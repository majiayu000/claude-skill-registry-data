---
name: ase-spec-grill
argument-hint: "[--help|-h] [--rounds|-r <n>] [--until|-u MUST|SHOULD|MAY] [--perspective|-p <perspective>] [--ground|-G] [--auto|-a] [--quiet|-q] [--diff|-d] [<spec-reference>]"
description: >
    Interview the user relentlessly about the open points of the
    SpecBook-based specification (SPEC) which a later reconciliation of
    the code to the specification would otherwise have to interpret on
    its own, and clarify them directly in the specification. Use when the
    user wants to stress-test the "spec" or "specification" before
    reconciling the code, get "grilled" on the specification, or know
    whether the specification is "sufficient for an implementation".
user-invocable: true
disable-model-invocation: false
effort: high
---

@${CLAUDE_SKILL_DIR}/../../meta/ase-control.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-control-subagent.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-skill.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-skill-hint.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-skill-boxing.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-skill-boxed.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-dialog.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-getopt.md

<purpose name="ase-spec-grill">
Iteratively Grill a Specification
</purpose>

<expand name="getopt"
    arg1="ase-spec-grill"
    arg2="--rounds|-r=1 --until|-u=(MUST|SHOULD|MAY) --perspective|-p= --ground|-G --auto|-a --quiet|-q --diff|-d">
    $ARGUMENTS
</expand>

<objective>
Interview the user relentlessly about every *open point* of the
specification which a later reconciliation of the code to it would
otherwise have to *interpret*, until reaching a shared understanding,
and clarify these points directly in the specification.
</objective>

@${CLAUDE_SKILL_DIR}/../../meta/ase-format-meta.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-format-spec.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-tenets.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-tenets-specifying.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-tenets-reconciliation.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-common-ground.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-common-grill.md

Procedure
---------

This skill is the *specification* counterpart of the task plan grilling
of `ase-task-grill`: it prepares a later `ase-sync-reconcile` with the
source `SPEC` and the target `CODE`, as `ase-task-grill` prepares a
later `ase-task-implement`. It modifies *only* the `SPEC` artifacts --
the kinds `CODE`, `DOCS`, `TASK`, `INFR`, and `OTHR` are *never*
touched. It is *stateless*: an open point the user leaves unanswered is
*not* recorded anywhere, as every run derives the open points afresh
from the specification.

1.  **Determine Specification:**

    1.  Set <spec-reference><getopt-arguments/></spec-reference>, with
        any leading and trailing whitespace stripped. Inherit the always
        existing <ase-session-id/> from the current context. Do not
        output anything.

    2.  If <getopt-option-rounds/> is not a positive integer, only
        output the following <template/> and then immediately *STOP*
        processing the entire current skill:

        <template>
        ⧉ **ASE**: ✪ skill: **ase-spec-grill**, ▶ ERROR: invalid `--rounds` value: **<getopt-option-rounds/>**
        </template>

    3.  Call the `ase_artifact_list(kind: [ "spec", "code" ])` tool of
        the `ase` MCP server *once*, set <corpus/> to the returned file
        list of the kind `spec`, and <code/> to the one of the kind
        `code`. If <corpus/> is empty, only output the following
        <template/> and then immediately *STOP* processing the entire
        current skill:

        <template>
        ⧉ **ASE**: ✪ skill: **ase-spec-grill**, ▶ ERROR: no specification artifacts below `<ase-spec-basedir/>`
        </template>

    4.  <if condition="<spec-reference/> is not empty">
        Resolve <spec-reference/> to individual files, expanding any
        directory or wildcard references with the `Glob` tool, keep only
        those files which are contained in <corpus/>, and set <sources/>
        to the resulting list, preserving order. If <sources/> is empty,
        only output the following <template/> and then immediately
        *STOP* processing the entire current skill:

        <template>
        ⧉ **ASE**: ✪ skill: **ase-spec-grill**, ▶ ERROR: no specification files to grill in: **<spec-reference/>**
        </template>
        </if>
        <else>
        Set <sources/> to <corpus/>, i.e., grill the *entire*
        specification.
        </else>

    5.  Read the **SpecBook SCHEMA Model** of the project (resolved as
        described in `ase-format-spec.md`) to learn the allowed object
        kinds, properties, nestings, and value constraints. Then read
        all files of <corpus/> -- the files of <sources/> are the
        *scope* of the grilling, while the entire specification stays
        the *context*. Finally, read those parts of the files of <code/>
        which realize the objects of <sources/>, to learn which points
        the existing code already settles. Do not output anything.

    6.  <if condition="<getopt-option-diff/> is equal `true`">
        Set <spec-before/> to the current content of every file of
        <corpus/>, as read in item 5 above, which remembers the
        specification *before* all rounds for step 3. Do not output
        anything.
        </if>

2.  **Iterate Over Open Points:**

    1.  Understand what "grilling" is about:

        <expand name="grill-understanding"
            arg1="the specification in <sources/>, as the source of a later reconciliation of the code to it"
            arg2="<getopt-option-perspective/>"
            arg3="<getopt-option-ground/>"></expand>

        <if condition="<getopt-option-ground/> is equal `true`">
        Ground the grilling, where the specification covers both the
        requirements and the architecture, but not the verification:

        <expand name="ground"
            arg1="the specification in <sources/>, as the source of a later reconciliation of the code to it"
            arg2=""
            arg3="WHAT HOW"></expand>
        </if>

    2.  Understand what an *open point* of the specification is: a
        point at which a later `ase-sync-reconcile` with the source
        `SPEC` and the target `CODE` would have to *interpret* the
        specification, i.e., choose on its own between several
        defensible realizations, because the specification is silent,
        ambiguous, or open there. Especially, check for:

        -   *Open Ends*: "TBD", "TODO", "to be defined", or open
            questions left in the specification.
        -   *Undescribed Objects*: objects without any description.
        -   *Missing Cases*: missing error and edge cases.
        -   *Missing Data Details*: missing attributes, types, or value
            constraints of data.
        -   *Missing Interface Details*: missing inputs and outputs of
            interfaces.
        -   *Missing Thresholds*: non-functional requirements without a
            concrete threshold.
        -   *Undefined Terms*: terms used but nowhere defined.

        Report only *material* open points -- not every conceivable
        detail. Never raise a point which merely concerns the inner
        realization, as the reconciliation decides it legitimately on
        its own (see the *No Fabrication* tenet of the **RECONCILIATION
        TENETS**). Never raise a point which concerns only the internal
        consistency or logical coherence of the specification, as the
        `ase-spec-lint` skill checks it.

        The existing code is the *current decision* of an open point: a
        point the code of <code/> already settles *unambiguously* and in
        line with the specification is a *fact* and hence *not* raised,
        while a point the code settles in *conflict* with the
        specification is raised. Do not output anything.

    3.  Set <grill-until/> to <getopt-option-until/>, but lowered to
        `SHOULD` if it is `MAY`, as the focus areas of this skill yield
        no open points of severity `MAY`. Do not output anything.

    4.  *Mark this skill as the active edit-capable skill* so that the
        ASE `pre-tool-use` hook auto-approves the subsequent `Edit`
        invocations on the specification. Call the `ase_state_set(key:
        "skill", val: "ase-spec-grill", session: "<ase-session-id/>")`
        tool of the `ase` MCP server. Then call the
        `ase_timestamp(format: "yyyy-LL-dd HH:mm")` tool of the `ase`
        MCP server *once* to find out the current time and store it in
        <timestamp-modified/>, and set <touched/> to empty (the list of
        specification files changed by all rounds). Do not output
        anything.

        *Critical safety invariant*: the marker set here grants `Edit`
        auto-approval and *MUST* be cleared again (step 2.6 below)
        *before* this skill yields control, *regardless* of how the
        rounds end -- whether they complete normally, stop early, are
        cancelled, or are aborted by any unexpected condition. Never
        leave this marker active for a later, unrelated `Edit`.

    5.  Perform *at most* <getopt-option-rounds/> grilling *rounds*,
        numbered <m/> (1-<getopt-option-rounds/>) -- the round count is
        a *maximum* only, as every round can *stop* the grilling *early*
        in its item 2 below.

        Set <grill-auto/> to <getopt-option-auto/>, so a dialog answer
        `AUTO GRILLING` (see item 3 below) switches only the remaining
        rounds of the *current* grilling to automatic answering. Do not
        output anything.

        For each round:

        1.  INITIALIZE ROUND:

            Explicitly start *from scratch* from *only* the *current*
            specification -- as updated by all previous rounds -- and
            *forget* all questions and answers gathered in previous
            rounds -- except the grounding facts <ground-facts/>. Set
            <round-id/> to `GRILLING ROUND <m/>/<getopt-option-rounds/>`
            if <getopt-option-rounds/> is greater than 1, or to
            `GRILLING` otherwise (a single round needs no round
            numbering). Do not output anything.

        2.  DETERMINE QUESTIONS:

            <expand name="grill-questions"
                arg1="<grill-until/>"
                arg2="✪ skill: **ase-spec-grill**"
                arg3="file paths, artifact ids, object kinds, object ids, property keys, references, and literal values"
                arg4="the specification, the code base,"
                arg5=", and *finally* by the decision tree order, which *overrides* the impact order wherever a decision has to be asked *after* the decisions it depends on">
                Raise questions *only* about the *open points* of the
                specification as understood in step 2.2, located in the
                files of <sources/>, while the *entire* specification
                stays the context. Raise *only* questions of the focus
                areas `DOMAIN`, `INTERFACE`, and `ARCHITECTURE`, and
                *no* questions at all of the focus areas
                `IMPLEMENTATION`, `REGRESSION`, and `CONFIRMATION`, as
                the inner realization is decided by the reconciliation
                and the verification is not subject of the
                specification grilling. Create a decisions/questions
                tree for the questions, capturing the dependencies
                between the decisions.

                For each question, set <items-N/> to the specification
                objects the question is about -- each with its file and
                object id or name -- possibly *none*, if the question
                concerns an aspect the specification does not cover yet.
            </expand>

            If <grill-stop/> is `true`, skip the remaining items of this
            round and all remaining rounds, and continue with step 2.6.

        3.  INTERACTIVE DIALOG:

            <if condition="<grill-auto/> is equal `true`">
            Answer the questions without any dialog:

            <expand name="grill-auto"
                arg1="✪ skill: **ase-spec-grill**"></expand>

            Treat <result/> as the combined free-text answers to all
            questions of the round and continue with item 4 below.
            </if>
            <else>
            Show the custom dialog of the expanded `custom-dialog`
            definition (not the built-in <user-dialog-tool/> tool). The
            dialog below carries the two fixed answer options
            `AUTO GRILLING` and `SKIP GRILLING`, dispatched as follows:

            -   If a <result/> is `AUTO GRILLING`, set
                <grill-auto>true</grill-auto>, so all remaining rounds
                are answered without any dialog, too, and answer the
                questions of this round like under `--auto`:

                <expand name="grill-auto"
                    arg1="✪ skill: **ase-spec-grill**"></expand>

                Treat <result/> as the combined free-text answers to all
                questions of the round and continue with item 4 below.

            -   If a <result/> is `SKIP GRILLING`, ask no further
                questions -- *all* questions of this round stay
                *unanswered* --, skip the items 4 and 5 below and all
                remaining rounds, and continue with step 2.6.

            -   If a <result/> is `CANCEL`, perform step 2.6 first (the
                specification updates of previous rounds are kept), then
                only output the following <template/> and then
                immediately *STOP* processing the entire current skill:

                <template>
                ⧉ **ASE**: ✪ skill: **ase-spec-grill**, ▶ status: **grilling stopped**
                </template>

            Show a custom dialog. Its only answer options are the two
            fixed ones, so the user normally answers all aspects in
            *one* free-text reply:

            <expand name="custom-dialog" arg1="--other">
                <round-id/>: What is your (combined) answer to all (or a subset) of the above questions? (keywords or `nX` short responses are sufficient)
                AUTO GRILLING: auto-choose the recommended answers of this and all remaining rounds
                SKIP GRILLING: skip all remaining grilling and keep the specification as is
            </expand>

            Dispatch `AUTO GRILLING`, `SKIP GRILLING`, and `CANCEL` as
            defined above. Otherwise, strip any leading `OTHER: ` prefix
            from <result/> and treat the remainder as the combined
            free-text answers to all questions of the round.
            </else>

        4.  MERGE ANSWERS INTO SPECIFICATION:

            Merge all gathered answers in <result/> of the round -- the
            combined reply -- *exclusively* into the `SPEC` artifacts.

            <expand name="grill-short-responses"></expand>

            A question *not* addressed by the combined reply accepts its
            answer marked with `★` (the recommendation) if one exists,
            and otherwise stays *unanswered*. An *unanswered* question
            leaves the specification *untouched*. For each *answered*
            question, apply its answer via the `Edit`/`Write` tools:
            refine the objects of <items-N/>, or, if <items-N/> is
            empty, add the objects the answer demands at their
            schema-conformant place, and remove every open end (like a
            "TBD") the answer resolves.

            The changes *MUST* honor the **SPECIFYING TENETS** and keep
            every touched artifact conformant to the `SPEC` format
            contract (`ase-format-spec.md`): the `Created:`/`Modified:`
            frontmatter block, the heading levels, the
            Complex/Concise/Grouped format variants, the schema-allowed
            object kinds, nestings, and property keys, the object ids and
            `{{<id/>}}` anchors, the `, BECAUSE ` rationale split, and
            the `[[xxx]]` references. Whenever a changed artifact
            carries a `Modified: <timestamp-modified-old/>` line, replace
            it with `Modified: <timestamp-modified/>`, and a newly
            created artifact gets <timestamp-modified/> for both its
            `Created:` and `Modified:` timestamps.

            Add every changed file to <touched/> (dropping duplicates),
            and set <changes/> to the specification objects changed or
            added in this round, each with its file. Do not output
            anything, except for the following warning:

            <if condition="<changes/> contains an object of a file *not* in <sources/>">
            An answer required a *foreign change* outside of the
            grilled specification files, which is applied nevertheless.
            Set <foreign/> to the comma-separated paths of these files
            and only output the following <template/>:

            <template>
            ⧉ **ASE**: ✪ skill: **ase-spec-grill**, ▶ WARNING: changed specification files outside of scope: **<foreign/>**
            </template>
            </if>

            <if condition="<changes/> is not empty">
            Validate the specification by calling the
            `ase_specbook_lint()` tool of the `ase` MCP server and
            reading its returned `diagnostics` array of `{ file, line,
            column, severity, message }` objects, restricted to the
            files of <touched/>. If it is not empty, fix the reported
            problems via the `Edit`/`Write` tools and call the tool
            again -- for at most *three* rounds in total. Do not output
            anything, unless diagnostics remain after the last round, in
            which case output the following <template/>, listing one
            bullet line per remaining diagnostic:

            <template>
            ⧉ **ASE**: **REMAINING DIAGNOSTICS**:

            -   `<file/>:<line/>:<column/>`: <message/>
            [...]
            </template>
            </if>

        5.  SHOW SPECIFICATION CHANGES:

            <if condition="<getopt-option-quiet/> is not equal `true`">
            Set <round-suffix/> to
            ` round <m/>/<getopt-option-rounds/>` if
            <getopt-option-rounds/> is greater than 1, or to empty
            otherwise, and only output the following <template/>, which
            shows every object of <changes/> as a line
            `-   `<file/>`: **<object/>**: <note/>`, with <object/> its
            kind and id or name and <note/> an ultra-brief description
            of the clarification, where an empty <changes/> renders as
            `(none)` -- this intentionally closes *every* round, so the
            intermediate specification changes stay visible:

            <template>
            <ase-tpl-head title="SPEC CHANGES" subtitle="after grilling<round-suffix/>"/>

            <changes/>

            <ase-tpl-foot title="SPEC CHANGES" subtitle="after grilling<round-suffix/>"/>
            </template>
            </if>

    6.  *Clear the active edit-capable skill marker* now that all
        `Edit` invocations are done, so a later unrelated `Edit` is
        *not* auto-approved. Call the `ase_state_delete(key: "skill",
        session: "<ase-session-id/>")` tool of the `ase` MCP server. Do
        not output anything.

3.  **Show Specification Diff:**

    <if condition="<getopt-option-diff/> is equal `true`">
    For every file of <touched/>, call the `ase_text_diff(before:
    "<before/>", after: "<after/>", label: "<file/>")` tool of the `ase`
    MCP server, with <before/> its content in <spec-before/> (or empty
    for a file created by the grilling) and <after/> its current
    content, and set <diff/> to the concatenation of the `text` output
    fields of these tool calls. You *MUST* *NEVER* compose the diff
    yourself.

    If <diff/> is empty, set <diff-block>(none)</diff-block>. Otherwise,
    set <diff-block/> to <diff/>, emitted *verbatim*, inside a fenced
    code block with the info string `diff`, whose fence is one backtick
    longer than the longest backtick run within <diff/> (and at least
    three backticks long).

    Then only output the following <template/>, which shows the
    cumulative change of all rounds -- *independent* of
    <getopt-option-quiet/> and of <ase-project-boxing/>, whose exposure
    rules are explicitly *overridden* here, as the user explicitly
    requested the diff:

    <template>
    <ase-tpl-head title="SPEC DIFF" subtitle="after grilling"/>

    <diff-block/>

    <ase-tpl-foot title="SPEC DIFF" subtitle="after grilling"/>
    </template>
    </if>

4.  **Finish:**

    1.  Set <files/> to the number of files in <touched/>. Then only
        output the following <template/>:

        <if condition="<files/> is `0`">
        <template>
        ⧉ **ASE**: ✪ skill: **ase-spec-grill**, ▶ status: **specification unchanged**
        </template>
        </if>
        <else>
        <template>
        ⧉ **ASE**: ✪ skill: **ase-spec-grill**, ✎ files: **<files/>**, ▶ status: **specification updated**
        </template>
        </else>

    2.  Finally, give the closing hints by expanding the following
        (which, depending on the configured <ase-guidance-level/>, may
        each expand into nothing and hence emit no output at all):

        <ase-tpl-hint level="normal">
        Use `/ase-sync-reconcile -s SPEC -t CODE` to reconcile the code to the clarified specification.
        </ase-tpl-hint>

        <ase-tpl-hint level="verbose">
        Use `/ase-spec-grill --rounds` to grill in several rounds, `--ground` to ground the questions in facts, `--auto` to accept the recommended answers unattended, `--diff` to review the specification changes, and a trailing `<spec-reference>` argument to grill only parts of the specification.
        </ase-tpl-hint>

