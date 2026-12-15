---
name: fuzz-run
description: "Run an existing harness binary in the background (no LLM). Used internally by fuzz-orchestrator; available standalone for manual use. — usage: [--slot <name> --harness <h> [--binary <path>] [--corpus <dir>]] [forks=N]"
argument-hint: "[--slot <name> --harness <h> [--binary <path>] [--corpus <dir>]] [forks=N]"
---

The main thread does not run Bash itself. Dispatch **ops-runner** to launch the fuzzer.

Parse `$ARGUMENTS`. If it contains `forks=N` (e.g. `forks=4`), the `FUZZ_FORKS_OVERRIDE=N` env var must be set when invoking `run-fuzzer.sh`.

## Steps

1. Build the script invocation:
   - If `$ARGUMENTS` contains `forks=N`: `FUZZ_FORKS_OVERRIDE=N ${CLAUDE_PLUGIN_ROOT}/scripts/run-fuzzer.sh <other args>`
   - Otherwise: `${CLAUDE_PLUGIN_ROOT}/scripts/run-fuzzer.sh $ARGUMENTS`
2. Dispatch `Agent(subagent_type: "ops-runner", prompt: "Run this exact command and return the resulting status: <command-from-step-1>. The fuzzer launches in the background (nohup) and writes its PID to fuzz/state/fuzzer-<slot>.pid.")`.
3. Read the Agent's return.
4. Print a one-line status (slot name, engine, PID) plus any warnings the script surfaced.

This launches the fuzzer in the **background** (nohup), records the PID to `fuzz/state/fuzzer-<slot>.pid` (slot defaults to `main`), and tees stdout/stderr to `fuzz/state/fuzzer-<slot>.log`. Stop with `/fuzz-stop`.

**Running two harnesses side by side (manual multi-slot)**: invoke once per harness with an explicit `--slot` name and the surgical stop semantics will preserve any other running slot:

```
${CLAUDE_PLUGIN_ROOT}/scripts/run-fuzzer.sh --slot main  --harness <harness-a>
${CLAUDE_PLUGIN_ROOT}/scripts/run-fuzzer.sh --slot alt   --harness <harness-b>
```

With no arguments, every slot in `fuzz/state/fuzz-config.json` `fuzzer_slots[]` is (re)launched; that is the normal way to run a multi-fuzzer campaign. `--slot` is the manual escape hatch for one slot. `run-fuzzer.sh` takes no positional arguments.

Fork count resolution (highest priority first):
1. `FUZZ_FORKS` environment variable
2. `forks=N` argument to this command (`FUZZ_FORKS_OVERRIDE`)
3. `fuzz/state/fuzz-config.json` "fuzz_forks" field
4. Default: 2

The fork count is capped at `nproc - 1` to leave a core for the orchestrator and system. Set via `${CLAUDE_PLUGIN_ROOT}/scripts/_lib/fuzz-config.sh set fuzz_forks N` to persist for the project.

Engine is auto-detected: libFuzzer if the binary exports `LLVMFuzzerTestOneInput`, AFL++ otherwise (requires `afl-fuzz` in PATH).

No header.txt refresh is needed — `run-fuzzer.sh` reads `fuzz-config.json` and `harnesses.json` directly.
