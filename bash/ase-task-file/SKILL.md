---
name: ase-task-file
argument-hint: "[--help|-h] [<id>:] [<instruction>]"
description: >
    List, add, get, replace, or delete the files attached to the current or given task plan.
    Use when the user wants to "attach", "upload", "add", "download", "fetch", "replace",
    "remove", or "list" a "file" of a "task" or "plan".
user-invocable: true
disable-model-invocation: false
effort: high
---

@${CLAUDE_SKILL_DIR}/../../meta/ase-control.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-skill.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-skill-hint.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-getopt.md

<purpose name="ase-task-file">
Manage Task Files
</purpose>

<expand name="getopt" arg1="ase-task-file" arg2="" arg3="colon">
    $ARGUMENTS
</expand>

<objective>
*List*, *add*, *get*, *replace*, or *delete* the *files* of the task plan.
</objective>

Procedure
---------

1.  **Determine Task and Instruction:**

    1.  Set <instruction><getopt-arguments/></instruction> (with any
        leading and trailing whitespace stripped). Inherit the always
        existing <ase-task-id/> from the current context and set
        <id><ase-task-id/></id>. If <getopt-task/> is not empty, set
        <id><getopt-task/></id>, as the option parser has already split
        off the task id prefix `<id>:` from <instruction/>. The current
        task id of the session is never switched. Do not output anything.

    2.  <if condition="<id/> does NOT match the regexp `^[a-zA-Z0-9#][a-zA-Z0-9#_-]*$`">
        Only output the following <template/> and then immediately
        *STOP* processing the entire current skill:

        <template>
        ⧉ **ASE**: ☻ skill: **ase-task-file**, ▶ ERROR: invalid task id **<id/>**
        </template>
        </if>

2.  **Determine Operations:**

    Derive from <instruction/> the ordered list <ops/> of the requested
    operations on the files of the task <id/>, each one of the
    following, where a file *name* consists of letters, digits, `.`,
    `_`, and `-` only, has at most 100 characters, and does not start
    with `.` or `-` (a local file is stored under its base name with
    every run of other characters replaced by `-`, unless the
    instruction names another name), and where an optional *MIME type*
    and an optional single-line *description* are taken over only if
    the instruction states them:

    -   `list`: list the files (also for an empty <instruction/>).
    -   `add`: add a local file (by its path), resp. a text the
        instruction provides inline, under a name.
    -   `get`: show the content of a file, resp. save it to a local path.
    -   `replace`: replace a file by a local file, resp. by an inline text.
    -   `delete`: delete a file.

    If <instruction/> is ambiguous (like a local path which does not
    exist, or a name matching no file of the task for `get`, `replace`,
    or `delete`), ask the user specific numbered questions first. Do not
    output anything else.

3.  **Perform Operations:**

    Perform the operations of <ops/> in their order, stopping at the
    first failed one, where a local file is *always* transferred by the
    `ase task file` CLI command (via the `Bash` tool), which reads and
    writes local files directly, and everything else via the
    `ase_task_file` MCP tool of the `ase` MCP server. Quote every path,
    name, MIME type, and description for the shell. Do not output
    anything related to these tool calls except the following
    <template/>s:

    -   `list`: Call the `ase_task_file(id: "<id/>", op: "list")` tool and
        parse its `text` output field as a JSON array of files. If it is
        empty, only output the following <template/>:

        <template>
        ⧉ **ASE**: ◉ task: **<id/>**, ▶ status: **no files**
        </template>

        Otherwise, only output the following <template/>, with one row
        per file (its size in bytes), aligning all column edges:

        <template>
        ⧉ **ASE**: ◉ task: **<id/>**, ▶ status: **<n/> file(s)**

        | FILE    | SIZE    | TYPE    | MODIFIED    | DESCRIPTION |
        | ------- | ------: | ------- | ----------- | ----------- |
        | <name/> | <size/> | <type/> | <modified/> | <desc/>     |
        | [...]   | [...]   | [...]   | [...]       | [...]       |
        </template>

    -   `add` resp. `replace` of a local file: Run the command
        `ase task file add|replace [-t "<type/>"] [-d "<desc/>"] "<id/>" "<name/>" "<path/>"`.
        `add` resp. `replace` of an inline text: Call the
        `ase_task_file(id: "<id/>", op: "add"|"replace", name: "<name/>",
        data: "<text/>"[, type: "<type/>"][, desc: "<desc/>"])` tool.

    -   `get` of a file to show: Call the `ase_task_file(id: "<id/>",
        op: "get", name: "<name/>")` tool and show its content: a text
        verbatim (in a fenced code block, unless it is Markdown to
        render), an image as seen, and other binary content by its MIME
        type and size only. `get` of a file to save: Run the command
        `ase task file get -o "<path/>" "<id/>" "<name/>"`.

    -   `delete`: Call the `ase_task_file(id: "<id/>", op: "delete",
        name: "<name/>")` tool.

    After each `add`, `get` (to save), `replace`, and `delete`, only
    output the following <template/>, with <done/> being `added`,
    `saved to "<path/>"`, `replaced`, resp. `deleted`:

    <template>
    ⧉ **ASE**: ◉ task: **<id/>**, ⧉ file: **<name/>**, ▶ status: **file <done/>**
    </template>

    If a tool call returns an `ERROR: <info/>` (like a file which exists
    already, a missing file, or a too large file), resp. the command
    fails with the error <info/>, only output the following <template/>
    and then immediately *STOP* processing the entire current skill:

    <template>
    ⧉ **ASE**: ◉ task: **<id/>**, ▶ ERROR: **<info/>**
    </template>

4.  **Give Hints:**

    Finally, give the closing hint by expanding the following (which,
    depending on the configured <ase-guidance-level/>, may expand into
    nothing and hence emit no output at all):

    <ase-tpl-hint level="verbose">
    The files of a task are shown on the `▶ files` tab of `ase task board`, where they can be uploaded, downloaded, replaced, and deleted, too.
    </ase-tpl-hint>

