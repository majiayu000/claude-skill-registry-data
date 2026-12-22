---
name: verify
description: Drive and prove behavior of Duragon, the local-first notes app (native GPUI Rust app `duragon`), live through the `duragon-drive` socket driver with real-window screenshots, or headless through `parity` and the test suite. Use to verify any UI or core change, run tests and clippy, or check idle CPU and the `--notes-mcp` server.
---

# Verify Duragon

Surfaces, in order of preference:

1. **Live app** (`duragon` built with `--features driver`, driven by `duragon-drive`). Use it to prove a keyboard-reachable behavior end to end on a real window, with a real screenshot.
2. **Headless harness** (`crates/app/src/verify/harness.rs`, the `test-support` tests, and `parity`). Use it for anything the live driver cannot reach (see Drive limits), for pixel baselines, and for motion at chosen clock times.
3. **Core and editor tests** for persistence, AI task plumbing, the editor model.

Feature recipes live in `features/README.md`. Read it, then the matching file.

All cargo runs inside `nix develop --command`, in the foreground, with `-p duragon-app` unless a task needs another crate. Never `cargo clean`. Never read or write the user's live data in `~/.local/share/dev.duragon.app/`. Always pass `--data-dir` a fresh temp dir (the scripts do).

## Launch

```sh
S=.claude/skills/verify/scripts
$S/launch.sh                 # no AI backend
$S/launch.sh --fake-claude   # AI calls answer with scripts/fake-claude.sh
```

It builds `duragon` and `duragon-drive` (debug, `driver` feature), starts the app on `/tmp/duragon-verify/<run>/data` with `DURAGON_DRIVER=<run>/driver.sock`, waits for `wait ready`, prints the run dir, and points `/tmp/duragon-verify/current` at it. A fresh data dir boots with one note, "Welcome to Duragon", and one Mind, "Duragon". Ready means the library loaded and the window drew, not only that the socket answers. The window appears on the user's desktop. Do not launch from a plain shell without the script: the binary needs the nix `LD_LIBRARY_PATH` (Wayland, xkbcommon, Vulkan) or it panics with "The wayland library could not be loaded".

Run state is in `$RUN/env` (`RUN`, `SOCK`, `PID`, `ROOT`). Set `DURAGON_VERIFY_RUN=<run dir>` to drive a run other than `current`.

## Doctor

```sh
$S/doctor.sh
```

Read-only. Checks the PID is alive and is this checkout's `target/debug/duragon`, the data dir is under `/tmp/duragon-verify`, the socket exists, and `wait ready` holds. Run it first whenever anything looks off. Exit 0 means worth driving.

## Drive

`$S/drive.sh <command>` is `duragon-drive` aimed at the current run. Commands come from `crates/app/src/verify/drive.rs` and `bin/duragon-drive.rs`. Snapshot fields are built in `verify/snapshot.rs`.

- `snapshot` returns JSON state: `ready`, `failure`, `open_note_id`, `open_note_title`, `notes[]` (id, title, folder_id, has_open_question), `folders[]`, `minds[]`, `layers[]` (what is open, such as `modal:customize:general`, `chat`, `modal:palette`, `find-bar`, `sidebar:pinned`), `sidebar`, `toast`, `just_my_words`, `last_action`, `theme`, `threads` (count, open_count, open_id, thinking), `editor` (blocks, widgets such as `inline-answer:<id>`, scroll_y).
- `keys "ctrl-n"` sends space-separated gpui keystrokes straight to the window (no focus needed). `type "text"` types characters. `Mod` is `ctrl` on Linux. It sends key-down only. GPUI presses a focused button on key-up of Enter or Space (`ClickEvent::Keyboard`), so `tab` moves the focus ring through a dialog, but `enter` or `space` on a focused button does nothing live (proven 2026-12-17 in Customize).
- `wait ready [ms]` and `wait note_drawn [ms]`. Any other predicate errors.
- `action open_note '{"id":"<id>"}'`, `action scroll_note '{"y":300}'`, `action scroll_code '{"index":0,"x":50}'`.
- `click` and `hover` are accepted but always answer `error: there is nothing to act on yet`. The `TestId` names (`NoteRow`, `SidebarTrash`, ...) exist in `verify/test_id.rs` and are used by headless tests, not by the live driver.

Default chords (`state/keymap.rs`): `ctrl-k` find or start a note, `ctrl-n` new note, `ctrl-j` chat, `ctrl-,` settings, `ctrl-f` find in note, `ctrl-shift-c` copy note, `ctrl-shift-e` export, `ctrl-shift-.` just my words, `ctrl-enter` ask Mind about selection, `escape` closes the newest open surface.

Drive limits. The live driver cannot click or press a focused button, so the sidebar (no chord), Trash, History, and every control inside a dialog are not live-drivable. Prove those headless: `nix develop --command cargo test -p duragon-app --features test-support --test <file> -- --test-threads=1` (`lifecycle.rs` trash and history, `shell.rs` folders, `p2_focusnav.rs` sidebar and dialog focus, `settings_customize.rs` and `p2_customize.rs` settings). Copy note (`ctrl-shift-c`) writes the user's system clipboard and export (`ctrl-shift-e`) opens a native save dialog, so prove both headless too (`lifecycle.rs`, `lifecycle_races.rs`). Say in the report which entry points you could not reach live.

The machine has no `python3`, `jq` or `sqlite3`. `snapshot` prints pretty JSON, so read fields with `grep '"open_note_title"'`, or flatten with `tr -d '\n '` and `grep -o '"layers":\[[^]]*\]'`. Count notes with `grep -c '"has_open_question"'`. Write the snapshot to a file before grepping it: piping into a reader that exits early panics `duragon-drive` with a broken pipe.

Pause 0.5 to 1 s after a key that opens a surface or a new note before typing, or the text is lost. Poll `snapshot` for AI results instead of sleeping long.

## Evidence

Runs keep proof in `/tmp/duragon-verify/<run>/evidence/`, outside the worktree and untouched by cleanup.

```sh
$S/shot.sh <name>     # prints /tmp/duragon-verify/<run>/evidence/<name>.png
$S/drive.sh snapshot > "$RUN/evidence/<name>.json"
```

`shot.sh` finds this run's window by PID with `hyprctl clients` and crops it with `grim`, so it never captures the user's own Duragon window. It needs Hyprland and the window visible on the active workspace (a window on another workspace or covered by another window captures what is on screen). The driver has no screenshot command. Headless screenshots come from `parity` (below).

Proof standards: drive the real user path with `keys` and `type`, not `action`, unless the feature has no key path. Capture the snapshot before and after the action as well as the screenshot. Check the side effect in state (`notes`, `threads`, `widgets`) as well as the pixels. The fake `claude` proves wiring only, never answer quality.

## Isolation

Verified 2026-12-15 while the user's release `duragon` was open: a second instance with its own `--data-dir` and its own `DURAGON_DRIVER` socket runs alongside it. There is no single-instance lock; the only shared state is the data dir and the socket path, and the scripts use a fresh `/tmp/duragon-verify/<run>` for both. Do not start an instance without `--data-dir`: it would open the user's notebook. Do not run a Vite or Tauri anything: the app is native now.

## Cleanup

```sh
$S/cleanup.sh
```

Kills only the PID recorded in `$RUN/env` (after checking `/proc/$PID/exe` is this checkout's binary), removes `$RUN/data` and the socket, and keeps `$RUN/evidence`, `app.log`, `build.log`. Run it after a failed attempt too. Never `pkill duragon` or kill by name: the user's own window has the same name. Delete old runs under `/tmp/duragon-verify/` only when their evidence is no longer needed.

## Headless visual parity (`parity`)

Renders named UI states offscreen with the wgpu headless renderer and diffs against baselines. Use it for pixel or motion questions, or when the live window is unavailable.

```sh
nix develop --command cargo run -p duragon-app --features test-support --bin parity -- --list
nix develop --command cargo run -p duragon-app --features test-support --bin parity -- --self-test --out /tmp/parity-selftest
nix develop --command cargo run -p duragon-app --features test-support --bin parity -- --gallery --out /tmp/parity-gallery
nix develop --command cargo run -p duragon-app --features test-support --bin parity -- --baseline <dir> --out /tmp/parity-out <state>...
```

## Tests and lints

```sh
nix develop --command cargo test --workspace -- --test-threads=1
nix develop --command cargo test -p duragon-app --features test-support -- --test-threads=1
nix develop --command cargo clippy --workspace --all-targets -- -D warnings
nix develop --command cargo clippy -p duragon-app --all-targets --features test-support -- -D warnings
```

- `duragon-core`: SQLite persistence, revisions, trash, AI tasks (fake `claude` via `tests/common.rs`), MCP server, credentials.
- `duragon-editor`: document model, schema, editing commands, Vim state machine, LaTeX scanner.
- `duragon-voice`: STT, VAD, TTS helper.
- `duragon-app`: views, state, editor integration, motion, headless visual and behavior tests.

## Release binary checks

```sh
nix develop --command cargo build --release -p duragon-app --bin duragon
```

`--notes-mcp` stdio server, against a fresh run's database (never the live one). Proven 2026-12-15 on the debug binary (`initialize` and `tools/list` answered, server `duragon_notes`); run it inside `nix develop` or with the nix `LD_LIBRARY_PATH`:

```sh
printf '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"verify","version":"0.1"}}}\n{"jsonrpc":"2.0","method":"notifications/initialized"}\n{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}\n' \
  | ./target/release/duragon --notes-mcp "$RUN/data/duragon.db" none
```

Idle CPU: start the release binary with `--data-dir <temp>` on a live Wayland window, sample `/proc/$PID/stat` utime+stime over 5 s (expect about 0 ticks idle), then kill that PID. A drawn-forever animation burns a core on X11 and Wayland alike, so this is the check for it.

## Gotchas

- AI features need a `claude` CLI. The app runs `$DURAGON_CLAUDE_BIN`, else `claude` from PATH, and the default provider is the Claude CLI. With no CLI installed, an addressed line or a chat message fails with no reply. `launch.sh --fake-claude` sets `DURAGON_CLAUDE_BIN` to a script that returns one canned answer to every call, logging calls to `$RUN/claude.calls` and stdin to `$RUN/claude.stdin` (each request's `TARGET` line says which passage it was about). The answer parses as an addressed-line or chat reply, a margin question and a selection question alike (`said: true`, `kind: question`, `quote: "monad"`, `message`, `drawing: false`). A margin question therefore lands only on a line containing "monad". A drawn reply cannot be shown live: `drawing: true` chains a Draw call that needs `{svg}`, which the fake does not return. Prove answer quality with the real CLI (`cargo test -p duragon-core --test real_cli -- --ignored --nocapture <test>`) and drawings with headless `p7_chat_drawings.rs`.
- The window theme follows the system. The test machine is dark.
- `target/` is per worktree. A first build in a new worktree takes minutes and gigabytes. Clean the worktree's target dir when finished with it.
