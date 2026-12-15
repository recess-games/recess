# Recess

Play Android games from Google Play on Linux. Recess opens the Google Play Games store in its own
window, installs games into [Waydroid](https://waydro.id), and runs each game in a window of its
own.

Recess is an unofficial project. It isn't affiliated with or endorsed by Google.

> Recess signs in the way Google's own client does. Google doesn't support this and could block it
> at any time. Use it at your own risk.

## What you need

- An x86_64 PC with a Wayland desktop and a GPU that Waydroid supports
- [Waydroid](https://docs.waydro.id/usage/install-on-desktops)
- Python 3.12 or newer, and [pipx](https://pipx.pypa.io)
- nftables, polkit, `erofs-utils` and `e2fsprogs`
- About 4 GB of free space during setup, plus room for your games

## Install

1. Install Recess from a copy of this repository:

   ```sh
   pipx install .
   ```

2. Give Waydroid the [Recess Android image](https://github.com/recess-games/android-image). It
   replaces the image Waydroid uses now:

   ```sh
   waydroid session stop
   sudo waydroid init -f -s GAPPS \
       -c https://recess-games.github.io/android-image/system \
       -v https://recess-games.github.io/android-image/vendor
   ```

   If you've used Waydroid before, its Android data won't work with this image. Move
   `~/.local/share/waydroid/data` somewhere else first.

3. Set it up. This downloads about 914 MB from Google once, then asks for your password:

   ```sh
   recess android setup
   ```

4. Sign in, and open the store:

   ```sh
   recess login
   recess store
   ```

The first start takes a few minutes, while Android gets ready and your account is added to it.

## Use

Install, play, update and uninstall games from the store. From a terminal:

| Command | What it does |
|---|---|
| `recess store` | open the store |
| `recess android status --wait 120` | start Android and wait until it's ready |
| `recess android launch PACKAGE` | start a game, such as `com.mobile.legends` |
| `recess android stop PACKAGE` | close a game |
| `recess android idle-stop MINUTES` | how long Android stays on when nothing uses it: 5 by default, 0 for always |
| `recess logout` | sign out of Recess; the account stays in Android |
| `recess android remove` | undo `recess android setup` |

**Fullscreen:** games open in a window. To change that for a game, start it once with
`recess android launch PACKAGE --window fullscreen`. Recess remembers it, also for the store's Play
button. `--window windowed` changes it back.

**Window rules:** a game's window has the app id `waydroid.PACKAGE`.

## Limits

- One game at a time. Running several at once isn't supported yet.
- No keyboard or mouse controls for games that only support touch.
- Android games only, not the store's PC games.
- The store is in English only.

## Problems

- **Something doesn't work:** run `recess -v store` to see more. The logs are
  `~/.cache/recess/daemon.log` and `~/.cache/recess/waydroid-session.log`.
- **The store opens, but Android never gets ready:** `recess android status` says why. After
  updating Recess, run `recess android setup` again.
- **A game doesn't show up, or won't start:** check that Waydroid runs the Recess image, with the
  command in step 2.

When you report a problem, include the logs, and remove anything private from them first.

## Licence

Recess is free software under the [GNU General Public License](LICENSE), version 3 or later.

That covers Recess's own code. The message formats in `src/recess/proto/defs/` and the client
values in `src/recess/constants.py` come from Google's client and are here only so that Recess can
work with Google's services. Google Play and Google Play Games are trademarks of Google LLC.

## More

- [How Recess works](docs/architecture.md)
- [Contributing](docs/contributing.md)
