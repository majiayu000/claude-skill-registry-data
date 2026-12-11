---
name: recap
description: "Draft the follow-up emails after a sales call, one per person who should hear about it, from the call summary or the transcript: the group recap on the team's recap template, the single-thread note to one participant that names the moment of the call worth naming and adds one resource opened and checked, and the above-the-line note to the manager or CEO above the attendees that reports progress and asks for nothing. Three variants, proposed at stop 0 from who was on the call. Drafts in chat and never sends; after the operator's ok it saves them to the deal folder on the desk and creates mailbox drafts when a Mail tool is connected. Not for: turning the call into its summary (process-call), the next touch to a prospect with no call behind it (outreach), what to do next on the deal (next-move), coaching the seller on the call (call-review), the CRM or entity write (sync)."
when_to_use: "'fammi il recap della call con X', 'scrivi la mail di recap', 'prepara il follow-up della call', 'recap per tutti i partecipanti', 'scrivi a Giulia dopo la call', 'single thread recap', 'una mail al loro CEO per dire che stiamo andando avanti', 'multithread above the line', '/recap'. Fires after process-call wrote the summary of a prospect or client call, or on a transcript pasted with the ask for a recap. Not a trigger: 'scrivi una cold email a X' (outreach), 'com'e' andata la call?' (call-review)."
goal: "Everyone who matters to the deal gets a written trace of the call, in the shape that fits their seat, while the call is still exact."
outcome: "the drafts in chat; after the operator's ok, 12-workspace/01-workstreams/gtm/03-pipeline/{slug}/recap-{YYYY-MM-DD}.md dated with the call and, when a Mail tool is connected, one mailbox draft per email; on a confirmed send, an [action] row handed to sync variant entity. Or a STOP record in .claude/skills/recap/memory.md"
inputs:
  required: [call-summary-or-transcript]
  recommended: [account-slug, org-chart, voice-file, mail-connection]
tier: shared
validation: outcome-anchored
status: draft
mcps_used: [notetaker, mail, search, scraper]
feeds_into: [sync/entity]
version: 1
last_updated: 2026-11-22
model: sonnet
---

# recap, the emails after a call

One call in, one draft per person who should hear about it. Nothing is sent: the operator approves the text, and a send is a separate event the operator confirms.

## How it works

### Stop 0, memory, the call and the variants

- Read [[.claude/skills/recap/memory.md]] first: its learnings patch the stops below.
- **The call**: the summary `process-call` wrote in `09-sources/call-summaries/{YYYY-MM}/`, found by the account and the date, or a transcript, pasted, as a file, or read from the Notetaker by its id. With a transcript only, the stops read it directly and the drafts carry no line the transcript does not hold.
- **No call**, no summary and no transcript: `STOP: no call`. Two summaries match and nothing says which: `STOP: ambiguous call`, naming both.
- **An internal call**, a summary of type `internal`, or every attendee on our own team in `03-entities/people/team/`: `STOP: internal call`.
- **Already drafted**: a `recap-{YYYY-MM-DD}.md` exists for this account and this call: show it and `STOP: duplicate`, unless the operator asks for it again.

Then propose the variants from who was on the call, one line each with its reason, and draft every one that applies unless the operator named one.

| Variant | Proposed when |
|---|---|
| `group` | two or more people from their side were on the call. [[.claude/skills/recap/variants/group.md]] |
| `single-thread` | one person from their side was on it, or the operator names one participant. [[.claude/skills/recap/variants/single-thread.md]] |
| `above-the-line` | the entity page, its org chart or the buying committee names a manager or CEO above the attendees. [[.claude/skills/recap/variants/above-the-line.md]] |

Open only the variant files proposed. A manager or CEO named nowhere: say it in one line, `above-the-line` is not drafted, and the line names the account's `org-chart.md` as where that person would be added.

### Stop 1, who was in the room, and who sits above them

- The participants of the summary, or the speakers of the transcript.
- The account: `03-entities/org/{slug}/{slug}.md` (Summary and State), its `org-chart.md`, and the people pages in `03-entities/people/contacts/`.
- Each attendee placed on a seat of [[01-foundations/02-audience/03-archetypes/buying-committee.md]]. A committee page still a skeleton: place them from the roles on the org chart, and say the page is empty.
- The person above: on the org chart, the CEO or the head of the attendees' function, who was not on the call. Never inferred from a title the brain does not hold.
- An account with no entity page: draft from the call alone, and say the page is missing.

### Stop 2, compact the call into a brief

Three sources are open, so the drafts are written from a brief and never from the pages. Per attendee: their goal and their pain in their words, quoted; the number they gave, attributed; the question they asked that showed how they think; the next step with its owner and date; the materials promised. Log what was opened and what was missing.

### Stop 3, the voice

- The operator's voice: `12-workspace/01-workstreams/gtm/01-knowledge/voice.md`, when it exists.
- Else the department's craft, [[02-wiki/02-demand-generation/01-context/03-outbound/email-craft.md]], and the reply ends with one line naming `voice.md` as the file that would make the drafts sound like the operator.
- The language is the language of the call, whatever the brain is written in.

### Stop 4, draft

Each variant file says what its email is built on, its shape and what never goes in. Common to the three:

- Every number is one the buyer said, as they said it. A figure we computed is not written.
- One next step, the one agreed on the call. A second ask is cut.
- No attachment and no product detail nobody asked for, the What never goes in section of [[02-wiki/03-sales-enablement/01-context/03-templates/recap-email.md]].
- Each draft is read against [[.claude/rules/banned-formulas.md]] before it is shown.

### Stop 5, show and wait

All the drafts in chat, each with its recipient, its subject and the line of the brief it rests on. Then wait for the operator's ok on the text. An ok given before the text was shown approves nothing.

### Stop 6, save, put in the mailbox, record the send

On the ok:

1. Write the approved drafts to the outcome file, each marked `drafted`, then run `python3 .claude/skills/brain-lint/scripts/lint.py --path <the file>` and fix every banned-formula and em-dash hit before reporting.
2. When the Mail row of [[.claude/tools/connections.md]] is `connected`, create one mailbox draft per email. Never send.
3. When the operator says a draft went out: mark it `sent` in the file, and hand `sync` variant `entity` one `[action]` row for the account's `history.md`, dated, naming the recipient.

## Output

`12-workspace/01-workstreams/gtm/03-pipeline/{slug}/recap-{YYYY-MM-DD}.md`, dated with the call, beside the precall brief of the same deal. One file per call, one section per email:

    ---
    status: emergent
    scope: personal
    description: "Recap emails after the call of YYYY-MM-DD with {Account}"
    last-reviewed: YYYY-MM-DD
    tags: [sales, pipeline]
    related: []
    ---

    # Recap, {Account}, YYYY-MM-DD

    ## {variant}, to {Name} ({role}), drafted|sent
    Subject: ...
    <the body, as approved>

    ## Provenance
    the call summary or transcript, the pages opened, the pages found empty

Approving a draft and sending it are two events: the `[action]` row waits for the send.

**STOP record**, in chat and as a dated row `YYYY-MM-DD | account | reason` under `## STOP records` of [[.claude/skills/recap/memory.md]]:

- `no call`: no summary and no transcript for the call named.
- `ambiguous call`: two calls match, both named.
- `internal call`: nobody from outside the company was on it.
- `duplicate`: the recap of this call already exists.
- `not approved`: the operator did not ok the text; nothing saved.
- `not sent`: saved and approved, the send not confirmed; no `[action]` row.

## References

- The three variants, one file each: [[.claude/skills/recap/variants/group.md]], [[.claude/skills/recap/variants/single-thread.md]], [[.claude/skills/recap/variants/above-the-line.md]]
- The team's recap template: [[02-wiki/03-sales-enablement/01-context/03-templates/recap-email.md]]
- When and how to widen past the champion: [[02-wiki/03-sales-enablement/01-context/01-sales-process/multithreading.md]]
- The seats of a purchase: [[01-foundations/02-audience/03-archetypes/buying-committee.md]]
- The department's email craft, when the operator has no voice file: [[02-wiki/02-demand-generation/01-context/03-outbound/email-craft.md]]
- The banned formulas: [[.claude/rules/banned-formulas.md]]
- The Mail, Search provider, Scraper and Notetaker roles: [[.claude/tools/connections.md]]
- The entity write: [[.claude/skills/sync/SKILL.md]]
- Memory, learnings and STOP records: [[.claude/skills/recap/memory.md]]
