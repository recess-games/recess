# How Recess works

```
 recess store ──── Unix socket ──── daemon ──── TCP ──── Android (Waydroid)
 store page,                        Waydroid session,     PCS, Play Store,
 library, sign-in                   PCS, idle stop        Recess's service, games
```

- **The store** (`src/recess/store/`) is Google's web page in QtWebEngine. The page asks for things
  ("install this game"), and Recess sends back the state of Android and of the library.
- **The daemon** (`src/recess/host/`) starts and stops Waydroid's session and talks to Android. It
  starts when something needs it, and stops, with Android, when nothing has used it for a while.
- **PCS** (Play Client Service) is Google's app inside Android that installs, updates, starts and
  closes games.
- **Recess's service** is ours. It says which games are installed and running, and does the few
  things PCS can't. It's part of the
  [Android image](https://github.com/recess-games/android-image), with the changes that give each
  game a window.

## The code

| Path | What's in it |
|---|---|
| `__main__.py` | the `recess` command |
| `constants.py` | values that must match the official client |
| `core/` | sign-in, tokens, settings, facts about this PC |
| `store/` | the store window, its bridge to the page, the library |
| `host/` | the daemon and its client, PCS's protocol, starting games |
| `android/` | Waydroid's session, setup, and the client for our service in Android |
| `proto/` | the message formats, generated; see [contributing](contributing.md#message-formats) |

## Setup

`recess android setup` does what can't be part of the image:

1. It downloads the official client's package from Google and keeps the files it needs: PCS, two
   Android libraries and the splash videos. They're Google's, so Recess never ships them.
2. As root, it puts the Android files in Waydroid's overlay folder, and adds a network rule: PCS
   connects to `10.0.2.2`, and the rule sends that to this PC. It also stops the desktop from
   offering to mount Android's disks, and opens the ports in ufw if that's active.

`recess android remove` undoes step 2.

## Signing in

`recess login` signs in through the browser. The store uses that sign-in, and the daemon uses it to
add the same account to Android. PCS then reports a device id and a token for the account, which
the store needs before it can install or update anything.

## An install

1. The page sends an install request through the bridge (`store/bridge.py`).
2. The library shows the game as pending, and the request goes to PCS through the daemon.
3. PCS has the Play Store install it, and reports the progress.
4. The daemon passes each change to the store, which updates the page.

Updates and uninstalls work the same way. A running game is closed before it's updated.

## Ports

All of them are on Waydroid's own network.

| Port | Who listens | For |
|---|---|---|
| 50050, 50051 | the daemon | PCS: one for each direction |
| 50052 | Recess's service in Android | JSON, one message a line |

The daemon's own socket is `$XDG_RUNTIME_DIR/recess/pcs.sock`, also JSON, one message a line
(`host/control.py`).

## Files

| Path | What's in it |
|---|---|
| `~/.config/recess/credentials.json` | the sign-in, readable only by you |
| `~/.local/share/recess/` | settings, Google's files, the store's browser data |
| `~/.cache/recess/` | logs, temporary downloads |
