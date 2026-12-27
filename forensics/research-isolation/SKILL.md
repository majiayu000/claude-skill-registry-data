---
name: research-isolation
description: Conduct independent research before a project audit. Check whether a prompt, prior work, shared files or grader clues could steer an investigation or invalidate a comparison. Prepare independent research briefs, separate sessions and assess what a trial can establish. Skip routine lookups, local incident diagnosis and ordinary summaries.
when_to_use: >-
  Invoke for “Research the options before you look at our design”, “Can we use yesterday's run as the control?” or “Would the question give the answer away?”
  Skip for “Why did our deployment fail?” (inspect the records), “Build a grader” (writing-agent-evals) or “Can a developer use this API?” (synthetic-developer-testing).
---

**Give the investigator enough evidence to change your mind. Keep your preferred conclusion private.** State the decision, the observation that could change it and what a real participant would need to know. Respect the user's scope, permissions, source limits and budget.

## Choose the starting point

- **Independent research.** Separate the subject from the prediction. If the user asks whether a specific option helps, name the option and its alternative in the question. Withhold who built it and which result they want. For open discovery, let the investigator find the options. If you already saw the proposed solution, prepare a [brief](references/brief.md) for a fresh investigator. For a combined request, save the research before applying it to the project. Stop after research when that is all the user asked for.
- **An experiment or a comparison.** [Check the comparison](references/comparison.md) before the first trial. Keep the participant's task separate from the evaluator's checks and the coordinator's map of conditions. For a replay, preserve the original words, help and distractions. For ordinary use, start with a real request and check it for coaching.
- **An existing run.** Inspect the available records. Distinguish what the agent could access, what it received and what it did. Preserve valid observations even when a comparison fails. Never fill gaps in a trace with assumptions. For a replacement control, [describe the matched setup](references/comparison.md). Include how to keep results private until both attempts finish. Check automatic instructions and count copies of the material under test in each environment, including other discovery locations.
- **A project fact.** Use the project's own evidence for a release failure, lookup or summary. A request to review a supplied draft needs the draft. Use adversarial for a requested second opinion and draft-and-judge for a requested multi-provider synthesis.

## Before anyone starts

Write the participant's message separately. Read it on its own. Could someone answer the brief completely while ignoring the comparison the user asked about? Restore any missing subject, alternative, outcome or constraint. Remove cues that require a finding, imply a winner or reveal a method the participant must discover. For consequential trials, [check the brief](references/brief.md) with a fresh reader. If asked for a plan, return the brief and setup without running it.

[Verify the environment](references/isolation.md) from the participant's side before dispatch. Use a fresh session and a separate workspace for each independent attempt. Check startup instructions, skills, history, tools and writable state. A new directory cannot retract information already delivered. If a required boundary cannot be enforced, do the permitted checks, disclose the gap and leave the affected claim open.

## Keep the evidence

Give independent investigators the same question. Save each first answer before sharing conclusions or asking anyone to challenge them. Record additional help separately. Do not assign a side to an investigator in a neutral comparison.

For research, [check the original evidence](references/evidence.md). Look for corrections and failed replications, including in papers that support another claim. Check the actual models, tasks and versions studied. Preserve the source and observation separately from the interpretation.

Before accepting a comparison, reproduce the deciding measurement from the original records. For paired results, account for changes in both directions. If verification fails, preserve the submitted result and show the discrepancy. Leave any unsupported claim open. Use an independent judge for unresolved decisions when available.

Report the answer, decisive evidence, material exposure or missing access and what remains uncertain. Include the exact brief and observed conditions when independence matters. Use the user's format. For requested project files, keep independent findings in `RESEARCH.md` and their project application in `AUDIT.md`. Let the coordinator write them.

Use writing-agent-evals to build cases, run comparisons and validate judges. Use synthetic-developer-testing for developer tasks and usability findings. Those skills define success for their work. Check here who can see that definition and when.
