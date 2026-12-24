---
name: ase-task-clear
argument-hint: "[--help|-h] [--next|-n <option>[,...]] [<id>]"
description: >
    Clear the implementation progress of the current or given task plan,
    so it can be implemented again from scratch.
    Use when the user calls to "clear", "reset", or "uncheck" the
    "task", "plan", "spec", or "specification", or wants to
    "re-implement" it after discarding a previous implementation.
user-invocable: true
disable-model-invocation: false
effort: high
---

@${CLAUDE_SKILL_DIR}/../../meta/ase-control.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-skill.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-skill-hint.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-skill-boxing.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-skill-boxed.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-dialog.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-getopt.md

<purpose name="ase-task-clear">
Clear a Task Plan
</purpose>

<expand name="getopt"
    arg1="ase-task-clear"
    arg2="--next|-n=(none|DONE|EDIT|IMPLEMENT|DRAFT)... --int-reuse-task"
    arg3="colon-or-bare">
    $ARGUMENTS
</expand>

<objective>
*Clear* the implementation progress of the task plan, so a fresh
implementation can run on it again.
</objective>

@${CLAUDE_SKILL_DIR}/../../meta/ase-format-task.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-common-task.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-common-task-io.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-common-task-next.md

<expand name="task-plan-only"/>

Procedure
---------

1.  **Determine Task:**

    1.  Set <instruction><getopt-arguments/></instruction> initially, with any
        leading and trailing whitespace stripped.
        Inherit the always existing <ase-task-id/> from the current context.
        Inherit the always existing <ase-session-id/> from the current context.
        Do not output anything.

    2.  React on task id:

        <expand name="task-react-id" arg1="ase-task-clear"></expand>

2.  **Determine Operation:**

    1.  Determine the current task plan content:

        <expand name="task-load-content"></expand>

        Set <content-before><task-content/></content-before> (remember the
        loaded plan content for the change check in step 3).

        <if condition="the frontmatter of <task-content/> carries a `Created: <text/>` key">
        Set <timestamp-created><text/></timestamp-created> (extract the
        original creation timestamp, so a complete save re-inserts it
        unchanged).
        </if>

    2.  <if condition="<task-content/> is empty">
        Complain and tell the user to use the `ase-task-edit` skill
        first to create a task plan. Then immediately stop processing
        this skill.
        </if>

3.  **Clear Task Plan:**

    1.  *Clear* the implementation progress of <task-content/>, which
        a previous implementation left behind, by applying *exactly*
        the following changes and changing *nothing else* of the plan:

        1.  *Checkboxes*: reset the checkbox of every body bullet-point
            in the state `[x]` (done), `[/]` (incomplete), or `[?]`
            (question) to `[ ]` (todo). Leave the checkbox of every
            bullet-point in the *inert* state `[-]` (cancelled) or `[>]`
            (deferred) *untouched*, as only the user resolves it.

        2.  *Tags*: remove every tag from the `Tags:` frontmatter key,
            except the `grilled:<section/>` tags of `ase-task-grill`,
            which stay in their original order, as clearing does not
            change the grilled plan content. Remove the entire
            `Tags:` key if no tag remains.

        3.  *Attachments*: remove every attachment block of the
            "backmatter" which carries either a `Type` key value
            `text/x-diff; charset=utf-8; kind="<name/>"` (any <name/>)
            and a `Desc` key without a `merged <commit/>` value -- the
            *undelivered* change sets, like the implementation draft, the
            implementation candidates, or the change set snapshot, as
            `ase-task-implement` refuses a stale one and builds upon a
            non-stale one -- or the `Type` key value
            `text/markdown; charset=utf-8; kind="<name/>"` with a <name/>
            of `proof`, `proof-candidate-<n/>`, or `selection` -- the
            proof ledgers and the candidate selection of the discarded
            implementation. Pass all
            other attachment blocks through *verbatim*, especially the
            *delivered* change sets.

        Set <removed/> to `true` if at least one attachment block was
        removed, or to `false` otherwise. Do not output anything.

    2.  *Persist only if changed*:

        -   <if condition="<task-content/> is equal to <content-before/>">
            Do *not* save and do *not* bump the timestamp, as there is
            nothing to clear. Only output the following <template/>:

            <template>
            ⧉ **ASE**: ◉ task: **<ase-task-id/>**, ▶ status: **plan already cleared**
            </template>
            </if>

        -   <if condition="<task-content/> is NOT equal to <content-before/> and <removed/> is `false`">
            Persist only the changed places, as the `ase_task_edit` tool
            keeps changes made meanwhile:

            <expand name="task-save-content" arg1="plan cleared"
                arg2="Re-apply the clearing of step 3.1 to it."
                arg3="partial"></expand>
            </if>

        -   <if condition="<task-content/> is NOT equal to <content-before/> and <removed/> is `true`">
            Persist the complete plan, as only the `ase_task_save` tool
            removes attachment blocks:

            <expand name="task-save-content" arg1="plan cleared"
                arg2="Re-apply the clearing of step 3.1 to it."></expand>
            </if>

    3.  *Reset status*: <if condition="<ase-project-task-lifecycle/> is `team` or `enterprise`">

        Set <status/> to the *effective* status of <task-content/> --
        the value of its `Status:` frontmatter key, or the default state
        of the model (`PLANNING` for `team`, `DRAFTED` for `enterprise`)
        if absent. Set <target/> to `PLANNING` for `team`, resp. to
        `PLANNED` for `enterprise`.

        <if condition="<status/> is NOT one of the states `ase-task-implement` accepts: `PLANNING`, `STALLED`, and `IMPLEMENTING` for `team`, resp. `DRAFTED`, `PLANNED`, `STALLED`, and `IMPLEMENTING` for `enterprise`">
        Call the `ase_task_status(id: "<ase-task-id/>", status:
        "<target/>")` tool of the `ase` MCP server, which changes the
        `Status:` key only and refuses a <target/> which the task
        lifecycle model does not reach from <status/>. Set <text/> to
        the `text` output field of this tool call. Do not output
        anything related to this MCP tool call.

        -   If <text/> starts with `ERROR:` (overriding the generic MCP
            tool error handling, as the cleared plan is already saved):
            Only output the following <template/>, directly followed by
            the hint, and then *continue* processing:

            <template>
            ⧉ **ASE**: ◉ task: **<ase-task-id/>**, ▶ WARNING: status **<status/>** cannot be reset to **<target/>**
            </template>

            <ase-tpl-hint level="minimal">
            Run `/ase-task-implement --stateless` to implement the plan regardless of its status.
            </ase-tpl-hint>

        -   Otherwise, only output the following <template/>:

            <template>
            ⧉ **ASE**: ◉ task: **<ase-task-id/>**, ◐ status: **<target/>** (*updated*), ▶ status: **status reset**
            </template>
        </if>

        </if>

4.  **Decide Next Step:**

    1.  *Determine next step*:

        <expand name="task-next-select"
            arg1="ase-task-clear"
            arg2="DONE|EDIT|IMPLEMENT|DRAFT">
            Next Step: How would you like to proceed with the plan?
            DONE: Stop processing.
            EDIT: Hand off plan to editing.
            IMPLEMENT: Hand off plan to implementation.
            DRAFT: Hand off plan to implementation drafting.
        </expand>

    2.  Check the tool <result/> and dispatch accordingly:

        -   If <result/> is `DONE` or `CANCEL`:
            Only output the following <template/> and then *STOP*.

            <template>
            ⧉ **ASE**: ◉ task: **<ase-task-id/>**, ▶ status: **plan cleared -- done**
            </template>

        -   If <result/> is `EDIT`:
            <expand name="task-next-handoff" arg1="ase-task-edit"
                arg2="plan cleared -- hand-off to edit"></expand>

        -   If <result/> is `IMPLEMENT`:
            <expand name="task-next-handoff" arg1="ase-task-implement"
                arg2="plan cleared -- hand-off to implementation"></expand>

        -   If <result/> is `DRAFT`:
            <expand name="task-next-handoff" arg1="ase-task-implement"
                arg2="plan cleared -- hand-off to implementation draft"
                arg3="--draft"></expand>

