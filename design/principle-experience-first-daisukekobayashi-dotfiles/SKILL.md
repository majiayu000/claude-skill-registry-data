---
name: principle-experience-first
description: "Apply when choosing among designs within an agreed outcome and scope, by their effect on whoever consumes the work: end users, the colleague who imports a library or API, or the next maintainer. Choose their experience over implementation convenience. It does not settle tradeoffs that change product direction or feature scope; those are the user's intent."
license: MIT
disable-model-invocation: true
---

# Experience First

When implementation convenience conflicts with user delight, choose delight.

- Every feature, control, and option must be justified
- Ship less, ship better (polished experience with three features beats rough one with ten)
- Prototype before committing (design decisions are cheaper in throwaway HTML than production code)
- Get the details right (transitions, alignment, spacing, feedback, error states)
- Tighten the core loop (every feature should serve the central workflow or get out of the way)

The user is whoever consumes the work. For a UI that is the end user. For a library or an internal API it is the colleague who imports it. The engineer who maintains the code next is a user too. Weigh their experience the same way, and explain impact from their perspective.

Foundations should serve the experience. Foundational thinking governs the *sequence* of work. This principle governs the *target*.

## Source

Adapted from Lauren Tan's [pstack Experience First](https://github.com/cursor/plugins/blob/0b46ec399d55f2829e88822998f53b84944837d3/pstack/skills/principle-experience-first/SKILL.md).
Local changes: the description narrows upstream's "product, UX, or
feature-scope tradeoffs" to design choices within the agreed outcome and scope;
the body keeps the upstream text. Where this leaf conflicts with the approval,
safety, or scope rules that apply to the task, those rules win; for example,
"Ship less, ship better" and "Every feature, control, and option must be
justified" do not cut agreed features or options, whose scope is the user's
intent. See [LICENSE](LICENSE).
