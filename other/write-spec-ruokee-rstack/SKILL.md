---
name: write-spec
description: Use when drafting or revising a task Spec, or when a discussion needs to be written up for someone else to implement and verify.
metadata:
  version: "1.0.10"
---

# Write a task Spec

Write the task agreement the Builder will implement and the Evaluator will check. Use the Spec as their entry point to all the task's Plan materials. A request just to compare approaches stays in discussion. A request to implement a settled Spec goes straight to Execute.

## Check the agreement

Compare the user's request with the existing Spec, discussion, and planning materials. Include decisions and corrections made in conversation. What should change, what must keep working, and under what conditions should each result hold?

Keep proposals separate from decisions. If the sources conflict or leave a requirement, design choice, or acceptance criterion open, state the question in `Open Questions` and identify the behavior or check it affects. Give the question to the Planner or user to decide.

## Draft the Spec

Read this package's [Spec template](./spec_template.md) before drafting. For a revision, consult it when editing implementation units, adding sections, or changing the format. Follow its rules for language, section order, fields, and omissions.

For a new Spec use the name the user specifies, then the project's naming convention, otherwise `spec.md`. Fill `Project` with the project name given in the request or task materials. If they omit it, write `Not specified`.

Write each decision and its conditions where the reader needs them. A simple task can fit in one Spec. Link to supporting material from the section that relies on it.

Reuse the existing implementation plan where it still applies. When the Spec needs a new or revised plan, use [plan-task](skill://plan-task) to arrange the work and its dependencies based on the agreed requirements.

In `Verification`, state the agreed inputs and expected results. When the Builder supplies evidence, describe what it must show. The Evaluator independently chooses how to verify the result.

## Revise the Spec

Edit the original file in place, preserving its name, case, and unit IDs. Trace each correction or new decision to the sections it affects, including the examples, implementation units, and acceptance criteria. Leave unrelated text intact.

Correcting a misstatement or settling an open question updates the relevant text. A proposal in a draft counts as an agreement only if it was adopted. Append a `Revision History` entry only when a decision replaces a settled agreement. Keep earlier entries in order.

Keep the settled Spec fixed during Execute and Verify. Return to Plan if the agreement itself needs to change.

## Check the handoff

Check the draft against the sources in both directions. Does it include every relevant decision, correction, and condition? Which part of the request or task materials supports each requirement and assignment in the draft?

Cover the links and other sections and read each implementation unit on its own. Can the Builder tell where to start, when each action can proceed, and what to hand over to whom?

Check that the Evaluator can distinguish the intended result from a plausible mistake. For example, hiding archived notes from the default view and deleting them can look identical there. The archive must still open the original note if preservation was agreed.

Save the agreed parts as `Draft` while a decision affecting delivery remains open. Mark the Spec `Ready` when the agreement is clear and the handoff passes these checks. Apply the same standard after a revision.

Give the user the saved path and status. For a `Draft`, point out what still needs a decision. For a `Ready` Spec, identify the unit the Builder can start with. Implementation requires authorization from the request.
