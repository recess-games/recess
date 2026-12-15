#!/usr/bin/env python3
"""Extract the protobuf schemas the client needs from the official client's descriptors.

    python tools/extract_protos.py            # regenerate src/recess/proto/defs/
    python tools/extract_protos.py --check    # exit 1 if defs/ is stale

Input: artifacts/protos/all.desc (never committed) and the types listed in
src/recess/proto/roots.txt. Output: the .proto files for those types and everything they
reference, plus the *_pb2.py / *_pb2.pyi that protoc generates from them.

What is kept, and what isn't:
- Pruned by type, not by file: only the messages, enums and services reachable from the roots.
  A nested type keeps its whole top-level message.
- Kept: everything that affects the wire or the generated classes: field numbers, types, labels,
  oneofs, proto3 `optional`, maps, proto2 defaults, `packed`, editions `features`, `allow_alias`,
  reserved ranges and names.
- Dropped: every other option (Google-internal annotations: jspb, datapol, …) and extensions.
  Imports are recomputed from the types actually referenced.
- Package names and type names are unchanged, so the wire format and the type URLs match the
  official client. File paths get the prefix recess/proto/defs/, so the generated modules
  import each other; well-known types (google/protobuf/*) come from the protobuf runtime.

Needs protoc on PATH. The generated code requires a protobuf runtime at least as new as protoc's
(see pyproject.toml).
"""

from __future__ import annotations

import argparse
import filecmp
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

from google.protobuf import descriptor_pb2 as dpb

REPO = Path(__file__).resolve().parent.parent
DEFAULT_DESC = REPO / "artifacts" / "protos" / "all.desc"
DEFAULT_ROOTS = REPO / "src" / "recess" / "proto" / "roots.txt"
SRC = REPO / "src"
PREFIX = "recess/proto/defs/"
MARKER = "README.md"
WKT_DIR = "google/protobuf/"

T_GROUP, T_MESSAGE, T_ENUM = 10, 11, 14
LABEL_REQUIRED, LABEL_REPEATED = 2, 3
SCALAR = {
    1: "double", 2: "float", 3: "int64", 4: "uint64", 5: "int32", 6: "fixed64", 7: "fixed32",
    8: "bool", 9: "string", 12: "bytes", 13: "uint32", 15: "sfixed32", 16: "sfixed64",
    17: "sint32", 18: "sint64",
}  # fmt: skip


class ExtractError(Exception):
    pass


# --- index -------------------------------------------------------------------


@dataclass
class Index:
    """Every file by name, and which files define each fully qualified name (".pkg.Name")."""

    files: dict[str, dpb.FileDescriptorProto]
    defined_in: dict[str, list[str]] = field(default_factory=dict)
    symbols: dict[str, set[str]] = field(default_factory=dict)  # file -> names it defines

    @classmethod
    def load(cls, path: Path) -> Index:
        fds = dpb.FileDescriptorSet.FromString(path.read_bytes())
        index = cls(files={f.name: f for f in fds.file})
        for f in fds.file:
            names = index.symbols.setdefault(f.name, set())
            scope = f".{f.package}" if f.package else ""
            for m in f.message_type:
                _collect_message(m, scope, names)
            for e in f.enum_type:
                names.add(f"{scope}.{e.name}")
            for s in f.service:
                names.add(f"{scope}.{s.name}")
            for name in names:
                index.defined_in.setdefault(name, []).append(f.name)
        return index

    def visible_files(self, file_name: str) -> list[str]:
        """The files whose definitions `file_name` can see: itself, its imports, and anything
        those re-export with `import public`, transitively."""
        seen, out = set(), [file_name]
        f = self.files[file_name]
        stack = list(f.dependency)
        while stack:
            dep = stack.pop()
            if dep in seen or dep not in self.files:
                continue
            seen.add(dep)
            out.append(dep)
            d = self.files[dep]
            stack += [d.dependency[i] for i in d.public_dependency]
        return out

    def resolve(self, type_name: str, from_file: str) -> str:
        """The file that defines `type_name` as seen from `from_file`."""
        candidates = self.defined_in.get(type_name, [])
        visible = [c for c in self.visible_files(from_file) if c in candidates]
        if len(visible) == 1:
            return visible[0]
        if not visible and len(candidates) == 1:
            return candidates[0]
        raise ExtractError(
            f"{type_name} (used in {from_file}) resolves to {visible or candidates or 'nothing'}"
        )

    def resolve_root(self, root: str) -> tuple[str, str]:
        """A roots.txt entry, "pkg.Name" or "pkg.Name@path/to/file.proto", to (file, ".pkg.Name")."""
        name, _, file_name = root.partition("@")
        full = "." + name.lstrip(".")
        candidates = self.defined_in.get(full, [])
        if file_name:
            if file_name not in candidates:
                raise ExtractError(f"root {root}: {full} is not defined in {file_name}")
            return file_name, full
        if len(candidates) != 1:
            hint = "" if not candidates else f"; pick one with {name}@<file>: {candidates}"
            raise ExtractError(f"root {root}: defined in {len(candidates)} files{hint}")
        return candidates[0], full


def _collect_message(m: dpb.DescriptorProto, scope: str, names: set[str]) -> None:
    full = f"{scope}.{m.name}"
    names.add(full)
    for n in m.nested_type:
        _collect_message(n, full, names)
    for e in m.enum_type:
        names.add(f"{full}.{e.name}")


# --- closure -----------------------------------------------------------------


def top_level(index: Index, file_name: str, full: str) -> str:
    """The top-level definition that contains `full` (itself if top-level)."""
    package = index.files[file_name].package
    prefix = f".{package}." if package else "."
    if not full.startswith(prefix):
        raise ExtractError(f"{full} is outside {file_name}'s package {package!r}")
    return prefix + full[len(prefix) :].split(".")[0]


def find_top(f: dpb.FileDescriptorProto, full: str):
    scope = f".{f.package}" if f.package else ""
    for group in (f.message_type, f.enum_type, f.service):
        for item in group:
            if f"{scope}.{item.name}" == full:
                return item
    raise ExtractError(f"{full} not found in {f.name}")


def message_references(m: dpb.DescriptorProto) -> list[str]:
    refs = []
    for fd in m.field:
        if fd.type == T_GROUP:
            raise ExtractError(f"proto2 groups aren't supported ({m.name}.{fd.name})")
        if fd.type in (T_MESSAGE, T_ENUM):
            refs.append(fd.type_name)
    for n in m.nested_type:
        refs += message_references(n)
    return refs


def references(item) -> list[str]:
    if isinstance(item, dpb.DescriptorProto):
        return message_references(item)
    if isinstance(item, dpb.ServiceDescriptorProto):
        return [x for meth in item.method for x in (meth.input_type, meth.output_type)]
    return []


def closure(index: Index, roots: list[str]) -> tuple[dict[str, list[str]], dict[str, set[str]]]:
    """Top-level definitions to keep, per file, and each kept file's imports."""
    keep: dict[str, list[str]] = {}
    imports: dict[str, set[str]] = {}
    queue = []
    for root in roots:
        file_name, full = index.resolve_root(root)
        queue.append((file_name, top_level(index, file_name, full)))

    seen = set()
    while queue:
        file_name, full = queue.pop()
        if (file_name, full) in seen:
            continue
        seen.add((file_name, full))
        keep.setdefault(file_name, []).append(full)
        imports.setdefault(file_name, set())
        for ref in references(find_top(index.files[file_name], full)):
            target = index.resolve(ref, file_name)
            if target.startswith(WKT_DIR):
                imports[file_name].add(target)  # from the protobuf runtime, not extracted
                continue
            if target != file_name:
                imports[file_name].add(target)
            queue.append((target, top_level(index, target, ref)))
    return keep, imports


# --- pruning -----------------------------------------------------------------


def prune_file(
    f: dpb.FileDescriptorProto, keep: list[str], imports: set[str]
) -> dpb.FileDescriptorProto:
    out = dpb.FileDescriptorProto(name=PREFIX + f.name, package=f.package, syntax=f.syntax)
    if f.HasField("edition"):
        out.edition = f.edition
    if f.options.HasField("features"):
        out.options.features.CopyFrom(f.options.features)
    out.dependency.extend(sorted(d if d.startswith(WKT_DIR) else PREFIX + d for d in imports))

    scope = f".{f.package}" if f.package else ""
    wanted = set(keep)
    for m in f.message_type:
        if f"{scope}.{m.name}" in wanted:
            out.message_type.add().CopyFrom(_strip_message(m))
    for e in f.enum_type:
        if f"{scope}.{e.name}" in wanted:
            out.enum_type.add().CopyFrom(_strip_enum(e))
    for s in f.service:
        if f"{scope}.{s.name}" in wanted:
            svc = out.service.add()
            svc.CopyFrom(s)
            svc.ClearField("options")
            for meth in svc.method:
                meth.ClearField("options")
    return out


def _strip_message(m: dpb.DescriptorProto) -> dpb.DescriptorProto:
    out = dpb.DescriptorProto()
    out.CopyFrom(m)
    out.ClearField("options")
    out.ClearField("extension")
    if m.options.map_entry:
        out.options.map_entry = True
    if m.options.HasField("features"):
        out.options.features.CopyFrom(m.options.features)
    for fd in out.field:
        packed = fd.options.packed if fd.options.HasField("packed") else None
        features = dpb.FeatureSet()
        features.CopyFrom(fd.options.features)
        fd.ClearField("options")
        fd.ClearField("json_name")
        if packed is not None:
            fd.options.packed = packed
        if features.ByteSize():
            fd.options.features.CopyFrom(features)
    for o in out.oneof_decl:
        o.ClearField("options")
    del out.nested_type[:]
    out.nested_type.extend(_strip_message(n) for n in m.nested_type)
    del out.enum_type[:]
    out.enum_type.extend(_strip_enum(e) for e in m.enum_type)
    return out


def _strip_enum(e: dpb.EnumDescriptorProto) -> dpb.EnumDescriptorProto:
    out = dpb.EnumDescriptorProto()
    out.CopyFrom(e)
    out.ClearField("options")
    if e.options.allow_alias:
        out.options.allow_alias = True
    if e.options.HasField("features"):
        out.options.features.CopyFrom(e.options.features)
    for v in out.value:
        v.ClearField("options")
    return out


# --- rendering ---------------------------------------------------------------


def _features(features: dpb.FeatureSet) -> list[str]:
    """`features.x = Y` items for the core features that are set (language extensions dropped)."""
    items = []
    for fd, value in features.ListFields():
        if fd.is_extension:
            continue
        if fd.enum_type is not None:
            value = fd.enum_type.values_by_number[value].name
        items.append(f"features.{fd.name} = {value}")
    return items


def _quote(text: str) -> str:
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


def _field_options(fd: dpb.FieldDescriptorProto, editions: bool) -> str:
    opts = []
    if fd.HasField("default_value"):
        v = fd.default_value
        opts.append(f"default = {_quote(v) if fd.type in (9, 12) else v}")
    if fd.options.HasField("packed"):
        opts.append(f"packed = {str(fd.options.packed).lower()}")
    feats = _features(fd.options.features)
    if (
        editions
        and fd.label == LABEL_REQUIRED
        and not fd.options.features.HasField("field_presence")
    ):
        feats.append("features.field_presence = LEGACY_REQUIRED")
    opts += feats
    return f" [{', '.join(opts)}]" if opts else ""


def _type(fd: dpb.FieldDescriptorProto) -> str:
    return fd.type_name if fd.type in (T_MESSAGE, T_ENUM) else SCALAR[fd.type]


def _render_field(fd, syntax, maps, ind, in_oneof=False) -> str:
    editions = syntax == "editions"
    if fd.label == LABEL_REPEATED and fd.type_name in maps:
        k, v = maps[fd.type_name]
        return f"{ind}map<{_type(k)}, {_type(v)}> {fd.name} = {fd.number}{_field_options(fd, editions)};"
    label = ""
    if not in_oneof:
        if fd.label == LABEL_REPEATED:
            label = "repeated "
        elif editions:
            label = ""  # presence comes from features
        elif fd.label == LABEL_REQUIRED:
            label = "required "
        elif syntax == "proto2" or fd.proto3_optional:
            label = "optional "
    return f"{ind}{label}{_type(fd)} {fd.name} = {fd.number}{_field_options(fd, editions)};"


def _render_enum(e: dpb.EnumDescriptorProto, ind: str) -> list[str]:
    out = [f"{ind}enum {e.name} {{"]
    if e.options.allow_alias:
        out.append(f"{ind}  option allow_alias = true;")
    out += [f"{ind}  option {item};" for item in _features(e.options.features)]
    out += [f"{ind}  {v.name} = {v.number};" for v in e.value]
    for r in e.reserved_range:
        out.append(f"{ind}  reserved {r.start}{'' if r.end == r.start else f' to {r.end}'};")
    if e.reserved_name:
        out.append(f"{ind}  reserved {', '.join(_quote(n) for n in e.reserved_name)};")
    return out + [f"{ind}}}"]


def _render_message(m: dpb.DescriptorProto, scope: str, syntax: str, ind: str) -> list[str]:
    full = f"{scope}.{m.name}"
    maps = {
        f"{full}.{n.name}": (n.field[0], n.field[1]) for n in m.nested_type if n.options.map_entry
    }
    out = [f"{ind}message {m.name} {{"]
    out += [f"{ind}  option {item};" for item in _features(m.options.features)]
    for e in m.enum_type:
        out += _render_enum(e, ind + "  ")
    for n in m.nested_type:
        if not n.options.map_entry:
            out += _render_message(n, full, syntax, ind + "  ")

    synthetic = {fd.oneof_index for fd in m.field if fd.proto3_optional}
    done = set()
    for fd in m.field:
        if fd.HasField("oneof_index") and fd.oneof_index not in synthetic:
            if fd.oneof_index in done:
                continue
            done.add(fd.oneof_index)
            out.append(f"{ind}  oneof {m.oneof_decl[fd.oneof_index].name} {{")
            out += [
                _render_field(g, syntax, maps, ind + "    ", in_oneof=True)
                for g in m.field
                if g.HasField("oneof_index") and g.oneof_index == fd.oneof_index
            ]
            out.append(f"{ind}  }}")
        else:
            out.append(_render_field(fd, syntax, maps, ind + "  "))

    for r in m.extension_range:
        out.append(f"{ind}  extensions {r.start} to {'max' if r.end >= 536870912 else r.end - 1};")
    for r in m.reserved_range:
        out.append(
            f"{ind}  reserved {r.start}{'' if r.end - 1 == r.start else f' to {r.end - 1}'};"
        )
    if m.reserved_name:
        out.append(f"{ind}  reserved {', '.join(_quote(n) for n in m.reserved_name)};")
    return out + [f"{ind}}}"]


def render(f: dpb.FileDescriptorProto, source_name: str) -> str:
    syntax = f.syntax or "proto2"
    out = [
        f"// Extracted by tools/extract_protos.py from the official client's {source_name}.",
        "// Pruned to the types this client uses. Do not edit: rerun the tool.",
    ]
    if syntax == "editions":
        out.append(f'edition = "{dpb.Edition.Name(f.edition).removeprefix("EDITION_")}";')
    else:
        out.append(f'syntax = "{syntax}";')
    if f.package:
        out.append(f"package {f.package};")
    out.append("")
    out += [f'import "{d}";' for d in f.dependency]
    if f.dependency:
        out.append("")
    out += [f"option {item};" for item in _features(f.options.features)]
    if f.options.HasField("features"):
        out.append("")
    scope = f".{f.package}" if f.package else ""
    for s in f.service:
        out.append(f"service {s.name} {{")
        for meth in s.method:
            cs = "stream " if meth.client_streaming else ""
            ss = "stream " if meth.server_streaming else ""
            out.append(
                f"  rpc {meth.name}({cs}{meth.input_type}) returns ({ss}{meth.output_type});"
            )
        out += ["}", ""]
    for e in f.enum_type:
        out += _render_enum(e, "") + [""]
    for m in f.message_type:
        out += _render_message(m, scope, syntax, "") + [""]
    return "\n".join(out).rstrip() + "\n"


# --- output ------------------------------------------------------------------

README = """\
# Extracted protobuf schemas

Generated by `tools/extract_protos.py` from the official client's descriptors: do not edit.
To add a type, list it in `../roots.txt` and rerun the tool.

These are interface definitions for the messages this client exchanges with Google's software,
pruned to what it uses, so it stays wire-compatible. Package and type names are Google's.
"""


def read_roots(path: Path) -> list[str]:
    roots = []
    for line in path.read_text().splitlines():
        line = line.split("#", 1)[0].strip()
        if line:
            roots.append(line)
    if not roots:
        raise ExtractError(f"{path} lists no roots")
    return roots


def generate(desc: Path, roots_file: Path, src_root: Path) -> list[str]:
    """Write the pruned .proto files and protoc's output under src_root/recess/proto/defs.
    Returns the written .proto paths, relative to src_root."""
    index = Index.load(desc)
    keep, imports = closure(index, read_roots(roots_file))

    defs = src_root / PREFIX
    defs.mkdir(parents=True)
    (defs / MARKER).write_text(README)

    protos = []
    for file_name in sorted(keep):
        pruned = prune_file(index.files[file_name], keep[file_name], imports[file_name])
        if any(not part.isidentifier() for part in Path(pruned.name).parent.parts):
            raise ExtractError(f"{pruned.name}: folder names must be Python identifiers")
        path = src_root / pruned.name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(render(pruned, desc.name))
        protos.append(pruned.name)

    protoc = shutil.which("protoc")
    if protoc is None:
        raise ExtractError("protoc not found on PATH")
    subprocess.run(
        [protoc, f"-I{src_root}", f"--python_out={src_root}", f"--pyi_out={src_root}", *protos],
        check=True,
    )

    for folder in [defs, *(p for p in defs.rglob("*") if p.is_dir())]:
        (folder / "__init__.py").touch()
    return protos


def tree(root: Path) -> set[Path]:
    return {
        p.relative_to(root) for p in root.rglob("*") if p.is_file() and "__pycache__" not in p.parts
    }


def check(desc: Path, roots_file: Path) -> list[str]:
    """Differences between the committed defs/ and a fresh extraction."""
    with tempfile.TemporaryDirectory() as tmp:
        generate(desc, roots_file, Path(tmp))
        fresh, current = Path(tmp) / PREFIX, SRC / PREFIX
        new, old = tree(fresh), tree(current) if current.exists() else set()
        problems = [f"missing: {p}" for p in sorted(new - old)]
        problems += [f"extra: {p}" for p in sorted(old - new)]
        problems += [
            f"differs: {p}"
            for p in sorted(new & old)
            if not filecmp.cmp(fresh / p, current / p, shallow=False)
        ]
        return problems


def write(desc: Path, roots_file: Path) -> list[str]:
    defs = SRC / PREFIX
    if defs.exists():
        if not (defs / MARKER).exists():
            raise ExtractError(f"{defs} exists but has no {MARKER}: not ours, not deleting it")
        shutil.rmtree(defs)
    return generate(desc, roots_file, SRC)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--desc", type=Path, default=DEFAULT_DESC, help="FileDescriptorSet to read")
    parser.add_argument("--roots", type=Path, default=DEFAULT_ROOTS, help="root types, one a line")
    parser.add_argument("--check", action="store_true", help="only report whether defs/ is stale")
    args = parser.parse_args(argv)

    try:
        if args.check:
            problems = check(args.desc, args.roots)
            for p in problems:
                print(p)
            print(
                "defs/ is stale: rerun tools/extract_protos.py" if problems else "defs/ is current"
            )
            return 1 if problems else 0
        protos = write(args.desc, args.roots)
    except (ExtractError, OSError, subprocess.CalledProcessError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    print(f"wrote {len(protos)} files to {SRC / PREFIX}:")
    for p in protos:
        print(f"  {p.removeprefix(PREFIX)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
