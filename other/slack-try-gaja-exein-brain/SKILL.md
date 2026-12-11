---
name: slack
description: "Publish one formatted message to a Slack channel and keep its twin in the repo. Two variants resolved at stop 0: update is written for a person and passes the chat-first approval, alert is produced by a detector and fills the shape its event declares. Channel-agnostic and project-agnostic: it resolves the target live against the workspace and the artifact home from the project it belongs to. Owns the house format and resolves the REGISTER from the channel, teaching or room, so messages do not drift between authors or between rooms. Not for: deciding WHETHER something deserves an update, that judgment stays human. Not for a daily session recap, that is session-end writing to the operator's day journal. Not for a client deliverable that has no declared shape. Not for a pull request, which the GitHub app posts by itself where it is installed. Not for diagnosing what an alert reported, which is research. Not for compacting an existing page, that is fold."
when_to_use: "'scrivi un update su slack', 'posta l'aggiornamento nel canale', 'racconta questa fase al team', 'update per il canale', 'manda l'alert nel canale', '/slack'. Fires when a phase closes, when a milestone lands, or when a change arrives that the reader has to act on, never on a working day with nothing closed. Called by process-call for THE CALL, by project-builder for THE PLAN, by brain-lint for THE HEALTH and by audit for THE AUDIT REPORT."
goal: "One update the team reads to the end, in a format that does not drift between authors or between channels."
outcome: "{project}/03-artifacts/slacks/YYYY-MM-DD-{slug}.md, carrying the Slack permalink in the body. No mirrors: block, because a posted message is an event and not a living surface. Or a STOP record in chat and in .claude/skills/slack/memory.md"
inputs:
  required: [subject, target-channel, project]
  recommended: [previous-update, source-pages]
tier: shared
validation: outcome-anchored
status: draft
mcps_used: [slack]
feeds_into: []
version: 5
last_updated: 2026-11-22
model: sonnet
---

# slack

The format is a write contract and this skill owns it. WHETHER a given moment deserves an update is judgment and stays with the operator: the bar is a milestone, never a working day.

## How it works

### Stop 0, memory, then the variant

Read [[.claude/skills/slack/memory.md]] first: its learnings patch the stops below.

| Variant | Who produced it | Schema |
|---|---|---|
| `update` | a person, or a recurring producer inside the repo | [[.claude/skills/slack/variants/update.md]] |
| `alert` | a detector, on an event nobody was watching for | [[.claude/skills/slack/variants/alert.md]] |

**The variant is resolved ONCE, here, and it decides two things and only two**: which schema is opened at stop 4, and which gate applies at stop 6. Every other stop is the same for both.

**It is WHO PRODUCED the message, and that is the only axis a variant may take here**, because those two decisions are exactly the ones producer identity settles. How the message is SHAPED is not a variant: it is resolved at stop 4 from the channel, and a fixed producer and a one-off compose differently inside the same variant.

### Stop 0b, is there something to say

Name it in one sentence. If the sentence needs an "and also" to feel worth posting, there is nothing to post: `STOP: nothing to say`. The skill emits a STOP instead of finding something.

On the `alert` variant the detector has already answered this, and what it must still answer is whether the event clears the floor its own spec declares.

### Stop 1, resolve the two targets

**The channel is resolved LIVE, against the workspace, every time.** `conversations.list` returns the name, the id, the purpose and the topic of every room the app can see. That is the channel list, and this brain keeps no second copy of it.

**No page in this repository holds channel addresses**, and that is the decision rather than an omission. A stored table goes false the day a channel is renamed, archived or recreated, and it goes false silently: the reader gets an id that resolves to nothing, or worse to something else. The workspace cannot go stale against itself.

`STOP: channel unresolved` when the name matches no live channel, or matches more than one.

Two regimes follow from whether an outside organisation is in the room, which `conversations.list` answers with `is_ext_shared`:

| Target | Gate |
|---|---|
| any internal channel, `all-` included | the normal chat-first approval at stop 6 |
| a Slack Connect channel, `{client}-{{company}}-{suffix}` | **double approval.** An outside organisation reads it, so the operator confirms the text AND confirms the destination, as two separate answers |

The doubling is not ceremony: approving a text and approving that a client sees it are two different judgments, and merging them is how the second one gets made by accident.

Some connectors post to internal channels only. When a post to a Slack Connect channel is refused, the approved text stays as a draft in the operator's Slack and the operator sends it; stop 7 records the permalink after.

**The project.** The artifact lives under the project the update belongs to, `{project}/03-artifacts/slacks/`, per [[05-projects/CLAUDE.md]]. No project means no declared home, and constitutional 3 says work without a declared home does not exist: `STOP: no home`.

**Already posted.** An artifact in that folder for the same subject and the same day that already carries a permalink: show it, `STOP: already posted`, and post nothing twice.

### Stop 2, the material, three sources at most

Only these, and only the part that postdates the previous update, never the page's whole history:

- the project's `history.md`, what closed.
- [[log.md]], the tagged lines since the previous update's date.
- the page the update narrates, whichever it is.

### Stop 3, compact before drafting

Distill into a brief of at most ten lines: what changed, what the reader has to know, what the reader has to do. **The draft is written from the brief, never from the sources.** Record what was opened and what was skipped, because a wrong compaction degrades silently. Mandatory: stop 2 opens three sources by contract, and three sources take a compaction stop.

### Stop 4, the house format

**A RECURRING producer fills a fixed shape rather than composing one.** The variant resolved at stop 0 says which schema is opened, and only that one:

| Variant | Schema | Which shape inside it |
|---|---|---|
| `alert` | [[.claude/skills/slack/variants/alert.md]] | the detector that fired: external signal, engagement, inbound, deal |
| `update` | [[.claude/skills/slack/variants/update.md]] | the caller, `project-builder` THE PLAN, `process-call` THE CALL, `brain-lint` THE HEALTH, `audit` THE AUDIT REPORT (`crm-audit-report`) |

**Why fixed and not composed.** A recurring update is read by somebody scanning for a change, and a shape that moves every week makes them read the whole message to find out whether anything moved. A one-off composes freely against the rules below and opens nothing, and so does a caller not in that table: the criterion for adding one is in the schema and is deliberately narrow.

#### The register is the CHANNEL's, and it is resolved before a line is drafted

The channel's own `purpose` on Slack, returned by the same `conversations.list` call as its id, says what the room is for, and what it is for decides how the message reads:

| Register | The channel's purpose says | How it reads |
|---|---|---|
| `teaching` | a body of work being explained | no greeting, no close, an emoji plus a bold heading per section |
| `room` | people talking | a greeting naming the moment, one `:emoji:` per paragraph, people named, a counterpart quoted in their words, a close |

**Neither is the default**: a purpose fitting neither is `STOP: register unresolved`. The fix is the channel's purpose on Slack, written by whoever knows why the room exists, never a guess here. **Fill each register from what this workspace has actually published, never from the two rows above**: [[.claude/skills/slack/schemas/registers.md]] says how.

#### The rules below govern every message, in both registers

| Element | Rule |
|---|---|
| Subject | carried by the first line: an emoji and a bold heading in `teaching`, a greeting naming the moment in `room` |
| Framing | at most two lines, and none when the reader already has the context |
| Teaching | prose, and a list where the cases are more than two |
| The rule | its own paragraph, one sentence, the thing worth remembering |
| Paths and field names | inline code |
| Closers | one line each, leading emoji, no heading above them |
| Open questions | a `⚠️` line at the end, stating plainly that it is unresolved |
| Length | shorter than the previous update whenever the material allows |
| Language | the language the channel is written in, read from its recent messages |

**NO TABLE IN THE BODY, and it is a property of the surface rather than a preference**: Slack posts the pipes. Where the material is genuinely a table it goes to a **canvas** and the message links it, or to labelled lines of the shape. Canvas markdown nests a line indented under a bullet as its child, so check the canvas after the first post. A blockquote is reserved for a counterpart's actual words, because that is what a reader takes it for. The evidence is in [[.claude/skills/slack/schemas/registers.md]].

Forbidden in the body, each one for a stated reason:

- **An intro that restates what the reader knows.** They work here. A greeting in the `room` register is not an intro: it names the moment and is one line.
- **A series counter.** "1 of 12" promises a cadence, and the gap shows the day it slips.
- **A metaphor the reader has to decode.** A sentence that needs a second reading gets rewritten.
- **Em-dashes.** Repo-wide, `brain-lint` fails on them, and [[.claude/mods/register.ts]] refuses the write.

### Stop 5, the copy check

Open [[.claude/rules/banned-formulas.md]] and run pass C, the judgment half. Passes A and B are regex and phrase matching and belong to `brain-lint`.

### Stop 6, the gate, and which one applies is the variant's ONE other decision

**`update`: chat first, and this one does not bend.** Present the full text in chat and WAIT. Never post first, never post while asking. An outward-facing artifact published before a human saw it is the failure this stop exists to prevent. An ok given before the text was shown approves nothing. On a Connect target, take the second approval here as its own answer.

**`alert`: the gate is GEOGRAPHIC.** An alert posts with no approval ONLY into a channel whose own `purpose` on Slack says it carries what the machines did, and everywhere else it takes the chat-first stop above. A routine firing at three in the morning has nobody in chat to approve it, so the permission is a property of the ROOM, written where the people in it can read what they consented to. A channel whose purpose does not say so is `STOP: not a machine feed`: the alert is presented in chat like an update.

On a rejection, keep the brief and emit `STOP: not approved`.

### Stop 7, the bundle

On approval, in ONE bundle:

1. Write the artifact at the resolved `outcome` path.
2. Post to the resolved channel ID.
3. Write the Slack permalink into the artifact BODY, as provenance. **No `mirrors:` block and no hash**: a posted message is an event, never a living surface to sync. **A canvas is the opposite case and keeps `mirrors:`**, with surface, URL, sync date and the hash of the BODY only, verified by `brain-lint` check `mirror-fresh`.
4. Append the [[log.md]] line, **in English**: the `Language` row governs the MESSAGE alone, and the artifact and the log line stay in English.
5. Regenerate [[index.md]].

### Stop 8, deposit

Name what was opened, what was skipped, the artifact written and the message permalink. The update points at the page it narrates, and that page never points back.

## Output

Declared home: `{project}/03-artifacts/slacks/YYYY-MM-DD-{slug}.md`, carrying the Slack permalink. The project is resolved at stop 1 and is never assumed.

**STOP records**, in chat and as a dated row `YYYY-MM-DD | subject | reason` under `## STOP records` of [[.claude/skills/slack/memory.md]]. Nothing is posted on any of them:

- `STOP: nothing to say` when no milestone landed.
- `STOP: no home` when the update belongs to no project, so the artifact has nowhere to live.
- `STOP: channel unresolved` when the name matches no live channel, or matches more than one.
- `STOP: already posted` when the artifact of this update already carries a permalink.
- `STOP: register unresolved` when the channel's purpose fits neither register of stop 4.
- `STOP: not a machine feed` on the `alert` variant, when the channel's own purpose does not say it carries what the machines did. The alert is presented in chat instead.
- `STOP: not approved` when the operator rejects the draft, or declines the second approval on a Connect target. The brief survives, the channel stays untouched.

## References

- This skill's own memory, its STOP records and what it has learned in the field: [[.claude/skills/slack/memory.md]]
- The fixed shapes for the four recurring producers, variant `update`: [[.claude/skills/slack/variants/update.md]]
- The four alert shapes and the rule every alert obeys, variant `alert`: [[.claude/skills/slack/variants/alert.md]]
- How each register is filled from the workspace, and the surface rules: [[.claude/skills/slack/schemas/registers.md]]
- The copy check run at stop 5: [[.claude/rules/banned-formulas.md]]
- Where a project's produced artifacts live: [[05-projects/CLAUDE.md]]
- The Slack role: [[.claude/tools/connections.md]]
