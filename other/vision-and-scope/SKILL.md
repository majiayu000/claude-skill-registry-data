---
name: vision-and-scope
description: Use only to write or revise VISION.md or discuss who owns a responsibility. Skip implementation and configuration edits when VISION.md is cited as context for work already in scope. Use for a project vision from a proposal, RFC, conversation or repository, a pending marketing vision, or a scope discussion between a package and its host.
when_to_use: >-
  Invoke for “What should this package own?”, “Which decisions belong to the caller?” or “Turn this RFC into our project vision.”
  Skip this skill for “Add another registry.” Read the existing vision and follow the implementation request.
---

Identify the target project or package. Use `VISION.md` at its root as the authority for project intent. In a workspace, check applicable parent boundaries and keep package decisions local.

**Scope defines what belongs. The current task defines what the agent may do.** A new registry can fit dependency discovery. That alone gives no permission to add it. Installing dependencies introduces a separate responsibility. Never change the vision to justify an implementation.

For a workshop or review, work in chat. For a request to create or update the document, write only the target `VISION.md`. Leave agent setup, planning and implementation to their respective tasks.

## Check for a change of responsibility before editing

Compare the existing vision with the proposed change. Who owns each affected responsibility today? Who would own it after the edit?

If a draft adds a responsibility, transfers it or removes an exclusion, **leave the file unchanged and ask who should own the work**. A request to refresh the vision from a draft authorizes a document update. It does not approve the draft's changes to scope. Name the current owner and the proposed owner, then wait. If the user ruled out questions, report the conflict in chat.

If the user already approved the specific change, apply it without asking again. For a first vision, use the supplied brief without requiring a separate approval to draft it.

**When creating or correcting a pending vision for a project marketing pass**, keep the draft pending and return to the confirmation step in `project-marketing`. Load that skill if needed. A correction authorizes the edit only. Skip this handoff for standalone vision work and for an already confirmed version.

**For this marketing handoff, ask the confirmation question even if the marketing skill is unavailable.** Summarize the draft's purpose and boundaries. Use the host’s question popup to ask “Is this the vision you want me to use for marketing?” Offer confirmation or revision. If a popup is unavailable, end the reply with that direct question. A pending notice alone is insufficient. Wait for the owner's answer before marketing.

## Establish intent

Start with the user's decisions, supplied documents and any existing vision. Read only enough additional context to resolve gaps. Check accepted RFCs, the README, public APIs, examples and tests as needed. A complete brief can be sufficient on its own.

- Keep alternatives, deferred ideas and open questions out of the commitments.
- Use code to establish current behavior. A shipped feature can conflict with the intended scope. Report that difference without making the feature a requirement. A choice the caller makes today can become a package feature later. Record it as an exclusion only when the owner or an accepted decision assigns it elsewhere.
- Infer what the evidence strongly supports. Identify material inferences and their sources in the handoff. Silence about a capability establishes neither ownership nor an explicit exclusion.

## Ask only when the answer changes the document

If the evidence settles the purpose and boundaries, proceed without an interview. Omit incidental unknowns. For a new project with little context, start with who needs what outcome.

When plausible answers change the audience, intended outcome or ownership, ask the fewest questions that resolve those decisions. Group independent questions. Give the relevant evidence and recommend an answer when the evidence supports one.

> The README assigns retries to the caller. The draft RFC moves them into the package. I recommend keeping retries with the caller so it controls the retry budget. Should the package take over retries?

Wait for the answer before recording a disputed decision. Ask a follow-up only if the answer leaves a consequential choice open. If a decision is unresolved and the user wants no questions, return the supported draft in chat and flag unresolved conflicts separately. Keep existing decisions intact.

## Write for the next agent

Use the project name as the title. Keep these headings stable in new documents. Preserve equivalent sections and unrelated content on updates. Leave an accurate document unchanged.

- `## Vision` — Who needs the package and what outcome should it make possible?
- `## Problem` — What prevents that outcome today?
- `## Principles` — Which decisions should guide a close call?
- `## Scope`
  - `### In scope` — Name the responsibilities the package owns. Use examples to clarify a boundary without turning the examples into a feature list.
  - `### Out of scope` — Record explicit exclusions and the responsible party when known. If none are established, say so. A deferred feature can still fit the vision.
- `## Success criteria` — Describe observable outcomes supported by the evidence. Avoid invented targets.

Include this rule under Principles or preserve its equivalent. “Work must serve an established responsibility and respect explicit exclusions. Do only what the current task requests. Resolve a new responsibility or a conflict with the user before proceeding.”

Test the draft against a plausible extension and a neighboring responsibility. Can another agent explain which fits and why? Tighten vague wording using the evidence. Keep speculative examples, interview notes and implementation plans out of the document. Report the resulting boundaries and any changes to prior decisions.
