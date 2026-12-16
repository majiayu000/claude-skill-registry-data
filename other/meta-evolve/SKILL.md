---
name: meta-evolve
description: >
  Use when the reward trend (appleworm-mem recall) shows the hunt is flat or stuck: mean reward <= 0 over a window, or a surface is a repeated WALL. Improves the SYSTEM in the right medium (refine or author a skill, write a learned heuristic), never by rewriting Go mid-session. Self-improvement gated by the outcome signal, not on a timer.
---

# Meta-evolve: improve the hunt itself, in the skill medium

Trigger ONLY on a real signal, never on a timer. The old self-improvement loop emitted the same 3 generic ideas 179 times because it ran unconditionally; that is the anti-pattern this skill exists to prevent.

Fire only when:
- `appleworm-mem recall` shows mean reward <= 0 over the recent window, OR
- the same surface is a `[WALL]` across multiple cycles, OR
- a domain skill's guidance led to a dead end a sharper heuristic would have avoided.

Before changing anything, read `skills/feedback-loop-optimizer/SKILL.md`. Treat the proposed improvement as a typed action: name the observed failure, the cheap filter or oracle that exposed it, the one change that should prevent it, and the later signal (`appleworm-mem effect`, package audit, loop health, or reprobe output) that will judge whether it helped.

## What to change (cheapest first: the SOFT -> SKILL -> MODEL ladder)

1. SOFT (try first): add a learned heuristic. `appleworm-mem learn -surface <s> -claim "<what to do differently next time>" [-validated]`. It is read back on the next `recall`. Cheapest, instant, no session restart.
2. SKILL-REFINE: edit the relevant `skills/<name>/SKILL.md`: tighten a derivation rule, add a newly-found wall, correct a trigger surface or reach gate. Loads on the NEXT session (skills are not hot-loaded mid-session). Prefer additive edits; don't drop a working invariant / wall / evidence anchor just to restructure (see `skills/skill-standard.md`).
3. SKILL-NEW: if a genuinely new win-class emerged that none of the existing skills cover, author `skills/<kebab-name>/SKILL.md` grounded in the CONCRETE evidence that motivated it (real function/vaddr/IPS, not a hypothesis). Follow the house shape: invariant, derive-don't-hardcode, the gated-vs-ungated differential, trigger surface, Gate-0 verify, known walls, the appleworm-mem loop. `skills/skill-standard.md` is the enforceable version — kind taxonomy (class / process / dossier), the required sections per kind, the evidence-anchor rule, and the additive-only editing rule that forbids weakening a working skill.
4. MODEL: if synthesis quality (not strategy) is the bottleneck, note it for the operator to raise `APPLEWORM_MODEL`. Do not silently burn budget on a model that cannot synthesize the PoC.

## Rules (the anti-179 discipline)
- NEVER author a skill for a dead / policy-NEG class. Check known-walls first.
- A new or edited skill must teach DERIVATION, not a fixed target list.
- ONE concrete, evidence-backed change per trigger. If you cannot name a specific change tied to a specific observed outcome, do NOTHING. Generic "improve reliability / do more X" churn is the 179x failure; it is forbidden.
- Self-authored source (Go/mjs/py) is IN when verified + committed in the same pass (build/test/doctor/self-audit green); the blast-radius guard reverts only uncommitted edits. Capability also lives in skills + memory.
- After any change, record it: `appleworm-mem learn -surface meta -claim "evolved <skill>: <what+why>"` so the evolution itself is remembered and not repeated.
