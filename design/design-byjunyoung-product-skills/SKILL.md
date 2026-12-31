---
name: design
description: Draws, tidies and repairs screens in Figma or HTML, with arrows, tokens and interaction; and a device's form. Triggers - "/product:design", "화면 그려줘", "페이지 정리해줘", "화살표 그려줘", "색을 토큰으로 연결해줘", "검토에서 나온 거 고쳐줘", "인터랙션 디자인해줘", "외형 디자인해줘", "draw this screen", "tidy this page", "connect these screens", "fix what the review found".
allowed-tools: AskUserQuestion, Bash, Read, Write, Edit, Skill, mcp__plugin_figma_figma__create_session, mcp__plugin_figma_figma__use_figma, mcp__plugin_figma_figma__get_metadata, mcp__plugin_figma_figma__get_screenshot, mcp__plugin_figma_figma__search_design_system, mcp__plugin_figma_figma__whoami, mcp__claude_ai_Notion__notion-fetch, mcp__claude-in-chrome__tabs_context_mcp, mcp__claude-in-chrome__tabs_create_mcp, mcp__claude-in-chrome__tabs_close_mcp, mcp__claude-in-chrome__navigate, mcp__claude-in-chrome__computer, mcp__claude-in-chrome__javascript_tool
---

# product:design — the one skill that writes to the design

**Part of a plugin.** The scripts this skill runs ship beside it under `${CLAUDE_PLUGIN_ROOT}`. If that path does not resolve, this file was installed on its own — stop and say the plugin itself is needed, rather than improvising what the scripts do.

**Mode.** Nothing in the request, the spec, the folder or `meta.mode` speaks of a body: a screen, go on. Otherwise read `${CLAUDE_PLUGIN_ROOT}/_common/mode.md` first. For a body [`device.md`](device.md) leads, with [`model.md`](model.md) before a 3D model is made, and nothing below that is about Figma.

**Then settle where the design is**, by *Which one* in `${CLAUDE_PLUGIN_ROOT}/_common/design-source.md`, and say it. In Figma, the documents below. In an HTML file, [`html.md`](html.md) takes the place of the first five, and of *Before anything* and every Figma call here. It says which settings to read, and which parts of them hold there too. A design that is only pictures is drawn as HTML from them, and that is said.

Six kinds of work, one document each. Read only the ones the request needs.

```
stub     stub.md     names, sections, places; a dashed frame for what is missing
screen   screen.md   a screen or a state, drawn from the nearest finished screen
wire     wire.md     arrows, their labels, the lines that group states
bind     bind.md     typed colours onto the design system's tokens
repair   repair.md   each finding of a review, and which of the above fixes it
interaction   interaction.md   how one state becomes the next, gestures, what answers a press
```

## When to invoke

- "draw this screen", "design the empty state", "fill this placeholder"
- "tidy this page", "group these into sections", "what states are missing here"
- "connect these screens", "redraw the arrows" after frames moved
- "bind these colours to tokens"
- "fix what the review found"
- "how should this open", "design the transition", "what does the light do when it is done"

## When NOT to invoke

- Finding out what is wrong, with nothing changed → `/product:review`. "Which colours are typed by hand" is that too
- Agreeing how a screen should look or work, with nothing written yet → `/product:sketch`
- Writing down what the screen has to do → `/product:prd`
- Making a component, a variant set or the tokens themselves → `figma:figma-generate-library`
- Flow across several product areas on one board → a FigJam diagram, `figma:figma-generate-diagram`
- A page that can be pressed → `/product:prototype`; the product's code → `/product:build`; checking a build → `/product:qa`

## Inputs

- `target` (required): a link to a page, a section, a frame or a stub, an HTML design, or a description of the screen to draw
- `work` (optional): any of `stub`, `screen`, `wire`, `bind`, `repair`, `interaction`, or for a body `form`, `interaction`, `material`. Omitted, it is worked out from the request, and the preview says which
- `spec_url` (optional): the document the drawn content has to match

## Before anything, in Figma

- **Load `figma:figma-use`** before any `use_figma` call, and `figma:figma-generate-design` with it before the first one that writes; name both in that call's `skillNames`. From the second this skill takes the finding of components and the editing of a screen that exists, not the page-level wrapper or building from HTML.
- **Settings**: `python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/resolve-config.py --js <fileKey>` prints the one line, `const CFG = {...};`, that every script takes first. A non-zero exit prints one line; show it and stop. A setting of `null` is one the file has not decided. Where the work needs it, use what the file already does, or ask; never a number of your own.
- **Seat**: call `whoami` once. With only View seats, say before planning anything that this file can be read and not changed, and stop. With mixed seats go on, and if the first write is refused for permission, report the seats and stop: no retry changes it.
- **Each call starts on the file's first page**, whatever the last one did. Put `await figma.setCurrentPageAsync(await figma.getNodeByIdAsync("<page id>"));` before anything else, and use one script file per call: two together do not run.
- **The page**: one matching `pages.readonly` is refused, for every kind of work. Sections matching `pages.exclude_sections` and numbers in `pages.protected_numbers` are not touched. On a page matching `pages.free`, section and layout rules are relaxed; everything about drawing still holds. One that matches none of these and not `pages.strict` either: ask, once, whether the section and layout rules apply here.

## Procedure

1. **Read.** The target, its section, the screens beside it, and what is already there: a stub, arrows with the names about to be made, an earlier attempt. For `screen`, the parts the design system has too (`search_design_system`): the preview names what will be used. For `repair`, the review's findings, or run `/product:review` with `track: design` first.
2. **Agree the direction**, where the work changes how a screen looks or behaves. Run `/product:sketch` first, through the Skill tool, and come back when the person says yes. Skip this when it is already agreed, or when the stub and the screen it comes from leave nothing to picture.
3. **Preview.** Every layer that will be added, changed, moved or removed, by name: the tables the companion documents describe, in one message. What a script would do comes from its dry run where it has one. Guesses are marked as guesses, and what is still open is listed.
4. **Go.** Nothing is written before it, however small the change, and it covers what was shown. If the work turns out to need more, preview that and ask again.
5. **Write**, in the order stub → screen → wire → bind, only the parts asked for. Read every position live, inside the script that uses it: the person may have moved things since the preview. Return the ids of what was made or changed, and check them before the next call builds on them.
6. **Review.** Run `/product:review` with `track: design` on the sections touched, through the Skill tool, and repair what this run caused: that is inside the go. A repair that changes what the preview showed is previewed. Where there is a spec, go through its entries as `${CLAUDE_PLUGIN_ROOT}/skills/review/match.md` says, *From the spec*. Then look once at a picture of the whole section, every frame drawn side by side, and go through `${CLAUDE_PLUGIN_ROOT}/_common/hand-over.md`.

**Colours that came in with a clone are bound behind a preview and a go of their own.** Everything else in a run shares one, colours that were already on the page included.

## When a run is finished

**A run is finished when the review shows no finding this run caused** — after the arrows, not before, since a screen placed and not yet connected is always reported as one nothing reaches. What counts depends on the work:

| Work | Held to |
|---|---|
| `stub`, `wire` | Structure and flow, warnings included |
| `screen` | The same, plus the six warnings about what a screen holds (`[stale layout]` to `[overlay]`), `[unbound]`, and the usability track |
| `bind` | The colour check |
| `repair` | The findings it set out to fix are gone and no new one has come |

- **A finding that was there before is reported, not repaired**, unless repairing it was the request. Take the review before writing when the page is not known to be clean, so the two can be told apart.
- **A finding that needs a person's decision does not keep the run open.** It is listed as open, with the question.
- **A stub does not clear a missing state.** The review goes on counting it until the screen is drawn, so the verdict can stay `BLOCKED`. Say which question it waits on.
- **A new screen nothing links to** is connected in the same run when it is known how a person gets there. When it is not, the preview asks. A stub is a screen too.

## The report

```
[done]       page · section · frames, states included — made, changed, removed
[pattern]    the arrangement followed · worked out from precedent · newly defined, and what it binds
[states]     per screen: drawn · stubbed · missing
[sources]    where the copy and values came from · which have no source
[open]       each question, and the spec entry it belongs to
[review]     the verdict · found before this run and left · needs a decision
```

`[open]` stops at the question. Who decides it, and by when, is not made up here. Nothing here says the design has been handed to engineering: that is for a person to say.

## Connections

**Nothing has to be connected.** What stands in for a connection that is not there, and what to do where the settings name one that does not answer: `${CLAUDE_PLUGIN_ROOT}/_common/connections.md`.

## Constraints

- **Change what the target describes and nothing beside it.** Something else that looks wrong is mentioned
- **Ask before deleting anything this run did not make**, and show what it is. Read it first: a stub somebody has started drawing in is no longer a stub
- **Size a call by whether it can be run again safely.** `clone()` and `createFrame` land on the page, so a call that makes frames also places them, and holds one section's worth at most. Renames can go together. A script sets the current page once, so two pages are two calls
- **A failed call**: read the file to see what was written before trying again
