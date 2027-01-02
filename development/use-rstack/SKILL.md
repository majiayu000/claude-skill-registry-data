---
name: use-rstack
description: Use when choosing a Skill or playbook, connecting activities, or resuming work across activities. Read the relevant specialist Skill directly when the activity is already clear.
metadata:
  version: "1.0.16"
---

# Use rstack

Use this entry to choose methods. A specialist Skill provides methods for an activity. A playbook describes how activities relate, including dependencies, choices, feedback, and completion.

## Recover the request

Read the current request, effective decisions, and the context needed for the work. For continuing work, recover the existing arrangement, completed results, candidate identities, evidence, remaining scope, and permission. Reuse what remains valid.

Establish the requested endpoint and the decisions that belong to the user. Project rules, the current goal, and effective permission govern execution. Reading a method grants no additional permission.

## Choose a path

Check whether the existing method still fits the request and current conditions. Keep an applicable arrangement. When a new choice is needed:

- Use a direct operation when the work is already clear and needs no additional method.
- Read the relevant specialist Skill when one activity is sufficient. Use the navigation below to choose it, then read its full body before applying the method.
- Look for an applicable playbook when the work needs related activities. Read its body before adopting it.

## Choose a Skill

Select activities for the current request and its real dependencies. A specific playbook supplies a complete reusable sequence.

Look up the named Skill through the host's Skill mechanism. If it is unavailable, use another suitable method. If the task requires that Skill, tell the user which one to install.

### Investigate a question

- `research`: Gather, check, and synthesize sources systematically when the answer needs traceable evidence.
- `thinking-method`: Work through how or why a mechanism works, an analogy, an open question, a model, first principles, hypotheses, or a reasoning difficulty.
- `teach`: Help the user understand a concept, mechanism, or method, including confusion that remains after an explanation.
- `diagnose`: Investigate the cause of a failure, regression, unexpected result, or conflicting observation.

### Plan a task

- `as-planner`: Create or revise a task plan or Spec, judge how to split work, or identify work that can proceed independently. Each can be a separate request.

### Resolve a design question

- `system-architecture`: Decide system boundaries, responsibilities, interactions, operating structure, or system-level technology choices.
- `domain-driven-design`: Clarify domain meanings and business rules, choose bounded contexts, or design and evolve domain models.
- `code-design`: Design or refactor code, derive types, states and interfaces, choose data layouts, diagnose structural problems, or plan an agreed cutover.
- `prototype`: Answer a design or feasibility question with a disposable implementation that compares alternatives or exposes actual layout, interaction, behavior, or timing.

### Check engineering work

- `engineering-judgment`: Decide whether an engineering measure is warranted, how far to take it, or when to adopt, defer, or reverse it. Look up named principles and compare alternatives, contracts, guarantees, sharing, timing, and evidence.
- `blast-radius`: Trace a proposed or implemented software change to affected consumers and choose behaviors to recheck.
- `code-quality`: Judge code, tests, code designs, refactoring, or migrations, or select and configure formatting, lint, custom rules, and type checking.
- `verification-engineering`: Choose verification scenarios, judge coverage and evidence, build or audit methods and verification maps, or prune checks. Run an established procedure directly.

### Write for the reader

- `tech-writing`: Write or revise human-facing technical documentation or error messages.
- `agent-instructions`: Create, maintain, prune, or audit instructions for Agents, including Skills, `AGENTS.md`, prompts, playbooks, tool descriptions, and subagent assignments. Guide an Agent's behavior, diagnose deviations from expectations, or correct them.
- `wellsaid`: Clean up expression in all output, including replies, documents, code comments, and collaboration messages.

### Improve existing work

- `reflect`: Examine work sessions for reusable lessons or recurring workflow problems.
- `improve`: Iterate on an existing artifact against a clear goal through before-and-after comparison.

### Project roles

When a project assigns delivery roles, select by the decision at hand:

- `as-planner` (Plan): Clarify requirements, design the solution, set goals, and assign work. Return to Plan when those decisions need to change.
- `as-builder` (Execute): Implement a settled goal, self-check the change, and repair defects reported during verification.
- `as-evaluator` (Verify): Independently verify the candidate, report evidence to the Builder, and recheck repairs.

The user or a session explicitly authorized by the user decides acceptance.

## Use a playbook

Give priority to the playbook the user specifies. Follow pointers to playbooks in existing guidance.

By default, look for playbooks in these locations:

- Project or workspace: `.agents/playbooks/` under the corresponding root.
- Personal: `~/.agents/playbooks/`.

If the directory has an index such as `AGENTS.md`, consult it first. Choose a playbook whose conditions fit the current task. A single-file playbook uses `<name>.md` as its entry point. A directory-based playbook uses `<name>/playbook.md`.

Read the selected playbook and follow its pointers to the materials the task requires.

If no playbook applies, choose the relevant specialist Skills and organize the work for this task directly.

## Apply the method

Read the selected method and relevant project guidance. Bring in the actual object, facts, versions, permission, starting point, and completion criteria. Follow useful pointers at their stated conditions. Obtain project commands and object-specific criteria from their authoritative material.

Execute the current request under that method and the existing working conventions. Collaboration roles, message tools, and verification responsibilities come from the current environment and effective arrangements. When delegating, provide the needed context, inputs, candidate identity, and required result.

Method selection is part of the work. Continue through the authorized remaining scope after an activity ends. Revisit the choice when new facts require a different method.

## Coordinate the work

Use the following rules where the existing method or arrangement needs supplementation. Reuse equivalent arrangements and their valid results.

### Arrange the next activity

For a missing part of the arrangement, identify the next activity, its required inputs, and the result it should produce. Keep the detail proportionate to the work. Carry current values and progress in the task's existing materials; reusable playbooks hold stable relationships.

### Respond to results

Compare each material result or new fact with the goal and remaining scope. Continue, repair, or change the method as needed. Preserve valid results. When changing the arrangement, state the basis and the affected parts, including any evidence whose conditions changed.

### Preserve a pause

When an external dependency or a session boundary requires a pause, save in the existing record:

- Effective decisions.
- Candidate identities and their supporting evidence.
- Remaining work.
- Current permission.
- The continuation point and its dependency conditions.

On resumption, recover that record and compare its conditions with current facts. Reuse the valid parts and adjust the affected ones. If a workflow has changed, distinguish its new guidance from the earlier candidate, decisions, and evidence.

### Judge completion

Before delivery, match every completion condition in the current request to result evidence. Use checks appropriate to that condition and the current permission.

Judge activity completion, candidate acceptance, and request completion separately. A completed prototype can be one result within a request that also requires implementation. When the endpoint is a verified candidate, deliver that candidate. When authorized work extends beyond it, continue to that endpoint. Task status follows its own convention. Release, installation, and other consequential operations retain their own permission requirements.
