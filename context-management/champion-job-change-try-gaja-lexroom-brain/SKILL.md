---
name: champion-job-change
description: "Find the champions and customer contacts who changed company, and get each move ready to work: read the people to watch (CRM contacts in the champion role, the people of closed-won deals, the contacts of the accounts in 04-customers/), check each one for a new employer through the Enrichment provider or the Search provider, sort them by script into moved, to check, promoted, no change and not found, a move counted only on the new employer read on the person's profile or a second source and never on a different domain alone, and per mover give the new company, its fit handed to icp-qualifier, and a first message drafted from the templates and the persona, shown and never sent; the moves land on the entity pages and in the CRM through sync after the ok. Not for: buying signals on a set of accounts (signal-scan); one signal on one account (research, variant signal); qualifying a list (icp-qualifier); the next touch on a thread already open (outreach)."
when_to_use: "'chi dei nostri champion ha cambiato lavoro?', 'controlla i cambi di lavoro dei contatti dei clienti', 'champion job change', 'i nostri champion si sono spostati?', 'segui i champion nella nuova azienda', 'chi e' andato via dai clienti questo mese?', 'qualcuno dei deal vinti ha cambiato azienda?', '/champion-job-change'. Fires on the champions in the CRM, the people of closed-won deals and the contacts of 04-customers/, on demand or on the cadence the desk declares."
goal: "Every watched person who changed company found, with where they went, whether the new company fits and a first message ready."
outcome: "12-workspace/01-workstreams/gtm/02-prospecting/{YYYY-MM-DD}-job-changes.md beside its evidence {YYYY-MM-DD}-job-changes.csv, plus the moves handed to sync (variants entity and crm) after the operator's ok, or a STOP record in .claude/skills/champion-job-change/memory.md"
inputs:
  required: [people-to-watch]
  recommended: [since-date, sources]
tier: shared
validation: outcome-anchored
status: draft
mcps_used: [crm, enrichment, search]
feeds_into: [icp-qualifier, sync/entity, sync/crm, outreach/signal-led]
version: 1
last_updated: 2026-11-22
model: sonnet
---

# champion-job-change, the people who already bought, at their new company

The people who carried a deal for us, checked for a new employer. A champion who moves has already bought once, and the company they left has lost the person who carried us.

## How it works

### Stop 0, memory and the watchlist

- Read [[.claude/skills/champion-job-change/memory.md]] first: its learnings patch the stops below.
- Build the watchlist from three sources, each person tagged with the one that put them there (`sources` narrows it):

| Source | How it is read |
|---|---|
| champion | the CRM contacts whose buy role is the champion, the field and the value read on [[02-wiki/04-revenue-operations/01-context/01-data-model/contact-record.md]] |
| closed-won | the people on deals in a won stage, the stages read on [[02-wiki/04-revenue-operations/01-context/01-data-model/deal-record.md]] |
| customer | each folder of `04-customers/` names its account; the people on that account's `org-chart.md` in `03-entities/org/` |

- Per person: name, LinkedIn URL (the match key that survives a change of company), last known company, its domain and title. A person in two sources is one row, the first source kept.
- Nobody to watch: `STOP: no one to watch`, naming the sources that answered empty. Today's file already exists: `STOP: already checked`, with its path.
- At most 100 people per run. The Enrichment provider is metered: print the number of lookups before the first, and over 50 wait for the operator's ok.

### Stop 1, check each person

- Read which vendor fills the Enrichment provider and the Search provider in [[.claude/tools/connections.md]], and the web contract in [[.claude/tools/routing.md]].
- Per person, the Enrichment provider first, by LinkedIn URL: current company, its domain, title, start date. Nothing returned, or no Enrichment provider: the Search provider on the name and the last company. An export of the Enrichment provider that the operator names is read in place of the lookups. None of the three: `STOP: no lookup tool`.
- Write each result as one row of `12-workspace/01-workstreams/gtm/02-prospecting/{YYYY-MM-DD}-job-changes.csv` with the columns `name, linkedin, source, old_company, old_domain, old_title, new_company, new_domain, new_title, start_date, source_url, tool, confirmed_by`. `source_url` is the page the new employer was read on, `confirmed_by` a second source that shows it. A field the tool did not return stays empty, never guessed.

### Stop 2, sort, by script

```bash
python3 .claude/skills/champion-job-change/scripts/moves.py 12-workspace/01-workstreams/gtm/02-prospecting/{YYYY-MM-DD}-job-changes.csv --since {since-date}
```

- `moved`, `to check`, `promoted` (same company, new title), `same`, `not found`; a move before `since-date` (default: 30 days ago) is kept and flagged, a move with no source URL is flagged `unsourced` and never written as a fact.
- A different domain alone never marks a move. `moved` needs the new employer named and read on the person's own profile, or shown by a second source; a company or domain change with neither is `to check`, with what would confirm it.
- Each `to check` row is opened on the person's profile, its experience section, or on a second source before Stop 3; what confirms it goes in `confirmed_by` and the script runs again. Still unconfirmed, it stays `to check`, reported as such and never as a move: no draft, no line on the account it left, nothing handed to sync.

### Stop 3, per mover, the work

1. **The new company**: name, domain, one line of what it does from the lookup.
2. **Its fit**: the new companies go to `icp-qualifier` as one list, on the operator's word; its verdict fills the Fit column and is never recomputed here. Not run: `not qualified yet`.
3. **The message**, drafted once per mover, from:
   - [[02-wiki/03-sales-enablement/01-context/02-scripts/referral-ask.md]], the part on a champion who moved;
   - the approach page of the persona their new title holds, routed by [[02-wiki/01-product-marketing/01-context/02-personas/README.md]]: Lead with, what to avoid;
   - [[01-foundations/02-audience/03-archetypes/champion.md]], what moves a champion;
   - [[02-wiki/02-demand-generation/01-context/03-outbound/outreach-guidelines.md]], read against the draft before it is shown.

   The draft opens on what they did with us at the old company and asks about the new one; no product pitch in the first touch. Generic default on skeleton pages: three to four sentences, their move named, what we did together, one question. Shown in chat, never sent: to send it, the operator takes it to `outreach` variant `signal-led`, which runs its gate and logs it.
4. **A promotion** inside a customer or a worked account: one line, the person can now decide; no draft.
5. **The account they left**: when it is a customer, one line naming the risk for its owner: the person who carried us is gone.

Compact what the four pages give into a brief of at most 10 lines before drafting. A page still a skeleton is skipped and logged; the report closes on one line naming it.

### Stop 4, write and show, then wait

- Write the file in the shape under Output, then show the movers, their fit and every draft in chat.
- No Mail tool call sends anything. Wait for the operator's ok before any write below.

### Stop 5, after the ok

Per confirmed mover, handed to `sync`:

- variant `entity`: on the person's page, a `[signal]` row `- YYYY-MM-DD [signal] joined {new company} as {title}. | src: <URL>`; on the account they left, the same event as a `[signal]` row; the cluster move from `people/contacts/` to `people/network/` that [[03-entities/CLAUDE.md]] names, proposed with its readers.
- variant `crm`: the contact's current company and title, the champion history kept in the field the contact record names for it.

## Output

**Declared home:** `12-workspace/01-workstreams/gtm/02-prospecting/{YYYY-MM-DD}-job-changes.md`, dated because checks accumulate, beside the evidence `{YYYY-MM-DD}-job-changes.csv`.

    ---
    status: emergent
    scope: personal
    description: "Job changes of YYYY-MM-DD"
    last-reviewed: YYYY-MM-DD
    tags: [gtm, people]
    related: []
    ---

    # Job changes, YYYY-MM-DD

    Watched N (champions, closed-won, customers), the tool that answered, since-date, pages opened and skipped.

    ## Movers                  the script's table, plus Fit
    ## Per mover
    ### {name}, {old company} to {new company}
    New company, fit, confirmation, the draft marked not sent.
    ## To check                the script's table: what was read, what would confirm it
    ## Promotions
    ## Accounts that lost a champion
    ## No change and not found
    ## Sharpen with            one line per skeleton page, its wiki-link

A run where nobody moved is a result: the file is written with everyone under No change.

**STOP record**, printed in chat and appended as a dated row `YYYY-MM-DD | sources | reason` under `## STOP records` of [[.claude/skills/champion-job-change/memory.md]]:

- `STOP: no one to watch`: the three sources gave nobody, each named.
- `STOP: already checked`: today's file exists, its path named.
- `STOP: no lookup tool`: neither the Enrichment provider nor the Search provider answered.

## References

- Memory, learnings and STOP records: [[.claude/skills/champion-job-change/memory.md]]
- The buy role, the LinkedIn key, the champion history: [[02-wiki/04-revenue-operations/01-context/01-data-model/contact-record.md]]
- The won stages: [[02-wiki/04-revenue-operations/01-context/01-data-model/deal-record.md]]
- The customers: [[04-customers/CLAUDE.md]]
- The pages, the clusters and the move between them: [[03-entities/CLAUDE.md]]
- The vendors: [[.claude/tools/connections.md]]; the web contract: [[.claude/tools/routing.md]]
- The sort: `.claude/skills/champion-job-change/scripts/moves.py`
- What a champion is: [[01-foundations/02-audience/03-archetypes/champion.md]]
- The ask to a champion who moved: [[02-wiki/03-sales-enablement/01-context/02-scripts/referral-ask.md]]
- The persona's approach: [[02-wiki/01-product-marketing/01-context/02-personas/README.md]]
- The rules a draft is read against: [[02-wiki/02-demand-generation/01-context/03-outbound/outreach-guidelines.md]]
- Why a mover is a hot signal: [[02-wiki/02-demand-generation/01-context/02-signals/signal-library.md]]
- The fit: [[.claude/skills/icp-qualifier/SKILL.md]]; the send and its log: [[.claude/skills/outreach/variants/signal-led.md]]
