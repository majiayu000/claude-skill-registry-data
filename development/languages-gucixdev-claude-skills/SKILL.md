---
name: languages
description: "Write and check code in any of his languages so it meets the standard of that language and runs everywhere - strict C89, C++ with every abstraction, Rust with no unsafe in his crates, Python, Bash and POSIX sh, Go, Perl, TypeScript, Elisp, Lean 4 - which language for which job, the standard and the strict check per language, the portability traps the compilers do not report, and a script that runs the checks. Use for any .c .h .cpp .hpp .rs .py .sh file, jaki jezyk, zgodne ze standardem, dziala wszedzie, przenosnosc, portability, c89, unsafe, clippy, shellcheck, sanitizer, strict build, posix."
metadata:
  priority: "1"
  tags: "#dev #c #c89 #cpp #rust #python #bash #sh #go #perl #typescript #elisp #standards #portability #quality #lint #unsafe #domain-code"
  requires: "skill:code skill:rules ?skill:godot ?cmd:gcc|clang ?cmd:g++|clang++ ?cmd:rustc ?cmd:cargo ?cmd:shellcheck cmd:bash cmd:grep"
  upstream: "merges the cpp skill and the language sections of code (languages); standards cited in references/standards.md"
---

# languages

One skill for every language he writes in. Each language has a **baseline standard**, a **strict build** that proves the
code meets it, and a list of **traps the compiler does not report**. The check is `scripts/lang-check`; run it before
"done" (`code (done)`). The traps below were run on this machine on 2026-12-06 (gcc 16.2, clang, rustc 1.100, shellcheck).

## Always

- Pick the language by the job (table below), unless he named one.
- Hold the code to the standard of its language, not to "it compiles here": strict flags, two compilers where there are
  two, a sanitizer build for C and C++, `shellcheck` for shell (`references/standards.md`).
- "Runs everywhere" means: clean under the strict standard on gcc and clang, no extension, no function the standard hides,
  no type whose size depends on the OS (`references/c89.md`, `references/bash.md`).
- When a decision of his clashes with the craft, say it once with the evidence and then do it his way; the skill records it
  as his rule, not the standard's (`skillmaxxing`). Open clashes: `references/rust.md` (unsafe), `references/c89.md`
  (fixed-size types versus C89 integers).

<!-- digest -->

## Which language for which job

| job | language | part |
|---|---|---|
| low-level, performance, things owned for ten years (allocators, layout, small libraries, kernels) | C89 | c89 |
| proofs about the optimized C | Lean 4 | others, `code (lean4)` |
| ecosystem-heavy work, backends, graphics, WASM | Rust, no unsafe | rust |
| everything where "every abstraction" pays, models, engines he does not read | C++20 | cpp |
| AI/ML glue, quick automation, plugins | Python | python |
| glue, build and test tooling, repeatable ops | Bash, POSIX sh when free | bash |
| web back ends, p2p, single-file SaaS and CRUD | Go (no toolchain here: container or CI) | others |
| one-liners on text and files | Perl | others |
| the web page and WASM glue | TypeScript (never plain JavaScript) | others |
| game logic in Godot | GDScript (`godot`) | others |
| his own language | gael (`gael`) | others |
| Python syntax at C speed | Mojo | others |
| avoid by default | Java, plain JavaScript, Haskell | - |

The full table, the Emacs list and when C versus Rust: `references/others.md`.

## The strict build per language

| language | baseline | strict check (what `lang-check` runs) |
|---|---|---|
| C89 | ISO/IEC 9899:1990, his fixed-size types, no `stdint.h` | `gcc` and `clang` `-std=c89 -pedantic-errors -Wall -Wextra -Werror`, plus text checks for C99 headers and `%zu` |
| C++ | C++20 (GCC 11+, Clang 13+, MSVC 2022) | `g++` and `clang++` `-std=c++20 -Wall -Wextra -Wpedantic -Werror`; hints for raw `new`, `delete`, `malloc` |
| Rust | edition 2024, `unsafe_code` lint set | a lint of `forbid` or `deny` must exist, `unsafe` is counted, `cargo clippy -- -D warnings` with `-r` |
| Python | `python3`, standard library first | syntax by `ast`, hint on a bare `except`, `ruff check` when installed |
| Bash / sh | the dialect of the shebang | `shellcheck -S warning -s DIALECT` |

## Traps the compiler may not report (all run here)

- `-std=c89` hides POSIX: `strdup` becomes an implicit declaration unless `-D_POSIX_C_SOURCE=200809L`.
- `stdint.h`, `stdbool.h`, `//`, `long long`, `%zu`, `snprintf` are C99: gcc and clang disagree on which they refuse, so
  use both; `stdint.h` neither refuses.
- `long` is 64 bits on Linux and 32 on Windows; only fixed-size typedefs with a size assert are portable.
- gcc rejects `__func__` under C90, clang accepts it; clang rejects `main` without a return, gcc accepts it.
- `#![forbid(unsafe_code)]` cannot be relaxed by an inner `allow`; one FFI module needs `deny` at the crate.
- `#!/bin/sh` with `[[ ]]` or arrays passes on bash and breaks on dash (shellcheck SC3010, SC3030).
- Signed overflow is caught only by the undefined-behaviour sanitizer, at run time, not by `-Wall`.

## Rules

- `scripts/lang-check [-q] [-p] [-s STD] [-r] [-l LANGS] [PATH]` before done; its FAIL lines are the work, its hints are
  for a person. Exit 1 means at least one FAIL. It needs no project files, only the compilers on the PATH.
- Vendored third-party code is not held to his standard (`lang-check` skips `vendor` and `third_party`); his own code is.
- A clash between a tool and a project's own flags: the project's build wins for building, the strict check still reports.
- Standards texts that are paid or copyrighted are cited, not copied (`which-license`); free sources are linked.

## Parts

- [c89](references/c89.md) - strict C, the traps table, his manifest, sanitizers, two-compiler rule.
- [cpp](references/cpp.md) - how C++ is written for him: every abstraction, zero cost, runs everywhere.
- [rust](references/rust.md) - no unsafe by default, the lint forms, clippy, edition, dependencies.
- [python](references/python.md) - composable blocks, errors, the standard library first.
- [bash](references/bash.md) - POSIX sh versus bash, portability, `run`, shellcheck.
- [others](references/others.md) - the full language table, Go, Perl, TypeScript, Elisp, GDScript, gael, Lean 4, Mojo.
- [standards](references/standards.md) - the standard, its free source and the checking tool for each language.
