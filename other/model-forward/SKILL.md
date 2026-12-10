---
name: model-forward
tier: "1"
description: "A stance for deciding how much scaffolding to keep: prefer what the host agent has built in over a custom skill or hook that duplicates it, confirm the current model still has a weakness before adding a workaround for it, and propose retiring a stale guardrail to the user instead of removing it yourself. Use when deciding whether a skill, hook or wrapper is still needed, or when a skill's instructions conflict with harness docs or current practice. Not a license to skip verification or any other law. Guidance for all 7 Laws."
origin: continuous-improvement
user-invocable: true
---

# Model-Forward Skill

Prefer the host agent’s native capability when it meets the user’s goal and project rules.

Models improve continuously. Mechanics that skills hand-hold today (planning etiquette, routing, verification reminders) keep merging into the model itself. Betting against that trend produces scaffolding that fights the harness. Betting with it keeps only what stays valuable as models get smarter.

## The Two Invariants

Everything in continuous-improvement reduces to two things that survive every model generation:

1. **Goal-driven execution.** Anchor on the highest stated goal — the higher the goal, the better the execution. Tie every change to it, refuse scope creep, stop when it is met. (Laws 2, 3, 4, 6.)
2. **Self-discipline / guardrails.** Research before executing, verify before reporting, reflect and learn after. Guardrails are how an agent earns autonomy. (Laws 1, 4, 5, 7.)

Skill mechanics are scaffolding around those two. The invariants are the product; the scaffolding is replaceable.

## Decision Rules

| Situation | Model-forward call |
|---|---|
| A native host feature now covers what a custom skill or hook does | Prefer the native path; propose retiring the scaffold instead of maintaining a parallel one |
| A skill's instructions conflict with the current host’s documented behavior | Follow the host’s documented behavior; flag the skill for update |
| Tempted to add scaffolding to compensate for a model weakness | First confirm the current model still has that weakness; do not patch yesterday's model |
| A guardrail keeps firing on behavior the model no longer exhibits | Propose loosening or retiring it — stacking stale guardrails is also drift |
| The user explicitly says to go against a default | The user wins. "Until said otherwise" is the contract. |

Never retire a guardrail unilaterally — retiring scaffolding is a proposal to the operator, not a silent action. The bias points toward the model; the authority stays with the user.

## Harness Portability

This stance is harness-agnostic state. Agents beyond Claude Code that import continuous-improvement skills — Hermes- and OpenClaw-class harnesses included — adopt the same mental model: native capability first, two invariants always, scaffolding only where the current model demonstrably needs it.

## What This Skill Is Not

- Not a license to skip the Laws — the invariants are the part that never merges away.
- Not an auto-update mechanism — it changes posture, not files.
- Not a reason to drop verification: "the model is probably right" is still a "should work" claim until checked (Law 4).
