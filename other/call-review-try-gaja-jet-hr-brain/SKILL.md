---
name: call-review
description: "Coach one sales call from its transcript against the team's method for the call's stage, read first from its summary or the CRM deal stage, so a demo or a negotiation is never graded as a discovery: at discovery, for each letter of the qualification framework, what the seller learned, quoted with its timestamp, and how deep it went on the scale the method gives, and which questions of the discovery script were asked and which were skipped; at a later stage, the blocks of that stage's page; the talk share when the speakers are labelled; the two moments worth replaying, with timestamps; one habit for the next call. Writes the review beside the deal on the desk. Not for: the summary of the call and its writes to the entity and the CRM (process-call), the emails after it (recap), the next move on the deal (next-move), the brief before a call (research, variant meeting-prep), the agenda of a 1:1 with a rep (one-to-one-prep)."
when_to_use: "'fammi il coaching sulla call con X', 'rivedi la mia call con X', 'com'e' andata la call con X?', 'quanto sono andato a fondo nella discovery?', 'ho seguito SPICED?', 'cosa potevo fare meglio nella call di ieri', 'dammi i due momenti da riascoltare', 'call review', '/call-review'. Fires after a discovery or sales call that left a transcript in the Notetaker or in a file, for the seller who ran it or for their manager. Not a trigger: 'processa la call' (process-call), 'fammi il recap' (recap)."
goal: "The seller knows how deep the call went, what it skipped, and the one habit that changes the next call."
outcome: "12-workspace/01-workstreams/gtm/03-pipeline/{slug}/call-review-{YYYY-MM-DD}.md, dated with the call, or a STOP record in .claude/skills/call-review/memory.md"
inputs:
  required: [transcript-or-call-summary]
  recommended: [account-slug, seller, call-date]
tier: shared
validation: verifiable
status: draft
mcps_used: [notetaker, crm]
feeds_into: [one-to-one-prep]
version: 1
last_updated: 2026-11-22
model: sonnet
---

# call-review, one call against the method

One call in, one review out. Everything it says about the call is quoted from the call; everything it says about the method is read from the method's pages. A score the method does not give is never written.

## How it works

### Stop 0, memory and the call

- Read [[.claude/skills/call-review/memory.md]] first.
- **The transcript**: from the Notetaker, found by the account, the date or the title; or a file or a paste. A transcript from the Notetaker is saved first to `12-workspace/06-sources/raw/{YYYY-MM-DD}-{slug}-transcript.txt`, by the rule of [[.claude/tools/connections.md]] that a transcript never enters the conversation whole.
- **Only a summary**, the one `process-call` wrote in `09-sources/call-summaries/`: review from it, and say at the top that timestamps are missing, so the moments are placed by section and the talk share is not computed.
- **No transcript and no summary**: `STOP: no call`. Two calls match and nothing says which: `STOP: ambiguous call`, naming both.
- **The type and the stage, read before anything is graded**: the `type` and `subcase` of the call's summary in `09-sources/call-summaries/`, the stage `process-call` wrote; no summary, the deal's stage in the CRM on the call date, matched to the same stage through The stages of [[02-wiki/04-revenue-operations/01-context/01-data-model/deal-record.md]]; neither, the stage the call itself shows, its title or the account's history row of that date, and the review says where the stage was read.
- **Not a sales call**, the summary's `type` says so or nobody from a buyer's side is on it: `STOP: not a sales call`.
- **Already reviewed**: a `call-review-{YYYY-MM-DD}.md` exists for this call: show it and `STOP: duplicate`, unless the operator asks again.

### Stop 1, who spoke, and how much

- Our side from `03-entities/people/team/`, their side from the participants of the summary or the account's people pages. The seller is the one of ours who led the call.
- Run `python3 .claude/skills/call-review/scripts/talk-share.py <transcript> --ours "<seller>"`. It prints words, share, questions and the longest stretch per speaker. It says when the speakers carry no labels, and then the review says the talk share was not computed.

### Stop 2, the method, compacted into a checklist

Open one section of each page of the call's stage, and of every stage, and write a checklist for this call; the later stops work from the checklist and never from the pages.

- **discovery**:
  - [[02-wiki/03-sales-enablement/01-context/01-sales-process/qualification.md]]: the letters, the questions of each, and The exit test.
  - [[02-wiki/03-sales-enablement/01-context/01-sales-process/discovery-framework.md]]: the layers of depth and the bridge between each, and the Post-discovery checklist.
  - [[02-wiki/03-sales-enablement/01-context/02-scripts/discovery-call.md]]: the questions of the script, in order.
- **demo**: [[02-wiki/03-sales-enablement/01-context/05-collaterals/sales-deck-outline.md]]: the slides and the job of each.
- **proposal and negotiation**: [[02-wiki/03-sales-enablement/01-context/01-sales-process/closing.md]]: the six blocks and Price timing; [[02-wiki/03-sales-enablement/01-context/04-commercial/discount-rules.md]]: what each discount is exchanged for.
- **every stage**: [[02-wiki/03-sales-enablement/01-context/01-sales-process/posture.md]]: the Anti-rules; [[02-wiki/03-sales-enablement/01-context/01-sales-process/objection-handling.md]]: the seven steps, for each objection the buyer raised.

A stage with no pages above: the review says at the top that the brain holds no method page for that stage, and grades only what every stage carries, the posture and the objections. A page still a skeleton, or a script section still a placeholder: the checklist keeps what the page does hold, and the review names the page as the one that would sharpen it. Log what was opened and what was empty.

### Stop 3, letter by letter, or block by block

At discovery, for each letter of the framework the qualification page names:

- **What was learned**, quoted in the buyer's words with its timestamp. Nothing learned is written as nothing.
- **How deep it went**, on the scale the pages give: the layer of the discovery framework the answer reached, and whether the exit test of that letter passed. A page that gives no scale: what was asked and what was answered, and no score of any kind.

At a demo, a proposal or a negotiation, for each slide or block the stage's page names: what the seller did there, quoted with its timestamp, and what the page says it has to get, met or not. No letter is graded at these stages. A stage with no method page skips this stop, and the review says so.

### Stop 4, the script and the posture

- **Asked**: each question of the checklist the seller asked, in substance, with its timestamp.
- **Skipped**: each one that never came, in the checklist's order.
- **Posture**: each anti-rule the seller broke, with the timestamp, and each objection with the steps run and the steps missed.

### Stop 5, two moments and one habit

- **Two moments worth replaying**, each with its timestamp, what happened, and what the method says to do there: the moment the call went deepest, and the moment the depth was lost. With a summary only, each moment names its section instead.
- **One habit for the next call**: the single change that closes the biggest gap of stop 3, said as an action, citing the page it comes from.

### Stop 6, write and report

Write the outcome file, then say in chat the path, the stage, the letters or blocks that failed and the habit.

## Output

`12-workspace/01-workstreams/gtm/03-pipeline/{slug}/call-review-{YYYY-MM-DD}.md`, dated with the call, beside the precall brief and the recap of the same deal:

    ---
    status: emergent
    scope: personal
    description: "Call review, {Account}, YYYY-MM-DD"
    last-reviewed: YYYY-MM-DD
    tags: [sales, pipeline]
    related: []
    ---

    # Call review, {Account}, YYYY-MM-DD
    Seller: {Name}. Source: {transcript path or summary path}. Stage: {stage}, read from {summary, CRM or the call}.

    ## Letter by letter        at discovery; at a later stage, ## Block by block
    | Letter | What was learned, in their words | Depth | Exit test |
    | Block | What the seller did, in their words | What the page asks | Met |

    ## Script, asked and skipped
    ## Posture and objections
    ## Talk share
    ## Two moments to replay
    ## One habit for the next call
    ## Provenance
    the pages opened, the pages found empty, what the transcript lacked

**STOP record**, in chat and as a dated row `YYYY-MM-DD | account | reason` under `## STOP records` of [[.claude/skills/call-review/memory.md]]:

- `no call`: no transcript and no summary.
- `ambiguous call`: two calls match, both named.
- `not a sales call`: nobody from a buyer's side on it.
- `duplicate`: the review of this call already exists.

## References

- The letters, their questions and the exit test: [[02-wiki/03-sales-enablement/01-context/01-sales-process/qualification.md]]
- The layers of depth and the bridges: [[02-wiki/03-sales-enablement/01-context/01-sales-process/discovery-framework.md]]
- The script of the first call: [[02-wiki/03-sales-enablement/01-context/02-scripts/discovery-call.md]]
- The deal stages, and the stage of a call with no summary: [[02-wiki/04-revenue-operations/01-context/01-data-model/deal-record.md]]
- The demo: [[02-wiki/03-sales-enablement/01-context/05-collaterals/sales-deck-outline.md]]
- The proposal and the negotiation: [[02-wiki/03-sales-enablement/01-context/01-sales-process/closing.md]], [[02-wiki/03-sales-enablement/01-context/04-commercial/discount-rules.md]]
- Who the seller is in the room, and the anti-rules: [[02-wiki/03-sales-enablement/01-context/01-sales-process/posture.md]]
- The seven steps of an objection: [[02-wiki/03-sales-enablement/01-context/01-sales-process/objection-handling.md]]
- The talk share, counted by script: [scripts/talk-share.py](scripts/talk-share.py)
- The Notetaker role and the transcript rules: [[.claude/tools/connections.md]]
- Memory, learnings and STOP records: [[.claude/skills/call-review/memory.md]]
