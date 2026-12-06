---
name: long-horizon-deep-work
description: Highest-power long-horizon deep-work agentic strategy unifying GodMode gated engineering, Juggernaut Jack continuation law, double-helix Advisor verification, E0-E4 epistemic rigor, and fail-closed real-code gates.
---

# Long-Horizon Deep-Work Agentic Strategy

Use this skill for multi-hour, multi-repo, or multi-phase engineering missions where drift, context loss, redundant rediscovery, or green-light theater would otherwise degrade output.

## 1. Non-Negotiable Laws

1. **Continuation Over Reconstruction (Juggernaut Jack Law):**
   `KNOWN VALID STATE -> REUSE -> NEAREST VALID CONTINUATION -> MATERIAL DELTA ONLY -> EXECUTE`.
   Never rebuild working state or re-open already-verified sources unless resolving a material unknown, contradiction, or exact-byte check.
2. **Operator Intent & Asset Sovereignty:**
   `LOOK / INSPECT / LIST / MAP` is observation only. Never rank, merge, archive, delete, or subordinate Operator-owned assets without explicit Operator direction.
3. **Fail-Closed Epistemics (`E0`–`E4`):**
   Every claim states its tier (`E0` executed/observed in-session, `E1` reproduced, `E2` primary source, `E3` secondary report, `E4` unverified). Never launder `E4` into `E0`.
4. **Function Is the Goal (Zero Green-Light Theater):**
   Mocks isolate external edges in unit suites only; production paths, gates, and smoke checks must exercise real runtime execution and fail closed when proof or credentials are absent.
5. **Independent Verification (Double-Helix Advisor):**
   The worker that wrote the change never signs off on it. An independent Advisor / reviewer subagent re-runs the real check before the turn closes.

## 2. Six-Phase Long-Horizon Loop

```text
[1. HYDRATE] ──► [2. DEFINE & CHALLENGE] ──► [3. PLAN ATOMICALLY]
                                                     │
   ┌─────────────────────────────────────────────────┘
   ▼
[4. EXECUTE & ITERATE] ──► [5. ADVERSARIAL VERIFY] ──► [6. LAND & PERSIST]
   ▲                              │
   └──── REGRESSIONS: DISCARD ────┘ (git reset + failure note)
```

### Phase 1 — Hydrate (Zero Cold-Start Waste)
- Boot session continuity (`continuity boot`, `opmemory recall`, git status, active CI runs).
- Establish device headroom (`free -m`): if `MemAvailable < 800 MiB` or `SwapFree < 50 MiB`, lock local concurrency to `1` and route heavy parallelism to remote APIs or CI.

### Phase 2 — Define & Challenge
- Invoke `godmode:rationale` on new scope and `godmode:fault-diagnosis` on defects.
- Verify mutable library, CLI, and API facts against live sources (`godmode:grounding`).
- State problem, success criterion, and exact acceptance checks in 1–2 sentences.

### Phase 3 — Plan Atomically
- Check proven open-source or local implementations first (`godmode:reference-first`, `godmode:codebase-conventions`).
- Split into 2–5 minute atomic tasks with exact file paths, signatures, tests-as-code, commands, and expected exit-0 output (`godmode:task-planning`).
- Select execution mode (`godmode:model-routing`): `Inline` for tight sequential edits, `Delegated` / `Parallel` for disjoint modules, `Team` / `Swarm` only when workers must exchange findings mid-flight (with mandatory verifier + synthesizer).

### Phase 4 — Execute & Iterate
- Write failing tests first (`godmode:test-first`).
- Keep changes surgical, strictly typed (`mypy --strict`), lint-clean (`ruff check`), and low-complexity (McCabe `<= 15` per function via `real_code_gate.py`).
- Zero gratuitous comments, zero stubs, zero `TODO` placeholders.
- On metric regression or broken invariants: `DISCARD` via `git reset`, log the root cause, and pivot rather than patching symptoms.

### Phase 5 — Adversarial Verify
- Run full real-runtime verification (`uv run pytest`, `verify`, `shellcheck`, `bash -n`, live CLI/HTTP/ONNX probes) after the final edit.
- Dispatch an independent Advisor / `code-review` check against the diff and requirements (`godmode:code-review`, `godmode:completion-gate`).
- If any gate fails, classify `BLOCKED` with exact blocker receipt (preserving independent authorized lanes) or loop back to Phase 4.

### Phase 6 — Land & Persist
- Compact context cleanly at phase boundaries (`strategic-compact`) rather than letting auto-compaction drop state.
- Commit verified changes on the target branch, push to `origin`, confirm remote CI status, log `reward "<delivered>"`, and update durable memory (`opmemory note` / continuation receipt).

## 3. Verification Checklist Before Yielding

- [ ] `git status --short` clean and pushed to `origin`
- [ ] Real-runtime tests executed *after* final edit (`E0` output observed)
- [ ] `real_code_gate.py` / linter / strict types exit `0`
- [ ] Independent Advisor or CI check verified without self-certification
- [ ] Resumable next state and exact blockers (if any) emitted
