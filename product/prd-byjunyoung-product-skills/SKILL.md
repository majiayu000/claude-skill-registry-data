---
name: prd
description: Writes or extends the spec, with a recommended answer in every gap, as markdown, in a repo or in Notion. Triggers - "/product:prd", "기획서 써줘", "PRD 작성", "PRD 보강", "기능 항목 추가", "사용자 그룹 추가", "write the spec", "write the PRD", "add a feature entry", "add a user group".
allowed-tools: AskUserQuestion, Read, Write, Edit, Bash, Glob, Grep, Agent, WebSearch, WebFetch, mcp__plugin_figma_figma__get_metadata, mcp__claude_ai_Slack__slack_read_thread, mcp__claude_ai_Slack__slack_read_channel, mcp__claude_ai_Notion__notion-fetch, mcp__claude_ai_Notion__notion-search, mcp__claude_ai_Notion__notion-duplicate-page, mcp__claude_ai_Notion__notion-create-pages, mcp__claude_ai_Notion__notion-update-page, mcp__claude_ai_Notion__notion-query-data-sources
---

# product:prd — the document that says what to build

**Part of a plugin.** The scripts this skill runs ship beside it under `${CLAUDE_PLUGIN_ROOT}`. If that path does not resolve, stop and say the whole plugin is needed.

The material is turned into a **recommended answer** for every gap. The person takes them all with one "go", or writes a different answer to any of them. The spec is read by people who cannot open the code.

| Document | Holds | Read |
|---|---|---|
| [`entries.md`](entries.md) | What one entry is, what each part of the spec holds, how long it may be | before drafting |
| [`voice.md`](voice.md) | The language it comes out in | before drafting, and at the check |
| [`coherence.md`](coherence.md) | Reading it for contradictions, missing cases and what engineering will ask | at the check |
| [`publish.md`](publish.md) | Where it is written, and how | at the preview |

## When to invoke

- The requirements of a new product or feature, for the first time
- Adding entries to a spec, or bringing it in line with what shipped
- Material exists (notes, designs, a thread) and no document does

## When NOT to invoke

- Agreeing how a screen looks or works, before anything is settled → `/product:sketch`
- Drawing what the spec describes → `/product:design`
- Finding out what is wrong with a spec that is there, or whether its design and its tasks still follow it → `/product:review`
- Writing down or filing a task → `/product:task`
- Checking a running build against what was asked → `/product:qa`

## Settings

**Nothing has to be connected.** What stands in for a connection that is not there, and what to do where the settings name one that does not answer: `${CLAUDE_PLUGIN_ROOT}/_common/connections.md`.

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/resolve-config.py
```

A non-zero exit prints one line: show it and stop. With no settings file it writes `./docs/prd/<product>.md`, relative to the folder it runs in. `prd.target` picks the place: `markdown` files, `git` (the same files on a branch), `notion`; null asks. Any other null setting skips what it governs. Say what was skipped.

## Procedure

**1. New or extend.** To extend, read the document first and show what is there and what will change. **Touch only what was asked for**: other problems are reported, not fixed.

**2. Gather.** Ask once what to start from, offering the places switched on in `sources` (`design`, `repo`, `docs`, `chat`). A chat thread is read with the calls of the adapter for `sources.chat_type`. Where two sources differ, follow *Newer beats older* in `${CLAUDE_PLUGIN_ROOT}/_common/hand-over.md`.

- `prd.notion.reference_docs`, where set, are read for tone and format
- **A report of `/product:research` is evidence, not a decision.** A theme goes in as its sentence with its counts and the report's path. A reading marked as Claude's carries `prd.assumption_label`, and what stands under what the study cannot say stays open. Its records are not opened or copied
- **A sketch agreed in this conversation is settled material**, and so is a `sketch.md` in the device's folder. Its decisions go in as decided, not asked again
- **Something with a body**: read `${CLAUDE_PLUGIN_ROOT}/_common/mode.md`. In `physical` and `both` the spec says so near its top, `Mode: physical`, and holds where it is used and by whom, the size, the budget and what must not change. In `both`, each entry says who answers it: the screen, the body, or both and what each does. A digital spec carries no line
- **Domains**: as many as `prd.domains.range`, not overlapping. A spec of one feature has the one domain it belongs to. With `prd.domains.align_with_design` on and a design file at hand, they follow its pages, and the file wins over the count

**3. Decide the entries**, by the test in `entries.md`, before writing any. List them for the person.

**4. Draft**, with every slot filled. Whatever the material can decide is written as a value, never as 'appropriately', 'as needed', 'and so on' or 'for now'. Your own inference carries `prd.assumption_label`. What the material cannot settle carries `prd.tbd_label`, **who decides it and by when**.

With `prd.precedent.enabled` on, a new feature entry is checked against precedent: `prd.precedent.archive_dir` first, then the services in `prd.precedent.reference_sources`, then the web. A service not connected is skipped and named. Precedent never reopens what this team decided. It goes into the recommendation, and into the entry's references as a `Precedent —` line.

**5. Ask about the gaps in one pass**, each with a recommendation from the material. What adopting a recommendation would raise next goes in the same pass.

**6. Check**, writing nothing. What is caught is corrected before the preview.

1. A word from `prd.forbidden_terms` is rewritten in the product's words. It may stay where the spec's terms table defines it
2. Every sentence, cell and open item against `voice.md`, and the parts and budgets against `entries.md`. In a spec being extended, only what this change writes
3. No fact, quote, number or link without a source, and no TBD the material could have settled
4. `coherence.md`, every item in order; what engineering will ask; and two fresh readers where an entry is new or behaves differently
5. The language is `meta.language`; emoji only with `prd.emoji` on
6. `${CLAUDE_PLUGIN_ROOT}/_common/hand-over.md`. For a change to a spec that is there, *When something has changed* as well: the screens, the page and the tasks that follow this entry are listed in the preview, with what no longer holds in each

**7. Preview and go.** Show the full text, **where it goes**, and what is **added, changed and deleted**, with the change-log line where the document keeps one. Not everything at once: the skeleton, then the user groups, then the entries a domain at a time. Close with `shall I proceed? (go / changes)`. A go covers what was shown. Nothing is written before it, a local file included.

**8. Write**, reading [`publish.md`](publish.md) for the target. Read back what was written.

## Ends with

```
[written]   the file or page, and the entries added or changed, by number
[settled]   what the interview decided
[open]      each TBD with its owner; engineering's apart, since they are the ones to raise first
[behind]    designs, pages and tasks that the change leaves behind, each with the line
[skipped]   settings that were null, sources not reached, checks that did not run
```
