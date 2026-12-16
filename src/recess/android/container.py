"""The changes Recess needs in Waydroid's container config. `waydroid init` and `waydroid upgrade`
overwrite them, so setup leaves a mark in the file: without it, setup has to run again.
"""

import logging
import os
import re
from pathlib import Path

log = logging.getLogger(__name__)

CONFIG = "var/lib/waydroid/lxc/waydroid/config"  # relative to the root
MARK = "# Set up by Recess\n"
SETUP_NEEDED = (
    "Waydroid isn't set up for Recess, or was initialized or upgraded since. Some games may not "
    "start. Stop Waydroid (`waydroid session stop`), then run `recess android setup`."
)
# Android devices don't set no_new_privs, and some games crash with it on.
_ON = re.compile(r"^[ \t]*lxc\.no_new_privs[ \t]*=[ \t]*1[ \t]*$", re.MULTILINE)
# The comment tells remove() that the setting was ours.
_OFF = "# Changed by Recess\nlxc.no_new_privs = 0"


def install(root: Path = Path("/")) -> None:
    """Make the changes, and leave the mark."""
    config = root / CONFIG
    text = _read(config)
    if text is None:
        return
    new = _ON.sub(_OFF, text)
    if not new.startswith(MARK):
        new = MARK + new
    if new != text:
        _write(config, new)
        log.info("set up %s", config)


def remove(root: Path = Path("/")) -> None:
    """Undo install()."""
    config = root / CONFIG
    text = _read(config)
    if text is None:
        return
    new = text.removeprefix(MARK).replace(_OFF, "lxc.no_new_privs = 1")
    if new != text:
        _write(config, new)


def is_set_up(root: Path = Path("/")) -> bool:
    """Whether setup ran since Waydroid last wrote its config. True when that can't be told."""
    try:
        text = _read(root / CONFIG)
    except OSError:
        return True
    return text is not None and text.startswith(MARK)


def _read(config: Path) -> str | None:
    try:
        return config.read_text()
    except FileNotFoundError:
        return None


def _write(config: Path, text: str) -> None:
    tmp = config.with_name(f".{config.name}.recess-tmp")
    tmp.write_text(text)
    tmp.chmod(0o644)
    os.replace(tmp, config)
