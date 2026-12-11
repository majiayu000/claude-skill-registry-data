---
name: proposal-builder
description: "Build the commercial proposal, or the answer to an RFP, for one deal: from the team's proposal and statement-of-work templates, the price list, the discount rules, the terms, the offer, the use cases and the proof points, and from what the buyer said on the deal's calls. Their situation in their words, what it costs them, the scope with what is excluded, the investment, the timeline and one next step owned by them. Every discount is checked by script against the discount rules, and one outside them is flagged for approval, never written as agreed. Two variants resolved at stop 0: proposal, and rfp when the buyer sent a tender or a questionnaire. Drafts in chat and never sends; saved to the deal folder on the desk after the operator's ok. Not for: the emails after a call (recap), the next move on the deal (next-move), a sales deck, the signed contract, the CRM write (sync)."
when_to_use: "'fammi la proposta per X', 'prepara la proposta commerciale per X', 'scrivi l'offerta per X', 'rispondi a questo RFP', 'compila il questionario del bando di X', 'prepara il preventivo per X con il 15% di sconto', 'fammi anche il SOW per X', '/proposal-builder'. Fires once the deal reaches the stage where the team sends a proposal, or when a buyer sends an RFP, a tender or a vendor questionnaire. Not a trigger: 'fammi il recap della call' (recap), 'che faccio adesso con X' (next-move)."
goal: "A proposal the buyer recognises themselves in, priced inside the rules, that somebody who was not in the room can read and decide on."
outcome: "the draft in chat; after the operator's ok, 12-workspace/01-workstreams/gtm/03-pipeline/{slug}/proposal-{YYYY-MM-DD}.md, dated with the day it is drafted; on a confirmed send, an [action] row handed to sync variant entity. Or a STOP record in .claude/skills/proposal-builder/memory.md"
inputs:
  required: [deal, call-summary-or-rfp]
  recommended: [discount-asked, sow-needed, crm-deal]
tier: shared
validation: outcome-anchored
status: draft
mcps_used: [crm]
feeds_into: [sync/entity]
version: 1
last_updated: 2026-11-22
model: sonnet
---

# proposal-builder, one deal, one proposal

One deal in, one proposal out, written from what the buyer said and priced from the pages that own the prices. Nothing is sent, and no discount the rules do not allow is written as agreed.

## How it works

### Stop 0, memory, the deal and the variant

- Read [[.claude/skills/proposal-builder/memory.md]] first.
- **The deal**: the account's entity page `03-entities/org/{slug}/{slug}.md` and its deal in the CRM. No deal named: `STOP: no deal`. Two accounts answer to the name: `STOP: ambiguous deal`, naming both.
- **The buyer's words**: at least one call summary, recap or note for the account, or the RFP itself. None: `STOP: no buyer words`, because a proposal with nothing of theirs in it is a brochure.
- **Already drafted**: a `proposal-{YYYY-MM-DD}.md` for this deal today: show it, `STOP: duplicate`. An earlier one: this draft is the next version, and the reply says what changed from it.

| Variant | Fires when |
|---|---|
| `proposal` | the team sends its own proposal after the calls. [[.claude/skills/proposal-builder/variants/proposal.md]] |
| `rfp` | the buyer sent a tender, an RFP or a vendor questionnaire, and its questions set the order. [[.claude/skills/proposal-builder/variants/rfp.md]] |

Open only the variant file resolved.

### Stop 1, what the buyer said

- The call summaries in `09-sources/call-summaries/` whose `account` is this one, newest first, and the recaps and call reviews in `12-workspace/01-workstreams/gtm/03-pipeline/{slug}/`.
- The account's State, `history.md` and `org-chart.md`: who reads the proposal, and who decides without having been in the room.
- The CRM deal: stage, amount, close date, the lines already quoted. With no CRM connected, the deal is read from the entity page and the reply says so.
- The exit test of [[02-wiki/03-sales-enablement/01-context/01-sales-process/qualification.md]]: a missing impact or critical event is flagged at the top of the reply, and the Price timing of [[02-wiki/03-sales-enablement/01-context/01-sales-process/closing.md]] is cited. It is a flag, not a stop.

### Stop 2, the offer and the price, compacted

Open one section of each and write a brief of what this buyer is offered; the draft works from the brief.

- [[01-foundations/03-offer/offerings.md]] and [[01-foundations/03-offer/packaging.md]]: the package that fits, what it excludes, the minimum viable sale.
- [[02-wiki/03-sales-enablement/01-context/04-commercial/pricing.md]]: the list price of each line, the add-ons, the one-off fees.
- [[02-wiki/03-sales-enablement/01-context/04-commercial/terms.md]]: length, billing, payment, renewal, and What a seller may change.
- [[02-wiki/01-product-marketing/01-context/01-messaging/use-cases.md]]: the use case of their segment.
- [[02-wiki/03-sales-enablement/01-context/05-collaterals/proof-points.md]]: the proof from the customer closest to them.

A page still a skeleton: the section it feeds is written from the buyer's words and the CRM deal, any price not on a page is `[PRICE TO CONFIRM]`, and the reply names the page. Log what was opened and what was empty.

### Stop 3, every discount checked

For each line priced below list, read the bands, the floor and the items never discounted from [[02-wiki/03-sales-enablement/01-context/04-commercial/discount-rules.md]], then run:

    python3 .claude/skills/proposal-builder/scripts/discount-check.py --list <list> --offered <price> --band "<max %>=<approver>" [--floor <floor>] [--item <line> --never <item>]

- `inside`: the discount is written, with the approver named in the reply and, from the band, what we get back for it.
- `outside`, `below-floor`, `never` or `no-rules`: the proposal shows the list price, and the discount goes to Approvals pending with the verdict, the approver the band would need, and the exchange that could buy it. It is never written as agreed.

### Stop 4, the statement of work

When the operator asks for it, or the variant's sections promise deliverables: the sections of [[02-wiki/03-sales-enablement/01-context/05-collaterals/sow-template.md]], filled from the scope of stop 2, with Out of scope written.

### Stop 5, draft and check

- Draft in the order the variant file gives, in the language of the buyer's calls.
- Every number attributed: theirs to the call that holds it, ours to the page that holds it. A figure nobody said and no page holds is not written.
- The five questions of Before it goes out of [[02-wiki/03-sales-enablement/01-context/05-collaterals/proposal-template.md]], one line each in the reply.
- The draft is read against [[.claude/rules/banned-formulas.md]].

### Stop 6, show, wait, save

- Show the draft with Approvals pending and the flags of stop 1 above it. Wait for the operator's ok on this text; an ok given before the text was shown approves nothing.
- On the ok, write the outcome file, run `python3 .claude/skills/brain-lint/scripts/lint.py --path <the file>` and fix every hit. Never send it.
- When the operator says it went out: mark it `sent`, and hand `sync` variant `entity` one `[action]` row for the account's `history.md`. Moving the deal stage is the seller's, through `sync` variant `crm`.

## Output

`12-workspace/01-workstreams/gtm/03-pipeline/{slug}/proposal-{YYYY-MM-DD}.md`, beside the recaps of the same deal:

    ---
    status: emergent
    scope: personal
    description: "Proposal to {Account}, YYYY-MM-DD"
    last-reviewed: YYYY-MM-DD
    tags: [sales, pipeline]
    related: []
    ---

    # Proposal, {Account}, YYYY-MM-DD, version N, drafted|sent
    <the sections of the variant, as approved>

    ## Approvals pending
    each discount the rules do not cover: line, list, offered, verdict, approver, exchange

    ## Provenance
    the calls quoted, the pages opened and found empty, each discount-check line

**STOP record**, in chat and as a dated row `YYYY-MM-DD | account | reason` under `## STOP records` of [[.claude/skills/proposal-builder/memory.md]]:

- `no deal`: no deal named.
- `ambiguous deal`: two accounts answer to the name, both named.
- `no buyer words`: no call summary, recap, note or RFP for the deal.
- `duplicate`: today's proposal for this deal exists.
- `not approved`: the operator did not ok the text; nothing saved.
- `not sent`: saved, the send not confirmed; no `[action]` row.

## References

- The two variants: [[.claude/skills/proposal-builder/variants/proposal.md]], [[.claude/skills/proposal-builder/variants/rfp.md]]
- The sections and the five checks: [[02-wiki/03-sales-enablement/01-context/05-collaterals/proposal-template.md]]
- The statement of work: [[02-wiki/03-sales-enablement/01-context/05-collaterals/sow-template.md]]
- The list prices: [[02-wiki/03-sales-enablement/01-context/04-commercial/pricing.md]]
- The bands, the floor, the items never discounted: [[02-wiki/03-sales-enablement/01-context/04-commercial/discount-rules.md]]
- The contract forms: [[02-wiki/03-sales-enablement/01-context/04-commercial/terms.md]]
- The offer and the packages: [[01-foundations/03-offer/offerings.md]], [[01-foundations/03-offer/packaging.md]]
- The use cases and the proof: [[02-wiki/01-product-marketing/01-context/01-messaging/use-cases.md]], [[02-wiki/03-sales-enablement/01-context/05-collaterals/proof-points.md]]
- The exit test and the price timing: [[02-wiki/03-sales-enablement/01-context/01-sales-process/qualification.md]], [[02-wiki/03-sales-enablement/01-context/01-sales-process/closing.md]]
- The discount, checked by script: [scripts/discount-check.py](scripts/discount-check.py)
- The banned formulas: [[.claude/rules/banned-formulas.md]]
- The CRM role: [[.claude/tools/connections.md]]
- Memory, learnings and STOP records: [[.claude/skills/proposal-builder/memory.md]]
