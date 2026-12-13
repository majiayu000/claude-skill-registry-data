---
name: compose-goal
description: "Compose an executable agent goal from a task, tracker issues, or requirement files. Produces a copyable /goal code block with one human outcome, live requirement references, real-behavior proof, subagent and upfront-approval settings, and an explicit hard-blocker contract, then either starts immediately or stops for handoff."
user-invocable: true
argument-hint: "<task description, requirement paths/IDs, or issue numbers>"
short_description: "Compose a verified agent goal."
allow_implicit_invocation: true
metadata:
  when: "handing a job to an autonomous run"
  situation: Working with agents
---

# Compose Goal

Compose one executable goal with a copy-and-pastable `/goal` code block.

<what-to-do>

### 0. Resolve ambiguity and ask the standard execution questions

Before drafting, ask two sets of questions together (omitting anything already
settled by the user's prompt; never ask ceremonial questions or invent answers):

1. **Ambiguity-killing questions** (only when material ambiguity remains about
   the human outcome, scope, target repository, or proof).
2. **Standard execution questions** (use this exact plain wording):

   - **Start now or send only?**
     > **Should I start this goal now in this session, or just send the copyable `/goal` block without starting?**
     > 1. **Start here now.** Print the `/goal` code block and begin executing it in this session right away.
     > 2. **Send the goal and don't start.** Print the copyable `/goal` code block so you can run it in another session.

   - **Subagents**
     > **How many subagents may run at once?**
     > 1. **Parallel (default cap, e.g., 3)** so independent pieces run at the same time.
     > 2. **Solo (0 subagents)** to keep all work in one thread.
     > 3. **Custom number** (state the limit).

   - **Upfront approval for steps that normally pause** *(include ONLY when the
     goal clearly requires one; fill in the exact actions from this goal, never
     ask generically)*
     > **To finish unattended, this goal will need to `<exact actions, e.g., add new tests for checkout / tag and publish v2.1 / run the production migration>`. Should I go ahead with those automatically, or pause for your sign-off?**
     > 1. **Approve them upfront.** Run `<exact actions>` automatically when reached so the run finishes without stopping.
     > 2. **Pause and ask.** Stop when `<exact actions>` is ready and wait for your go-ahead.

Wait for the user's answers before drafting or starting.

Completion criterion: every material ambiguity and applicable standard question
is answered.

### 1. Load the drafting contract and live sources

Read [`references/goal-rules.md`](references/goal-rules.md) before drafting.

Read the target repository's instruction files and inspect the commands that
define its test, build, and verification surfaces. Follow those instructions
when composing the goal.

Read every live requirement source the request names:
- For local requirement, spec, or commitment files: read each file directly.
- For GitHub issues (when the repository uses them): read each issue's full
  body with `gh issue view <number> --repo <owner/repo> --json number,title,state,body`.

Use those sources as composer input. The drafted goal records live references
(file paths, IDs, or issue numbers), never copied requirement bodies or copied
acceptance criteria.

Completion criterion: the user request, target repository, relevant
instructions, live requirement sources, and available proof surfaces are
identified.

### 2. Establish the outcome

Write the human outcome before listing implementation work. State what a person
can do when the goal is complete, what must be true in the product, and why it
matters.

Treat crate counts, file migrations, deleted languages, closed issues, and
proof files as means or evidence. They may constrain or verify the work, but
they cannot replace the outcome.

Keep one goal to one coherent human outcome. If the request contains separate
outcomes, resolve that split before drafting instead of flattening unrelated
work into one goal.

Completion criterion: the outcome can be read without opening the repository,
and every requested behavior has a place in that outcome.

### 3. Run the traceability gate

For every behavior named in the outcome, privately map four things:

- the source of the requirement (user request, live file/ID, or live issue);
- the implementation surface that is in scope to make it true;
- the real product, API, client, or test state that proves it; and
- the output the executing agent must show in the transcript.

A verification step is traceable only when all four are present. A screen,
route, or workflow may be absent today when the goal explicitly includes
building it. A proof-only screen is never an implementation surface.

When a required verification step names behavior outside the goal's boundaries,
ask one focused question or report the exact orphan requirement before
proceeding. Do not fill the gap with a fake page, state-changing buttons that
touch no product state, a screenshot, a recording, or a file whose existence
only proves that the artifact was made.

Completion criterion: every outcome behavior and verification step has one
requirement source, one in-scope implementation path, and one real proof
surface, or the goal is held for the user's decision.

### 4. Draft the goal

Follow the exact structure in [`references/goal-rules.md`](references/goal-rules.md).

Include:
- the human outcome and short current-state paragraph;
- the subagent concurrency limit chosen in Step 0;
- any upfront-approved actions (or explicit pause points) chosen in Step 0;
- live references to any requirement files, IDs, or issues (never copied bodies);
- concrete `Verified by:` clauses and transcript-visible verification steps;
- the behavioral contract and hard-blocker list from `references/goal-rules.md`.

### 5. Output the copyable `/goal` code block

Always output the goal in a fenced code block so the user can copy and paste it
directly:

- When the goal is compact, put the full `/goal ...` prompt directly inside the
  code block.
- When the goal is long and being handed off to another session, save the full
  goal to a durable local file outside the repository (for example,
  `~/.local/state/agent-goals/<slug>.md`, never a session scratch directory
  that disappears when this session exits) and print a short copyable `/goal`
  code block pointing at that file:

~~~text
/goal Read and complete the agent goal at <local-goal-path> exactly as written. Done when <verification sentence>; paste each verification command's output into the transcript as proof. Keep working until every verification line is true. Stop only on a hard blocker or if I say stop.
~~~

### 6. Start or stop

- If the user chose **Start here now**: begin executing the goal immediately
  after printing the code block.
- If the user chose **Send the goal and don't start**: stop after printing the
  copyable code block (and the local file path if saved). Do not edit repository
  files or start implementation.
</what-to-do>
