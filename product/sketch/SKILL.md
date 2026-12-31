---
name: sketch
description: Agrees how a screen should look and work, or a device's direction, one decision at a time, before design. Triggers - "/product:sketch", "와이어프레임 먼저", "스케치부터 해줘", "방향부터 맞추자", "이 기기 스케치해줘", "버튼 역할 정해줘", "sketch this first", "wireframe this", "what would this screen look like", "sketch this device".
allowed-tools: AskUserQuestion, Bash, Read, Write, Edit, Glob, WebSearch, WebFetch, mcp__plugin_figma_figma__get_metadata, mcp__plugin_figma_figma__get_screenshot, mcp__claude_ai_Notion__notion-fetch
---

# product:sketch — agree the direction before the file

Where something will look or behave differently, the direction is agreed here first. For a screen that is a wireframe in text, and **nothing is written**: not to the design file, not to disk, not to a page.

**Mode.** Nothing in the request, the spec, the folder or `meta.mode` speaks of a body: a screen, go on. Otherwise read `${CLAUDE_PLUGIN_ROOT}/_common/mode.md` first. For a body [`device.md`](device.md) leads, and what it settles is kept in a file. What follows is for a screen.

**Part of a plugin.** The scripts and criteria this skill reads ship beside it under `${CLAUDE_PLUGIN_ROOT}`. If that path does not resolve, stop and say the plugin itself is needed.

## When to invoke

- "sketch this first", "wireframe this", "what would this screen look like"
- A screen is about to change and nobody has pictured it yet
- Before a spec is written for a screen whose layout is not settled
- A device needs ideas, one of them chosen, and the role of its controls

## When NOT to invoke

- A stub that already settles the layout, writing into the design file, or a picture to look at instead of text → `/product:design`
- Sizes, or a drawing to scale, of a device → `/product:design`
- Finding out what is wrong with a screen that exists → `/product:review`
- Writing the requirements down → `/product:prd`, which takes a sketch agreed in the same conversation as settled

## Inputs

- `target` (required): the screen or the change, in words, or a link to a stub or to the screen as it is today
- `spec_url` (optional): what the direction has to fit

## Connections

**Nothing has to be connected.** What stands in for a connection that is not there, and what to do where the settings name one that does not answer: `${CLAUDE_PLUGIN_ROOT}/_common/connections.md`.

## Read first

Say what was read in the first message.

1. **Today's screen**, read as `${CLAUDE_PLUGIN_ROOT}/_common/design-source.md` says. None: the person's description, and say so. For a new screen, the nearest one in the same feature: the new one takes its header, menu and frame from it.
2. **The spec**: `spec_url`, or the one found as the start of section 2 in `${CLAUDE_PLUGIN_ROOT}/skills/review/usability.md` says. None is fine; say so.
3. **The criteria** this screen will be judged by once it is drawn:

```
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/criteria.py --locale <tag> <fileKey>
```

`<tag>` is the language of the screen's own words, `ko` for Korean. For an HTML design, `<fileKey>` is the file's path. With no design yet, leave it out. A non-zero exit prints one line: show it and stop. Use the criteria whose `applies` fits this screen.

## The shape — always this order

1. **The list of what has to be decided**, numbered, each with its recommendation, before the first question, so that *yes to all* is an answer. What nobody mentioned is on it: *A short request* in `${CLAUDE_PLUGIN_ROOT}/_common/hand-over.md`.
2. **One question at a time**, with its recommendation. If an answer opens a new question, ask that before the next number.
3. **A table once it is settled**: item │ decision │ rests on.
4. **A rough picture in text for each moment the screen changes**: at rest, right after the action, while it runs, when it fails, when there is nothing. One line under each says what changed since the last.
5. **A tree of what leads to what**, and on which action.
6. **Two or three lines on what differs from today.**

Then ask once whether the wireframe is right. **A yes ends this skill. It is not a go for anything**: `/product:design` still shows its own preview and asks.

A value put in to make the picture readable is marked as an example.

## What a recommendation rests on

Every recommendation ends with one of these:

| It rests on | Write |
|---|---|
| A criterion | The criterion's id in brackets, `[way-out]`, and in a few words what it says |
| The spec, or how this product already does it | Which entry, or which screen |
| Neither, or a criterion that does not apply to this screen | `preference` |

An option that breaks a criterion may still be offered, with that said beside it: which one it breaks, and what a person using the screen would run into. If the person takes it, the table says so, and the review will report it unless it is recorded there as an exception.

## Drawing in text

- **Words inside a box are plain English letters**, or single letters explained outside it. A Korean, Japanese or Chinese character takes two columns, and every right-hand edge after it moves
- Make the lines with a short script instead of counting columns
- A size is an estimate, and says so
- In the tree, vertical lines only at the left edge

## The report

```
[read]       the screen and the spec it started from
[settled]    the decision table
[moments]    the pictures and the tree
[differs]    what changes from today
[open]       what was put off, and the spec entry it belongs to
[next]       what can go to /product:design now, and what has to be settled first
```

No copy is saved. The decisions go into the spec with `/product:prd`, the moments and the tree into the design with `/product:design`, which asks again in a later conversation.
