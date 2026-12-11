---
name: customer-handoff
description: "Hand a won deal to delivery: write the customer charter in 04-customers/{slug}/governance/charter.md that churn-prevent and renewal-radar read, the terms (start, end, notice, value, owner, executive sponsor), the scope and what is excluded, the success criteria, the stakeholders by business identity, the ramp and the commitments, from the won deal's record, the signed terms, the proposal, the call summaries and the entity pages, with the dates by script and a privacy check; open the folder's README, latest.md with the kickoff actions and the risks, and history.md at the signature. Hands the CRM status to sync (crm) and the entity rows to sync (entity), never writing either. Not for: the proposal before the signature (proposal-builder), why the deal was won (win-loss), a customer at risk (churn-prevent), the renewals across the base (renewal-radar)."
when_to_use: "'abbiamo chiuso X, fai l'handoff', 'X ha firmato', 'passa X al delivery', 'prepara il charter del cliente', 'handoff al customer success', 'apri la cartella cliente di X', 'onboarding del nuovo cliente X', 'closed won X', '/customer-handoff'. Fires when a deal reaches the won stage in the CRM or the operator says it signed."
goal: "A won deal reaches delivery with its terms, success criteria and stakeholders in the one charter every later customer skill reads, and nothing promised is lost between sales and delivery."
outcome: "04-customers/{slug}/governance/charter.md after the operator's ok, with the folder's README.md, management/latest.md and management/history.md opened beside it; the CRM status and the entity rows handed to sync (variants crm and entity). Or a STOP record in .claude/skills/customer-handoff/memory.md"
audience: customer-facing
inputs:
  required: [deal]
  recommended: [signed-terms, proposal, call-summaries, crm-deal, start-date]
tier: shared
validation: verifiable
status: draft
mcps_used: [crm, notetaker]
feeds_into: [sync, churn-prevent, renewal-radar]
version: 1
last_updated: 2026-12-02
model: sonnet
---

# customer-handoff, a won deal into the customer folder

One won deal in, its charter out: what they bought, until when, what success means to them, who is who, what we promised. It is the file the customer skills read after the signature, so its terms keep the labels they read. Terms come from what was signed; what was only said on a call is confirmed before it enters, because the client reads this file.

## How it works

### Stop 0, memory, the deal and the folder

1. Read [[.claude/skills/customer-handoff/memory.md]]: its learnings patch the stops below.
2. **Resolve the account** to one slug, through the anchors of [[03-entities/CLAUDE.md]]. No account named: `STOP: no deal`, ask which one. A name matching two accounts: `STOP: ambiguous deal`, both named.
3. **Won**, read in this order: the CRM deal at the won stage of the stage table in [[02-wiki/04-revenue-operations/01-context/01-data-model/deal-record.md]]; an `[outcome]` row of the signature in the entity `history.md`; the operator saying it signed. None of the three: `STOP: not won`, asking whether it signed. A deal still being worked is next-move's, its proposal proposal-builder's.
4. **A charter already there**, `04-customers/{slug}/governance/charter.md`: `STOP: charter exists`, its path named. A new engagement replacing it is the operator's word: then the new charter supersedes it in place, as [[04-customers/CLAUDE.md]] says, and `history.md` records the transition.

### Stop 1, what the deal left, compacted

Open one source at a time, the strongest first:

| Source | What it gives | Weight |
|---|---|---|
| the signed order form or contract, when the operator gives it | start, end or term, notice, renewal, value, billing, scope, special terms | 1.0 |
| the CRM deal, read-only, its fields as [[02-wiki/04-revenue-operations/01-context/01-data-model/company-record.md]] and the deal record name them | value, close date, owner, products | 1.0 |
| the newest `proposal-*.md` in the desk folder `12-workspace/01-workstreams/gtm/03-pipeline/{slug}/` | scope and exclusions, investment, term, timeline, the commitments it states | 1.0 when the operator says it was signed as is, otherwise to verify |
| the call summaries in `09-sources/call-summaries/` whose `account` is the slug, oldest first; the Notetaker for a call with no summary | their goals and success criteria in their words, what we committed, integrations, risks | 0.75 |
| the entity page `03-entities/org/{slug}/`: the page, `history.md`, `org-chart.md` | who is who, the deal's dated events | as each row states |

Then the company pages, each read when written: [[02-wiki/03-sales-enablement/01-context/04-commercial/terms.md]] (the standard term, notice and renewal, defaults for what the signed terms leave out, shown as defaults), [[01-foundations/02-audience/03-archetypes/buying-committee.md]] (the seats to fill), and `client-onboarding.md` and `success-plan.md`, whose folder README [[02-wiki/05-customer-success/01-context/01-onboarding/README.md]] says whether they exist (the ramp, and what a success plan commits to).

Compact everything into a brief before drafting, one row per fact, `fact | value | source | weight`, at most 25 rows. Log each source opened and each skipped. A skeleton or missing page never stops the run: the ramp takes the default of stop 2, and the chat and `latest.md` close on the line naming the pages that would sharpen it.

### Stop 2, the dates, by script

```bash
python3 .claude/skills/customer-handoff/scripts/charter.py dates --start <start> --months <term> --notice <days> \
  kickoff=+5wd first-value=+30d review=+90d
```

`--end <date>` instead of `--months` when the signed terms state the end. The ramp offsets are the onboarding page's when it is written, otherwise the defaults above: a kickoff within five working days of the start, a first value milestone at 30 days, a review against the success criteria at 90 days. Every date of the charter and of `latest.md` is copied from this output. No end anywhere: the charter says `End: not stated in the signed terms`, and getting it is the first item of `## Open`.

### Stop 3, the charter, drafted and checked

The shape is under Output. What enters it:

- **Terms**: from a source at 1.0 only. A term found only on a call or only as a default of the terms page is shown to the operator to verify, and enters only once verified; otherwise it is `not stated` and an item of `## Open`.
- **Success criteria**: what, measured by, the target, by when, from their words on the calls and from the proposal. One said only in words is written in their words and marked in `latest.md` as to make measurable at kickoff, where the client confirms every criterion taken from a call.
- **Stakeholders**: business identity only, the name, the title, the seat in the purchase as the buying committee names it, the side. Never a personal email, a private phone or an address. A seat nobody fills is `/` and an item of `## Open`.
- **Commitments and special terms**: the signed ones with the document they are written in. One said on a call and signed nowhere is a claim of whoever said it, on its date, per the weight rules of [[.claude/rules/knowledge-format.md]] section 4: it enters only when the operator confirms it at the ok, otherwise it goes to `## Open`.
- **Never in the charter**: risks, internal politics, our reading of the deal. The client reads `governance/`, so these go to `latest.md`.

Save the draft to a temporary folder outside the repository and run both checks, then fix and rerun until both exit 0. A personal contact found is removed, and the kind, never the value, is named in chat.

```bash
python3 .claude/skills/customer-handoff/scripts/charter.py check <draft>
python3 .claude/skills/sync/scripts/privacy_check.py <draft>
```

### Stop 4, show, then the ok

Show in chat: the charter draft, each fact to verify with its source, the risks, the kickoff actions with their dates, the hand-offs of stop 6. Ask for the ok, then WAIT. An ok given in the request itself counts, and the draft is still shown. No ok: nothing is written, `STOP: no ok`.

### Stop 5, the writes

1. `04-customers/{slug}/governance/charter.md`, as approved.
2. `04-customers/{slug}/README.md` when missing, the door of [[04-customers/_TEMPLATE/README.md]]: who the client is, the engagement in two lines, the entity page, who reads what.
3. `04-customers/{slug}/management/latest.md`: the last point (the signature, its date), the next step (the kickoff, its date), the blockers, then `## Open` with each kickoff action and its owner and date, each fact to confirm, each criterion to make measurable, each risk to watch with its source.
4. `04-customers/{slug}/management/history.md`, starting at the signature: `YYYY-MM-DD | [milestone] **Signed**, <what they bought, in five words> -> [[04-customers/{slug}/governance/charter.md]]`.
5. Rerun both checks on the charter as written, the privacy check on the other three files, and `python3 .claude/skills/brain-lint/scripts/lint.py --path 04-customers/{slug}`. Fix every hit.

The desk folder `03-pipeline/{slug}/` is read and never moved, and nothing verbatim from it enters the customer folder.

### Stop 6, the hand-offs, each on its own ok

- To [[.claude/skills/sync/SKILL.md]], variant `entity`: the `[outcome]` row of the signature when `history.md` lacks it, § State rewritten to link `04-customers/{slug}/management/latest.md`, and a stakeholder of the charter with no person page, which the notability gate decides.
- To `sync`, variant `crm`: the account status to the customer value of the company record, the deal to the won stage when it is not there, and the contract fields the data model names.

This skill writes neither store: a hand-off not approved is listed in `## Open`.

## Output

**Declared home:** `04-customers/{slug}/governance/charter.md`, the baseline of the engagement per [[04-customers/_TEMPLATE/README.md]]. It is read by the client, by [[.claude/skills/churn-prevent/SKILL.md]] at its stop 1 (scope, success criteria, end, notice, value, the executive sponsor) and by [[.claude/skills/renewal-radar/SKILL.md]] at its stop 1 when the CRM holds no contract field (end, value, notice). The Terms list keeps the labels they read: Start, End, Notice, Value, Owner, Executive sponsor.

```markdown
---
status: emergent
scope: company
description: "<customer>, the engagement terms"
last-reviewed: YYYY-MM-DD
tags: [client, contract]
related: []
---

# Charter, <customer>

## Terms

- Signed: YYYY-MM-DD
- Start: YYYY-MM-DD
- End: YYYY-MM-DD
- Notice: N days before the end, by YYYY-MM-DD
- Renewal: <automatic for N months | by decision>
- Value: <number> per year
- Billing: <frequency>, <currency>
- Owner: <our account owner>
- Executive sponsor: <name>, <title>

## Scope
Included: <...>. Excluded: <...>.

## Success criteria
| Criterion | Measured by | Target | By |

## Stakeholders
| Seat | Name | Title | Side |

## Ramp
| Milestone | Owner | Due |

## Commitments and special terms
| Commitment | Agreed in |

## Definition of done
<when this engagement counts as delivered>
```

The charter declares its ground once, a `ground-default` above the first heading in the format of [[.claude/rules/knowledge-format.md]] section 4: the signed document or the CRM deal as `source`, `weight: 1.0`, `trust: candidate`. A block taken from a call summary carries its own marker with only what differs, that summary as `source` and `weight: 0.75`. Markers are invisible to the client. A generic run ends, in chat and in `latest.md`, on one line: `Sharper with: client-onboarding.md and success-plan.md in 02-wiki/05-customer-success/01-context/01-onboarding/, and terms.md`.

**STOP record**, a dated row `YYYY-MM-DD | account | reason` under `## STOP records` of the memory, printed in chat too:

- `STOP: no deal`: no account named.
- `STOP: ambiguous deal`: the name matches two accounts, both named.
- `STOP: not won`: no won stage, no signature row, and the operator did not say it signed.
- `STOP: charter exists`: the customer folder holds a charter, its path named.
- `STOP: no ok`: the operator did not approve; nothing written.

## References

- Memory, learnings and STOP records: [[.claude/skills/customer-handoff/memory.md]]
- The dates and the charter check, and their tests: [[.claude/skills/customer-handoff/scripts/charter.py]]
- The privacy check: [[.claude/skills/sync/scripts/privacy_check.py]]
- The customer folder, its birth and its shape: [[04-customers/CLAUDE.md]], [[04-customers/_TEMPLATE/README.md]]
- The readers of the charter: [[.claude/skills/churn-prevent/SKILL.md]], [[.claude/skills/renewal-radar/SKILL.md]]
- Entity pages, anchors and the timeline: [[03-entities/CLAUDE.md]]
- The won stage and the CRM fields: [[02-wiki/04-revenue-operations/01-context/01-data-model/deal-record.md]], [[02-wiki/04-revenue-operations/01-context/01-data-model/company-record.md]]
- The standard terms: [[02-wiki/03-sales-enablement/01-context/04-commercial/terms.md]]
- The seats of a purchase: [[01-foundations/02-audience/03-archetypes/buying-committee.md]]
- The onboarding pages, when written: [[02-wiki/05-customer-success/01-context/01-onboarding/README.md]]
- The proposal on the desk: [[.claude/skills/proposal-builder/SKILL.md]]
- The weight bands and the ground marker: [[.claude/rules/knowledge-format.md]]
- The writer of the entity page and the CRM: [[.claude/skills/sync/SKILL.md]]
