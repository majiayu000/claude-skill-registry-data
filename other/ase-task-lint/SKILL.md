---
name: ase-task-lint
argument-hint: "[--help|-h] [--auto|-a] [--severity|-S AUTO|LOW|MEDIUM|HIGH] [--include|-i <aspect>[,...]] [--exclude|-e <aspect>[,...]] [--next|-n <option>[,...]] [<id>]"
description: >
    Lint the current or given task plan for its internal quality problems:
    its format, the classification, consistency, redundancy, traceability,
    and decisiveness of its bullet-points, the falsifiability of its
    confirmations, and the coherence of its metadata. Use when the user
    wants to "lint" or "check" the "task" or "plan" for its internal
    consistency or coherence.
user-invocable: true
disable-model-invocation: false
effort: high
---

@${CLAUDE_SKILL_DIR}/../../meta/ase-control.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-skill.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-skill-hint.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-skill-findings.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-skill-boxing.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-skill-boxed.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-dialog.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-getopt.md

<purpose name="ase-task-lint">
Lint a Task Plan
</purpose>

<expand name="getopt"
    arg1="ase-task-lint"
    arg2="--auto|-a --severity|-S=(AUTO|LOW|MEDIUM|HIGH) --include|-i=(none|T01|T02|T03|T04|T05|T06|T07|T08)... --exclude|-e=(none|T01|T02|T03|T04|T05|T06|T07|T08)... --next|-n=(none|DONE|GRILL|EDIT|IMPLEMENT|DRAFT)... --int-reuse-task"
    arg3="colon-or-bare">
    $ARGUMENTS
</expand>

<objective>
*Lint* the task plan for its *internal* quality problems, like
inconsistencies, contradictions, and broken traceability, and correct
them.
</objective>

@${CLAUDE_SKILL_DIR}/../../meta/ase-format-task.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-common-task.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-common-task-io.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-common-task-next.md

<expand name="task-plan-only"/>

Lint Aspects
------------

The linting judges the plan *strictly internally*: it reads *only* the
plan itself -- its frontmatter, its body, and, as context only, its
sketch pages -- and *neither* the code base *nor* any other artifact,
and it asks the user *no* question about the plan. Open decisions and
conflicts with the code base are the subject of `ase-task-grill`, and
hence are *never* reported here. Bullet-points in the *inert* checkbox
states `[-]` (cancelled) and `[>]` (deferred) are subject of `T01`
only, as they are neither realized nor checked.

The following *aspects* are checked, each with its id, its name, and its
default severity:

-   `T01 FORMAT` (`LOW`, `MEDIUM` if it breaks the reading of the plan):
    a violation of the plan <format/>: the frontmatter key order and value
    alignment, the `#   TASK:` title line, the three section headings and
    their order, the bullet-point syntax `-   <box/> <type/>: **<summary/>**: <text/>`
    with a known checkbox state and type, a <summary/> of more than 3
    words, a line break inside an inline code span, a bare `---` line
    outside a fenced code block, or an unclosed fenced code block.

-   `T02 CLASSIFICATION` (`MEDIUM`): a bullet-point whose type does not
    fit its content or its section: a realization detail in a `DOM` or
    `IFC` bullet-point, a requirement in an `ARC` or `IMP` bullet-point,
    an architecture decision typed `IMP` (or vice versa), a check in the
    `DESIGN (HOW)` section, a `CHANGELOG.md` change not typed `IMP`, a
    lint or build procedure not typed `REG`, or the types of a section not
    in their order (`DOM` before `IFC`, `ARC` before `IMP`, `REG` before
    `CON`).

-   `T03 CONSISTENCY` (`HIGH` for a contradiction, `MEDIUM` for a drift):
    bullet-points contradicting each other (in a value, a behavior, an
    interface, or a decision), or a *drifting* terminology: one concept,
    file path, identifier, signature, option, configuration key, or value
    named or spelled differently, or different concepts named alike. The
    correction aligns the drifting side to the prevailing one.

-   `T04 REDUNDANCY` (`LOW`, `MEDIUM` if the restatements diverge in
    wording): bullet-points restating the same fact, within a section or
    across sections, instead of stating it once. The correction merges
    them into the more precise one.

-   `T05 TRACEABILITY` (`HIGH` for an unrealized requirement, `MEDIUM`
    otherwise): a `DOM` or `IFC` bullet-point realized by no `ARC` or
    `IMP` bullet-point, or, if the plan has a `VERIFICATION (WHEN)`
    section, confirmed by no `CON` bullet-point; an `ARC` or `IMP`
    bullet-point serving no `DOM` or `IFC` bullet-point (scope creep),
    except supporting work like a `CHANGELOG.md` entry; or a `CON`
    bullet-point confirming no `DOM` or `IFC` bullet-point. A plan
    deliberately omitting its `VERIFICATION (WHEN)` section is *never*
    reported for missing confirmations.

-   `T06 DECISIVENESS` (`MEDIUM`): a *gap* -- a bullet-point deciding
    nothing, like "TBD", "handle edge cases", "add appropriate
    validation", or "add tests" -- or a *transcript* -- a spelled-out code
    body, except for the unified diff preview of a `RESOLVING` plan. The
    correction of a transcript reduces it to the exact file, signature,
    and values it pins.

-   `T07 FALSIFIABILITY` (`MEDIUM`): a `CON` bullet-point which is no
    falsifiable claim, as it lacks the observable outcome, the expected
    value or property, its implementation-independent source, or the
    check deciding it, or as it reads its expectation off the
    implementation.

-   `T08 METADATA` (`LOW`, `MEDIUM` for a `Kind` contradicting the
    body): frontmatter keys incoherent with the body: a title longer than
    50 characters or not summarizing the `DOM` bullet-points, a `Kind`
    not matching the kind of change the body describes, a
    `grilled:<section/>` tag of a section the plan does not have, or an
    `After` key listing the task itself. The `Status` key is *never*
    reported, as only the task lifecycle changes it.

Every *finding* of an aspect carries the following fields:

-   `aspect`: the aspect, as `TXX - NAME` (like `T03 - CONSISTENCY`).

-   `severity`: `HIGH`, `MEDIUM`, or `LOW` (starting from the default
    severity of its aspect, adjusted by its actual impact on a subsequent
    implementation), or `ACCEPTED` if the plan itself *explicitly*
    states the finding as a deliberate decision (like a deliberate
    deviation or a deliberately omitted confirmation).

-   `line`: the line number of its *anchor* within the loaded plan, i.e.,
    the first line of the first bullet-point (or frontmatter key) it is
    about.

-   `evidence`: the cited lines of the plan proving the finding
    *verbatim*, each as `<line/>: <text/>` (see the *Findings* rules).

-   `description`: two lines `● **WHAT**: <what/>` and `○ **WHY**: <why/>`,
    each a single, brief sentence, stating the problem resp. why it harms a
    subsequent implementation.

-   `correction`: the kind of correction -- `exact`, `best-guess`,
    `question`, or `none` -- together with its *edits*, a list of
    `{ old, new }` text replacements on the plan, where every `old` is
    copied verbatim from the plan and is unique in it, and every `new` is
    what `old` becomes:

    -   `exact`: the correction is *derivable* from the plan alone, like a
        format fix, an alignment of a drifting name to the prevailing one,
        or a merge of redundant bullet-points.

    -   `best-guess`: the correction *adds* a decision the plan does not
        already contain, like a missing `ARC`, `IMP`, or `CON`
        bullet-point, the content of a gap, or the source of a
        confirmation.

    -   `question`: the finding is *undecidable* from the plan alone, like
        a contradiction without any hint which side is right. The edits
        set the checkbox of every involved bullet-point in the state
        `[ ]` to `[?]`, so a subsequent `ase-task-grill` asks about it
        (also in an already grilled section), and change no other text.
        Prefer `question` over `best-guess` for a gap whose content
        demands a decision of the user.

    -   `none`: no correction exists at all, as no involved bullet-point
        is in the state `[ ]` or `[?]` (e.g. only `[x]` bullet-points of
        an already implemented plan). The edits are empty.

    The edits *never* change the checkbox of a bullet-point in the state
    `[/]`, `[x]`, `[-]`, or `[>]`, *never* change the `Status`, `Id`,
    `Created`, `Modified`, or `Effort` frontmatter keys, and *never*
    touch the backmatter.

Procedure
---------

1.  **Determine Task:**

    1.  Set <instruction><getopt-arguments/></instruction> initially, with any
        leading and trailing whitespace stripped.
        Inherit the always existing <ase-task-id/> from the current context.
        Inherit the always existing <ase-session-id/> from the current context.
        Do not output anything.

    2.  React on task id:

        <expand name="task-react-id" arg1="ase-task-lint"></expand>

    3.  Determine the *effective aspect set* <aspects/>: parse
        <getopt-option-include/> and <getopt-option-exclude/> as
        comma-separated token lists, silently dropping the `none` sentinel
        and any empty token. If a token <token/> is *not* one of the aspect
        ids `T01`...`T08`, only output the following <template/> and then
        immediately *STOP* processing the entire current skill:

        <template>
        ⧉ **ASE**: ☻ skill: **ase-task-lint**, ▶ ERROR: invalid aspect id: **<token/>**
        </template>

        Otherwise set <aspects/> to *all* eight aspect ids `T01`...`T08`
        if both lists are empty, to the *include* list if only it is
        non-empty, to all eight *minus* the *exclude* list if only it is
        non-empty, and to the *include* list *minus* the *exclude* list if
        both are non-empty. If the resulting <aspects/> is *empty*, only
        output the following <template/> and then immediately *STOP*
        processing the entire current skill:

        <template>
        ⧉ **ASE**: ☻ skill: **ase-task-lint**, ▶ ERROR: options `--include` and `--exclude` cancel out to an empty aspect set
        </template>

    4.  Determine the *effective severity floor* <floor/> and the
        *condensed* reporting <condensed/>:

        -   <if condition="<ase-project-boxing/> is equal `black` and <getopt-option-severity/> is equal `AUTO`">
            The task plan is classified as a *black box*, so the user does
            *not* want its problems surfaced (an explicit `--severity`
            lifts this skip). Only output the following <template/> and
            then continue directly with step 5, *skipping* steps 2 to 4:

            <template>
            ⧉ **ASE**: **LINT**: *suppressed* (`project.boxing` is `black`)
            </template>
            </if>

        -   Set <floor/> to <getopt-option-severity/> if it is not equal
            `AUTO`, as an *explicitly* given severity floor always wins
            over the boxing. Otherwise, set <floor>MEDIUM</floor> if
            <ase-project-boxing/> is equal `grey`, and <floor>LOW</floor>
            otherwise.

        -   Set <condensed>true</condensed> if <ase-project-boxing/> is
            equal `grey` or `black`, and <condensed>false</condensed>
            otherwise: a *condensed* report shows one line per edit instead
            of the unified diff of a correction.

        Do not output anything else.

2.  **Determine Task Plan:**

    1.  Determine the current task plan content:

        <expand name="task-load-content"></expand>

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

3.  **Investigate Task Plan:**

    1.  *Silently* determine the findings of <task-content/> for every
        aspect in <aspects/>, as defined in the *Lint Aspects* above.
        If the backmatter carries sketch pages (attachments with a `Type`
        key `image/svg+xml; kind="sketch"; page="<n/>"`), fetch each one
        via the `ase_task_attachment` tool of the `ase` MCP server and
        consult it as *context* only: a bullet-point contradicting a
        sketch is a `T03` finding, but the sketch itself is never linted.

        Be *conservative* and avoid false positives: report a finding
        *only* if its cited `evidence` proves it *verbatim*, never report
        a mere matter of taste, and never report an open decision or a
        conflict with the code base, as these belong to `ase-task-grill`.
        When two findings share the same anchor `line` and `aspect`, keep
        only the first one.

    2.  *Apply the severity floor* <floor/>, with the ordinal rank
        `LOW`=1, `MEDIUM`=2, `HIGH`=3: keep a finding if and only if its
        `severity` is `ACCEPTED` *or* its rank is greater than or equal
        to the rank of <floor/>, and silently drop all others. Then sort
        the findings by their `severity` in the order `HIGH`, `MEDIUM`,
        `LOW`, `ACCEPTED`, and within the same severity by their `line`.
        Set <findings/> to the result.

    3.  Output the summary of <findings/> with the following
        <template/>, with one line per aspect of <aspects/> with at least
        one finding, in the aspect order `T01`...`T08`:

        <template>
        ⧉ **ASE**: **LINT SUMMARY**:

        ⧉ **ASE**: **TX - XXX**: N issues
        ⧉ **ASE**: **TX - XXX**: N issues
        [...]
        </template>

        Else, if <findings/> is empty, output the summary with the
        following <template/> instead and continue directly with step 5,
        *skipping* step 4:

        <template>
        ⧉ **ASE**: **LINT SUMMARY**:

        *(no problems detected)*
        </template>

4.  **Correct Task Plan:**

    1.  Set <content-before><task-content/></content-before> (remember
        the plan content for the change check in item 3), set <total/>
        to the number of findings in <findings/>, <index/> to `0`, and
        <outcomes/> to an empty list. Do not output anything.

    2.  Iterate over all findings:

        <for items="<findings/>">

        1.  Increment <index/> by one. Set <aspect/>, <severity/>,
            <description/>, and <correction/> to the corresponding fields
            of <item/>, and set <anchor/> to `` `<ase-task-id/>`:<line/> ``,
            with <line/> being its `line` field.

            As corrections of previous findings can have changed
            <task-content/> meanwhile, *re-derive* the edits of
            <correction/> against the *current* <task-content/>, so every
            `old` is again copied verbatim from it and unique in it. If a
            previous correction already resolved the finding, record
            `RESOLVED` as the outcome of <index/> in <outcomes/>, output
            nothing for it, and continue with the next <item/>.

        2.  Determine the correction preview <preview/>, unless the kind
            of <correction/> is `none`:

            <if condition="<condensed/> is equal `true`">
            Set <preview/> to one line per edit of <correction/>, joined
            by newlines, of the form
            ``⧉ **ASE**: <anchor/>: `<old-snippet/>` → `<new-snippet/>` ``,
            where <old-snippet/> and <new-snippet/> are the single-line
            collapses of its `old` resp. `new` (joining their lines with
            ` ⏎ `, or `∅` if empty).
            </if>
            <else>
            Set <before/> to the frontmatter and body of the current
            <task-content/> (without its backmatter), and <after/> to
            <before/> with all edits of <correction/> applied. Call the
            `ase_text_diff(before: "<before/>", after: "<after/>", label:
            "<ase-task-id/>")` tool of the `ase` MCP server and set
            <preview/> to its `text` output field, emitted *verbatim*
            inside a fenced code block with the info string `diff`, whose
            fence is one backtick longer than the longest backtick run
            within it (and at least three backticks long). You *MUST*
            *NEVER* compose the diff yourself.
            </else>

        3.  <if condition="<getopt-option-auto/> is not equal `true` or the kind of <correction/> is `best-guess` or `none`">

            Report the finding with the following <template/>:

            <template>
            ⧉ **ASE**: [<index/>/<total/>]: **<aspect/> PROBLEM** (`<severity/>`): <anchor/>

            <description/>

            </template>

            </if>
            <else>

            Report the correction with the following one-line
            <template/>, emitted directly before the correction is
            applied, where <keywords/> are *one to three* keywords
            summarizing it (like `Drifting Option` or `Missing
            Realization`) and <summary/> is a one-sentence summary of
            <description/>:

            <template>
            ⧉ **ASE**: [<index/>/<total/>]: **<aspect/>**: **<keywords/>**: <summary/>
            </template>

            </else>

        4.  <if condition="the kind of <correction/> is `none`">

            Report the missing correction with the following
            <template/>, set <result>REJECT</result>, and *skip* item 5:

            <template>
            ⧉ **ASE**: **<aspect/> SOLUTION**:

            *(no correction applicable -- manual action required)*

            </template>

            </if>
            <elseif condition="<getopt-option-auto/> is not equal `true` or the kind of <correction/> is `best-guess`">

            Report the correction with the following <template/>:

            <template>
            ⧉ **ASE**: **<aspect/> SOLUTION**:

            <preview/>

            </template>

            </elseif>

        5.  <if condition="<getopt-option-auto/> is equal `true` and the kind of <correction/> is `best-guess`">

            A *best-guess* correction adds a decision on behalf of the
            user, so it is *never* applied unattended. Report this with
            the following <template/> and set <result>REJECT</result>:

            <template>
            *(best-guess correction not applied under `--auto` -- re-run without `--auto` to review it)*

            </template>

            </if>
            <elseif condition="<getopt-option-auto/> is not equal `true`">

            Show the custom dialog of the expanded `custom-dialog`
            definition (not the built-in <user-dialog-tool/> tool):

            <expand name="custom-dialog" arg1="--other">
                CORRECTION: How would you like to proceed with this proposed correction?
                ACCEPT: Apply this proposed correction.
                REJECT: Skip this proposed correction.
            </expand>

            </elseif>
            <else>

            Set <result>ACCEPT</result>. Do not output anything else.

            </else>

        6.  Check <result/> and dispatch accordingly:

            -   <if condition="<result/> is `ACCEPT`">
                Apply all edits of <correction/> to <task-content/>,
                record `APPLIED` as the outcome of <index/> in
                <outcomes/> (or `FAILED`, if an `old` could not be found
                verbatim), and continue with the next <item/>. The plan
                is persisted only once, in item 3 below.
                </if>

            -   <if condition="<result/> starts with `OTHER`">
                Derive a *new* correction for the *same* <item/>,
                incorporating the free-text hint of the user, *reassign*
                <description/> and <correction/> to it (keeping the
                rules of the *Lint Aspects* above), and loop back to item
                2 of this iteration. There is *no* cap on refinement
                rounds.
                </if>

            -   <if condition="<result/> is `REJECT` or `CANCEL` or starts with `ERROR`">
                Record `SKIPPED` as the outcome of <index/> in
                <outcomes/>, and continue with the next <item/>.
                </if>

        </for>

    3.  *Persist only if changed*:

        <if condition="<task-content/> is equal to <content-before/>">
        Do *not* save, as no correction was applied.
        </if>
        <else>
        Persist only the changed places, as the `ase_task_edit` tool
        keeps changes made meanwhile:

        <expand name="task-save-content" arg1="plan linted"
            arg2="Re-apply the edits of all findings with the outcome `APPLIED` in <outcomes/> to it, re-deriving them against the reloaded plan."
            arg3="partial"></expand>
        </else>

    4.  <if condition="<getopt-option-auto/> is equal `true`">

        Under `--auto`, the findings are reported only briefly, so recap
        the outcome of all findings with the following <template/>:

        <template>
        ⧉ **ASE**: **LINT RESULT**:

        | *#* | *Aspect* | *Severity* | *Location* | *Summary* | *Status* |
        | --: | -------- | ---------- | ---------- | --------- | -------- |
        <rows/>
        </template>

        Hints:

        -   <rows/> has one row `` | <index/> | **<aspect/>** | `<severity/>` | <anchor/> | <summary/> | **<status/>** | `` per finding of <findings/>, in order
        -   <summary/> is a one-line summary of the <description/> of the finding, at most 60 characters long, with every `|` escaped as `\|`
        -   <status/> is the outcome of the finding in <outcomes/>, where `SKIPPED` covers both the findings without an applicable correction and the unapplied best-guess corrections

        </if>

5.  **Finish Linting:**

    1.  Only output the following <template/>:

        <template>
        ⧉ **ASE**: **LINT FINISHED**
        </template>

    2.  Give the closing hints by expanding the following (which,
        depending on the configured <ase-guidance-level/>, may each
        expand into nothing and hence emit no output at all):

        <if condition="at least one applied correction is of the kind `question`">
        <ase-tpl-hint level="minimal">
        Use `/ase-task-grill` to resolve the bullet-points marked `[?]` for their undecidable findings.
        </ase-tpl-hint>
        </if>

        <if condition="<getopt-option-auto/> is not equal `true`">
        <ase-tpl-hint level="verbose">
        Use `/ase-task-lint --auto` to apply all non-best-guess corrections unattended, `--severity` to change the reporting floor, and `--include`/`--exclude` to narrow the checked aspects.
        </ase-tpl-hint>
        </if>

6.  **Decide Next Step:**

    1.  *Determine next step*:

        <expand name="task-next-select"
            arg1="ase-task-lint"
            arg2="DONE|GRILL|EDIT|IMPLEMENT|DRAFT">
            Next Step: How would you like to proceed with the plan?
            DONE: Stop processing.
            GRILL: Hand off plan to grilling.
            EDIT: Hand off plan to editing.
            DRAFT: Hand off plan to implementation drafting.
            IMPLEMENT: Hand off plan to implementation.
        </expand>

    2.  Check the tool <result/> and dispatch accordingly:

        -   If <result/> is `DONE` or `CANCEL`:
            Only output the following <template/> and then *STOP*.

            <template>
            ⧉ **ASE**: ◉ task: **<ase-task-id/>**, ▶ status: **plan linted -- done**
            </template>

        -   If <result/> is `GRILL`:
            <expand name="task-next-handoff" arg1="ase-task-grill"
                arg2="plan linted -- hand-off to grilling"></expand>

        -   If <result/> is `EDIT`:
            <expand name="task-next-handoff" arg1="ase-task-edit"
                arg2="plan linted -- hand-off to edit"></expand>

        -   If <result/> is `DRAFT`:
            <expand name="task-next-handoff" arg1="ase-task-implement"
                arg2="plan linted -- hand-off to implementation draft"
                arg3="--draft"></expand>

        -   If <result/> is `IMPLEMENT`:
            <expand name="task-next-handoff" arg1="ase-task-implement"
                arg2="plan linted -- hand-off to implementation"></expand>

