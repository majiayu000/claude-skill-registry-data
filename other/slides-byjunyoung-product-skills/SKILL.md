---
name: slides
description: Makes a deck from a document, data or a brief, in Figma Slides or HTML, styled only from a template. Triggers - "/product:slides", "슬라이드로 만들어줘", "발표 자료 만들어줘", "덱 만들어줘", "발표 템플릿 추출", "make this into a deck", "turn this doc into slides", "extract the slide template".
allowed-tools: Read, Write, Edit, Bash, AskUserQuestion, Skill, mcp__plugin_figma_figma__create_session, mcp__plugin_figma_figma__use_figma, mcp__plugin_figma_figma__create_new_file, mcp__plugin_figma_figma__upload_assets, mcp__plugin_figma_figma__get_screenshot, mcp__plugin_figma_figma__whoami, mcp__claude-in-chrome__tabs_context_mcp, mcp__claude-in-chrome__tabs_create_mcp, mcp__claude-in-chrome__tabs_close_mcp, mcp__claude-in-chrome__navigate, mcp__claude-in-chrome__find, mcp__claude-in-chrome__computer, mcp__claude-in-chrome__javascript_tool
---

# product:slides — from a source to slides

**Part of a plugin.** The scripts this skill runs ship beside it under `${CLAUDE_PLUGIN_ROOT}`. If that path does not resolve, this file was installed on its own: stop and say the whole plugin is needed, rather than improvising what the scripts do.

**Never a value of its own.** Every colour, size and position comes from the template, measured once into local files. A slide laid out by eye always leaves the template's type scale, and the deck stops looking like one deck.

| Document | Holds | Read |
|---|---|---|
| [`html.md`](html.md) | The whole of it in an HTML file, without Figma | when the deck is one |
| [`setup.md`](setup.md) | Measuring a template into local files | when there are none, or the template changed |
| [`pitfalls.md`](pitfalls.md) | What goes wrong, by the moment it does | before the outline and the build |
| [`check.md`](check.md) | The checks on structure and on wording | after each batch, and at the end |

**Where the deck is made**, said before the brief: `slides.type`, where it is `figma` or `html`. With `auto`, the kind of deck the person named or handed over; otherwise Figma Slides where the Figma tools are there and `whoami` shows a seat that can edit, and an HTML file where not. A deck that will be edited by others in slides belongs in Figma: say so when it is being made as HTML.

## When to invoke

- A document, a set of numbers or a brief has to be presented
- A team's slide template has to be measured, or was revised

## When NOT to invoke

- Drawing a product's screens → `/product:design`
- Writing the document the deck is made from. Finish the source first → `/product:prd` for a spec
- Collecting the material for a recurring report. Do that before, and hand it over as the source

## Settings

**Nothing has to be connected.** What stands in for a connection that is not there, and what to do where the settings name one that does not answer: `${CLAUDE_PLUGIN_ROOT}/_common/connections.md`.

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/resolve-config.py
```

`slides.assets_dir` is where the measured template is kept: `template-spec.md`, `template.js` and `template-assets/`. Null: ask. A non-zero exit prints one line; show it and stop.

**For Figma, call `whoami` first.** A View seat cannot write a deck. With only View seats say so now and offer the HTML file, before an outline is agreed that nobody can build.

## Procedure

For an HTML file, steps 2 to 5 are as written, and `html.md` has the template, the building and the checks: the preview then names the file's path, and nothing is uploaded or deleted.

**1. The template.** With `template-spec.md` and `template.js` in place and nothing revised, go on. Otherwise run `setup.md`. **A team with no template of its own** picks one in Figma's Templates panel, and that one is measured. If only the template was asked for, stop after its report.

**2. The brief.** The source; in front of whom and for how long, which sets the number of slides, roughly one a minute; and whether it stands alone or joins a deck that exists. A long report in a short deck feels thin: agree what is dropped.

**3. Read the source, all of it.** Numbers, quotes and pictures carry a presentation, and a summary has none of them. List the pictures it already has and **look at each one**: a file name says what somebody meant to shoot. Nothing goes on a slide that the source does not say.

**4. The outline, before any slide.** A table: number, title, what it carries, which archetype of the catalog, which picture. Mark where the order leaves the source's and which sections are left out. An item with no picture becomes a diagram, a table or a large figure, never an empty card.

Settle here **how closely to follow the template**. It is a menu, not a deck, so the more of its archetypes are used, the more titles and content move from slide to slide. Either keep the archetypes' own positions with the title held to one place, or follow each archetype as it is. The person chooses.

**5. Preview and go.** The outline, the file that will be made and in whose drafts, the template that will be applied to it in the browser, the pictures that will be uploaded, and **what is deleted at the end**: the template's sample slides and the frames the upload leaves. Close with `shall I proceed? (go / changes)`. In a deck that exists, name the slides that are added and changed. What was there and is not on the list is not touched.

**6. Build.**

1. Load `figma:figma-use` and `figma:figma-use-slides`, and name both in every call's `skillNames`
2. For a new file load `figma:figma-create-new-file`, then `create_new_file`, of type `slides`. **Then the template goes on**, through the browser: *Applying a template* in `setup.md`. The theme the file started with is scaffolding; take nothing from it
3. Applying it brings the sample slides in. Note their ids: they are what is deleted later, and nothing else is. One of them is the sample to copy from
4. Prepare the pictures: plain file names, their real proportions (`sips -g pixelWidth -g pixelHeight` on a Mac), captions and source numbering cropped off. `upload_assets` gives a hash for each. Note the frames it leaves
5. Each call's script is `${CLAUDE_PLUGIN_ROOT}/_common/scripts/deck-base.js`, then `template.js`, then three to five slides. It starts with `await loadFonts()` and `await useSample("<id>")`. **What `loadFonts` could not load goes to the person**, by name: a substitute has other widths, and lines break elsewhere
6. Use the catalog's builders. Where none fits, cut the content to the nearest one or split the slide
7. Check each batch by `check.md` before the next, and look at the first one with the person if they are there

**7. Finish.** Put the slides in order (append each to the row, in the final order), bind the named styles with `applyTextStyles`, delete the samples and upload frames noted earlier, and run all of `check.md`, wording included, then `${CLAUDE_PLUGIN_ROOT}/_common/hand-over.md`: every number on a slide against its source.

## Ends with

The deck's link or path, the slides in a line each, what was left out of the source, fonts that were substituted, and checks that found something and were left. Speaker notes only when asked.

Asked to change a deck, edit its slides. Rebuild only when the person says from scratch.

## Constraints

- No slide before the go, and nothing deleted that the preview did not name
- No invented position, colour, size or fact
- The template's own file is never written to
- A wordmark or a motif in a background picture is used as the picture, never drawn again
