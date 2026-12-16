---
name: re0-tutorial
description: "Learn one skill of the suite through three graded levels whose completion rests on the learner's own submission, never on an invocation trace."
disable-model-invocation: true
---
Advance a human-chosen exercise through three levels, grade the learner's submitted work, and append a private attempt record.

## Goal & Workflow
Teach one skill's best practice (L1), reasoning about combinations (L2), and application to a real problem (L3), grading only the learner's own submission (never invocation traces or simulations).
1. **Start** only on human invocation: agree on target, level, and exercise id; read installed target skills + Verification; state submission and grading criteria without preferring an invocation lane.
2. **Present task** from the table below without doing the learner's steps, writing their submission, or supplying the L3 combination; wait for their work.
3. **On resume**, run `node scripts/attempt.mjs --exercise <id> --skills <skill folders...> --version <version> [--json]` (`<version>` = pinned commits token e.g. `<a>+<b>`; exits 0 `fresh`/`match`/`version-only`, 3 `content-difference`/`stale`, 4 `unreadable`, 2 usage error -> fix and rerun). Never remap a renamed dependency.
4. **Check authorship & grade** strictly in order: (1) missing artifact/account -> `not-completed`, no badge; (2) agent-produced -> `not-completed`, no badge; (3) inconclusive or ambiguous authorship -> `not-completed` + `pending-clarification` naming settling learner evidence (no trace inference); (4) verified learner work passing all level criteria -> `completed` (exercise badge only; failing any criterion -> `not-completed`, no badge).
5. **Append record** at `next path` (`.re0/tutorial/<exercise>/<version>-<attempt>.local.md`, untracked under `.re0/` / `*.local*`), never editing or deleting prior records; report grade, clarifications, and path.

| Level | Learner submission | Grading criterion |
|---|---|---|
| L1 | Apply one skill to own real artifact; submit artifact. | Check artifact against target skill's Verification (name trigger). |
| L2 | Work through a given >=2-skill combo; submit artifact + account of order, omission, and authority. | Check step order, skips, and authority against shipped contracts + artifact (reasoned no-skip/no-user-step passes; fabricated fails). |
| L3 | Solve randomized real-codebase problem choosing own combo; submit artifact. | Judge standalone artifact for the problem (agent-supplied combo fails). |

### Local record and resume
Record fields: `exercise`, `version`, `attempt`, `learner-action`, `evidence`, `result`, `skill-set digest`, level, dependencies, citations, reasons, clarifications/predecessor links, plus `actor` and `host-trace` marked supporting context only. Only new learner evidence changes `not-completed` in a subsequent record.
- `match`: continue at saved point (new attempt id once recorded).
- `version-only` (uninterrupted): resume, noting version delta in a new linked record without changing grade/badge.
- `content-difference` (same name, changed digest): preserve prior record, note delta in new linked record; if quoted Verification passage remains verbatim, resume and grade against it, else classify prior attempt `stale` and open a new version-marked attempt without badge.
- `stale` (dependency renamed/retired/missing): preserve prior file intact, mark `stale` in new current-version attempt without badge or remapping.
- Interrupted attempt -> `incomplete` (not a grade); continue only on matching version, else new version-marked attempt (takes precedence over `version-only`).

## Rules & Verification
- User-invoked only; never perform the exercise, supply L3 combos, or claim competence/certification/transfer; keep L2 even when a pipeline exists.
- Confirm before finishing that all 7 disjoint scenarios (`Present`, `Absent`, `Inconclusive`, `Agent-authored`, `Stale-dependency`, `Version-only difference`, `Content-only difference`) follow their single outcome/record action, every record uses an unused path with all required fields leaving prior records intact, and report claims no unmeasured human transfer.
