---
name: tauri-best-practices
description: Build or review a Tauri 2 desktop app - commands, typed IPC (tauri-specta), events vs channels, large data, state, capabilities, CSP, offline rules, installer and app size. Use when the UI needs something from Rust, when adding a command, job, window, plugin or capability, or when changing tauri.conf.json or the installer.
metadata:
  stage: stack
---

# Tauri 2 best practices

## Goal

A light, fast, offline desktop app: Rust owns the system, the WebView only draws.

## When to use

- New or changed `#[tauri::command]`, event, channel, job, window, plugin, capability, CSP or bundle setting.

Not for: pure Rust logic → `rust-best-practices`; UI → `react-best-practices`.

## Rules

### Process split

- The core (Rust) process owns files, settings, projects, dialogs and all OS access.
- The WebView renders and calls typed commands. No business rules that need the disk live in TS.

### Commands

- Commands live in modules (`commands/project.rs`), are thin: parse input, call a domain crate, map the error.
- `async fn` for anything that does IO; never block the main thread.
- Return `Result<T, IpcError>` where `IpcError` is one serializable type `{ code, message }`.
- Types exported with tauri-specta to a generated TS package; the UI never calls raw `invoke("name")`.
- `build.removeUnusedCommands: true` in `tauri.conf.json`.

### Moving data

| Need | Use |
| --- | --- |
| Request → reply, small JSON | command |
| Progress, logs, frames, ordered stream | `tauri::ipc::Channel<T>` passed to the command |
| Rare app-wide notice (settings changed) | event (`emit`), not for high frequency |
| Large binary reply (image, video chunk) | `tauri::ipc::Response` (skips JSON) |
| Large binary upload | raw request body (`tauri::ipc::Request`) or a file path chosen in Rust |

- Never base64 big data through JSON.
- Long work is a job: returns an id, streams progress on a channel, supports cancel.

### State

- `app.manage(...)` once at setup; read with `State<'_, T>`. No extra `Arc` for managed state.
- `std::sync::Mutex` unless the guard crosses `.await`. Type aliases for state types (a wrong `State<T>` fails only at runtime).

### Security (offline app)

- Capabilities in `src-tauri/capabilities/*.json`, one file per window, least privilege: list single permissions, not `default` sets.
- No `fs`, `http`, `shell` plugins exposed to the WebView. File dialogs and file IO happen in Rust.
- CSP set explicitly: `default-src 'self'`, `connect-src ipc: http://ipc.localhost`, `img-src 'self' blob: data:`, no remote origins, no CDN scripts. Add `'wasm-unsafe-eval'` only if WASM is used.
- No network at all, unless a spec adds a signed updater by ADR.
- Treat file contents and metadata as data, never as HTML.

### Size and speed

- Release profile from `rust-best-practices`.
- Vite production build with code splitting; heavy screens lazy-loaded.
- Bundle only needed fonts and assets; compress images; no dev tools in release.
- Installer: NSIS, per-user install, WebView2 bootstrapper (`embedBootstrapper` or download) chosen in the spec.
- App identifier is permanent once shipped: changing it orphans user data.

## Steps

1. Read `.agents/project.md` and the spec's IPC decisions.
2. Add or change the command in Rust with a test, regenerate bindings, use them from TS.
3. Update the capability file for exactly that command.
4. Run the routine checks; for bundle changes also build the installer and record its size.

## Output

Command + generated binding + capability entry + tests; review lists any wider permission, raw invoke, blocking call or network use as a finding.

## References

- Calling Rust (commands, errors, Response): https://v2.tauri.app/develop/calling-rust/
- Calling the frontend (events vs channels): https://v2.tauri.app/develop/calling-frontend/
- State management: https://v2.tauri.app/develop/state-management/
- Capabilities: https://v2.tauri.app/security/capabilities/
- CSP: https://v2.tauri.app/security/csp/
- Process model: https://v2.tauri.app/concept/process-model/
- App size: https://v2.tauri.app/concept/size/
- Releases: https://v2.tauri.app/release/
