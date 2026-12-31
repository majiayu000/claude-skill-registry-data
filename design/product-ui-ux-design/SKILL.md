---
name: product-ui-ux-design
description: "Design or review a UI: layout, interaction, states. Triggers: UI polish, redesign the UX, 页面怎么设计, 交互怎么做, 设计走查, 设计验收, 页面别扭, 间距, 空状态, 错误提示."
---

# Product UI/UX Design

Use this skill to design product interfaces (web, app, mini-program, desktop, terminal) and to decide whether a design is acceptable. It covers:

- user and task fit, information architecture, interaction flows and component semantics
- the visual system, layout rhythm, behavioral and aesthetic logic, and micro-feedback
- empty, error and loading states, accessibility, perceived performance, adaptation, launch acceptance, iteration signals, AI-assistant patterns and trust-sensitive data
- the choice of design sources, and evidence-backed design verdicts

Do not let the product category or the origin of a source define the design. A component library only provides parts; it does not decide hierarchy, state coverage, interaction quality, trust or visual craft.

## Who owns what

- This skill owns the design intent, the design hypotheses, the acceptance criteria and the final design verdict.
- `testing-strategy` chooses the assertion and rendered-evidence layers, and owns automated proof and test sufficiency.
- Each changed or claim-bearing backend/config/content/inference owner owns its producer artifact or version identity, its execution environment, and the runtime facts about its API, events, logs and output.
- The complete affected client-owner set owns implementation and runtime evidence: React web → `web-react-dev`; Vue/Svelte/static/vendor/other web → its installed owner or fail-closed project-convention lookup; native mobile/host → `app-cross-platform-dev`; mini-app → `miniapp-product-dev`; terminal/CLI/TUI → `terminal-cli-dev`; Electron/desktop/TV shell → its installed owner or the same lookup. In composite hosts, content and shell have separate owners.
- `feature-risk-router` grades the risk of destructive, public, financial, permission, privacy, legal, compliance or other high-impact changes.
- `product-rd-workflow` owns delivery across stages. A narrow UI/UX task can use this skill directly.
- `skill-extraction-workflow` owns changes to this skill.

This skill does not own client code or test layers. In turn, a stack skill must not decide product hierarchy or accept a redesign by itself.

## Know what a design source is worth

Classify each source before you use it:

- **Current product source:** an approved current design, the production contract of a component or token, or behavior that is rendered today.
- **Candidate source:** a draft, exploration or proposal. It is a hypothesis until accepted.
- **Historical or reference-only source:** copies, archived or deprecated files, reports, slides, superseded screens. Never turn these directly into rules.
- **Partial source:** a current, unfinished file. Use it only for the states it specifies.

If sources conflict, keep the stronger or more current rule, merge compatible variants, and drop what is stale, duplicated or product-specific. Record which source specifies a state, and what stays open. If you cannot access a source, use this skill's references, state the limit and carry on.

**If the current authoritative source specifies a state or a treatment, acceptance is conformance,** not the author's approval. Record `matches source`, or name the divergence, and correct code that has drifted from the source. To change a treatment on purpose, update the design source that owns it and obtain the source's required review before code follows. If you cannot edit that source, first create an explicitly authorized replacement decision as the new reviewable source. A chat approval, a code comment or a silent divergence in code does not replace a design source. What the source leaves unspecified remains design freedom.

Theory and standards differ in authority. `references/external-ui-ux-quality-benchmarks.md` separates standards, stable mechanisms, context-dependent findings, guidance, vendor conventions and local heuristics. A named law, a vendor recommendation or a remembered number is not a cross-platform acceptance rule.

## Workflow

### 1. Write the context brief

Clarify only what changes the decision:

- target users, a representative task, goal, prior knowledge and use environment
- product and surface type, platform and runtime, delivery stage, density and affected consumers
- current evidence, explicit constraints, behavior that must stay, risk and consequences
- one delivery depth: copy-only, narrow visible change, new or reshaped screen, or systemic redesign
- every work mode that applies: shared system, source/code evidence, design-to-code, audit/review, naming/version synchronization, same-stack multi-project, multi-stack

Do not ask the user for facts that the task, repository, design source or running product already shows. A stakeholder's or reviewer's preference without user or task evidence is an assumption, not a user need.

### 2. Turn observations into design hypotheses

For each important decision, record:

`observation → user/task risk → design hypothesis → acceptance evidence → boundary/retest condition`

Cover the layers that apply:

- **Structure:** information groups, hierarchy, primary and secondary actions, navigation, progressive disclosure, and return context
- **Interaction:** entry, action, feedback, pending and final states, cancellation, undo, retry, and recovery from interruption
- **Behavior:** repeated actions, reconciling optimistic updates, offline, degraded or partial results, permissions, and stale state
- **Visual craft:** focal point, density, rhythm, typography, color weight, surface hierarchy, component semantics, and one coherent direction
- **Accessibility and adaptation:** semantics, keyboard, focus, touch, target sizes per platform, text scaling, localization, reduced motion, viewport and container changes, safe areas, and input mode
- **Trust:** source, scope, permission, automation status, consequences, review state, and support or audit context

Prefer visible signifiers and a clear chain from state to action to feedback over claims such as "intuitive" or "lower cognitive load". Name the burden you reduce (recall, search, switching, uncertainty or errors) and how to observe it.

Name the controls, states, actions, focus return, failure oracle, scenarios and platform exceptions. For an open, reversible parameter, choose a testable provisional value, range or rule. Label it as a hypothesis, with the evidence that would replace it and a fallback. Defer only what is irreversible, has serious consequences, or needs authority you lack. Never universalize or omit any of these, leave placeholders, or decide in place of an owner.

### 3. Follow the delivery contract

For any change that is visible at run time, load and follow `references/delivery-contract.md`. A runtime-visible task enters `references/delivery-contract.md` directly; the specialized router is not a prerequisite to that canonical path. A valid low-risk `copy-only` change uses the lightweight copy record and the lightweight Phase 0 of the contract. Every other visible change uses the full record. The order is always:

1. Design brief.
2. Test Phase 0: choose the tests.
3. Producers and clients do their work.
4. Test Phase 1: run the tests and decide whether they are sufficient.
5. Design verdict.

**Before the first implementation edit,** the draft must contain all design inputs that the contract defines. A full record includes `visual_source` and `visual_conformance` rows. Then `testing-strategy` chooses the verifier, the assertion and rendered layers and the oracles. Every changed producer and every affected client owner confirms its local target and its plan for evidence.

**After the implementation,** the producer records the immutable identity of its artifact, configuration, prompt or model, and the facts about its API, events and output. Each client records the facts of its platform and which producer version it exercised. Test Phase 1 cites the complete design, test, producer and client records with their candidate bindings, and decides each criterion and overall sufficiency. Only then comes the design verdict.

**If the record was missed,** stop. Record the process defect, reconstruct the record from evidence that is older than the change, and audit the existing diff before you edit further or hand off. A retroactive brief cannot bless the implementation.

Treat each redesigned screen as its own slice of information architecture and behavior. Only a pure token or component sweep may cover several screens at once. Link to the contract instead of copying its fields. Legacy names: the **implementation-owner checkpoint** (the brief, Phase 0 and all changed producers and affected clients) and the **cross-stack page-slice gate** (the contract for new or reshaped screens and systemic redesigns).

### 4. Do not claim more than the evidence shows

Use the dimensions of evidence in `references/delivery-contract.md` that match the claim. Evidence for one dimension does not count for another, so verify each required one.

- Source code, a story, a test file or a token reference proves only that it exists.
- A command that passes proves only what it asserts, on the target it ran on.
- A screenshot proves only the state and size it shows.
- Automated accessibility checks do not replace keyboard or assistive-technology checks, or standards conformance.
- User evaluation does not replace standards conformance, and one participant does not represent a population.
- A heuristic review finds risks and hypotheses. It is not final acceptance.

Every automated design gate states its coverage: what it detects, which paths and states it scans, what it is known to miss, and which manual or runtime checks remain.

### 5. Give the verdict and the next state

Record the result of each criterion. Bind every design, test, producer and client member that changed or supports a claim to an immutable commit or tree, an artifact digest, or a base plus a bundle of uncommitted changes. A branch name can move, so use it only for planning. A run on uncommitted changes cannot be relabeled `commit:HEAD`.

Follow the matrix in the contract for who gives the verdict and which state follows. Authors may accept their own work only under its low-risk, deterministic exception. Redesigns, shared direction, brand or high-risk work, criteria that need judgment, and work rejected earlier as `design-judgment` or `mixed` need the user or a named independent design owner.

- Missing evidence or silence is `pending`, never acceptance.
- If required runtime evidence is planned or unavailable, the state is `pre-runtime-test-ready` or `blocked`.
- After a `deterministic-conformance` rejection, you may fix that criterion, bind the new version and run again.
- After a `design-judgment` or `mixed` rejection, the state stays `design-rejected` until a revised design target is rendered and accepted independently. After a second `design-judgment` rejection, stop changing the implementation and ask the user or the design owner for direction.

## Hard rules

### Preserve behavior unless you declare a change

The current implementation is not automatically the design spec. Classify each difference on its own:

- `defect-fix`: behavior or rendering is wrong or misleading. Fix it.
- `design-freedom`: visual language, grouping, treatment of components, and states that nobody specified. Improve them, but do not pretend that the source asked for it. Visuals are free only where the visual-system source is silent.
- `behavior-change`: added or removed controls, different routes, write flows, semantics or return behavior. Name the product, implementation, test and risk owners, and the evidence.

Split mixed changes. If a change cannot be split, `behavior-change` outranks `defect-fix`, which outranks `design-freedom`.

### Specify every state, not only the happy path

Cover the states that apply: initial, empty, loading or pending, success, failure, retry, disabled, limited or missing permission, offline or degraded, partial, long content, interrupted and recovered. If an overlay can avoid remounting a stateful workspace, keep the draft, focus, selection, scroll and media state. Verify this at run time.

Every optimistic UI must reconcile with the state on the server. Distinguish a server rejection, a confirmed but normalized value, a timeout with an unknown result, an offline queue, a conflict or superseded value, and partial success. Never show a stale optimistic value as success.

### Match friction and feedback to the consequences

- Prevent invalid states where practical. Prefer constraints, local validation, preview, undo, retry, restore and reversible actions to confirmations everywhere. Interrupt only if the consequences justify it.
- Choose one main place for an error or status by its scope, the way to recover, how durable and final it is, and whether a retry is safe.
- A high-risk flow must tell the user whether the action happened, whether a retry is safe, what still works, and the support or audit ID or next step.
- If trust depends on it, AI and automation show the difference between candidate, draft, reviewed, accepted, rejected and applied.

### Design for the actual space and input

Base layouts on content, container or window size, text scale, input capability and user preferences, not on device names alone. Test between breakpoints, not only at three polished sizes. A component may adapt to its container while the viewport stays the same.

Platform values stay with their platform. Web WCAG criteria, Apple and Android guidance, mini-program and desktop conventions, and terminal geometry are not interchangeable.

### Prove design-system claims

Use semantic tokens and component APIs for stable decisions, including accessibility and state variants. A token file, a component library, a story catalog or a README does not prove visual consistency. Representative components, examples, docs and stories must pass the same theme, responsive, state and accessibility checks as production.

If you find a class of defects that can repeat, list the sibling consumers and states and sweep detection across them. For classes of text and source defects you may use grep or static analysis. But render classes such as overflow, clipping, reversed drawing, wrong state geometry or encoding artifacts require you to re-render every sibling; grep alone cannot close them. Apply the fix only to surfaces that are in scope or already migrated. Record the rest with an owner, and do not widen the scope silently. If a later review finds the same class again, the sweep was incomplete.

### Keep evidence reviewable and safe

Store before-and-after renders, traces, DOM or cell-grid dumps, recordings and task evidence where reviewers can open them. Bind each to its command, the complete immutable set of candidate bindings, target, state and dimension. Use test or sanitized accounts, and redact credentials, tokens, personal data, customer data and private paths. A build or lint summary or a transcript written by hand is not rendered evidence.

## References

Load `references/design-execution-checklist.md` only when the task needs one or more specialized work-mode, platform, risk, or evidence references whose route is not already unambiguous below. Do not load the router solely to reach `references/delivery-contract.md` or another unambiguous common route. When the router applies, select one delivery-depth profile for runtime work, then add every triggered work-mode and risk lens and load the union of their required references. A source-only audit may go straight to its reference or use only its work mode. Record why you load each extra reference, and never load all of them.

| Task | Reference |
| --- | --- |
| Runtime handoff or acceptance | `references/delivery-contract.md` |
| Source origin, classification of Figma files or code | `references/source-map.md` |
| Theory, standards, vendor conventions, claims about evidence | `references/external-ui-ux-quality-benchmarks.md` |
| Behavior, aesthetics, trust and friction | `references/behavioral-aesthetic-logic.md` and `references/interaction-design-patterns.md` |
| Visual hierarchy and craft | `references/visual-craft.md` |
| Responsive layout and rendered acceptance | `references/layout-recipes-and-screenshot-acceptance.md`, and the reference for the platform |
| Tokens, components, a shared design system | `references/tokens-and-components.md` and `references/design-system-source-of-truth.md`. Add `references/multi-project-token-consistency.md` only for consistency across projects |
| Product lifecycle, iteration after launch | `references/product-lifecycle-acceptance-and-iteration.md` |

To change this skill, use `skill-extraction-workflow`: keep a source register and obligation map, establish a falsifiable baseline before you change behavior, and run the repository's full validation and both review gates.

## Output

Lead with the decision or the finding. For a narrow task or a single surface, use at most four flat sections by default: the decision, the state and interaction model, observable acceptance, and evidence limits with the next owner. Use a compact table or bullets. Add nested sections only for another surface or a state that really differs.

- The delivery record stores evidence. Link to it or name it instead of repeating its matrices and role fields.
- Mention an evidence limit, source conflict, platform difference or handoff once, where it changes a decision.
- Prefer concrete labels, state names, actions, failure conditions and runnable scenarios to process narration. Remove every paragraph that changes no decision, criterion, owner, evidence level or risk.
- Label proposals, source presence, measured validation, production evidence, and user or owner authorization separately.
