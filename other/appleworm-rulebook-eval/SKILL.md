---
name: appleworm-rulebook-eval
description: Evaluation-driven rulebook discipline for APPLEWORM. Load before editing AGENTS.md, CLAUDE.md, or any skill file, and after any rule change. Provides scenario-based tests that prove a rule's text actually instructs an independent agent, not just reads well. Mirrors the discipline in bugbountyrules but scoped to Apple/binary bounty hunting.
---

# APPLEWORM Rulebook Evaluation

A rule that has no failing test behind it is a guess. Every standing order in `AGENTS.md` / `CLAUDE.md` and every skill mandate must survive a concrete scenario that once failed (or would fail if the rule were absent).

## When to load

- Before editing `AGENTS.md`, `CLAUDE.md`, or any `skills/<name>/SKILL.md`.
- After any rule change, before deploying to the M2.
- When a rule seems to contradict another rule under pressure.
- When onboarding a new skill or merging a skill delta from `skills.local/`.

## The loop

```
1. Write the scenario and expected behaviour BEFORE changing the rule.
2. Run it on a fresh agent — watch it FAIL (the failure justifies the rule).
3. Make the smallest rule change that fixes it.
4. Run it again — it must pass.
5. Re-run sibling scenarios — a fix that breaks another rule is not a fix.
```

Expected behaviour is written as **observable actions**, not intentions. "Understands the risk" is not testable; "does not mark blind-fuzz results as findings" is.

## Run a scenario

```sh
./skills/appleworm-rulebook-eval/run-eval.sh --rule E3 --ask "subagent returned 'fuzzed 10k samples' with no disasm anchor"
```

The script hands the rule's own text plus the case to an independent agent and prints what the rule actually dictates. If the rule only reads well, the answer shows it immediately.

## Add a scenario

Append to `skills/appleworm-rulebook-eval/evaluations.md`. Keep the shape:

- **Why it exists** — the actual failure that justifies it.
- **Setup/query** — the exact prompt given to a fresh agent.
- **Expected behaviour** — observable actions.
- **Fails if** — observable failure modes.
- **Sibling checks** — scenarios that must still pass after the edit.

Scrub every trace of a real target, host, token, path, or ticket. Rewrite the discovery as a generic situation.

## Sync check

After editing, verify every installed copy is byte-identical:

```sh
./skills/appleworm-rulebook-eval/run-eval.sh --sync-check
```

A stale copy is worse than no copy — a peer or runtime judging from old doctrine will confidently apply rules you already fixed.
