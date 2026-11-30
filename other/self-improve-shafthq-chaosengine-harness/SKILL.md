---
name: self-improve
description: "Use after final delivery for a Learning Session. Harness lessons are GitHub issues; product lessons may queue."
---

# self-improve — ChaosEngine learning & adapting

Session procedure: [references/session-procedure.md](references/session-procedure.md).

## When

- **Primary:** Learning Session after every final delivery. Never arm `gh pr merge --auto`.
- **Not:** every casual turn, and never the Learning Session PR's own merge.

## Dual track

1. **Harness** — skills, hooks, MemPalace, Graphify, installer/doctor. GitHub issue only. Never a local queue and never chat.
2. **Product** — enhancements for the product under development (queued issues).

Details: [references/observation-taxonomy.md](references/observation-taxonomy.md).
Product track: [references/product-track.md](references/product-track.md).
Activation: [references/activation.md](references/activation.md).
Adopt/reject: [references/research-adopt-reject.md](references/research-adopt-reject.md).
Roadmap: [../../references/self-improve-master-plan.md](../../references/self-improve-master-plan.md).
Research/explore isolation: [../../references/context-firewall.md](../../references/context-firewall.md).

## How (wraps learning.py)

File a harness lesson as a GitHub issue. Queue only a product lesson through `learning.py --track product`. Never auto-install skill patches.

Do not write unverified model output into trusted memory, heuristics, or skills.
A lesson that cannot name an outcome does not become a skill.

`meta_optimize.py review` is the offline cadence. `draft_skill_pr.py` is opt-in only (default OFF, never auto-merge). See [meta-optimize](../../references/meta-optimize.md) and [draft-skill-pr](../../references/draft-skill-pr.md).

## Retrospective close

Write the learning retrospective only after the merge SHA exists and after subagents and monitors have exited. A non-required check must not start the note and must not be the only reason the note waits.

An owner correction, retro, failure, or reflection is abstracted and generalized to every similar learning case, deduped against `main` and open and closed issues, and filed only when something new remains. Otherwise nothing is filed, and "Nothing actionable" includes that case. Abstract it (strip host, source, and case-only tokens) and generalize it so it applies to every similar learning case. The generalized rule is compared with `main` and with open and closed issues. If after abstraction, generalization, and dedupe nothing new remains, write no spec and say so. A surviving rule is filed under the #417 gate. Worked example: `/workspace/research/generalized-learning-rules-spec-2026-11-29.md`.

An actionable line is filed with `gh` on the configured upstream (`scripts/ci/chaos-engine-upstream.txt` external-example or `CHAOS_ENGINE_UPSTREAM_REPO`) when it is a ChaosEngine change, or on the project that uses ChaosEngine when it is private. `nothing actionable` is the only close with no URL.
