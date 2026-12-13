---
name: fast-verify
description: Verify, compare, apply or undo Fast Anything V3 trials. Use when checking whether a claimed speedup preserves behavior or when reviewing a saved performance session.
---

# Review optimization evidence

Use `fast_history` and `fast_status` to locate the exact session. Check the measured workload and the attempt ID. Run `fast_verify` for a new edit. The CLI equivalent is `fast-anything verify --session ID --attempt a1 --json`. The CLI accepts `--gain 5` for five percent. MCP takes `gain` as 0.05.

Read `fast_context` with the session and attempt to see the original constraints. Compare its planned checks against what actually ran in `result.checks`. Check `outcome` and the evidence level first. Check `scan.stdoutChecks` for mismatches, `scan.stdoutPolicy` for user exclusions and `result.observed` for the actual stdout mode, output file count and state check count. Never widen exclusions to make a trial pass. Confirm which attempt won the current comparison. A prepared copy is unfinished. In a whole-workload trial, verify the baseline, outputs, declared state, tests, memory and timing. Explain that individual calls and outside writes were not compared. In replay mode read the replay counts, held-out share, skipped cases, planted bugs caught, observed writes, checks and memory ratio. For multiple functions, read the counts and runtime names under `result.replay.targets`. Inspect `fast_report` for raw samples, the 95% interval and original-versus-original noise. A missing check or a narrow workload limits the conclusion. A close first timing is extended once on its own, and `timing.extendedFrom` shows the first run count. If it is still noisy, use more runs on a quiet machine. Check `previous` for earlier verification results. Keep earlier inconclusive outcomes visible.

Inspect `fast_diff` for untested behavior, removed work or a changed contract. Report the measured before and after times, limitations and session ID. When authorized to deliver a winner, call `fast_apply` with the session. Rebuild compiled TypeScript and custom ports as specified, then recheck the application. For an authorized rollback, use `fast_undo` with that same ID. Preserve later user edits if drift is detected.
