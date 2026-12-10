---
name: design-preferences
description: "Plan or review a UI change from its user task, reuse scoped preferences, and inspect rendered behavior; do not impose a new brand or restyle an approved interface without scope."
license: MIT
---

# Design and preferences

Use `docs/design/principles.md` in a full checkout or `.scopeway/runtime/docs/design/principles.md` in an installed project. Apply these principles to the changed journey and the project's approved design system.

Run `node tools/scopeway.mjs design brief` and route the affected UI. For a new page with an agreed brief, `design brief BRIEF_JSON` returns a compact packet with product facts, scoped direction, interaction outcomes and failure cases. The [design workflow](../../docs/workflows/design.md) defines its input. Audit an existing interface before proposing a new composition; load only relevant guidance.

Name the audience, first question, supporting evidence, primary action, return path, default task, and occasional management mode. Reuse approved tokens, primitives, and scoped decisions. Keep fonts, palettes, radii, layouts, charts, mascots, and models configurable. For a consequential unresolved preference, clarify before dependent work; the strict-four-options profile uses four viable choices with a recommendation and one tradeoff each. Settled choices proceed.

For a new direction, compare two short layouts using real content. Identify which specific record or decision changes the composition. If another product could use the same screen by replacing its title and image, change the hierarchy or interaction. On a phone, check how far someone goes before reaching the first useful record, control, or answer. Muted colors or a new typeface do not resolve a generic structure.

Preserve each exact requested outcome and its source in `requirements`, with named registered verification commands and source/test/data inputs. The design packet returns copyable `taskCriteria` proof bindings. A declared `system` or data relationship must name a required criterion whose inputs include the actual profile or dataset. Measure rendered corners, inset edges, plotted fractions, labels and unknown states; matching CSS class names are insufficient. Use authorized primary references to compare applicable content hierarchies rather than copying one layout. The [Apple conformance method](../../docs/research/apple-conformance.md) distinguishes portable principles from native APIs and scoped project pixel values.

Treat examples as tests, not new company definitions. Test shared behavior with an unfamiliar case. Choose graphics by the question and measured data; unknown is not zero and demo is not live.

After a complete first pass, use `route --file <page-path> --phase review` and inspect real desktop, short-height and narrow renders. Exercise the primary action, keyboard/focus return and applicable failure/reduced-motion states. Record the actual viewport and outcome. Correct observed defects and inspect the resulting state; do not invent a defect to satisfy a ritual. If browser tools are unavailable, report that boundary and leave required rendering acceptance pending. Code and behavior must work; comment volume and an attractive first screenshot do not establish completion.
