---
name: blood-lang
description: Write, test, build and ship Blood code (`.blood` files, `package.blood`/`workspace.blood`), use the Blood toolchain (blood check/test/build/pkg), decode Blood diagnostics, or work anywhere in the Blood ecosystem (blood-web, bloodshot, blood-sound, thorn, switchblade, crypt, bleed). Blood is anomalyco's self-hosting systems language — native + WASM, ownership without GC, compile-time service injection, refinement types, pre-alpha.
metadata:
  version: 1.0.0
personas:
  - DEV
  - ARCH
  - DEVX
  - QA
  - MOBILE
triggers:
  - blood
  - blood-lang
  - blood lang
  - .blood
  - blood-web
  - blood check
  - blood test
  - blood build
  - blood pkg
  - package.blood
  - workspace.blood
  - thorn
  - blood-p2p
  - blood ecosystem
  - بلوود
  - لغة بلوود
  - لغة blood
tech_stack:
  - blood
---

# Blood (`anomalyco/blood`, v0.0.x pre-alpha)

A stupidly fast, self-hosting language compiling to native (LLVM) and WebAssembly. Reference snapshot: **v0.0.30** (Dec 2026). Pre-alpha means syntax/CLI break between versions with zero back-compat — **always check the pin** in `workspace.blood`/`package.blood` (`toolchain: "X.Y.Z"`) before writing code, and prefer live queries (`blood map`, `blood show`, `blood guide`) over memory when the toolchain is installed. Migration path: `blood rewrite --to X.Y.Z [--apply]`.

Adapted from the official `skills/blood` in the MIT-licensed repo, extended with ecosystem intelligence. Mirrored references: `references/{language,traps,errors,packages}.md` are byte-identical to upstream v0.0.30 — **grep them when stuck, never read them upfront**.

## Version awareness (critical)

- Blood ships fast: v0.0.19 → v0.0.30 in ~2 weeks. Every fact here can drift.
- **First move in any Blood project:** read the toolchain pin. If the installed `blood --version` differs, either use `blood toolchain use <ver>` or write code for the PINNED version's syntax.
- Official migration docs: `blood guide upgrading`; upstream skill updates ship in the repo itself (`skills/blood/SKILL.md` in `anomalyco/blood`).

## Install (Windows — this machine)

Windows x86-64 is **experimental** in 0.x. Needs: **Clang 16+, `lld-link`, MSVC Build Tools, Windows SDK**.

```powershell
# Inspect first, then run:
powershell -File install.ps1   # https://raw.githubusercontent.com/anomalyco/blood/HEAD/tools/install/install.ps1
# installs to $env:LOCALAPPDATA\Programs\Blood\bin, adds to PATH; reopen shell; blood --version
```

LLVM on Windows: `winget install LLVM.LLVM` gives `clang.exe`/`lld-link.exe`/`wasm-ld.exe`. Set `$env:BLOOD_CC` if clang isn't found. WASM builds also need `wasm-ld` (`$BLOOD_WASM_LD`). Cache lives in `%LOCALAPPDATA%\blood\cache`. Fallback: `docs/windows-bootstrap.md` in the repo. macOS/Linux use `install.sh` + `blood update`; see `references/language.md` or the repo README.

## The workflow (never deviate)

1. **Before writing any helper, even small:** `blood pkg search <kw>` (offline catalog) + `blood map --sig 'std.*<kw>*'` — the first-party library is huge (~100 packages: `http`, `sql`, `csv`, `regex`, `ui`, `tui`, `mcp`, `tls`, `grpc`, `verify`...). Hand-rolling what exists is the #1 sin. Full catalog: `references/packages.md`.
2. **Inner loop:** edit → `blood test` (incremental; runs reaching tests only; may skip untested `main()`).
3. **Finish gate:** `blood check` + `blood lint`; `blood build` for binaries. Never edit files via check/test/build — only `lint --fix`/`rewrite` mutate.
4. Blood is **store-backed**: `--db DIR`/`$BLOOD_DB`; auto-syncs disk edits on default branch. `--json` on every verb for machine-readable output (exit 1 = diagnostics, 2 = usage refusal).
5. **Do NOT dump** `references/*.md` or `blood guide <topic>` upfront — grep one section when stuck. `blood show --docs std.Vec.get` prints one definition.

## Write this, not that (v0.0.30 essentials)

| Write | Not |
|---|---|
| `pub`/`priv` explicit on items & fields | bare items (parse as public today, flipping) |
| `let i: u64 = 0`; `i += 1` | `let mut` (rejected — `let` is mutable until borrowed) |
| `f(mut x)`, `f(move x)` at call site | `f(x)` for mut/move params |
| `.Some(x)`, `.Ok(v)`, `.Err(e)`, `.None` | `Option.Some { value: x }` |
| `f()?`, `f() ?? default`, `try f()`, `catch` | `.unwrap()` (does not exist) |
| `fn f(x: T) -> U needs { S } fails { E }` | needs/fails before `->` |
| `x.to_u64()`, `s.push(t)`, `"hi $n (${u.age + 1})"` | `as` casts, `+` on str, `"$u.age"` |
| `loop (i: u64 = 0) { continue(i + 1) }` | recursion for unbounded iteration (no tail-call guarantee) |
| `v.get_view(i)` / `v.get_cloned(i)` / `v[i]` | `v.get(i)?` (clones; silent-clone trap) |
| `if x is .Some(v)`, `let .Some(v) = x else { return }` | 2-arm match |
| `std.sys.Stdio.write_out(s)?` in `Host` | FFI prints |
| `pub fn main() -> u8` | `std.os.exit(1)` |
| `dbg(expr)` (stripped in release; banned in external deps) | ad-hoc prints |

Ownership core: zero-RC 24-byte buffers (`str` ≤23B inline SSO), one owner per heap allocation, `.clone()` explicit, affine by default / `linear struct` must-be-consumed / `@derive(Copy)` bitwise. Params borrow unless `mut`/`move`. Views don't keep buffers alive — `.to_owned()` a view. Generic `<T>` implies `Discard` — write `<T: ?Discard>` for linear payloads.

## The effect system (Blood's signature feature)

Everything outside the program is a **service** declared in `needs`, wired with `provide` + `layer`. The compiler resolves service calls statically.

```blood
fn page_size() -> u64 needs { std.sys.Fs } {
    let text = std.sys.Fs.read_text("page_size.txt") ?? ""
    std.num.parse_u64(text.trim()) ?? 25
}

test "reads page size" {
    provide { std.sys.MemFs } {   // in-memory FS — no disk touched
        std.sys.write_text("page_size.txt", "50\n")?
        assert page_size() == 50
    }
}
```

- `service` declares ops; `layer S.Impl: S` implements; `provide { S.Impl }` wires. Composite: `layer Host = { ... }`; `std.sys.Host` covers Fs/Clock/Process/Net/Env/Stdio/Random/TlsRoots (lazy per-use, never `std.os.Libc`).
- Name layers `Service.Impl`: `.Live` = production, `.Memory` = in-memory, `.Deterministic`/`.Fixed`/`.Null` for tests.
- `provide` topologically sorts layers, drops stateful ones LIFO; wrapping layers (`layer S.Wrap: S needs { S }` with `..` delegation) chain middleware-style.
- Tests wire host layers directly; non-`main` helpers must declare matching `needs`.

## Testing (built-in, first-class)

- `test "name" { assert cond }` beside code. Property testing: `test "x" (seed: u64, mut random: std.Tape)` — auto-shrinks failures, prints `--replay` token.
- `blood test --seeds 0:100`, `--fuzz 10s`, `--trace`, `--engine vm|native`.
- Model checking via `pkg/verify`; deterministic simulation via `std.sim` (SimHost, SimNet, SimClock, fault injection: partition/heal/disk_crash).
- `@budget(max_heap_allocs: 0)` on test wrappers proves allocation-free paths.
- Traps are unchecked-ownership-free but real: `integer_overflow` (checked arithmetic even in release!), `bounds_check`, `division_by_zero`, `utf8_boundary`. Native binaries exit 101 on trap.

## Crypto/TLS — no default backend

Real apps MUST wire `provide { crypto.awslc.Sys, crypto.awslc.Live, tls.awslc.Sys, tls.awslc.Live }` (AWS-LC audited, `allow_ffi: true`). Tests may use `crypto.Unaudited`/`tls.Unaudited` (pure Blood, unaudited). `tls.Disabled` rejects TLS. `http`/`grpc`/`pg`/`redis`/`jwt` fail without these.

## Security traps for reviewers

- `std.Map`/`Set`/`OrderedMap` are **unseeded** — HashDoS-able. Use `std.SecureMap` for untrusted keys.
- Secrets: `std.Redacted<T>` (never logs), `std.crypto.Secret` for `volatile_zero`.
- No CORS-equivalent footguns in core, but `http` server CSRF/`__Host-` cookies are in `blood-web`'s `web.http`, not automatic in raw `pkg/http`.
- Zero `unsafe` in `.blood` files — it's not a user-facing feature at all; FFI is the trust boundary (`allow_ffi`).

## CLI map

| Need | Command |
|---|---|
| New project | `blood new app [--lib\|--workspace]` → `cd app && blood test` |
| Inspect API | `blood show --docs std.sys.Fs` / `blood map --sig 'std.text.*'` / `blood guide <topic>` |
| Packages | `blood pkg search/add/info/why/lock/fetch` (`add` prints needed `Grant`s/`--caps`/`--allow-ffi` — add them, re-run) |
| Check/test/build | `blood check` / `blood test [-k x] [--release]` / `blood build ENTRY -o out [--target wasm32-unknown-unknown] [--emit exe\|dylib\|cdylib\|staticlib\|ir]` |
| Lint/migrate | `blood lint [--fix]` / `blood rewrite --to VER [--apply]` |
| Measure | `blood bench`, `blood profile ENTRY [--alloc]` |
| Single-file script | `blood run script.blood -- args` (std-only isolated workspace; needs `namespace`/`unloaded` inside a package) |
| Toolchains | `blood toolchain install/list/use <ver>`, `blood update` |

## The ecosystem (what exists — don't reinvent)

Full detail in `references/ecosystem.md`. Headlines:

- **In the compiler repo itself** (1P, `source: .Blood` deps): ~100 packages — `ui` (native GPU windows), `tui`/`terminal`/`pty`, `http`+`http.client/server`+`http.h3`, `sql`+`bsqlite`+`pg`, `mcp` (full protocol!), `grpc`, `quic`, `tls`, `s3`, `kv`, `redis`, `parquet`, `arrow`, `gguf`, `git`, `pdf`, `svg`, `image`, `audio`, `gpu`, `shader`, `tree_sitter`, `regex`, `diff`, `otel`, `metrics`, `lua`, `verify`, compression (brotli/lz4/xz/zip/tar/zstd in std)...
- **Sibling org projects written in Blood:** `blood-web` (web framework v4: SSG/SSR/islands/SPA, zero-import WASM, ~10KB br boot), `bloodshot` (film studio — own aiZee skill), `blood-sound` (sound studio — own aiZee skill), `bleed` (browser design tool, ~285k lines), `switchblade` (launcher), `crypt` (mail client), `thermite` (IaC), `isocast` (OBS alternative), `blood-p2p` (WebRTC transport), `thorn` (package manager with JS recipes), `bpack` (OCI images), `casket` (build isolation), `blood-discord-bot` (MCP server), `blood-watch` (ecosystem tracker).
- **Community (1,351+ repos, Dec 2026, exploding):** TypeScript 7 compiler ports, TLA+ tools port, Minecraft server/mod loaders, game engines, OLAP/SQLite-in-Blood engines, ESP32 target, OpenAI SDK, coding-agent rewrites. When evaluating a Blood library, check `blood pkg search` FIRST, then GitHub topic search.
- **Editor support:** `blood lsp` built-in; `tree-sitter-blood`, `blood-textmate` grammars; Zed extension in `anomalyco/zed-extensions`.

## aiZee integration notes

- When a task touches `.blood` files: load this skill + `tech-stack/blood-<ver>.md` matching the pin in `workspace.blood` (`toolchain:` field) — `[VER-01]` equivalent for Blood.
- Working inside `anomalyco/blood` itself (compiler): read its `AGENTS.md`, `docs/compiler-workflow.md`, `docs/invariants.md` — strict invariants (Blood-only tooling, zero unsafe, canonical caches, no mirrors).
- Satellite products have their own aiZee skills: `bloodshot`, `blood-sound` — load them for film/sound work.
- Blood repos embed their own upstream skills (`skills/*/SKILL.md` in-repo) — prefer those when cloned locally; aiZee mirrors are the fallback.

## Where to read next

| Need | Read |
|---|---|
| Stuck on a diagnostic | grep `references/errors.md` / `references/traps.md` |
| Syntax detail | grep `references/language.md` (or `blood guide language`) |
| Package lookup | `references/packages.md` or `blood pkg search` |
| Ecosystem/repos/install | `references/ecosystem.md` |
| Topic deep-dives (mirrored guide cards) | grep `references/guide/{ownership,effects,bytes,concurrency,resilience,http,telemetry,testing,ui,tui,perf,ffi,style,naming,upgrading,packages}.md` — full mirror of upstream `docs/guide/` (= `blood guide <topic>` offline) |
| Whole-program examples | `examples/` (tour, idioms, concurrency, io, cli) |
| Version-specific rules | `tech-stack/blood-0.0.30.md` in aiZee root |
