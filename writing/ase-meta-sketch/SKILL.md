---
name: ase-meta-sketch
argument-hint: "[--help|-h] [--loop|-l] [open|export|import|convert] [<uri>] [<file>]"
description: >
    Open a SketchBook book of Excalidraw pages for sketching concepts
    together with the user, and keep the renderings of all its pages in
    the context, or export a page as an SVG, PNG, or PDF file, or import
    an SVG or PNG file into a page, or convert the sketch of a page into
    a fresh high-fidelity SVG file, optionally again on every change of
    the page. Use when the user wants to "sketch", "handdraw", "draw", or
    "paint" an aspect, wants to "export", "import", or "convert" a
    sketch, or refers to a URI starting with "sk:".
user-invocable: true
disable-model-invocation: false
effort: high
allowed-tools:
    - "Bash(sketchbook await *)"
---

@${CLAUDE_SKILL_DIR}/../../meta/ase-control.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-skill.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-skill-boxed.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-dialog.md
@${CLAUDE_SKILL_DIR}/../../meta/ase-getopt.md

<purpose name="ase-meta-sketch">
Sketch Concepts in a SketchBook
</purpose>

<expand name="getopt"
    arg1="ase-meta-sketch"
    arg2="--loop|-l">
    $ARGUMENTS
</expand>

<objective>
*Open* a *SketchBook* book of Excalidraw pages for sketching concepts
together with the user and keep the renderings of all its pages in the
context, or *export* a page or book into a file, *import* an image file
into a page, or *convert* the sketch of a page into a fresh,
high-fidelity SVG file.
</objective>

SketchBook
----------

-   The user sketches in the *rich client* (an Excalidraw editor in the
    browser), and you *see* the sketches: every page of the opened book
    is a rendered PNG file in its book directory. You *never* draw into
    the pages yourself: the SketchBook MCP tools are *read-only* towards
    the page content, except for the import of an image into a page on
    the explicit request of the user.

-   A *sketchbook URI* has the syntax
    `sk:[//<shelf>][/<book>][#<page>|#<alias>]`, where the shelf is
    `temp` (the default: non-persistent, private to this session),
    `project` (persistent, shared by all sessions of this project),
    `user` (persistent, shared by all projects), or an explicit shelf id
    `T-<id>` or `P-<id>` (as in the rich client URLs), an omitted book
    is the singleton book `default`, and an all-digit fragment is a page
    number, otherwise a page alias. Its canonical form is
    `sk://<shelf>/<book>[#<page>|#<alias>]`. An `@` after the page (like
    `sk://user/foo#3@`) addresses the optional *attachment* of the page
    (a PNG or SVG image, whose preview is then the sole content of the
    page).

-   The *index* `index.json` of a book lists all its pages in the form
    `{ "index": [ { "page": <N>, "alias": <alias>|null, "hash":
    <sha1>|null, "attachment": "png"|"svg"|null, "blank": <boolean> },
    ... ] }`, where the page PNG file is `<N>.png` (or `<N>-<alias>.png`
    with an alias) in the book directory (the directory of `index.json`),
    `hash` is the SHA-1 hash of this file, and `blank` marks a page still
    empty. It is rewritten on every change of a
    page, so it always reflects the current state.

-   Your agent tool reports changes of a file only if you have written
    it yourself before. Hence, the book directory also holds the *watch
    file* `index.watch.json`, an identical copy of `index.json`, which
    is rewritten together with it, and which you *arm* by reading it
    with the `Read` tool and then writing back its unchanged content
    with the `Write` tool, once only, as it stays armed afterwards. You
    *MUST* *NEVER* write `index.json` or any page file.

-   The MCP tools `sketchbook_open`, `sketchbook_read`,
    `sketchbook_export`, and `sketchbook_import` are provided by the
    MCP server of *SketchBook* (e.g., through its agent tool plugin, its
    stdio bridge `sketchbook mcp`, or a remote MCP connector), so their
    full tool names carry the prefix of this server. If they are listed
    as deferred, load them once before their first call.

<define name="sketchbook-ask">

Ask the user for the missing <arg1/> and set <answer/> to the reply:
show the custom dialog of the expanded `custom-dialog` definition (not
the built-in <user-dialog-tool/> tool), whose only answer option is
the fixed `STOP SKILL`, so the user normally answers with the missing
<arg1/> in *one* free-text reply:

<expand name="custom-dialog" arg1="--other">
    <arg2/>: <content/>
    STOP SKILL: stop the entire skill immediately
</expand>

If <result/> is `STOP SKILL` or `CANCEL`, only output the following
<template/> and then immediately *STOP* processing the entire current
skill:

<template>
⧉ **ASE**: ✪ skill: **ase-meta-sketch**, ▶ status: **sketching stopped**
</template>

Otherwise, strip any leading `OTHER: ` prefix from <result/> and set
<answer/> to the remainder, with any leading and trailing whitespace
stripped.

</define>

Procedure
---------

1.  **Determine Operation:**

    1.  <if condition="any of the SketchBook MCP tools `sketchbook_open`, `sketchbook_read`, `sketchbook_export`, and `sketchbook_import` is listed neither among your tools nor among your deferred tools">
        Immediately, before any other work and any other tool call, only
        output the following <template/> and then immediately *STOP*
        processing the entire current skill:

        <template>
        ⧉ **ASE**: ✪ skill: **ase-meta-sketch**, ▶ ERROR: SketchBook MCP tools not available
        ⧉ **ASE**: ▷ hint: **install *SketchBook* via `npm install -g @rse/sketchbook`, hook it into the agent tool via `sketchbook setup install --tool <ase-agent-tool/>`, and restart the session**
        </template>
        </if>

    2.  Set <arguments><getopt-arguments/></arguments>, with any leading
        and trailing whitespace stripped, and split it into
        whitespace-separated tokens, honoring single and double quotes
        (a quoted token is *one* token, with its surrounding quotes
        removed). If the *first* token is `open`, `export`, `import`, or
        `convert`, set <operation/> to this token and <operands/> to the
        list of the *remaining* tokens. Otherwise (also for an empty
        <arguments/>), set <operation>open</operation> and <operands/> to
        the list of *all* tokens. Do not output anything.

    3.  <if condition="<getopt-option-loop/> is `true` and <operation/> is not `convert`">
        Only output the following <template/> and then immediately
        *STOP* processing the entire current skill:

        <template>
        ⧉ **ASE**: ✪ skill: **ase-meta-sketch**, ▶ ERROR: option `--loop` is supported by operation `convert` only
        </template>
        </if>

    4.  <if condition="<operation/> is `export`, `import`, or `convert`">

        1.  Set <arg/> and <file/> to the *first* and *second* token of
            <operands/> (each empty, if missing). Do not output anything.

        2.  <if condition="<arg/> is empty">
            <expand name="sketchbook-ask"
                arg1="sketchbook URI"
                arg2="SketchBook URI">
                Which sketchbook URI `sk:[//<shelf>][/<book>][#<page>|#<alias>]` shall be used?
            </expand>
            Set <arg><answer/></arg>.
            </if>

        3.  Set <uri/> to the canonical form `sk://<shelf/>/<book/>#<page/>`
            of <arg/>, where <shelf/> defaults to `temp`, <book/> to
            `default`, and <page/> (a page number or alias, keeping a
            trailing `@` of an attachment for the operations `export` and
            `import`) to `1`. Always pass <file/> to the MCP tools as an
            absolute path, resolved against your working directory. Do not
            output anything.

        </if>

2.  **Operation: open:**

    Enter this item only if <operation/> is `open`; otherwise silently
    *skip* it entirely.

    1.  Set <arg/> to the *first* token of <operands/>. If <arg/> is
        empty, set <arg>sk://temp/default</arg>. Do not output anything.

    2.  Call the MCP tool `sketchbook_open(uri: "<arg/>")`. It accepts
        the short forms `<book>`, `<shelf>/<book>`, `//<shelf>`, and
        `#<page>` (without `sk:`), opens the book (creating it with an
        empty first page if missing), and returns a JSON text with the
        canonical sketchbook `uri`
        (`sk://<shelf>/<book>[#<page>|#<alias>]`), the rich client `url`,
        optionally its external `tunnel` URL, and the absolute path
        `index` of the `index.json` of the book. Set <uri/>, <url/>,
        <tunnel/>, and <index/> to the `uri`, `url`, `tunnel`, and
        `index` fields of the returned JSON text (<tunnel/> empty, if
        missing).

        If the call fails, set <message/> to its error, only output the
        following <template/>, and then immediately *STOP* processing
        the entire current skill:

        <template>
        ⧉ **ASE**: ✪ skill: **ase-meta-sketch**, ▶ ERROR: **<message/>**
        </template>

        Otherwise, do not output anything.

    3.  Read the watch file `index.watch.json` (the copy of <index/>)
        with the `Read` tool, and write back its unchanged content with
        the `Write` tool, then read every page PNG file it lists (`<N>.png`
        or `<N>-<alias>.png` in the directory of <index/>) with the
        `Read` tool, so that the index and the renderings of all pages
        are in your context, and remember the index as the *previous
        state*. Do not output anything.

        Only if these files cannot be read directly (e.g., as your agent
        tool has no access to the local path <index/>), call the MCP tool
        `sketchbook_read(uri: "<uri/>")` instead, which returns the index
        followed by the rendering of every page, and skip arming the
        watch file. Without it, no changes get reported, so in item 4
        below re-read the book (or a single page <n/> via
        `sketchbook_read(uri: "sk://<shelf>/<book>#<n/>")`) with this tool
        whenever the user refers to it.

        Only *after* all these tool calls, so it lands in the final text
        message of the turn (as an agent tool may collapse text emitted
        between tool calls into a summary), only output the following
        <template/>, which shows the URI and the URL (as a clickable link)
        to the user, so they can sketch the page contents in the browser:

        <template>
        ⧉ **ASE**: ✪ skill: **ase-meta-sketch**: URI ▶ <uri/> (*reference*)
        ⧉ **ASE**: ✪ skill: **ase-meta-sketch**: URL ▶ <url/> (*editor, direct*)
        <if condition="<tunnel/> is not empty">
        ⧉ **ASE**: ✪ skill: **ase-meta-sketch**: URL ▶ <tunnel/> (*editor, tunnel*)
        </if>
        </template>

    4.  Finish the skill processing, but for the *remainder of the
        session*, also after this skill finished, honor the following
        *re-synchronization rule*: never trust an earlier rendering in
        your context, as the user keeps sketching. Instead,
        *re-synchronize* the book whenever `index.watch.json` (or
        `index.json`) was reported as changed, the user refers to a page
        like `sk:#N` (or `sk:#<alias>`), or the user refers to the book as
        a whole:

        1.  Take the current index from the reported change of
            `index.watch.json`. Only if no change was reported since you
            last read it, or the reported change does not show its whole
            content (from line 1 to the closing `}`), read
            `index.watch.json` again with the `Read` tool. Compare its
            entries, identified by their page PNG files, against the
            *previous state*, and only output the following <template/>:

            <template>
            ⧉ **ASE**: ✪ skill: **ase-meta-sketch**: URI ▶ <uri/> ▷ *re-synchronized*
            </template>

        2.  Read the PNG file of every newly listed page <n/> with the
            `Read` tool, and for each only output the following
            <template/>:

            <template>
            ⧉ **ASE**: ✪ skill: **ase-meta-sketch**: URI ▶ <uri/>, page <n/> ▷ *added*
            </template>

        3.  Read the PNG file of every page <n/> whose `hash` differs
            from the *previous state* again with the `Read` tool, as its
            earlier rendering in your context is outdated, and for each
            only output the following <template/>:

            <template>
            ⧉ **ASE**: ✪ skill: **ase-meta-sketch**: URI ▶ <uri/>, page <n/> ▷ *updated*
            </template>

        4.  Drop the PNG file of every page <n/> which is no longer
            listed from your context, i.e. disregard its earlier rendering
            from now on, and for each only output the following
            <template/>:

            <template>
            ⧉ **ASE**: ✪ skill: **ase-meta-sketch**: URI ▶ <uri/>, page <n/> ▷ *removed*
            </template>

        5.  Remember the just read index as the new *previous state*. Do
            *not* arm the watch file `index.watch.json` again, as arming
            it once in item 3 above suffices. Do not output anything.

3.  **Operation: export:**

    Enter this item only if <operation/> is `export`; otherwise silently
    *skip* it entirely.

    1.  If <file/> is empty, set <file/> to `<book/>-<page/>.svg`. For an
        attachment (<page/> ending with `@`), which is exported in its
        own format regardless of the file extension, take the extension
        of an empty <file/> from the `attachment` field of the page in
        the `index.json` of the book instead. Set <format/> to the
        lower-cased extension of <file/>.

        <if condition="<format/> is not `svg`, `png`, or `pdf`">
        Only output the following <template/> and then immediately
        *STOP* processing the entire current skill:

        <template>
        ⧉ **ASE**: ✪ skill: **ase-meta-sketch**, ▶ ERROR: unsupported export file **<file/>** (expected `*.svg`, `*.png`, or `*.pdf`)
        </template>
        </if>

        If <format/> is `pdf` and <arg/> has no page, drop the page from
        <uri/>, to export the whole book. Do not output anything.

    2.  Call the MCP tool `sketchbook_export(uri: "<uri/>", format:
        "<format/>", output: "<file/>")`, which writes the export into the
        local file <file/>.

        Only if it fails as it requires the stdio bridge `sketchbook mcp`
        (e.g., for a remote MCP connector), and <format/> is `svg`, call
        it again without `output`, and write the SVG text of the returned
        resource into <file/> with the `Write` tool.

        If it still fails, set <message/> to its error, only output the
        following <template/>, and then immediately *STOP* processing
        the entire current skill:

        <template>
        ⧉ **ASE**: ✪ skill: **ase-meta-sketch**, ▶ ERROR: **<message/>**
        </template>

    3.  Set <FORMAT/> to the upper-cased <format/> and only output the
        following <template/>:

        <template>
        ⧉ **ASE**: ✪ skill: **ase-meta-sketch**: URI ▶ <uri/> (*reference*)
        ⧉ **ASE**: ✪ skill: **ase-meta-sketch**: <FORMAT/> ▶ <file/> (*export*)
        </template>

4.  **Operation: import:**

    Enter this item only if <operation/> is `import`; otherwise silently
    *skip* it entirely.

    1.  <if condition="<file/> is empty">
        <expand name="sketchbook-ask"
            arg1="image file"
            arg2="Image File">
            Which SVG or PNG file shall be imported into <uri/>?
        </expand>
        Set <file/> to <answer/>.
        </if>

    2.  <if condition="<arg/> has no page">
        As the import *irreversibly* replaces the content of the page,
        never import into the default page `1` silently:

        <expand name="sketchbook-ask"
            arg1="page"
            arg2="Page">
            Which page number or alias (with a trailing `@` for its attachment) of <uri/> shall be replaced by the import?
        </expand>
        Set <page/> to <answer/> and set <uri/> to
        `sk://<shelf/>/<book/>#<page/>` again.
        </if>

    3.  Set <format/> to the lower-cased extension of <file/>.

        <if condition="<format/> is not `svg` or `png`">
        Only output the following <template/> and then immediately
        *STOP* processing the entire current skill:

        <template>
        ⧉ **ASE**: ✪ skill: **ase-meta-sketch**, ▶ ERROR: unsupported import file **<file/>** (expected `*.svg` or `*.png`)
        </template>
        </if>

        Do not output anything.

    4.  Call the MCP tool `sketchbook_import(uri: "<uri/>", input:
        "<file/>")`, which reads the local file <file/> and replaces the
        content of the page by it (an SVG converted into native Excalidraw
        shapes), or, for an attachment (<page/> ending with `@`), stores
        it as the attachment of the page, whose preview then replaces the
        content of the page.

        Only if it fails as it requires the stdio bridge `sketchbook mcp`
        (e.g., for a remote MCP connector), and <format/> is `svg`, read
        <file/> with the `Read` tool, and call it again with `data` (the
        SVG text) and `format: "svg"` instead of `input`.

        If it still fails, set <message/> to its error, only output the
        following <template/>, and then immediately *STOP* processing
        the entire current skill:

        <template>
        ⧉ **ASE**: ✪ skill: **ase-meta-sketch**, ▶ ERROR: **<message/>**
        </template>

    5.  Set <FORMAT/> to the upper-cased <format/> and only output the
        following <template/>:

        <template>
        ⧉ **ASE**: ✪ skill: **ase-meta-sketch**: URI ▶ <uri/> (*reference*)
        ⧉ **ASE**: ✪ skill: **ase-meta-sketch**: <FORMAT/> ◀ <file/> (*import*)
        </template>

        If the book is opened (see *Operation: open*), its
        re-synchronization reports the updated page as usual.

5.  **Operation: convert:**

    Enter this item only if <operation/> is `convert`; otherwise silently
    *skip* it entirely.

    1.  Set <loop><getopt-option-loop/></loop>. If <file/> is empty, set
        <file/> to `<book/>-<page/>.svg`. Do not output anything.

        <if condition="the lower-cased extension of <file/> is not `svg`">
        Only output the following <template/> and then immediately
        *STOP* processing the entire current skill:

        <template>
        ⧉ **ASE**: ✪ skill: **ase-meta-sketch**, ▶ ERROR: unsupported conversion file **<file/>** (expected `*.svg`)
        </template>
        </if>

    2.  <if condition="<loop/> is `true`">
        Call the MCP tool `sketchbook_open(uri: "<uri/>")`, set <index/>
        to the `index` field of its returned JSON text, and set <watch/>
        to `sk://<shelf>/<book>#<page/>` with the `shelf` and `book`
        fields of it (the explicit shelf id, as the CLI has no session of
        its own). Read <index/> with the `Read` tool, and set <hash/> to
        the `hash` of the entry of <page/> (by its `page` number or
        `alias`), or to `none` if it is `null`.

        If your agent tool has no shell, or <index/> is not accessible
        locally, set <loop>false</loop> and only output the following
        <template/>:

        <template>
        ⧉ **ASE**: ✪ skill: **ase-meta-sketch**, ▶ status: **looping not supported** (no shell or no local access to the book)
        </template>
        </if>

    3.  Call the MCP tool `sketchbook_read(uri: "<uri/>")`, which returns
        the current rendering of the page. You *MUST* *NEVER* pass
        `scene: true`, as the scene of a sketch easily exceeds the MCP
        output limit, and *NEVER* read or parse the page file. You *MUST*
        *NEVER* rely on an earlier rendering in your context.

        If the call fails, set <message/> to its error, only output the
        following <template/>, and then immediately *STOP* processing
        the entire current skill:

        <template>
        ⧉ **ASE**: ✪ skill: **ase-meta-sketch**, ▶ ERROR: **<message/>**
        </template>

    4.  Comprehend the sketch from its rendering alone: its visual
        intent, and the positions, sizes, colors, texts, and connections
        of its elements, where you interpret hand-drawn strokes by their
        meaning (e.g., handwriting as text, scribbled outlines as boxes,
        scribbled fills as solid fills). Do not output anything.

    5.  Write a fresh, self-contained, high-fidelity SVG file <file/>
        from scratch with the `Write` tool, which preserves the layout,
        proportions, colors, and all texts of the sketch, but replaces
        its hand-drawn strokes by clean geometry: straight and orthogonal
        lines, aligned and equally sized boxes, arrowheads via markers,
        real `<text>` elements in a sans-serif font stack (centered in
        their shapes), a `viewBox` of the aspect ratio of the sketch, and
        a white background. Do not output anything.

    6.  Call the `ase_rasterize(file: "<file/>")` tool of the `ase` MCP
        server, which returns the rasterized PNG image of <file/>,
        compare it against the rendering of the page, and fix every
        deviation (e.g., missing elements, overlapping texts, or detached
        arrows) in <file/>. Then only output the following <template/>:

        <template>
        ⧉ **ASE**: ✪ skill: **ase-meta-sketch**: URI ▶ <uri/> (*reference*)
        ⧉ **ASE**: ✪ skill: **ase-meta-sketch**: SVG ▶ <file/> (*conversion*)
        <if condition="<loop/> is `true`">
        ⧉ **ASE**: ✪ skill: **ase-meta-sketch**: URI ▶ <uri/> ▷ *watching* (*re-converts on every change*)
        </if>
        </template>

    7.  <if condition="<loop/> is `true`">
        Wait for the next change of the page:

        -   Run the shell command
            `sketchbook await --delay 2 --hash "<hash/>" "<watch/>"`,
            which ends once the page differs from the state <hash/> and
            then stayed unchanged for 2 seconds. Run it in the background,
            if your agent tool re-invokes you on its end (e.g., the
            `run_in_background` of the `Bash` tool of *Claude Code*),
            meanwhile serving other requests of the user. Else run it in
            the foreground with the longest possible timeout, re-running
            it on every timeout.

        -   On its end, if its output reports `(changed)`, set <hash/> to
            the hash of its `SHA1` output line and continue with item 3
            above, re-converting the page into <file/>.

        -   On its end, if its output reports `(removed)` (exit code 2),
            only output the following <template/> and end the loop:

            <template>
            ⧉ **ASE**: ✪ skill: **ase-meta-sketch**: URI ▶ <uri/> ▷ *removed* (*watching ended*)
            </template>

        -   On an error, set <message/> to it, only output the following
            <template/>, and end the loop:

            <template>
            ⧉ **ASE**: ✪ skill: **ase-meta-sketch**, ▶ ERROR: **<message/>**
            </template>

        The loop also ends when the user asks to stop it. On its end,
        terminate a still running `sketchbook await` command.
        </if>

