---
name: iru-update-docs
description: "/iru-update-docs [<git-ref-or-range>] [target: markdown|antora|mcp] [pages: <paths>] [content: <kinds>] - updates the repository's Antora AsciiDoc or Markdown docs to reflect code changes: uncommitted changes plus unmerged branch commits, or the given ref/range (commit, main..HEAD, tag). Produces data model, UML, sequence, workflow, architecture, API, configuration, equation and figure content on request. Uses Mermaid and MathJax only where the pipeline supports them. For repositories with a UI it maintains the User interface section illustrated with UI-test screenshots (reference/ui-docs.md). Proposes matching updates to a connected documentation MCP (Confluence, Notion) for approval before sending; skips if read-only. Use whenever source changes should be reflected in the docs site."
model: sonnet
effort: medium
---

# Update Docs

Bring an Antora-based documentation module's `.adoc` pages (or, in a repository documented in Markdown, its `.md`
pages; and its `nav.adoc`/`antora.yml` if structure or version changed) up to date with changes already made to the codebase. This skill only edits documentation — it
does not change source code, and it does not invent new documented behavior that isn't actually in the code. It
makes no assumptions about this being any particular repository, project, or language — discover everything
about the docs module and the codebase fresh each run.

## Arguments

Optional `key: value` lines (or inline): `target: markdown|antora|mcp`, `pages: <comma-separated paths>`,
`content: <comma-separated kinds>` (`data-model`, `uml-class`, `sequence`, `workflow`, `architecture`, `api`,
`configuration`, `equations`, `figures`). Any other text is the git ref/range of Step 1. `iru-code` Step 8 passes them
from the plan's `AC-DOC` task. Read `reference/markdown-docs.md` (next to this file) for their full meaning, the
Markdown path and what each content kind produces. With none given, behave exactly as described below.

## Step 1 — Determine the diff to document

- **Argument provided** (a commit, ref, or range like `main..HEAD`): use `git diff <arg>` as the scope.
- **No argument**: default to everything not yet merged plus anything still dirty:
  ```bash
  git status
  git diff <base-branch>...HEAD
  git diff
  ```
  (determine the repo's actual base branch first — e.g. `git symbolic-ref refs/remotes/origin/HEAD` or
  `git branch -a`; ask the user if it's genuinely ambiguous).
- If the resulting diff is empty (no local changes, branch even with base), tell the user there is nothing to
  document and stop rather than guessing at unrelated updates.
- Read the full diff, not just file names — the doc updates must be grounded in what actually changed, not in
  file names alone.

## Step 2 — Locate the documentation module

Don't assume a fixed docs path. Find the Antora module(s) actually present, typically by locating `antora.yml`
file(s) in the repository (`find . -name antora.yml -not -path '*/node_modules/*'`).

- **`target` never narrows what is kept in sync.** It names where the `pages:` and `content:` requested by an `AC-DOC`
  go. Whatever its value, the repository's own documentation that the diff affects (the Antora module if one exists, else
  the Markdown docs) is still updated as below, so behaviour that changed is never left stale.
- **`target: markdown`, or no `antora.yml` found and the repository has a Markdown docs folder or README sections**:
  take the Markdown path of `reference/markdown-docs.md` (GitHub-flavoured: ```` ```mermaid ```` fences, equations as
  `$...$` / `$$...$$`, SVG figures beside the pages with relative links). Steps 3 and 5 apply unchanged, Step 4
  edits the `.md` pages instead, Step 4b and the Antora build of Step 6 are skipped, and Step 6 runs only the Mermaid
  check. Do not offer to set up Antora in that case.
- **`target: antora` or `target: mcp`**: `antora` behaves as below. `mcp` sends the requested pages and content to the
  documentation MCP in Step 5 (approval before sending, as always), in addition to updating the repository's own affected
  pages as described here.
- **No `antora.yml` found anywhere and no Markdown docs**: there is no documentation module yet to update. Ask the user whether Antora
  documentation should be set up now (via the `iru-setup-antora` skill) before continuing — don't assume either way.
  - **User agrees**: delegate scaffolding to the `iru-setup-antora` skill, run as a sub-agent via the Agent tool.
    Brief that sub-agent with the actual context (what changed, per Step 1/3) so its starter pages aren't generic
    boilerplate disconnected from this update. After it finishes, re-run the `find . -name antora.yml ...` search
    to pick up the newly created module and proceed with the rest of this step as normal. If the sub-agent
    reports it stopped short (e.g. Node.js isn't installed, per its own Step 1) and therefore no module was
    created, relay that blocker to the user and stop rather than continuing without docs.
  - **User declines**: stop the `iru-update-docs` skill entirely — with no documentation module, there is nothing
    for it to update, so don't fall back to any other action.
- **One or more found**: for each one found:

- Read it to get the component name, version, and the nav file(s) it declares under `nav:`.
- Read each declared `nav.adoc` to get the real page list, then skim each listed page (title + first section is
  usually enough) to build a live map of what topic each page actually covers. Don't rely on page names alone —
  a page called `overview.adoc` in one repo might be called `index.adoc` or `intro.adoc` in another.
- Note the antora playbook file (commonly `antora-playbook.yml` or `site.yml`, usually near the docs module root
  or repository root) and read it once to check which Asciidoctor/Antora extensions are already wired up (e.g. a
  Mermaid extension, a MathJax/stem extension, search) — this determines what's actually safe to use in
  Step 4, since a diagram/equation macro with no matching extension configured just renders as literal text.
  Search is **Pagefind** when `docs/package.json` has a `pagefind` dependency or the playbook registers the
  `ui-overrides` search partials (`partials/header-content.hbs`, `partials/footer-scripts.hbs`); older sites use the
  `@antora/lunr-extension`. Pagefind needs no page markup, but it indexes only the article body, so keep content in the
  page, not in nav or header. `reference/toolchain.md` (next to this skill) lists the pinned toolchain; if the site is on an
  older Antora or still on Lunr, tell the user `/iru-update-antora` upgrades it, and do not upgrade it here.

## Step 3 — Understand what changed, in code terms

For every changed source file, determine in concrete terms, adapting to whatever language/stack this repository
actually uses:

- New or removed public classes/interfaces/functions/exports/endpoints, and any renamed ones.
- Behavioral changes to existing abstractions, especially ones already described in the docs (check the page
  map from Step 2).
- New variants/subtypes of an existing abstraction — these are the changes most likely to need a new branch in
  an existing decision tree/diagram or a new row in an existing comparison table.
- Changes to build/tooling that affect documented commands (e.g. a version bump, a new build profile, a new
  generated report, a changed CLI flag).

Cross-check against the repository's own contributor guide, if one exists (`CLAUDE.md`, `AGENTS.md`, or a
top-level `README`) so the docs stay consistent with it; if the diff changes something that guide also
describes, flag that to the user as a possible follow-up — this skill only edits the docs module, not that
guide.

## Step 4 — Map changes to affected pages, then edit them

Using the live page map built in Step 2 (not any assumption about fixed page names), decide which pages the
diff actually affects — don't touch pages the diff doesn't concern. A new abstraction variant typically touches
whichever page holds its decision tree/comparison table plus any page listing the top-level API surface. A
behavior-only fix with no API/semantics change usually needs no doc update at all — say so if that's the case
instead of forcing an edit. Only touch `nav.adoc`/`antora.yml` if a page was added/removed/renamed or the
component version should track a source version bump.

When editing:

- Match the conventions already used in that module's existing pages — read a couple of them first to learn the
  local section-title style, table syntax (`[cols=...]`), code-block language tags, and cross-link style
  (`xref:page.adoc[]`) rather than assuming AsciiDoc defaults or another project's conventions.
- Verify every class/method/field/endpoint named in prose or code blocks actually exists with that exact
  signature — read the real source rather than trusting the diff summary alone. Code snippets must be valid
  against the current API.
- **Mermaid diagrams** (`[mermaid]` fenced blocks): only use these if Step 2 confirmed a Mermaid extension is
  already wired into the playbook. Add one when a decision process, data flow, or before/after transformation is
  genuinely clearer as a diagram than prose — don't add one for something a short sentence already covers
  clearly, and don't introduce the syntax at all if the extension isn't configured (it would render as literal
  text) unless you also wire up the extension or explicitly flag the gap to the user. Write every diagram per
  `reference/mermaid.md` (`&lt;` for tag-like text, no unescaped quotes in labels, small enough for the layout).
- **MathJax equations** (`stem:[...]` inline or a `[stem]` block with `:stem: latexmath` in the page header, rendered
  to SVG at build time; never bare `\( \)` or `\[ \]`, which stay literal text with no build error, see
  `reference/toolchain.md` "Verified behaviors"): only use these if Step 2 confirmed a MathJax/stem extension is wired in. Add one only if the change actually
  introduces math worth stating precisely (e.g. a complexity bound or a formal definition); most changes won't
  need one, so don't force one in.
- **Requested content** (`content:`/`pages:`): produce each listed kind on the named pages, on Antora with the
  syntax of the bullets above, following the table in `reference/markdown-docs.md`; if a needed extension is not wired
  in, say so and use a table or SVG figure.
- If a change needs an entirely new page, create it in the same directory as the module's other pages, add an
  `xref:` entry to the relevant `nav.adoc` in a sensible position, and link to/from related existing pages.
- **Nav authoring rules** for every `nav.adoc` edit: each entry is an `xref:` link or a text-only group heading
  **with children** (never an empty group heading); never link an entry to a `#fragment` (the bundle's script then
  collapses the nav); a group renamed here that is listed in the playbook's `site.keys.nav_open_groups` is renamed
  there too; prefer a section `index.adoc` link over a text-only heading for a group whose pages should be reachable
  from other sections. After changing `nav.adoc`, when `ui-overrides/partials/nav-tree.hbs` exists, build the site and
  run `node scripts/nav-fix/check-nav-dead-ends.mjs build/site --sample` from the docs module; fix any dead end or broken
  nav link it reports.
- Preserve any existing disclaimers/notices (e.g. an AI-generated-content notice) already present on a page
  unless the change specifically concerns them.

## Step 4b — Document the user interface (repositories with a UI only)

Read `reference/ui-docs.md` (next to this file) — it defines when a repository counts as having a UI, the
`ui/` page and `images/ui/` layout, what each page contains, which screenshots each page uses, and how screenshots
are synchronised. If the repository has no UI, skip this step. Otherwise:

- **No `ui/` section yet** (first run on a UI repository): build it for the whole UI, not only the diff — inventory
  every screen and component from the code and its doc comments, and every flow from the app's navigation
  definition, then write `ui/index.adoc`, `ui/navigation.adoc` and one page per screen/component, and add the
  **User interface** section to `nav.adoc`.
- **`ui/` section exists**: from Step 3's findings, regenerate the pages of every screen/component whose source
  changed, add pages for new ones, remove pages of deleted ones, and refresh `ui/index.adoc` and
  `ui/navigation.adoc` when the inventory or navigation changed. Leave untouched pages alone.
- Then run the screenshot synchronisation in `reference/ui-docs.md` §5 exactly once: fresh captures (offer to run
  the UI test gate when `.ui-screenshots/` is missing or stale), copy only referenced screenshots whose bytes
  changed, replace a changed component's old images, delete images and pages of removed components and any
  unreferenced image under `images/ui/`, then delete `.ui-screenshots/`.

If `reference/ui-docs.md` is missing (the skill was copied without it), document screens and components as
ordinary pages and leave screenshots out, and say so in Step 7's report.

## Step 5 — Update external documentation via a documentation MCP, if connected

Search for connected documentation/knowledge-base MCP tools (e.g. Confluence, Notion — `ToolSearch` with queries
like "confluence", "notion", "documentation", "wiki"). These are optional, environment-specific connectors, not
something every session has available.

- **If none is connected**: skip this step entirely and note that briefly in Step 7's report — there is nothing
  to do here.
- **If one or more are found**: before searching for pages, check what that connector's own tools (via
  `ToolSearch`) actually expose — read-oriented ones (search/get/read a page) vs. write-oriented ones
  (create/update/append a page). Some environments connect a documentation MCP in read-only mode deliberately
  (e.g. a Confluence connector scoped to search-and-read only, with no create-page/update-page tool at all).
  - **Only read tools are available, no write tool exists**: warn the user explicitly that the connected
    documentation MCP (name it) only supports read access, so no new or updated documentation can actually be
    generated/sent there this run, then skip the rest of this step entirely — don't spend effort drafting a page
    update that can never be applied. Note this briefly in Step 7's report too.
  - **A write tool is available**: continue with the sub-steps below.
  1. **Find the relevant existing page(s) first.** Search the connected space using keywords drawn from Step 3's
     findings (the changed classes/behaviors/commands) and the topics already touched in Step 4, so any update
     is grounded in that system's actual current content and structure rather than guessed at. Read the found
     page(s) in full — title, current structure/sections, and content — before drafting anything. If nothing
     relevant exists, say so rather than inventing a page to update.
  2. **Draft the proposed update** against that real content: what would change on each affected page (or, only
     if genuinely nothing relevant exists yet and a new page is clearly warranted, propose creating one) —
     grounded in the same diff-driven understanding from Step 3, never inventing behavior the code doesn't
     actually have.
  3. **Show the user the proposed change before sending anything.** Identify the page being targeted (title/
     link) and show a clear before/after (or diff-style listing) of exactly what would be written. Ask via
     `AskUserQuestion` whether to send it, skip it, or revise it further.
  4. **Only on explicit approval**, call the MCP tool to apply the update (update the existing page, or create
     the new one if that's what was proposed and approved). If the user declines or asks for changes, do not
     call the MCP write tool — revise the draft and re-confirm, or drop it if they'd rather skip external docs
     this round.
- This is a best-effort enrichment layered on top of the Antora updates from Step 4 — it never blocks, replaces,
  or substitutes for keeping the Antora pages themselves in sync.

## Step 6 — Verify the site still builds

If a working Node.js toolchain is available and the playbook found in Step 2 is an Antora playbook:

```bash
cd <docs-module-directory>
npm install
npx antora <playbook-file>
```

Report any Antora/Asciidoctor errors (broken `xref:`, malformed tables, bad Mermaid/MathJax syntax) and fix them
before finishing. Then, when a page you touched has a `[mermaid]` block, run the Mermaid check of
`reference/mermaid.md` (`npm i --no-save mermaid@11 jsdom@31 puppeteer@25`, then `npm run validate:mermaid` or the
repository's `scripts/mermaid/validate-mermaid.mjs modules --render`): the build does not parse Mermaid, so a broken
diagram ships silently. When the repository has neither the script nor `scripts/mermaid/`, run the copy of an installed
`iru-setup-antora`, `iru-update-antora` or `iru-build-docs` from `docs/`; with none installed, skip the check, open the
touched pages of the built site to confirm every diagram drew, and recommend `/iru-update-antora` (it copies
`scripts/mermaid/` into the repository). Fix every diagram it reports in a page you touched; list failures in pages you
did not touch without fixing them. When puppeteer cannot run, drop `--render` and say so. If Node isn't available or the build can't be run, say so explicitly and note the pages were
updated but not locally verified against a real build. On the Markdown path, Step 6 is only the Mermaid check of
`reference/markdown-docs.md` §4.

## Step 7 — Report

Summarize, per page touched: what changed in the source that drove the edit, and what was updated in the docs.
Explicitly call out pages you considered but left unchanged because the diff didn't affect their content, and
any doc gaps you noticed but didn't fix because they were outside the scope of the diff being documented. For a UI repository, also report Step 4b's screenshot synchronisation: images added, replaced, unchanged and deleted, pages added/removed under `ui/`, and every state left "screenshot pending". If
Step 5 found a connected documentation MCP, also report what was sent (page, link), what was proposed but
declined/skipped by the user, and if none was connected, say so briefly.

End the report by reminding the user to check the generated documentation themselves before trusting it — point
them at the built site's start page under the module's build output directory (from Step 5, if the build ran),
since MathJax equations and cross-page links can look fine in source but render wrong, and this skill's own build
check does not visually inspect the output. State the Mermaid check result (passed, failures left in untouched pages,
or skipped and why).
