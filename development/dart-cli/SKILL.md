---
name: dart-cli
description: >-
  Use when building or refactoring pure-Dart CLI tools, console utilities, or
  scripts (exitCode instead of exit(N), CommandRunner/ArgParser from
  package:args, POSIX sysexits codes, stdout/stderr separation, SIGINT/SIGTERM
  shutdown, AOT dart compile exe, subprocess spawning) or cross-platform file
  path handling (package:path, package:file, Windows URI/backslash safety).
  Pure Dart; skip for Flutter UI.
license: MIT
compatibility: Dart SDK (pure Dart; no Flutter dependency).
metadata:
  version: "1.4.0"
  family: "engineering-guardrails"
---

# Pure-Dart CLI Architecture and Cross-Platform Paths

Apply alongside `flutter-engineering-guardrails`. Keep pure-Dart CLIs, console utilities, and scripts free of Flutter dependencies and `flutter_lints`. Verify actual SDK and package versions before adopting APIs (R0a).

## 1. Process Lifecycle: Avoid `exit(N)`

Calling `dart:io`'s `exit(code)` terminates the OS process immediately without unwinding Dart frames:
- Disconnects debuggers running with `--pause-isolates-on-exit`.
- Yields 0% `package:coverage` because VM Service RPCs never execute at shutdown.
- Drops buffered bytes in `stdout` / `stderr` `IOSink` streams.
- Skips `finally` blocks (leaving temp directories, locks, or open sockets behind).

**Rule:** return an `int` exit code from `CommandRunner<int>` (`package:args`) or set `exitCode = code` and allow `async main()` to return naturally. On unhandled internal failures, throw so the runtime prints the stack trace and exits non-zero.

### Standard POSIX Exit Codes

| Code | Meaning | `package:io` Constant |
| --- | --- | --- |
| `0` | Success | `ExitCode.success.code` |
| `64` | Command-line usage error | `ExitCode.usage.code` |
| `65` | Input data format error | `ExitCode.data.code` |
| `70` | Internal software error | `ExitCode.software.code` |
| `78` | Configuration error | `ExitCode.config.code` |

Use `package:io`'s `ExitCode` when declared; use POSIX integer literals for minimal zero-dependency scripts.

## 2. Streams, Arguments, and Signal Teardown

- **Stream routing:** write primary / machine-readable output (JSON, SARIF, reports) to `stdout`; write progress, warnings, and diagnostics to `stderr` so pipes stay valid.
- **Argument parsing:** prefer `ArgParser` or `CommandRunner<int>` from `package:args` when the tool has flags or subcommands; respect existing hand-rolled parsers on zero-dependency CLIs (R2).
- **Signal handling:** subscribe to `ProcessSignal.sigint` (and `ProcessSignal.sigterm` on POSIX—guard platform support since `sigterm` throws on Windows) to trigger graceful cancellation, close files/sockets, and cancel the signal subscription in `finally` so the event loop can exit.
- **Flush carefully:** only await `stdout.flush()` / `stderr.flush()` when synchronizing with an imminent teardown; catch `SocketException` when a downstream pipe reader (`| head`) closes early.

```dart
import 'dart:io';

Future<void> main(List<String> args) async {
  var cancelled = false;
  final sigintSub = ProcessSignal.sigint.watch().listen((_) {
    cancelled = true;
    stderr.writeln('Interrupted; cleaning up...');
  });
  StreamSubscription<ProcessSignal>? sigtermSub;
  if (!Platform.isWindows) {
    sigtermSub = ProcessSignal.sigterm.watch().listen((_) {
      cancelled = true;
      stderr.writeln('Terminated; cleaning up...');
    });
  }

  try {
    if (args.isEmpty) {
      stderr.writeln('Usage: mytool <input-path>');
      exitCode = 64;
      return;
    }
    if (cancelled) {
      exitCode = 130;
      return;
    }
    stdout.writeln('Processed ${args.first}');
    exitCode = 0;
  } finally {
    await sigintSub.cancel();
    await sigtermSub?.cancel();
  }
}
```

(Add `import 'dart:async';` for `StreamSubscription`.)

## 3. Subprocess Spawning and AOT Resilience

- **No shell interpolation:** invoke `Process.run(exe, ['--flag', userPath])` or `Process.start(...)` with argument lists (`runInShell: false` by default). Never build command strings containing untrusted paths or arguments.
- **AOT binaries (`dart compile exe`):**
  - Do not assume `Platform.resolvedExecutable` is the `dart` VM—inside an AOT executable it points to the compiled binary itself.
  - Do not assume source files or assets sit beside the binary; resolve explicit inputs or locate tools via `PATH` / environment variables.
  - Propagate child exit codes, bound stdout/stderr capture for large outputs, and kill orphaned child processes on cancellation/timeout.
- **Executables in `pubspec.yaml`:** expose CLI entrypoints under `bin/` and declare them in the `executables:` map so `dart pub global activate` and package consumers find them cleanly.

## 4. Cross-Platform File Paths (`package:path` & `package:file`)

Never treat native file paths as raw slash-delimited strings: `.split('/')`, `'$dir/$file'`, and `.startsWith('foo/')` silently break on Windows backslashes (`\`) and produce duplicate slashes (`//`).

- **Decompose & join:** use `p.split(path)` to inspect path segments and `p.join(dir, 'sub', 'file.json')` to build cross-platform paths. For strictly POSIX-targeted static subpaths, 2-argument boundary joining (`p.join(home, '.config/app/settings.json')`) avoids duplicate slashes while staying single-line and greppable.
- **Normalize vs canonicalize:** `p.normalize(path)` resolves `.` and `..` lexically; `p.canonicalize(path)` consults the filesystem (symlinks, relative roots, case folding) when comparing physical file identity.
- **Location suffixes:** strip trailing `<path>:<line>` or `<path>:<line>:<col>` suffixes with a regex (`RegExp(r'^(.*?):(\d+(?:-\d+)?)$')`) **before** passing the path to `package:path` or `Uri` APIs (on Windows, `C:` otherwise parses as a URI scheme and `:line` as a port).
- **Path ↔ URI conversion:** always use `p.toUri(path)` and `p.fromUri(uri)` instead of `Uri.parse(path)`.
- **Testable I/O:** inject `FileSystem` from `package:file` when unit tests need an isolated `MemoryFileSystem` without touching disk (or use `Directory.systemTemp.createTemp` with `addTearDown` cleanup for real filesystem integration tests).

## 5. Testing CLI Applications

- Keep core command logic callable in-process with injectable `StringSink` (`stdout`/`stderr`) and working directory/filesystem parameters for fast, deterministic unit tests.
- Add at least one end-to-end subprocess smoke test via `Process.run` verifying exit codes (`0` success, `64` bad usage, `65` malformed input), clean `stdout` vs `stderr` separation, and behavior on empty/missing inputs.
- Confirm tests pass without calling `exit(N)` inside library code and without leaking temp files.
