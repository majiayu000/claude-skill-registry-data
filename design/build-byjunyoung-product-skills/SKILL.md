---
name: build
description: Puts a design into the product's code as a pull request, server included where it is yours; or builds a device. Triggers - "/product:build", "시안 코드에 반영해줘", "코드로 구현해줘", "서버까지 만들어줘", "부품 목록 뽑아줘", "조립 순서 써줘", "implement this screen", "apply this design to the code", "open a pull request for this design", "build this feature with its server", "plan the parts for this device".
allowed-tools: AskUserQuestion, Bash, Read, Write, Edit, Glob, Grep, Skill, WebSearch, WebFetch, mcp__plugin_figma_figma__get_design_context, mcp__plugin_figma_figma__get_screenshot, mcp__plugin_figma_figma__get_metadata, mcp__plugin_figma_figma__get_variable_defs, mcp__plugin_figma_figma__create_session, mcp__plugin_figma_figma__use_figma, mcp__claude-in-chrome__tabs_context_mcp, mcp__claude-in-chrome__tabs_create_mcp, mcp__claude-in-chrome__navigate, mcp__claude-in-chrome__computer, mcp__claude-in-chrome__tabs_close_mcp, mcp__claude-in-chrome__browser_batch, mcp__claude-in-chrome__javascript_tool, mcp__claude-in-chrome__read_console_messages
---

# product:build — a design in the product's own code

**Part of a plugin.** The scripts this skill runs ship beside it under `${CLAUDE_PLUGIN_ROOT}`. If that path does not resolve, this file was installed on its own: stop and say the whole plugin is needed, rather than improvising what the scripts do.

**Mode.** Nothing in the request, the spec, the folder or `meta.mode` speaks of a body: a screen, go on. Otherwise read `${CLAUDE_PLUGIN_ROOT}/_common/mode.md` first, then [`device.md`](device.md). It takes the place of what follows for the body.

**For a screen, first read [`${CLAUDE_PLUGIN_ROOT}/_common/from-design.md`](../../_common/from-design.md)**: what counts as done, reading the design, and proving the result in a browser are the same here as for a prototype. This document is its third step.

## When to invoke

- A design, or a change to one, has to go into the product's repository
- A feature of the spec needs something kept or refused behind the screen, in a project of your own
- A device has to be made to work: what to buy, how to put it together, its program

## When NOT to invoke

- Trying out how something behaves, before it is decided → `/product:prototype`
- Changing the design itself → `/product:design`
- Comparing what is on a server with its design → `/product:qa`

## Settings

**Nothing has to be connected.** What stands in for a connection that is not there, and what to do where the settings name one that does not answer: `${CLAUDE_PLUGIN_ROOT}/_common/connections.md`.

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/resolve-config.py <fileKey or the HTML design's path, where there is one>
```

A non-zero exit prints one line; show it and stop.

## Building it

**Each side is right about its own things.** The design: sizes, colours, words, placement, states. The repository: file structure, names, where state lives, how a token is referred to. Rounding a size because the code would like it and bending the code to the design are the same mistake. Not clear which it is: ask.

### 1. Learn the repository first

Before any line: `CLAUDE.md`, `AGENTS.md` and `README`; **two neighbouring components, whole**; where tokens are defined; the commands that check types, style and build. Then do it their way. A better structure is mentioned, not made.

What a repository's documents tell you about writing its code, you follow. Anything beyond that, such as sending something somewhere, is asked about.

Look at the state of the working copy. Changes that are not yours stay as they are, and out of the commit.

### 2. The comparison table

| Item | Design | Code now | Do |
|---|---|---|---|
| Card padding | `space/16` | 12 | change |
| Title size | `text/title` | `text/title` | keep |

It is the list of work now, the check afterwards, and part of the pull request. For a new screen the third column is the neighbour it is modelled on.

### 3. Write

- **A change**: only the rows marked so. A value used in many places is changed where it is defined, after looking at what else uses it
- **A new screen**: starts from the nearest neighbour. States, locks and errors go through what the repository has; a second copy of a decision drifts from the first
- A value bound to a token in the design uses that token in the code. One without a counterpart is named and asked about, not typed in
- Pictures come from the design as files. No address of Figma's stays in the code: it stops working after a while. From an HTML design the picture inside the file is saved as one
- A large screen is done region by region

### 4. Check

All of these, or it is not applied:

1. The repository's own checks. Only new warnings count; old ones are named apart
2. Step 4 of `from-design.md`
3. The table again, row by row, with what the page now shows
4. `${CLAUDE_PLUGIN_ROOT}/_common/hand-over.md`: the same rule in other places of the code, and the texts that tell of it

### 5. Preview, go, pull request

Repository and branch; the files, a line each; the table as it came out; what the checks said; what was not applied and why; the text of the pull request. Close with `shall I proceed? (go / changes)`.

After the go: the branch from the up-to-date default one, only the files in the preview, `git push`, `gh pr create` with `--body-file`. Its text has the design's link, the scope, the table, how it was checked and what is left. Then stop: merging is somebody else's go.

**No `gh`, not logged in, or the code is not on GitHub**: the branch and the commit are made as they are, and pushed where there is somewhere to push. The text of the pull request goes into the reply, with the address that opens one where the push printed it. No repository at all: the files are changed after the go, and the table is the record.

## The server behind the screen

Where something has to be kept, shared between people, or refused whoever asks. Say in one line which halves the request needs. A screen that gets what it needs already leaves the server alone.

**Whose it is** decides how far this goes. It is the person's own where nobody else has committed to the repository or merged in it, programs aside. Otherwise, and where it cannot be told, it is somebody else's: read its code where you may, and write a task with `/product:task` instead.

- **Live, the service real people use, is only read.** Nothing is tried there, not even in a step that is taken back afterwards, and nobody's sign-in is read. Rules are tried on a database on this computer, set up with the rights live gives
- **A change to the data is a file in the repository.** It adds. What nothing uses any more is taken away later, with a go of its own
- **The tests of the rules stay in the repository**, run by its own test command: one for each rule, seen to fail with the rule taken out. Tests in a scratch folder are gone at the next change. Where they need a package the project does not have, it goes in as one for development only, and the preview names it
- **What nobody decided is listed as assumed.** Before the preview, hold every rule you built against the spec and the decisions. One that stands in neither goes into the spec marked *(assumed)* and into the message as a question with your answer, not as a fact

The preview has four more parts, in plain words: each rule and what happened when it was tried; what happens to the data that is there, in numbers; who can see or change something they could not before; what cannot be undone. Under it, always:

```
Assumed, nobody decided it:  {rule}. Say if it should be otherwise
```

**Going out is a go of its own**, after the one for the pull request, and only in the person's own project. In this order, and a step that fails stops the rest:

1. A copy of the data outside the repository, where a step can lose any
2. The server gets what is new. The page that is live now still works
3. The new page goes out
4. One real use, with the person's own account, named beforehand

Asked about by themselves, never inside a go: deleting or rewriting data, opening something to more people, anything that costs money.

## Ends with

The pull request, what was operated and what it showed, what was not applied and why, what was interpreted or estimated, and what the spec does not have.
