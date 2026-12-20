---
name: practice-cpp
description: 'Use when writing, reviewing, or refactoring C++ code, or when settling C++ design, ownership, error handling, test, or toolchain choices. Not for C code or for build scripts in other languages.'
---

# C++ practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill names the C++23 forms, the library gates, and the commands that prove a change on GCC, Clang, and MSVC.

## Before you write

Read the project pins first: `CMakeLists.txt`, `CMakePresets.json`, `vcpkg.json`, `.clang-format`, `.clang-tidy`, and the toolchain file. Name the effective dialect and compiler versions before you change anything. The project's pin wins: never raise a pin, a baseline, or a flag set unasked. When the project pins an older toolchain, work inside it and say which rules need a newer one.

Build facts an agent gets wrong:

- Configure and build with presets: `cmake --preset <name>`, `cmake --build --preset <name>`, `ctest --preset <name>`. `CMakePresets.json` is checked in; `CMakeUserPresets.json` is personal and never checked in.
- Set `CMAKE_EXPORT_COMPILE_COMMANDS` so `clang-tidy -p` reads `compile_commands.json`. Only the Ninja and Makefile generators implement it.
- A project that does not use modules sets `CMAKE_CXX_SCAN_FOR_MODULES` to `0`; scanning is on by default for C++20 and newer.
- `.clang-tidy` holds `Checks` and `WarningsAsErrors`, and enables `bugprone-*`, `modernize-*`, `performance-*`, and `cppcoreguidelines-*` at minimum. `.clang-format` is found in parent directories; create one with `clang-format -style=llvm -dump-config > .clang-format`.
- `vcpkg.json` in the project root engages manifest mode. `builtin-baseline` pins the registry commit for version resolution, and `version>=` sets minimums.
- Warnings: GCC and Clang take `-Wall -Wextra -Wpedantic -Wconversion -Wsign-conversion -Wshadow -Werror`; MSVC takes `/W4 /WX /permissive-`, where `/W1` is the command-line default.
- Sanitizers: build with `clang++ -O1 -g -fsanitize=address -fno-omit-frame-pointer` and link the final step with `clang++`. Add `-fsanitize=undefined`. `-fno-sanitize-recover=<check>` fails fast, `-fsanitize-trap=<check>` traps, and `-fno-sanitize=<check>` disables one check. The `vptr` check is opt-in: it is not part of `-fsanitize=undefined`, it is incompatible with `-fno-rtti` and with `-fsanitize-trap=vptr`, and it must link with `clang++`.

Grounded on 2026-12-12 against GCC 16.2, Clang 23.1.7, MSVC 14.52, and CMake 4.5.1.

## Picks for new code

| Job | Pick | Replaces | Why |
|---|---|---|---|
| Property testing | FuzzTest | RapidCheck | one target runs as a unit test and as a fuzzer; RapidCheck's releases feed had no entries on 2026-12-12; FuzzTest's fuzzing mode requires Linux and Clang |
| Package manager | `vcpkg` manifest mode with `builtin-baseline` | Conan 2, vendored copies | `vcpkg.json` with a baseline pins the dependency graph beside the presets |
| Gap filling | Abseil LTS August 2026 | hand utilities and older Boost pieces | reviewed pre-standard pieces from an LTS branch; use Boost only where `std` and Abseil lack an answer |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Stale form | Current form | Since |
|---|---|---|
| no `-std` on a target, so the dialect comes from the compiler | `-std=c++23` on GCC and Clang, `/std:c++23` on MSVC 14.52 and later; GCC 16 defaults to C++20 (release notes), Clang and MSVC defaults unconfirmed on 2026-12-12 | C++23 |
| `/std:c++23preview` | `/std:c++23`; `/std:c++23preview` is a deprecated alias, and the 14.43 to 14.51 toolsets still need it (unconfirmed on 2026-12-12) | MSVC 14.52 |
| `import std;` in shared code | keep it out until CI proves it on all three compilers; GCC needs `-fmodules` (unconfirmed on 2026-12-12); CMake 4.5 limits `import std` to Clang 18.1.2 and later, MSVC 14.36 and later, and GCC 15 and later (GCC 16 and later on macOS) under Ninja | CMake 4.5 |
| `<generator>`, `<spanstream>`, `std::move_only_function`, or `<stacktrace>` assumed on every compiler | not every compiler ships them; gate each C++23 library header on its `__cpp_lib_*` macro, since Apple Clang version numbers mislead (unconfirmed on 2026-12-12) | C++23 |
| `register`, GCC `-fconcepts-ts`, `std::bind`, `std::strstream` | plain declarations; C++20 concepts; lambdas, which `modernize-avoid-bind` enforces; `std::spanstream` where `libc++` supports it | `-fconcepts-ts` removed in GCC 15 |
| `std::print` assumed on every compiler | GCC 14 and MSVC 19.37 (`__cpp_lib_print`); libc++ is partial at 17 and full at 18 on cppreference; keep `{fmt}` 12.2.1 only where that macro is absent | C++23 |
| `std::format` assumed on every compiler | GCC 13 and MSVC 19.29 (`__cpp_lib_format`); libc++ from 17 on cppreference | C++20 |
| `std::thread` with a manual stop flag | `std::jthread` with `std::stop_token`; GCC 10 and MSVC 19.28; libc++ is partial at 17 and full at 20 on cppreference; the flag races shutdown | C++20 |
| `std::ranges::to` for containers | GCC 14 is partial and GCC 15 is full, libc++ 17, MSVC 19.34 (`__cpp_lib_ranges_to_container`); gate on the macro | C++23 |
| `views::join_with` | GCC 13, libc++ 21, MSVC 19.34 (`__cpp_lib_ranges_join_with`) | C++23 |
| pointer plus size pairs for a grid | `std::mdspan` where `__cpp_lib_mdspan` is set; GCC 16, libc++ 18 (partial at 17), MSVC 19.39 | C++23 |
| `std::expected` with monadic chains | monadic operations need GCC 13, libc++ 17, MSVC 19.36 (`__cpp_lib_expected` 202211L) | C++23 |
| `const` and non-`const` overload pairs with duplicated bodies | one explicit object parameter function; gate on `__cpp_explicit_this_parameter` (GCC 14, Clang 18, MSVC 19.43) | C++23 |
| `operator()` on a stateless functor taking `this` | `static operator()` and `static operator[]`; GCC 13, Clang 16, MSVC 19.44 | C++23 |
| `if consteval` guessed at run time, or `consteval` unsupported | `consteval` needs GCC 11 and MSVC 19.29 (GCC 10 is partial; the Clang version is unconfirmed on 2026-12-12); `if consteval` needs GCC 12, Clang 14, MSVC 19.44 | C++20, C++23 |
| `__FILE__` and `__LINE__` in logs | `std::source_location` (GCC 11, MSVC 19.29, `__cpp_lib_source_location`); libc++ 15 is partial and libc++ 16 is full | C++20 |
| shared read-only data through a plain object | `std::atomic_ref` (GCC 10, MSVC 19.28, `__cpp_lib_atomic_ref`; libc++ 19) where the object is not already atomic | C++20 |
| `<flat_map>` or `<flat_set>` on MSVC 14.50 | MSVC 14.50 lacks both; they arrive in 14.51 and ship in 14.52; `<flat_map>` needs GCC 15 and libc++ 20 | MSVC 14.51 |
| `constexpr` `<cmath>` or `<cstdlib>` on MSVC 14.52 | opt in with `/Zc:cmath` (unconfirmed on 2026-12-12) | MSVC 14.52 |
| `std::formatter<std::filesystem::path>` | C++26; GCC 16 with `__cpp_lib_format_path`; earlier toolchains keep `{fmt}` (unconfirmed on 2026-12-12) | C++26 |
| C++26 contracts or reflection | not published: the work was reopened and a second approval ballot is planned; GCC 16 lists P2900 Contracts and P2996 Reflection, and its notes show `-freflection`; use neither in portable code | C++26 (pending) |

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Run the project's own scripts when they exist. Otherwise run each check under a timeout:

```sh
timeout 120 clang-format --dry-run --Werror <files>
timeout 300 cmake --preset <name>
timeout 900 cmake --build --preset <name>
timeout 300 clang-tidy -p <build-dir> --warnings-as-errors='*' <files>
timeout 600 ctest --preset <name> --output-on-failure --timeout 300
```

`clang-format --dry-run` alone only warns and exits zero, so keep `--Werror`. `--warnings-as-errors='*'` makes `clang-tidy` fail on every warning, not only the ones `WarningsAsErrors` names.

## Keep this skill current

When the grounding date is over 90 days old or a command fails as written, open the release pages in references/versions-and-sources.md, correct the facts, and update the date.

## Reach for more only when

| File | Load when |
|---|---|
| `references/practices.md` | the task reviews existing code or designs a public API |
| `references/common-failures.md` | a build, test, or run fails and the cause is not yet known |
| `references/security.md` | the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses |
| `references/concurrency.md` | the task adds threads, async tasks, shared state, locks, channels, or cancellation |
| `references/performance.md` | the task optimizes a measured hot path |
| `references/testing.md` | the task writes or repairs tests |
| `references/versions-and-sources.md` | refreshing the skill or checking where a version fact came from |
