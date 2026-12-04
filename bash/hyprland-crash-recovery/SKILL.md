---
name: hyprland-crash-recovery
license: Apache-2.0
compatibility: Linux desktop running Hyprland under uwsm with systemd user services. The cursor branch assumes Omarchy's startup cursor; the rest needs only hyprctl, systemctl --user, journalctl and coredumpctl.
description: >
  Recover a Hyprland desktop after the compositor crashed and restarted:
  point commands at the new instance, restart the user services and apps
  still tied to the old one, and put the cursor theme back. Use when
  Hyprland shows its safe mode banner or restarted unexpectedly, or when,
  after a crash, hyprctl says it can't connect to a socket, an app's global
  shortcut keybinds do nothing, the cursor has the wrong theme or size, or
  the wallpaper, bar or a background app is gone or stuck.
---

# Hyprland Crash Recovery

When Hyprland crashes, uwsm's `start-hyprland` starts a new instance with a new instance signature, and so a new control socket. Everything that started under the old one keeps its address and its dead Wayland connection: shells, user services and apps. Recovery means finding what's still tied to the old instance and moving it over. Fix only what the crash broke.

## 1. Confirm the crash and find the new instance

- `coredumpctl list Hyprland --since -1d` gives the crash time. The user journal has `start-hyprland ]: Hyprland exit not-cleanly, restarting` at the same moment, and Hyprland writes a crash report under `~/.cache/hyprland/`.
- uwsm puts the new signature into the systemd user environment: `systemctl --user show-environment` and read `HYPRLAND_INSTANCE_SIGNATURE`. Its directory under `$XDG_RUNTIME_DIR/hypr/` is the one whose `.socket.sock` answers.
- Before saying what caused the crash, compare its time with what you ran. Read the top frames of the backtrace for the cause, and don't guess. Use `diagnose-crash`, if it's available, when the user wants the cause found.

## 2. Shells that still point at the old instance

Your own shell, and every terminal, Herdr pane or service started before the crash, still has the old `HYPRLAND_INSTANCE_SIGNATURE`. In those, `hyprctl` fails with `Couldn't connect to …/.socket.sock`.

- Run your `hyprctl` commands with the new signature in front of each one: `env HYPRLAND_INSTANCE_SIGNATURE=<new> hyprctl …`.
- Tools that run inside the agent's service, such as OpenCode's Code Mode namespaces, inherit its old address too. When one fails with that socket error, run the same CLI from the shell with the `env` prefix.
- Give the user the `export HYPRLAND_INSTANCE_SIGNATURE=<new>` line for their open shells. Terminals opened after the restart are already right.
- Leave Herdr's server and the OpenCode service alone unless the user agrees: restarting them closes every pane and the session you're running in.

## 3. User services

List running user services with their start time, and read each one's journal since the crash. Restart a service when it started before the crash and either logs trouble with the old socket or Wayland, or is a Wayland client: a wallpaper daemon, input method, dictation or other app with global shortcuts, a portal, or anything that calls `hyprctl`.

- Check the logs as well as the unit state. A Wayland client can hang while it shuts down and still show `active (running)`, so systemd never restarts it. Look for repeated "still quitting" or similar lines.
- Skip services that started after the crash, which often includes the Hyprland portal and anything uwsm or Hyprland's autostart brought up again. Also skip services that never touch the desktop.
- Don't restart `wayland-wm@*`, `wayland-session-bindpid@*`, PipeWire or D-Bus. They belong to the session itself.
- After restarting, check the logs again for a line saying it reached the new instance, and for new errors.

## 4. Global shortcuts

A Hyprland bind that calls `global` does nothing until the app has registered that shortcut again with the new instance. `hyprctl globalshortcuts` must list every ID the binds use. If an app's IDs are missing, restart the app or its service and check again.

## 5. The cursor

Omarchy hides the cursor at startup and sets the real theme once the session is up. A crash restart can skip that last step, leaving the default arrow or the wrong size.

- `hyprctl -j getoption cursor:invisible`, `cursor:enable_hyprcursor` and `cursor:sync_gsettings_theme` should read false, true and true. `hyprctl eval` prints only `ok`, so it can't be used to read values.
- Take the theme and size from `HYPRCURSOR_THEME` and `HYPRCURSOR_SIZE` in the systemd user environment or the Hyprland config, then apply them:
  - `hyprctl setcursor <theme> <size>` for Hyprland and Wayland apps.
  - `XCURSOR_THEME=<theme> XCURSOR_SIZE=<size> DISPLAY=:0 xsetroot -cursor_name left_ptr` for X11 apps under Xwayland.
- An app that was already open may keep the old cursor until it restarts.

## 6. Apps and the report

Apps in `app-Hyprland-*.scope` units died with the compositor. Autostart entries run again in the new instance, but apps the user opened by hand need opening again. Tell the user which ones were running before the crash; the journal lists each scope as it stops.

Report what crashed and when, what you restarted and why, what you left alone (with the command the user can run), and anything they need to reopen.
