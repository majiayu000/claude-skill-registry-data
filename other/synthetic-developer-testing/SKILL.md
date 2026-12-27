---
name: synthetic-developer-testing
description: Assess developer experience (DX) through usability studies, developer personas, desk checks or session analysis. Use when the deliverable is a study plan, evidence of friction or recommendations. Skip requests to write or edit a README, even for first use. Assess discovery, guides, API familiarity, editor help, CLI feedback, notifications, reading effort, error recovery, stack traces, customization, generated code and first contributions. Exclude implementation, brand appeal, consumer UX and general agent evals.
when_to_use: >-
  Invoke for “Can users switch frameworks without relearning our API?”, “What makes our DX awkward?”, “Can developers use the README alone?”, “Can someone find our package without its name?” or “Could developers recover from this error?”
  Skip this skill for “Rewrite the README” (project-marketing), “Choose a name” (project-naming), “Implement a spinner” (writing-code) or “Why did our agent eval pass with a wrong answer?” (writing-agent-evals).
---

Start with a usability question. **What does the developer want to do, and how will they know it worked?** Follow the decisions they make, including the work behind a successful result. Respect the user's limits. Leave the package and drafts intact. Run permitted tests in disposable consumer projects.

## Design the study

For package work, read the package’s `VISION.md` from `vision-and-scope` and applicable parent visions. Identify the audience, intended outcome and where the caller takes over. Check each relevant promise against public guidance and the installed version when available. Cite conflicts. Treat drafts and missing intent as assumptions. Use available examples and evidence of use to fill gaps.

A **developer persona** describes a pattern of goals, behavior and constraints. A **session** is one encounter with a participant. Report coverage by persona. Read only the guides for the work in scope.

Before a session, [check the invitation](references/sessions.md#check-the-invitation). Give the participant a goal and real constraints. Keep the team's prediction about the developer out of the role. Use research-isolation when you need to check what participants or evaluators can see.

- **Broad study or synthetic test.** [Design developer personas](references/personas.md). Use evidence of real workflows first. Adapt the three provisional personas to the audience. Explain omissions. Use recorded evidence and local checks first. Only on an explicit request for live model trials, [run independent sessions](references/sessions.md) for each relevant persona on GPT-6 Luna and GPT-6.3 Astra. Otherwise supply the unrun briefs. If isolation is unavailable, state the gap, do permitted direct checks and supply the unrun briefs.
- **Plan only.** Use the persona and session guides. Deliver neutral participant briefs and separate private checks. Mark each persona as planned.
- **Saved sessions.** [Assess the records](references/evidence.md). Keep actual participants, access and missing evidence visible. Do not invent personas or run new trials. Close the report with a proposed retest of the same developer task.
- **Desk check.** Trace the supplied material. Separate direct checks from predictions about developers.

## Follow the developer’s work

For a broad review, [trace the journey](references/experience.md) from discovery and fit through first use, a changed requirement and recovery. Use the same guide for focused discovery or fit tests. **Even on success, compare the original request with the final artifact.** What did the developer or assistant have to translate, calculate or reconstruct? Show a simpler way to express the intent or explain what to preserve.

Use the relevant checks even if participants skipped a step. Keep focused tests within their question.

- For familiar APIs, [test prior knowledge](references/transfer.md) through a second action. Look for familiar syntax with a different effect.
- For names and editor help, [test the call in context](references/api.md) and check completion in an installed consumer.
- For any user-facing communication, [check what the developer must read and when they get interrupted](references/communication.md). Follow the task across docs, UI, commands, notifications and assistant replies. Keep requested detail and recovery steps available. Read `../project-marketing/references/voice.md` privately when available.
- For failures, [trace two paths](references/errors.md). Can the caller recover from the message and linked help? Can a maintainer identify the failing function in the shipped stack? Flag unnamed frames even when the public export is visible.
- For adaptation, generated code or contributions, [find the right place to change behavior](references/changes.md). Can users customize without a fork? Can a newcomer scan the code, locate a rule and safely change it?

In a broad study, include a failure and a realistic customization request. Where developers read source or generated output, include a first-time contributor or maintainer. Keep their source access separate from a consumer’s.

## Report what to change

Lead with the consequence for the developer. Prioritize wrong results, lost work, blockers and repeated effort. Show the persona, task, expected effect, exact cue, action, result and evidence. Separate observations, explanations and preferences. [Account for each attempt](references/evidence.md) in participant studies. Keep human evidence, simulations and coding agent work separate. Simulations cannot establish human behavior, brand recall or adoption.

Show the current and proposed interaction, the work removed, ownership and compatibility cost. Check a competing explanation. **Show visual changes in a multiline code block.** For a new setting, include a retest with an invalid value.

**Before sending, read the code blocks without the prose.** Correct either omission, even in a desk check.

- If a specification governs a branch, put the verified document, edition, section and reason in a comment immediately beside that branch in the code block. Never invent a citation.
- When naming a JavaScript callback that reads `this`, show the full replacement in a code block. Explain how it keeps the receiver. For array `map`, pass `this` as the second argument to `map`. Preserve validation, errors and effects.

**End every findings report with a retest of the developer task only.** Use matched conditions and a fresh participant per version. Specify what should improve and what must still work. Label untested proposals.

For standalone copy or brand work use project-marketing, for naming use project-naming, for implementation use writing-code and for general agent evaluations use writing-agent-evals.
