# Contributing

## Getting started

```sh
python3 -m venv .venv
.venv/bin/pip install -e '.[dev]'
.venv/bin/pytest
```

The tests need no Google account, no Waydroid and no display. Before sending a change:

```sh
.venv/bin/ruff check src tests tools
.venv/bin/ruff format src tests tools
```

[How Recess works](architecture.md) explains the parts. To try a change for real, follow the
[README](../README.md#install) and run your copy with `.venv/bin/recess`.

## Rules

- **Never commit Google's files**, such as apps, libraries or videos. Recess downloads them on each
  user's PC.
- **Don't change what's sent to Google without a reason.** Header order, parameter order and
  encoding match the official client on purpose, and the tests check them. Recess sends no
  telemetry.
- **Values from the official client** go in `constants.py`, and nowhere else.
- **Add a test** for each fix and feature.
- **Comments say why**, when the code can't.

## Changing Android

The Android image has [its own repository](https://github.com/recess-games/android-image), which
explains how to build it and how to try a change without a full build.

If Recess needs something new from the image, raise `ro.recess.image` there and `MIN_IMAGE` in
`src/recess/android/overlay.py`. Setup then asks users to update.

## Message formats

`src/recess/proto/defs/` holds the formats of the messages exchanged with the store page and PCS.
They're generated, so don't edit them. To add one, list it in `src/recess/proto/roots.txt` and run
`tools/extract_protos.py`. That needs the official client's message descriptors in
`artifacts/protos/all.desc`. They aren't in this repository: if you don't have them, open an issue.

## Debugging

- `recess -v` logs more, and `-vv` logs everything.
- `recess store --devtools 9222` opens Chromium's developer tools on that port.
- `RECESS_HTTP_DEBUG=1` prints sign-in requests. **Its output contains your tokens: don't share it.**
- `RECESS_MACHINE_TIER=silver` (or `gold`, `diamond`) changes how powerful the store thinks this PC
  is.
- Waydroid can log Android's side: `sudo waydroid logcat`.
