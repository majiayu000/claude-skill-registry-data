---
name: systematic-debug
description: Use when root-causing a health/loop/pipeline bug whose cause is not obvious from the summary line — instrument the real runtime values, reproduce deterministically, and verify the fix end-to-end instead of patching a guessed hypothesis.
---

# Systematic debugging (instrument, reproduce, trace)

Load this the moment a doctor/self-audit/health signal or a stuck pipeline stage has a cause you cannot name with certainty. The failure mode it prevents: patching the symptom from a plausible-but-untested hypothesis, or declaring "root cause" without reproducing it. A hypothesis you did not print is not a root cause.

## The method

1. **Reproduce deterministically first.** Isolate the exact code path and run it with controlled inputs until the symptom appears on demand. If you cannot reproduce it you cannot fix it — and you cannot verify a fix. If the live file is under the blast-radius guard or a flock, copy it to a throwaway path (`/tmp/…`) and run that.
2. **Instrument the decision point — never guess.** Print the ACTUAL runtime values of every operand in the condition that is (mis)behaving, right before it: `sys.stderr.write("a=%s b=%s cond=%s\n" % (a, b, a>=b))`. "It should be true" is not evidence. The bug is almost always a value you assumed, not the value that is there.
3. **Binary-search the failure.** Once you see the operands, find WHICH one is wrong and walk up the chain: is the INPUT wrong, the READ wrong, the COMPARE wrong, or the PERSIST wrong? Add a print at each stage; the first value that surprises you is the bug's neighborhood.
4. **Verify the fix against the exact repro.** Re-run the deterministic repro and watch the corrected behavior end-to-end — the rotation actually advances 0→1→2→3, the tool actually resolves, the reward actually changes. "It compiles / tests pass" is necessary, not sufficient; a fix you did not watch produce the right output is still a guess. Watch it iterate several times, not once.

## Traps that have actually bitten APPLEWORM (check these first)

- **Falsy-zero defaults.** `int(x.get(k, -1) or -1)` returns -1 when `x[k] == 0`, because `0` is falsy — a valid 0-index/0-count is silently replaced by the default. This pinned `frame_focus_idx` on frame 0 for 98h and starved the memcorrupt frame (fixed `2e509a28`, scripts/self_audit.py). Grep your own `or <default>` / `x or y` on any field that can legitimately be `0` / `""` / empty.
- **Env/PATH deltas between contexts.** A tool that "is not found" but demonstrably exists is a PATH/permission gap in THIS process's environment, not a missing capability. `appleworm-mem doctor` from the self_audit launchd job (PATH without /opt/homebrew) reported `tart binary unavailable` and went red; the fix made the binary PATH-self-sufficient (`5f3d6981`, cmd/appleworm-mem/main.go `ensureToolPath`). Reproduce with `env -i PATH=/usr/bin:/bin <cmd>` before concluding a capability is gone.
- **Stale state / write races.** A value that "won't change" may be reset by another writer (a daemon, the guard, a second code path) between your write and the read. Grep for EVERY assignment to the field; confirm exactly one writer before blaming your logic. Two producers of the same file → the later one silently overwrites the first.
- **A green check in your own env ≠ green in the runtime.** self_audit runs from a different launchd context than the overseer process. If self_audit reports a FAIL you can't reproduce, it is an environment delta — reproduce it in that environment, do not dismiss it as stale.

## Do not fold on a symptom

If the summary says a class/lane/stage is starved or a check is red, the cause is upstream — instrument toward it, do not park it. Cross-reference `push-harder` (don't fold early) and `known-walls` (don't re-burn dead shapes). Record the root cause + fix with `appleworm-mem feedback action` so the whole class cannot silently recur.

Evidence anchors: `frame_focus_idx` falsy-0 pin (commit `2e509a28`, scripts/self_audit.py); launchd-PATH tool-not-found (commit `5f3d6981`, cmd/appleworm-mem/main.go `ensureToolPath`).
