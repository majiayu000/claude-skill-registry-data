---
name: churn-prevent
description: "Build the save plan for one customer at risk: the risk signals read with their date and source (calls, tickets, usage, a champion who left, silence, delivery blocked), the hypothesis of the cause marked as ours, the save plan with dated actions and an owner each, the dates by script, and the message to the executive sponsor drafted in chat and never sent, all filed in the customer's folder in 04-customers/ after the operator's ok. Not for: scanning the whole base for renewals and risk (renewal-radar), the brief before a booked call (research/meeting-prep), writing the CRM or the entity page (sync)."
when_to_use: "'Acme sta per andarsene, cosa facciamo?', 'prepara un piano per salvare questo cliente', 'questo cliente e' a rischio churn', 'il champion di Acme se n'e' andato', 'Acme non risponde da settimane', 'scrivi allo sponsor di Acme', 'save plan per Acme', '/churn-prevent'."
goal: "One customer at risk gets a cause we can test, a dated save plan with owners, and a message to its sponsor ready for the operator's ok."
outcome: "04-customers/{slug}/implementation/research/{YYYY-MM-DD}-churn-prevent.md, with the plan's actions under ## Open of 04-customers/{slug}/management/latest.md and one line in its history.md. Or a STOP record in .claude/skills/churn-prevent/memory.md"
audience: customer-facing
inputs:
  required: [customer]
  recommended: [renewal-date, sponsor, call-summaries, usage, tickets]
tier: shared
validation: outcome-anchored
status: draft
mcps_used: [crm, notetaker, mail, calendar, enrichment-provider]
feeds_into: [sync, update]
version: 1
last_updated: 2026-11-22
model: sonnet
---

# churn-prevent, the save plan for one customer at risk

One customer. The signals are read with their source, the cause is a hypothesis of ours until the customer confirms it, every action carries a date and an owner, and the message to the sponsor waits in chat for the operator. Nothing is sent.

## How it works

### Stop 0, memory and the customer

1. Read [[.claude/skills/churn-prevent/memory.md]]: its learnings patch the stops below.
2. **Resolve the customer** to one slug, through the anchors of [[03-entities/CLAUDE.md]], then its folder `04-customers/{slug}/`.
   - No customer named: STOP `no customer`, ask which one.
   - A name matching two customers: STOP `ambiguous customer`, list both and ask.
   - No folder and no customer status in the CRM: STOP `not a customer`. A prospect going quiet is a deal, not a churn.
3. **A plan already open**: a `*-churn-prevent.md` in its `implementation/research/` dated in the last 14 days. STOP `plan exists` with its path, unless the operator asks for a new one; then the new one names the old.

### Stop 1, what they bought and what the brain says about churn

- The customer folder, as [[04-customers/CLAUDE.md]] and [[04-customers/_TEMPLATE/README.md]] shape it: `governance/charter.md` (scope, success criteria, end date, notice, value), `management/latest.md` (where delivery stands, `## Open`), `management/history.md` (`[deviation]` rows).
- The entity page, `03-entities/org/{slug}/`: § State, `history.md`, `org-chart.md`.
- The customer success pages, read when written: `churn-signals.md` in `02-wiki/05-customer-success/01-context/02-health/` (what precedes a loss, which signal is decisive), `renewal.md` in `02-wiki/05-customer-success/01-context/03-renewal/` (when the conversation opens, how it is won). Their folder READMEs, [[02-wiki/05-customer-success/01-context/02-health/README.md]] and [[02-wiki/05-customer-success/01-context/03-renewal/README.md]], say whether they exist.
- **Those pages still empty**: the default signals and plan shape below apply, the plan is marked `generic`, and it ends, in chat and in the file, on the line naming the pages.

### Stop 2, the risk signals, each with its date and source

| Signal | Where it is read |
|---|---|
| a statement of doubt, a competitor named, a budget cut, a reorganisation | the call summaries of the last 120 days in `09-sources/call-summaries/` for the account, else the Notetaker |
| a champion or sponsor who left | `org-chart.md`, the `[signal]` rows, the Enrichment provider's job change when connected |
| silence | the CRM's last interaction, the newest dated row of the entity `history.md`, meetings cancelled in the Calendar, emails unanswered in the Mail |
| value not landed | the charter's success criteria against `latest.md` and the `[milestone]` rows |
| delivery blocked | the blockers of `latest.md`, the `[deviation]` rows |
| usage down, tickets up | the product and support tools when [[.claude/tools/connections.md]] lists them, else `[UNAVAILABLE]` |

A source that does not answer is named, never read as a clean signal.

### Stop 3, compaction

Several sources meet here, so the brief is written before any reasoning: one row per signal, `signal | date | source | weight`, the weight read the way [[.claude/rules/knowledge-format.md]] section 4 bands it (observed by us 0.9, said by them 0.75, second-hand 0.55). Log what was opened and what was skipped. The stops below work from this table only.

### Stop 4, the cause, marked as ours

One cause, two at most, each written `[HYPOTHESIS]`, with the signals it rests on and the one fact that would disprove it. Read against what they bought: the charter's success criteria not met, a champion gap, a price or budget change, a product gap, a competitor, an owner change on our side. A cause no signal supports is not written.

### Stop 5, the save plan, dated by script

Three to six actions. Each: what, who owns it (the operator, someone named on the team, the sponsor), by when, the signal it answers, what done looks like. The default shape when the renewal page is empty:

1. the sponsor conversation, within 5 working days
2. a champion re-established when the old one left: the replacement mapped and met
3. a value review against the charter's success criteria, 30 days before the notice deadline
4. each blocker of `latest.md` closed, with its date
5. the renewal decision, by the notice deadline

The dates come from the script, never from mental arithmetic:

    python3 .claude/skills/churn-prevent/scripts/plan_dates.py --end <end> --notice <days> --last-touch <date> \
      sponsor-call=+5wd new-champion=+10wd value-review=notice-30 renewal-decision=notice-0

A date already past prints as today with `late`: the plan says so. No end date anywhere: the plan says `/` for the end-anchored actions and the end date goes under Gaps.

### Stop 6, the message to the sponsor, in chat only

To the executive sponsor named in the charter or `org-chart.md`; when that person left, to the one who replaced them, named as new. In the customer's language and the team's voice, [[02-wiki/01-product-marketing/01-context/03-brand/brand-guidelines.md]] and the desk voice file `12-workspace/01-workstreams/gtm/01-knowledge/voice.md` when present.

- Under 120 words: the outcome they bought, what we see at the level the evidence carries, one meeting proposed on a date from stop 5.
- Never the hypothesis stated as fact, never an internal label (risk, churn, save plan), never a fact below 0.9 unless verified first, as `audience: customer-facing` requires.
- Run the banned formulas of [[.claude/rules/banned-formulas.md]] on it before showing it.

It is shown in chat and never sent, and no draft is created in the Mail.

### Stop 7, the ok, then the writes

Show the signals, the cause, the plan and the message, then ask for the ok. WAIT. On the ok:

1. Write the file in Output, the message as approved inside it.
2. Add each action, with its date and owner, under `## Open` of `management/latest.md`, and one dated line in `management/history.md`: `YYYY-MM-DD | [decision] save plan opened, <the cause in five words> -> <the file>`.
3. A durable fact the run found and the entity page lacks (the champion who left) goes to `history.md` through [[.claude/skills/sync/SKILL.md]], variant `entity`. A field to change in the CRM goes through `sync`, variant `crm`, only on its own ok.
4. The operator's first action becomes a todo through [[.claude/skills/update/SKILL.md]], variant `todo`, when the operator wants it there.

No ok: nothing is written, STOP `no ok`.

## Output

Declared home: `04-customers/{slug}/implementation/research/{YYYY-MM-DD}-churn-prevent.md`. The customer door puts working analyses in `implementation/research/`; the plan is internal, so it stays out of `governance/` and `management/plan/`, which the client reads.

```markdown
---
status: emergent
scope: company
description: "Save plan for <customer>, YYYY-MM-DD"
last-reviewed: YYYY-MM-DD
tags: [customer-success, plan]
related: []
---

# Save plan, <customer>, YYYY-MM-DD

**Contract:** ends <date>, notice by <date>, value <value>. **Definitions:** churn and renewal pages filled | generic. **Sources:** <each answered or [UNAVAILABLE]>.

## Signals
| Signal | Date | Source | Weight |

## Cause
[HYPOTHESIS] <the cause>. Rests on: <signals>. Disproved by: <fact>.

## Plan
| Action | Owner | Due | Answers | Done when |

## Message to the sponsor
<as approved, with the date of the ok. Not sent by this skill>

## Gaps
<what could not be read, what would change the plan>

## Opened
<each file opened, each source skipped and why>
```

A generic run ends on one line: `Sharper with: churn-signals.md and renewal.md in 02-wiki/05-customer-success/01-context/`.

**STOP record**, a dated row `YYYY-MM-DD | customer | reason` under `## STOP records` of the memory, printed in chat too:

- `no customer`: no customer named.
- `ambiguous customer`: the name matches more than one customer.
- `not a customer`: no customer folder and no customer status in the CRM.
- `plan exists`: a plan younger than 14 days is open, its path named.
- `no ok`: the operator did not approve; nothing written.

## References

- Memory, learnings and STOP records: [[.claude/skills/churn-prevent/memory.md]]
- The plan's dates: [[.claude/skills/churn-prevent/scripts/plan_dates.py]]
- The customer folder and its files: [[04-customers/CLAUDE.md]], [[04-customers/_TEMPLATE/README.md]]
- Entity pages, anchors and the timeline: [[03-entities/CLAUDE.md]]
- The churn signals page, when written: [[02-wiki/05-customer-success/01-context/02-health/README.md]]
- The renewal page, when written: [[02-wiki/05-customer-success/01-context/03-renewal/README.md]]
- The weight bands and the hypothesis mark: [[.claude/rules/knowledge-format.md]]
- The voice of the message: [[02-wiki/01-product-marketing/01-context/03-brand/brand-guidelines.md]]
- The banned formulas: [[.claude/rules/banned-formulas.md]]
- The tools by role: [[.claude/tools/connections.md]]
- The writer of the entity page and the CRM: [[.claude/skills/sync/SKILL.md]]
- A todo: [[.claude/skills/update/SKILL.md]]
- The whole base scanned: [[.claude/skills/renewal-radar/SKILL.md]]
