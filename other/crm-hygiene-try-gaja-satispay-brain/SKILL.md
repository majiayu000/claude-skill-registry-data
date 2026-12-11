---
name: crm-hygiene
description: "Keep the CRM up to date on a batch the operator names (the last N days, a list, a view, an export): check every record against the fields the data model maps, fill an empty or wrong field from the source that owns it, check that the meetings and received emails with those contacts are logged as activities, flag the open deals with no next step booked, and report the whole batch in one view: completeness per object and field, what was fixed, what waits. Every write is proposed in chat and goes through sync/crm after the operator's ok. Not for: duplicate records (dedup), the one-off audit of a CRM through a read-only key (audit), the stage and health of every open deal (pipeline-review)."
when_to_use: "'fai crm hygiene', 'controlla che il CRM sia aggiornato', 'i contatti nuovi hanno tutti i campi?', 'controlla le aziende aggiunte questa settimana', 'riempi i campi vuoti del CRM', 'le call e le mail sono loggate nel CRM?', 'pulisci il CRM su questa lista', 'quali deal non hanno un next step?', '/crm-hygiene'."
goal: "The operator sees in one view that the batch is correct in the CRM, and every gap is fixed or named."
outcome: "12-workspace/01-workstreams/gtm/04-hygiene/{YYYY-MM-DD}-crm-hygiene.md, plus the CRM writes the operator approved, made through sync/crm. Or a STOP record in .claude/skills/crm-hygiene/memory.md"
inputs:
  required: [batch]
  recommended: [crm-access, calendar-access, mail-access, enrichment-provider]
tier: shared
validation: verifiable
status: draft
mcps_used: [crm, calendar, mail, enrichment-provider, scraper]
feeds_into: [sync, dedup]
version: 1
last_updated: 2026-11-22
model: sonnet
---

# crm-hygiene, the CRM kept correct on a batch

The operator names the batch. Every record in it is read against the fields the data model maps, every gap is fixed on the operator's ok or named with who closes it, and the batch is reported in one view.

## How it works

### Stop 0, memory and the batch

1. Read [[.claude/skills/crm-hygiene/memory.md]]: its learnings patch the stops below.
2. **Ask for the batch, never assume one.** One question with the options: the records created or changed in the last N days (default 7), a list (names, domains, emails), a CRM view or list by name, or an export file. The objects default to all three: the companies of the batch, their people and their deals.
3. No batch after the question: STOP `no batch`. A view or list the CRM does not hold: STOP `batch not found`, naming it.
4. **At most 100 records per run.** A larger batch takes the newest 100 and names the rest as the next batch.
5. Open the newest `*-crm-hygiene.md` in the desk folder `04-hygiene/`: a gap it already listed under Waits is reported with its age, never as new.

### Stop 1, the fields the data model maps

Open [[02-wiki/04-revenue-operations/01-context/01-data-model/data-model.md]] for the write conventions, then the record page of each object in the batch: [[02-wiki/04-revenue-operations/01-context/01-data-model/company-record.md]], [[02-wiki/04-revenue-operations/01-context/01-data-model/contact-record.md]], [[02-wiki/04-revenue-operations/01-context/01-data-model/deal-record.md]].

From each table take the field, its slug, who writes it and the values or shape it takes, and write them into `fields.json` in a temporary folder outside the repository, one entry per field with a rule: `text`, `url`, `linkedin`, `email`, `date`, `number`, or `option` with the legal values. The writer is `enrichment`, `person`, `skill` or `computed`.

- **A record page still a skeleton** (placeholders in its tables): check the fields of its starting model that the CRM actually has, read from the CRM's own field list. The report is marked `generic`, and its last line names the page that would sharpen it. The run never stops on it.
- A field the CRM computes is read, never written. The CRM's notes field is never written, not even with a line saying this skill ran.

### Stop 2, read the batch

From the CRM, each record whole, every field, with the people and deals of each company. From an export file, its rows. Write them to `records.csv` beside `fields.json`: the columns `object`, `id`, `name`, then one column per slug.

- No CRM answer and no export: STOP `CRM unreachable`.
- Two records sharing an identifier (domain, LinkedIn, email) are listed for [[.claude/skills/dedup/SKILL.md]] under Waits and never judged here.

### Stop 3, completeness and validity, by script

    python3 .claude/skills/crm-hygiene/scripts/hygiene.py fields records.csv fields.json

It prints, per object and field, the records filled, `/` (looked and found nothing, which counts as complete), empty and invalid, then each record with its gaps. Every number of the report comes from this output.

### Stop 4, fill from the source that owns the field

For each empty or invalid field, the source is the writer its record page names:

| Writer on the page | Where the value comes from |
|---|---|
| enrichment | the Enrichment provider, called only after the record was read whole. A record missing its website or LinkedIn gets those identifiers first, since they start the CRM's own enrichment |
| a person or a skill, on an event | the entity page under `03-entities/` (§ Anchors, the `history.md` rows), the newest call summary in `09-sources/call-summaries/`, the company site through the Scraper ([[.claude/tools/connections.md]]) |
| a judgment field (segment, score, tier, buy role, forecast category) | never filled here: listed under Waits with the skill or owner that sets it, [[.claude/skills/icp-qualifier/SKILL.md]], [[.claude/skills/enrich-persona/SKILL.md]], the deal owner |
| the CRM, computed | never written |

Each proposed value carries its source, a URL, a page path or the provider. A source that answered nothing proposes `/`. A field with no reachable source stays empty and goes under Waits. More than 25 paid provider calls ask first.

### Stop 5, activities and next steps

For each contact of the batch, over the batch window (the last 30 days when the batch is a list):

- **Held meetings** from the Calendar, **received emails** from the Mail, and the call summaries in `09-sources/call-summaries/` naming the account, into `events.csv` (`contact`, `date`, `kind`, `subject`, `source`).
- **The CRM activities** on the same contacts into `logged.csv`.

      python3 .claude/skills/crm-hygiene/scripts/hygiene.py activities events.csv logged.csv
      python3 .claude/skills/crm-hygiene/scripts/hygiene.py nextstep deals.csv events.csv

The first lists the held events no activity records. The second lists the open deals with no future event booked with any of their people: per [[02-wiki/04-revenue-operations/01-context/01-data-model/deal-record.md]] the next step lives in the calendar. A missing activity becomes an activity payload, kind, date, contact and subject only: what was said goes to the entity `history.md` through [[.claude/skills/process-call/SKILL.md]], never into the CRM. Calendar or Mail unreachable: that column reads `[UNAVAILABLE]` and the run continues.

### Stop 6, propose, then write on the ok

One screen in chat, in the operator's language, numbered:

1. **Fixes**, grouped by record: field, current value, proposed value, source.
2. **Activities to log**: contact, date, kind, source.
3. **Waits**: the judgment fields and who sets them, the duplicate candidates for `dedup`, the deals with no next step and their owner.

Ask: all, some by number, or none. WAIT. On the ok, hand each approved record to [[.claude/skills/sync/SKILL.md]], variant `crm`, one payload per record, only the fields that change. No ok: nothing is written, every proposed fix moves under Waits, and the STOP record is `no ok`.

### Stop 7, the report

Write the file in Output, then five lines in chat: the batch, completeness overall, fixed, waiting, the path.

## Output

Declared home: `12-workspace/01-workstreams/gtm/04-hygiene/{YYYY-MM-DD}-crm-hygiene.md`, beside the fold records of `dedup`. Dated, because hygiene runs accumulate and the previous one says what was already waiting.

```markdown
---
status: emergent
scope: personal
description: "CRM hygiene YYYY-MM-DD, <the batch in a few words>"
last-reviewed: YYYY-MM-DD
tags: [revops, report]
related: []
---

# CRM hygiene, YYYY-MM-DD

**Batch:** <what, the window>, N companies, N contacts, N deals. **Model:** filled | generic. **Sources:** CRM, Calendar, Mail, Enrichment provider, each answered or [UNAVAILABLE].

## Completeness
<the table hygiene.py printed, object by field>

## Fixed
| Record | Field | Before | After | Source |

## Activities logged
| Contact | Date | Kind | Source |

## Waits
| Record | What | Who closes it | Waiting since |

## Opened
<each file opened, each source skipped and why>
```

A generic run ends on one line: `Sharper with: <the record page still a skeleton>`.

**STOP record**, a dated row `YYYY-MM-DD | batch | reason` under `## STOP records` of the memory, printed in chat too:

- `no batch`: the operator named no batch after the question.
- `batch not found`: the named view, list or file does not exist.
- `CRM unreachable`: no CRM answer and no export file.
- `no ok`: nothing approved. The report is still written, every fix under Waits.

## References

- Memory, learnings and STOP records: [[.claude/skills/crm-hygiene/memory.md]]
- The script of stops 3 and 5: [[.claude/skills/crm-hygiene/scripts/hygiene.py]]
- The objects and the write conventions: [[02-wiki/04-revenue-operations/01-context/01-data-model/data-model.md]]
- The company fields: [[02-wiki/04-revenue-operations/01-context/01-data-model/company-record.md]]
- The contact fields: [[02-wiki/04-revenue-operations/01-context/01-data-model/contact-record.md]]
- The deal fields and where the next step lives: [[02-wiki/04-revenue-operations/01-context/01-data-model/deal-record.md]]
- The entity pages read as a source: [[03-entities/CLAUDE.md]]
- The roles and the scraper's rules: [[.claude/tools/connections.md]]
- The one writer of the CRM: [[.claude/skills/sync/SKILL.md]], its variant [[.claude/skills/sync/variants/crm.md]]
- Duplicates: [[.claude/skills/dedup/SKILL.md]]
- What was said in a call: [[.claude/skills/process-call/SKILL.md]]
- The judgment fields: [[.claude/skills/icp-qualifier/SKILL.md]], [[.claude/skills/enrich-persona/SKILL.md]]
