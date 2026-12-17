---
name: animation
description: "Use when building, reviewing or auditing animation code, or naming a motion effect."
license: MIT
---

# Animation — consolidated motion skill

One skill routing across ten references: build, review, audit-and-plan,
discovery, and language. Invoke with the animation task or motion question.
Pick the reference that matches the task and follow it end-to-end.

## Definition of done

- The applicable reference's definition-of-done checks pass for the task

## References

| Task                                                                                           | Reference                                       |
| ---------------------------------------------------------------------------------------------- | ----------------------------------------------- |
| Build an animation from scratch (gate → purpose → tool → properties → curve)                   | [build.md](references/build.md)                 |
| Ready-to-build implementations (press, dropdown, tooltip, modal, drawer, toast, stagger, drag) | [recipes.md](references/recipes.md)             |
| Emil Kowalski's design-engineering philosophy — the bar behind everything                      | [craft.md](references/craft.md)                 |
| Name a motion effect from a vague description                                                  | [vocabulary.md](references/vocabulary.md)       |
| Find places that don't animate but should                                                      | [opportunities.md](references/opportunities.md) |
| Audit a codebase's motion and write self-contained fix plans                                   | [improve.md](references/improve.md)             |
| The eight audit categories and exact target values                                             | [audit.md](references/audit.md)                 |
| Plan format for improvement plans                                                              | [plan-template.md](references/plan-template.md) |
| Review a diff's animation code                                                                 | [review.md](references/review.md)               |
| Precise review values (curves, durations, springs, performance)                                | [standards.md](references/standards.md)         |

## Cross-cutting rules

- **Boundary with kernel-design (`../kernel-design/SKILL.md`).** This skill implements and audits animation
  code; kernel-design (`../kernel-design/SKILL.md`) decides motion values, tokens, brand, and
  reduced-motion behavior. Motion values resolve to the project's shared token
  source — extend it, don't fork a parallel system.

- **Frequency gates everything.** Keyboard-initiated and 100+/day actions never
  animate; delight is reserved for rare/first-time moments.
- **`transform` and `opacity` only**, origin-aware entrances, never `scale(0)`.
- **UI stays at or under 300ms** with the shared easing tokens (see
  [standards.md](references/standards.md#easing)) — never built-in curves or
  `ease-in`.
- **Transitions and springs over keyframes** for anything triggered rapidly or
  reversible mid-motion.
- **Reduced motion and hover gating ship with the animation**, not as a
  follow-up.
- **Exception: the user's recorded personal rules.** In the user's own projects,
  a motion rule recorded in kernel-design's
  personal-style-rules.md (`../kernel-design/references/personal-style-rules.md`)
  wins over the rules above where they conflict (for example the "Settle"
  form-message motion, which animates height and exits with a 250ms ease-in).
  Apply it only where it speaks to the task, and only in their projects; everywhere
  else these rules stand.
