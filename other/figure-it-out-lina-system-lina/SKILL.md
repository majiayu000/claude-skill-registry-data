---
name: figure-it-out
description: "Design an auditable playbook when no narrower one fits: a large migration, an ambitious multi-part change, or work a human reviews after stepping away. Scales rigor to the task, runs a hypothesis loop, and logs decisions. Use for /figure-it-out or 'figure it out'."
disable-model-invocation: true
---
# Figure it out

Design an auditable phase workflow when no narrower playbook fits. Open a checklist starting with reading the Principles section of **follow-playbook**, then add Phases A-E:

- **Phase A (Frame):** quantify scope and blockers, define falsifiable done predicate (**prove-it-works**), set rigor high on one-way doors / blast radius (gates + artifacts, not effort), and share framing/tradeoffs before multi-hour runs (**never-block-on-the-human** handles reversible work).
- **Phase B (Design workflow):** decompose riskiest-first into atomic landable units with verification harness + pre-change baseline first (**foundational-thinking**). Run **architect** (**arena**) only on one-way-door designs (**laziness-protocol** skips settled shapes). Parallelize across disjoint worktrees/branches (**separate-before-serializing-shared-state**) using job-matched subagent reasoning per **follow-playbook**. Review phase list, then inline steps between C and D logging each unit as it lands.
- **Phase C (Run loop):** per unit: state hypothesis -> smallest change -> measure on real artifact -> keep or revert (**sequence-verifiable-units**). Never trust self-reports; suspect measurement on easy passes; pair workers with judges (`VERIFIED` / `NOT VERIFIED` / `INCONCLUSIVE`, never hiding negatives; fix bad gates in own change).
- **Phase D (Audit trail):** log via **show-me-your-work** (commit trail for ambitious work).
- **Phase E (Verify & hand back):** verify end-to-end against Phase A predicate on real product; encode recurring fixes as gates/lints/scripts (**encode-lessons-in-structure**).
**Reply:** designed playbook, rigor level + why, decision-trail path, predicate verification, open items.
