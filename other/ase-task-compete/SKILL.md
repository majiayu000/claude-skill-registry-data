---
name: ase-task-compete
argument-hint: "[--help|-h] [--next|-n <option>[,...]] [--keep|-k] [--worktree|-w <name>] [--source|-s <source>] [--changeset|-c <changeset>] [--stateless|-S] [<id>]"
description: >
    Let the competing implementation candidates of the current or given
    task plan compete: prove and review each candidate, rank them, and
    promote exactly one winner into the change set of the task. Use when
    the user wants the "best" of several implementation "candidates" of a
    "task" or "plan" selected, ranked, or compared ("best-of-N").
user-invocable: true
disable-model-invocation: false
effort: high
---

@${CLAUDE_SKILL_DIR}/../../meta/ase-control.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-control-subagent.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-control-worktree.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-skill.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-skill-hint.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-skill-boxing.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-skill-boxed.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-dialog.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-getopt.md

<purpose name="ase-task-compete">
Select the Best Implementation Candidate
</purpose>

<expand name="getopt"
    arg1="ase-task-compete"
    arg2="--next|-n=(none|DONE|EDIT|INTEGRATE)... --keep|-k --worktree|-w= --source|-s= --changeset|-c= --stateless|-S --int-reuse-task"
    arg3="colon-or-bare">
    $ARGUMENTS
</expand>

<objective>
*Select* the best of the competing implementation candidates of a task
plan: prove and review them, rank them by *fixed* criteria, and promote
exactly *one* winner -- or none -- into the *changeset* of the plan.
</objective>

@${CLAUDE_SKILL_DIR}/../../meta/ase-format-task.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-common-task-io.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-common-task-next.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-common-changeset.md

<define name="compete-temp-remove">
For every candidate with a non-empty <temp-dir/>, run the commands
`git worktree remove --force "<temp-dir/>"`, `git worktree prune`, and
`rm -f "<temp-dir/>.diff" "<temp-dir/>.proof"` (each taken exactly as
given), ignoring any failure, and set its <temp-dir></temp-dir> (empty).
Do not output anything.
</define>

<define name="compete-dest-remove">
If <dest-created/> is `true`, remove the context worktree created by this
run again, as it carries nothing, but would pin a later run to its
outdated source: run the command `git worktree remove "<dest-dir/>"`
(*without* `--force`, so a worktree with changes is kept) and, only if it
succeeded, the command `git worktree prune` and, only if
<dest-branch-created/> is `true`, too, the command
`git branch -D "<own-worktree/>"` (each taken exactly as given), ignoring
any failure, and set <dest-created>false</dest-created>. Do not output
anything.
</define>

Rules
-----

-   **Select, never repair**: do *not* fix, merge, or combine
    candidates. The winner is promoted *exactly* as it was proven and
    reviewed.

-   **Evidence only**: every rank stems from the persisted proof ledger,
    the returned review findings, and the counted diff lines. You *MUST*
    *NEVER* estimate or invent a value, or prefer a candidate by taste.

-   **No winner is a valid result**: a `NONE` verdict is a *successful*
    run of this skill. Never lower the bar to get a winner.

Procedure
---------

1.  **Determine Task and Candidates:**

    1.  Set <instruction><getopt-arguments/></instruction> initially, with any
        leading and trailing whitespace stripped.
        Inherit the always existing <ase-task-id/> from the current context.
        Inherit the always existing <ase-session-id/> from the current context.
        Do not output anything.

    2.  React on task id:

        <expand name="task-react-id" arg1="ase-task-compete"></expand>

    3.  *Remember* the options, as the nested skill calls of step 2 parse
        options of their own: set <own-next/>, <own-keep/>,
        <own-worktree/>, <own-source/>, <own-changeset/>, and
        <own-stateless/> to <getopt-option-next/>, <getopt-option-keep/>,
        <getopt-option-worktree/>, <getopt-option-source/>,
        <getopt-option-changeset/>, and <getopt-option-stateless/>, and
        set <own-id><ase-task-id/></own-id>. Do not output anything.

    4.  Determine the current task plan content:

        <expand name="task-load-content"></expand>

    5.  If the <task-content/> is still empty, complain and tell the user to
        use the `ase-task-edit` skill first to create a task plan. Then
        immediately stop processing this skill.

    6.  Set <own-status/> to the effective status of <task-content/> --
        the value of its `Status:` frontmatter key, or the initial state
        of the model (`PLANNING` for `team`, `DRAFTED` for `enterprise`)
        if absent. It is *remembered* like the options above, as the
        nested skill calls and `task-load-content` overwrite <status/>.

        <if condition="<own-stateless/> is not equal `true`, <ase-project-task-lifecycle/> is `team` or `enterprise`, and <own-status/> is not one of `PLANNING`, `STALLED`, `IMPLEMENTING`, and `IMPLEMENTED` for `team`, resp. `DRAFTED`, `PLANNED`, `STALLED`, `IMPLEMENTING`, `IMPLEMENTED`, `DECLINED`, and `QUALIFYING` for `enterprise`">
        Only output the following <template/>, directly followed by the
        hint, and then immediately *STOP* processing the entire current
        skill, leaving the plan and the artifacts *untouched*:

        <template>
        ⧉ **ASE**: ◉ task: **<ase-task-id/>**, ▶ ERROR: candidates of plan with status **<own-status/>** cannot compete
        </template>

        <ase-tpl-hint level="minimal">
        Run `/ase-task-compete --stateless` to select a candidate regardless of the plan status.
        </ase-tpl-hint>
        </if>

    7.  <if condition="the `VERIFICATION (WHEN)` section of <task-content/> has no `REG` or `CON` bullet-point in a state other than `[-]` and `[>]`">
        Without verification claims no candidate can ever be proven. Only
        output the following <template/>, directly followed by the hint,
        and then immediately *STOP* processing the entire current skill:

        <template>
        ⧉ **ASE**: ◉ task: **<ase-task-id/>**, ▶ ERROR: plan has no active `REG` or `CON` verification claims to compete on
        </template>

        <ase-tpl-hint level="minimal">
        Use `/ase-task-grill --focus VERIFICATION` to fix the verification claims, and then create the candidates again.
        </ase-tpl-hint>
        </if>

    8.  Set <candidates/> to all attachment blocks of the "backmatter" of
        <task-content/> with a `Type` key value of
        `text/x-diff; charset=utf-8; kind="candidate-<n/>"` (<n/> from
        `1` to `9`), sorted by <n/>. Drop every *stale* one according to
        the plan format, and output the following <template/> for it:

        <template>
        ⧉ **ASE**: ◉ task: **<ase-task-id/>**, ▶ WARNING: candidate **candidate-<n/>** is **stale** (older than the plan) and ignored
        </template>

        For every remaining candidate, set its <temp-dir></temp-dir>
        (empty) and its <base/> to the commit of the `base <commit/>`
        value of its `Desc` key, and set its <proof/>, <failed/>,
        <review/>, <high/>, <medium/>, and <lines/> to `-` each.
        If its `Desc` key carries the `partial` marker, the candidate is
        *incomplete* by its own account: set its <proof>PARTIAL</proof>.

        <if condition="<candidates/> is empty">
        Only output the following <template/>, directly followed by the
        hint, and then immediately *STOP* processing the entire current
        skill:

        <template>
        ⧉ **ASE**: ◉ task: **<ase-task-id/>**, ▶ ERROR: no implementation candidates exist
        </template>

        <ase-tpl-hint level="minimal">
        Run `/ase-task-implement --candidate <n>` once for each `<n>` of `1`, `2`, etc. to create the candidates.
        </ase-tpl-hint>
        </if>

    9.  Determine the *destination* of the winner, *before* any effort is
        spent on a selection which could not be promoted afterwards. Set
        <task-source/> to <own-source/> if it is not empty, otherwise to
        the value of the `Source:` frontmatter key of <task-content/>, or
        to the configured default <ase-project-task-default-source/> if
        the key is absent, and parse it:

        <expand name="changeset-value"
            arg1="Source"
            arg2="<task-source/>"
            arg3="`worktree`, `branch`"
            arg4="◉ task: **<ase-task-id/>**"></expand>

        Set <dest-source-type><value-type/></dest-source-type> and
        <dest-source-name><value-name/></dest-source-name>. Set
        <task-changeset/> the same way from <own-changeset/>, the
        `Changeset:` frontmatter key, or the configured default
        <ase-project-task-default-changeset/>, and parse it:

        <expand name="changeset-value"
            arg1="Changeset"
            arg2="<task-changeset/>"
            arg3="`worktree`, `branch`, `attachment`"
            arg4="◉ task: **<ase-task-id/>**"></expand>

        Set <dest><task-changeset/></dest>,
        <dest-type><value-type/></dest-type>, and
        <dest-name><value-name/></dest-name>.

        Set <dest-commit/> to the output of the command
        `git rev-parse HEAD` if <dest-source-type/> is `worktree`, resp.
        of the command
        `git rev-parse --verify --quiet "refs/heads/<dest-source-name/>"`
        if it is `branch`. Set <dest-created>false</dest-created> and
        <dest-branch-created>false</dest-branch-created>. Set
        <blocker></blocker> (empty) and then set it to the first of the
        following reasons which applies:

        -   `source <task-source/> does not exist`, if this command failed.

        -   `option --worktree requires a worktree changeset`, if
            <own-worktree/> is not empty and <dest-type/> is not
            `worktree`.

        -   `changeset <dest/> is itself a candidate`, if <dest-type/> is
            `attachment` and <dest-name/> starts with `candidate-`.

        <if condition="<blocker/> is empty">
        Prepare the context worktree, where, if <own-worktree/> is not
        empty, you first determine whether the branch <own-worktree/>
        exists already, by running the command
        `git rev-parse --verify --quiet "refs/heads/<own-worktree/>"`:

        <expand name="changeset-context"
            arg1="<own-worktree/>"
            arg2="◉ task: **<ase-task-id/>**"
            arg3="false"
            arg4="true"
            arg5="<dest-commit/>"></expand>

        If this *created* the context worktree (instead of reusing it),
        set <dest-created>true</dest-created>, and, if its branch did not
        exist before, also
        <dest-branch-created>true</dest-branch-created>.

        Set <dest-dir><context-dir/></dest-dir>. If <dest-type/> is
        `branch` and the branch <dest-name/> is checked out in a
        registered worktree according to `git worktree list --porcelain`,
        set <dest-dir/> to the directory of this worktree instead.

        Set <dest-tip/> to the commit the winner would be applied onto:
        the output of the command `git -C "<dest-dir/>" rev-parse HEAD`
        if <dest-type/> is `worktree`, the output of the command
        `git rev-parse --verify --quiet "refs/heads/<dest-name/>"` if it
        is `branch` (empty if this branch does not exist yet), or empty
        if it is `attachment`. Then set <blocker/> to the first of the
        following reasons which applies:

        -   `working copy is not on branch <dest-source-name/>`, if
            <dest-type/> is `worktree`, <own-worktree/> is empty,
            <dest-source-type/> is `branch`, and the command
            `git branch --show-current` reports neither
            <dest-source-name/> nor the branch of a `branch:<name/>`
            value of the `Changeset:` frontmatter key of <task-content/>
            (or of its configured default), as the `qualifier` agent
            processes such a changeset in place.

        -   `changeset <dest/> is neither at its source nor at the base of the candidates`,
            if <dest-tip/> is not empty, differs from <dest-commit/>, and
            differs from the <base/> of at least one candidate, as it
            then carries e.g. an earlier implementation or an outdated
            source, onto which no candidate was ever proven.

        -   `<dest-dir/> has uncommitted changes`, if <dest-type/> is
            `worktree`, or is `branch` and this branch is checked out in
            <dest-dir/>, and the command
            `git -C "<dest-dir/>" status --porcelain -- . ":(exclude).ase"`
            reports any output, as the winner would get mixed with them.
        </if>

        <if condition="<blocker/> is not empty">
        Expand the following, only output the following <template/>, and
        then immediately *STOP* processing the entire current skill,
        leaving the plan and all candidates *untouched*:

        <expand name="compete-dest-remove"></expand>

        <template>
        ⧉ **ASE**: ◉ task: **<ase-task-id/>**, ▶ ERROR: winner cannot be promoted: **<blocker/>**
        </template>
        </if>

2.  **Prove and Review Candidates:**

    1.  *Prove* every candidate whose <proof/> is still `-`, *strictly one
        after another*, as witnesses of concurrent proofs could collide
        on shared resources like network ports. For each one, first
        output the following <template/>:

        <template>
        ⧉ **ASE**: ◉ task: **<own-id/>**, ⚑ candidate: **candidate-<n/>**, ▶ status: **proving**
        </template>

        Then call the tool `Skill(skill: "ase:ase-task-prove", args:
        "--next DONE --changeset attachment:candidate-<n/> <own-id/>")`
        and follow the loaded skill up to its end. A *STOP* in it --
        regular or on an error -- ends *only* this nested skill and
        *NEVER* the current one: *immediately continue* here afterwards.
        The nested skill persists its ledger as the attachment
        `text/markdown; charset=utf-8; kind="proof-candidate-<n/>"`.

        Set <proof/> to the <verdict/> of this very run (`PROVEN` or
        `NOT PROVEN`), and <failed/> to the sum of its `FAILED`,
        `VACUOUS`, and `BLOCKED` claims. If the nested skill ended with an
        error and hence without a verdict, set
        <proof>NOT PROVEN</proof> and <failed/> to the number of *all*
        active `REG` and `CON` claims.

    2.  *Materialize* every candidate with a <proof/> of `PROVEN`, as only
        those can win, so a review of any other one would be wasted. Set
        <temp-hash/> to the first 8 characters of the output of the
        `ase_mint(type: "sha1", hint: "<own-id/>:candidate-<n/>:compete")`
        tool of the `ase` MCP server, and set <temp-id/> to <own-id/> with
        all characters other than `A-Z`, `a-z`, `0-9`, `_`, and `-`
        stripped, followed by `-candidate-<n/>-compete-<temp-hash/>`.
        Determine the directory by calling the `ase_worktree_path(id:
        "<temp-id/>", temp: true, create: true)` tool of the `ase` MCP
        server -- you *MUST* *NEVER* assemble this path yourself. If it
        exists and is registered according to
        `git worktree list --porcelain` with a `detached` line, it is a
        leftover of an earlier run: remove it via
        `git worktree remove --force` and `git worktree prune`. If it then
        still exists, it is *not* owned by this skill, so treat the
        materialization as failed. Otherwise, set <temp-dir/> of the
        candidate to it and run the following commands (each taken exactly
        as given):

        `git worktree add --detach "<temp-dir/>" "<base/>"`

        `cd "<origin-dir/>" && ase task attachment get -o "<temp-dir/>.diff" "<own-id/>" 'text/x-diff; charset=utf-8; kind="candidate-<n/>"'`

        `git -C "<temp-dir/>" apply --index "<temp-dir/>.diff"`

        `git -C "<temp-dir/>" diff --cached --numstat HEAD`

        Set <lines/> to the sum of all added and deleted lines reported by
        the last command (counting a binary file as `0`). If a command or
        the determination of the directory fails, or if there are no
        changed files at all, set <review>FAILED</review>. Do not output
        anything.

    3.  *Review* every candidate with a <proof/> of `PROVEN` and a
        <review/> of `-` with a *fresh context* each. Set <parts/> to these
        candidates, and, if it is not empty, invoke the following tool
        *once per candidate*, with *all* invocations issued *in parallel*
        within a *single* message, as reviews only read:

        ```text
            Agent(
                description:       "Review Investigation (candidate-<n/>)",
                subagent_type:     "ase:ase-repo-review",
                prompt:            "Review in focused mode the changes of scope: staged in worktree <temp-dir/>",
                run_in_background: false
            )
        ```

        Parse each single result message as a JSON object (if it is
        wrapped into a code fence or surrounded by prose, parse just its
        outermost `{...}` object). If no such object with a `findings`
        list can be parsed, invoke the tool for this candidate *once*
        more with ` -- return ONLY the JSON object` appended to its
        `prompt`. If this fails again, set <review>FAILED</review> for
        this candidate, as you *MUST* *NEVER* invent findings.

        Otherwise, set <high/> and <medium/> to the number of its
        findings with the `severity` `HIGH` resp. `MEDIUM`, and set
        <review/> to `REJECT` if <high/> is greater than `0`, or to
        `APPROVE` otherwise, exactly like `ase-repo-review` does.

3.  **Rank Candidates:**

    1.  Sort <candidates/> by the following criteria, where a later one
        decides only on a tie of *all* earlier ones, and where a `-` value
        sorts last, and set <rank/> of each one to its position:

        1.  <proof/> of `PROVEN` before `NOT PROVEN` before `PARTIAL`
        2.  smaller <failed/>
        3.  <review/> of `APPROVE` before `REJECT` before `FAILED`
        4.  smaller <high/>, and then smaller <medium/>
        5.  smaller <lines/>
        6.  smaller <n/>

    2.  Set <winner/> to the first candidate and
        <verdict>SELECTED</verdict> if *both* its <proof/> is `PROVEN`
        *and* its <review/> is `APPROVE`. Otherwise, set
        <winner></winner> (empty) and <verdict>NONE</verdict>.

    3.  Set <reason/> to a single sentence naming the criterion which
        decided between the first and the second candidate, resp. why
        no candidate qualifies. Set <ranking/> to the following, with one
        row per candidate in the sorted order:

        <template>
        | RANK | CANDIDATE | PROOF | FAILED | REVIEW | HIGH | MEDIUM | DIFF LINES |
        | ---- | --------- | ----- | ------ | ------ | ---- | ------ | ---------- |
        | <rank/> | candidate-<n/> | <proof/> | <failed/> | <review/> | <high/> | <medium/> | <lines/> |

        <reason/>
        </template>

        Do not output anything yet.

4.  **Promote Winner:**

    <if condition="<verdict/> is equal `SELECTED`">

    1.  Fetch the proof ledger of the winner by running the command
        `cd "<origin-dir/>" && ase task attachment get -o "<temp-dir/>.proof" "<own-id/>" 'text/markdown; charset=utf-8; kind="proof-candidate-<n/>"'`
        (taken exactly as given), where <temp-dir/> and <n/> are the ones
        of <winner/>, also in the following. Its diff file is
        `<temp-dir/>.diff`.

        Set <onto/> to <dest-tip/>, or to <dest-commit/> if <dest-tip/> is
        empty.

        <if condition="<dest-type/> is not `attachment` and <onto/> differs from the <base/> of <winner/>">
        The source moved since the candidate was created, so the winner is
        promoted onto a commit it was *not* proven and reviewed on. Only
        output the following <template/> and then continue:

        <template>
        ⧉ **ASE**: ◉ task: **<own-id/>**, ▶ WARNING: winner **candidate-<n/>** was proven and reviewed on base **<base/>**, but is promoted onto **<onto/>** -- prove the plan again before integrating it
        </template>
        </if>

    2.  Apply the change set to the destination <dest/>. Every
        `git apply` below is *atomic*: it either applies the entire
        change set or changes nothing. If one fails (as the source
        drifted since the candidate was created), do *not* apply any hunk
        manually, as the result would be neither proven nor reviewed.

        -   `worktree`: Run the command
            `git -C "<dest-dir/>" apply "<temp-dir/>.diff"` and leave the
            change set *uncommitted*.

        -   `branch`: Use the `Read` tool to read the file
            `skills/ase-task-implement/branch.md` below
            <ase-plugin-root/>, set
            <changeset-name><dest-name/></changeset-name>,
            <source-commit><dest-commit/></source-commit>, and
            <getopt-option-no-cleanup>false</getopt-option-no-cleanup>,
            and perform its steps in this order, where, before any *STOP*
            on an error in `branch-prepare`, you *MUST* first expand
            `compete-temp-remove` (as below), so no temporary worktree
            is left behind:

            <expand name="branch-prepare"/>

            Run the command
            `git -C "<work-dir/>" apply "<temp-dir/>.diff"`, and if it
            succeeded, commit the change set:

            <expand name="branch-store"/>

        -   `attachment`: Store the change set already here, *before* the
            plan is changed, so a failure leaves the plan untouched and
            no candidate stale, by running the command
            `cd "<origin-dir/>" && ase task attachment set -d "base <base/>" "<own-id/>" 'text/x-diff; charset=utf-8; kind="<dest-name/>"' "<temp-dir/>.diff"`
            (taken exactly as given).

        If the change set was not applied (and committed resp. stored) successfully,
        the promotion is *blocked*: expand the following, only output the
        following <template/>, directly followed by the hint, and then
        immediately *STOP* processing the entire current skill, leaving
        the plan and all candidates *untouched*:

        <expand name="compete-temp-remove"></expand>

        <expand name="compete-dest-remove"></expand>

        <if condition="<dest-type/> is `branch` and <work-created/> is `true`">
        Also remove the worktree created by this run, as it carries at
        most the change set still kept as the candidate, by running the
        commands `git worktree remove --force "<work-dir/>"` and
        `git worktree prune`, and, only if <dest-tip/> is empty (i.e.,
        the branch was created by this run, too), the command
        `git branch -D "<dest-name/>"` (each taken exactly as given),
        ignoring any failure.
        </if>

        <template>
        ⧉ **ASE**: ◉ task: **<own-id/>**, ▶ ERROR: winner **candidate-<n/>** does not apply to changeset **<dest/>**
        </template>

        <ase-tpl-hint level="minimal">
        Create the candidates again from the current source, or use `/ase-task-integrate --changeset attachment:candidate-<n/>` to deliver the winner with a semantic merge. As the latter bypasses `<dest/>`, first change the `Source:` of every task stacked onto it to the integration target, else it keeps waiting.
        </ase-tpl-hint>

    3.  Record the promotion in the plan. Reload it via the
        `ase_task_load(id: "<own-id/>")` tool of the `ase` MCP server
        into <task-content/>, and then call the `ase_task_edit(id:
        "<own-id/>", edits: [ { old: "<old/>", new: "<new/>" }, ... ])`
        tool *once* with one pair per changed place (each <old/> being
        copied verbatim and unique in the plan), and *no* other change:

        -   Set the checkbox of every bullet-point in the state `[ ]`,
            `[?]`, or `[/]` to `[x]`, as the winner is complete and all
            of its claims are proven. Leave the ones in the *inert*
            states `[-]` and `[>]` *untouched*.

        -   Replace the tag `ase-agent-implementer:candidates` in the
            `Tags:` frontmatter key (if present) by
            `ase-agent-implementer`, as the candidates are selected now.
            But if <own-status/> is `QUALIFYING`, leave it *untouched*, as the
            agent which claimed the task replaces it itself.

        Skip the call without any pair. If the edit is refused, reload
        the plan, derive the pairs again, and call the tool *once* more.

    4.  Store the attachments *afterwards*, so they never fall behind the
        `Modified` key of the plan, by running the command
        `cd "<origin-dir/>" && ase task attachment set -d "Proof Ledger" "<own-id/>" 'text/markdown; charset=utf-8; kind="proof"' "<temp-dir/>.proof"`
        (taken exactly as given) and, only for a <dest-type/> of
        `attachment`, by running the storing command of sub-step 2 *once
        again*, which refreshes the `Modified` key of the change set.

        If the latter fails even on a second try, the winner is stored,
        but *stale*: expand `compete-temp-remove` as above, only output
        the following <template/>, and then immediately *STOP* processing
        the entire current skill, keeping all candidates:

        <template>
        ⧉ **ASE**: ◉ task: **<own-id/>**, ▶ ERROR: winner **candidate-<n/>** is stored in changeset **<dest/>**, but **stale** (older than the plan)
        </template>

    </if>

    Then, for *both* verdicts, continue as follows:

    5.  Record the ranking by calling the `ase_task_edit(id: "<own-id/>",
        attach: [ { type: "text/markdown; charset=utf-8;
        kind=\"selection\"", desc: "<verdict/><of/>", data: "<ranking/>" }
        ])` tool of the `ase` MCP server, where <of/> is
        `: candidate-<n/>` for `SELECTED` and empty for `NONE`. Do not
        output anything.

    6.  <if condition="<verdict/> is equal `SELECTED` and <own-keep/> is not equal `true`">
        Remove the candidates, as the winner lives in <dest/> now: reload
        the plan as defined by `task-load-content` (without its output),
        set <timestamp-created/> to its `Created:` value, remove every
        attachment block with a `Type` key value of
        `text/x-diff; charset=utf-8; kind="candidate-<n/>"` or
        `text/markdown; charset=utf-8; kind="proof-candidate-<n/>"` (any
        <n/>), pass everything else through *verbatim*, and save it, whose
        unchanged body keeps its `Modified:` value:

        <expand name="task-save-content" arg1="candidates removed"
            arg2="Remove the same attachment blocks from it again."></expand>
        </if>

    7.  Remove the temporary worktrees and, without a winner, also the
        still empty context worktree:

        <expand name="compete-temp-remove"></expand>

        <if condition="<verdict/> is equal `NONE`">
        <expand name="compete-dest-remove"></expand>
        </if>

    8.  <if condition="<verdict/> is equal `SELECTED`, <own-stateless/> is not equal `true`, and <ase-project-task-lifecycle/> is `team` or `enterprise`">
        Call the `ase_task_status(id: "<own-id/>", status: "<to/>")` tool
        of the `ase` MCP server, where <to/> is `QUALIFIED` if
        <own-status/> is `QUALIFYING` (set by the agent which claimed the task for its
        qualification), or `IMPLEMENTED` otherwise. Do not output
        anything.
        </if>
        <else>
        Leave the `Status:` key *untouched*. Do not output anything.
        </else>

5.  **Report Selection:**

    1.  Output the following <template/>, where <of/> is as above. As a
        headless run is judged by it, output it *only* here, after the
        promotion succeeded, and *exactly* as given:

        <template>
        ⧉ **ASE**: **SELECTION VERDICT**: **<verdict/>**<of/>

        <ranking/>
        </template>

    2.  <if condition="<verdict/> is equal `SELECTED`">
        <ase-tpl-hint level="minimal">
        The winner is promoted into changeset `<dest/>` -- review it there, then use `/ase-task-integrate` to deliver it.
        </ase-tpl-hint>
        </if>
        <else>
        <ase-tpl-hint level="minimal">
        Nothing was promoted and all candidates are kept -- inspect them and their proof ledgers via `/ase-task-view --full`, and refine the plan or create further candidates.
        </ase-tpl-hint>
        </else>

6.  **Decide Next Step:**

    1.  Set <getopt-option-next><own-next/></getopt-option-next> and
        <ase-task-id><own-id/></ase-task-id>, as the nested skills
        changed the former. *Determine next step*:

        <expand name="task-next-select"
            arg1="ase-task-compete"
            arg2="DONE|EDIT|INTEGRATE">
            Next Step: How would you like to proceed with the selection?
            DONE: Stop processing.
            EDIT: Hand processing off to editing the plan.
            INTEGRATE: Hand processing off to integrating the winner.
        </expand>

    2.  Check the tool <result/> and dispatch accordingly:

        -   If <result/> is `DONE` or `CANCEL`, or if <result/> is
            `INTEGRATE` while <verdict/> is `NONE`:
            Only output the following <template/> and then *STOP*.

            <template>
            ⧉ **ASE**: ◉ task: **<ase-task-id/>**, ▶ status: **selection completed -- done**
            </template>

        -   If <result/> is `EDIT`:
            <expand name="task-next-handoff" arg1="ase-task-edit"
                arg2="selection completed -- hand-off to edit"></expand>

        -   If <result/> is `INTEGRATE`:
            Set <handoff-args></handoff-args> (empty). If <own-worktree/>
            is not empty, append ` --worktree <own-worktree/>`; if
            <own-changeset/> is not empty, append
            ` --changeset <own-changeset/>`; and if <own-stateless/> is
            `true`, append ` --stateless` to <handoff-args/>, so the
            integration delivers the very change set just promoted.

            <expand name="task-next-handoff" arg1="ase-task-integrate"
                arg2="selection completed -- hand-off to integration"
                arg3="<handoff-args/>"></expand>

