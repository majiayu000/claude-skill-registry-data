---
name: icp-qualifier
description: "Qualify a list of companies against the ICP and make it CRM-ready: apply the general exclusions and those of the segment, read the firmographic and technology criteria, assign the segment and a provisional Account Score, and write the Fit Explainer, the one line that says why this company is worth a call. Batch front-of-funnel filter, one verdict per company, shown in chat before anything is written; on the operator's ok the page is born through sync for every company the team will work and the company payload goes to sync for the CRM. Not for: sourcing companies (list-build), the account POV and the diagnosis (research), contacts and angles (enrich-persona), the message (outreach), the CRM or entity write itself (sync), the engagement stage (engagement-tracker) or the Tier (account-tiering)."
when_to_use: "'qualifica questa lista', 'scora questi account', 'questa azienda e' in ICP?', 'passa il gate?', 'rendi questa lista pronta per il CRM', '/icp-qualifier'. Fires on a list handed over by list-build, on a pre-filtered list from a partner, and on a single company. Not a trigger: 'trovami aziende come X' (list-build), 'dammi i tier degli account' (account-tiering)."
goal: "One list in, one verdict, one segment and one reason to call per company."
outcome: "the verdict table in chat; after the operator's ok, 03-entities/org/{slug}/ born through sync variant entity for every in verdict, a [decision] row on 03-entities/org/{slug}/history.md for a refusal only where the page already exists, and the company payload handed to sync variant crm; the source list file enriched with the facts observed. Or a STOP record in .claude/skills/icp-qualifier/memory.md"
inputs:
  required: [companies]
  recommended: [list-file, segment, prior-verdict]
tier: shared
validation: verifiable
status: draft
mcps_used: [crm, enrichment-provider, platform-reader, search, scraper]
feeds_into: [research, account-tiering, sync]
version: 2
last_updated: 2026-11-22
model: sonnet
---

# icp-qualifier, one verdict per company

A list in, a decision per company out. It answers two separate questions and never confuses them: does this company qualify, which the exclusions and the criteria settle, and why would they take the call, which the Fit Explainer says.

## How it works

### Stop 0, memory, the input, what is already known

Read [[.claude/skills/icp-qualifier/memory.md]] first: its learnings patch the stops below.

- **No company in the input**: `STOP: no companies`.
- **More than 50 companies**: `STOP: blast radius`, with the count, and the run asks which 50 go first.
- **A company with no resolvable domain**: `STOP: not qualifiable` for that row, which goes back to `list-build`. The rest of the list runs.

Then each company is matched against `03-entities/org/` by the anchors and in the order of [[03-entities/CLAUDE.md]], then against the CRM.

- **Two pages match one company**, or only the name matches: `STOP: ambiguous company`, naming both, for that row.
- **Already qualified**: a current verdict and no firmographic moved since. That row is skipped, `STOP: already qualified`.

### Stop 1, the gate, read before any tool

1. [[01-foundations/02-audience/01-icp/exclusion-rules.md]]: the General exclusions, and the exclusions of each segment with the question that settles each one.
2. [[01-foundations/02-audience/01-icp/icp.md]]: the Segments, the Firmographic criteria, the Technology criteria and the Edge cases.

Compact both into a lens of at most 10 lines: what kills, what is out, what only a question settles, which segments exist. The later stops work from the lens. No exclusion row filled on the first page: `STOP: no gate`, naming the page, because there is nothing to qualify against.

### Stop 2, enrich, cheapest rung first

| What it settles | First | Fallback |
|---|---|---|
| model, stage, funding, headcount, industry, geography, technology, mail provider | the Enrichment provider, company lookup on the domain: one call returns all of it | the Search provider |
| who works in the function the product serves, and the open roles | the open postings of the same call | the Platform reader on the company page, then the careers page with the Scraper |
| who the investors are | the investor field of the same call | the Search provider |
| what they sell, in their own words | the Scraper on the home page | the Search provider |

One enrichment call answers most of the gate. Never open a browser in a batch pass, and never fire a second surface for a field the first already returned. Each role's vendor is in [[.claude/tools/connections.md]].

### Stop 3, the verdict

| Verdict | When |
|---|---|
| `kill` | a general exclusion fires. Never scored |
| `outside` | a criterion of the ICP falls outside its acceptable range, or a segment exclusion fails on evidence |
| `conversation` | a segment exclusion cannot be settled from outside. It waits for the answer to the question the exclusion page writes for it, obtained by asking, never for a trigger on their side |
| `in` | nothing fires and the criteria sit inside their ranges |

**Absence of evidence is never a failure.** Enrichment sees a fraction of any stack: a tool detected on their website says what runs the website, not what the team works in, and a tool not detected is unknown. Detected is evidence in favour; unknown is carried forward as a question for the call, and never produces an `outside`.

### Stop 4, the segment

The Segments table of [[01-foundations/02-audience/01-icp/icp.md]], its Edge cases read first. A company that straddles two segments takes the one whose language the buyer leads with. The segment goes into its field and never into the prose of another field. A Segments table still empty: the segment is `[UNAVAILABLE]` and the run continues.

### Stop 5, the Account Score

The rows and the bands of [[02-wiki/04-revenue-operations/01-context/02-scoring/account-scoring.md]], with When a row is unread applied as written: a missing observable scores 0 with the gap named, the score is labelled provisional, a company whose size cannot be read is not scored, a `kill` is not scored. A page with no rows yet: the score is `[UNAVAILABLE]` and the run continues. `research`, variant `pre-outreach`, recomputes the score on verified data.

### Stop 6, the Fit Explainer

The one line a person reads before picking up the phone. The rules and the examples are [[.claude/skills/icp-qualifier/worked-examples/fit-explainer.md]], read before writing, every run. The short form: 250 characters at most, no score, no segment label, no internal vocabulary, the observables with their numbers and then one sentence that says why now. A no is written in the same register as a yes.

### Stop 7, show and wait

The verdict table in chat, one row per company: the verdict, the segment, the score marked provisional, the Fit Explainer, and the fact each verdict rests on. Then wait for the operator's ok. An ok given before the table was shown approves nothing. No ok: nothing is handed on, `STOP: not approved`.

### Stop 8, propagate on two legs

On the ok:

**The entity leg.** An `in` is the decision to work the account, the third birth condition of [[03-entities/CLAUDE.md]], so `sync` variant `entity` creates the page, writes the firmographics as `[fact]` rows and appends the `[decision]` row with the verdict and its reason. An `outside`, `conversation` or `kill` gets its `[decision]` row only where a page already exists: forty refusals do not create forty pages, and the CRM holds them.

**The CRM leg.** The company payload goes to `sync` variant `crm`, each slug copied from [[02-wiki/04-revenue-operations/01-context/01-data-model/company-record.md]] and never guessed from a label: the identifiers, the firmographics, the Segment, the Account score and the Fit explainer. A field queried that returned nothing is written `/`; a field never queried stays empty.

**What this skill never writes**: the Tier, which `account-tiering` writes from the matrix of [[02-wiki/04-revenue-operations/01-context/02-scoring/account-tiering.md]] once this run's scores exist, and the engagement stage, which is `engagement-tracker`'s. It sets no default for either.

**The list file.** Each row of the source list gains the facts observed and their date, never the verdict: a row is a fact about the company, a verdict is a judgment that lives in the CRM.

## Output

The verdict table in chat, then, on the operator's ok, `03-entities/org/{slug}/` born through `sync` for every `in`, a `[decision]` row on `03-entities/org/{slug}/history.md` for a refusal where the page exists, and the company payload handed to `sync` for the CRM.

**STOP record**, in chat and as a dated row `YYYY-MM-DD | company or list | reason` under `## STOP records` of [[.claude/skills/icp-qualifier/memory.md]]:

- `no companies`: the input holds no company.
- `blast radius`: more than 50 companies, with the count.
- `not qualifiable`: no resolvable domain; back to `list-build`.
- `ambiguous company`: two pages, or only the name, match; both named.
- `already qualified`: the verdict is current and nothing moved.
- `no gate`: the exclusion page holds no row.
- `not approved`: the table was shown and no ok came; nothing handed on.

## References

- The general and segment exclusions: [[01-foundations/02-audience/01-icp/exclusion-rules.md]]
- The segments, the criteria and the edge cases: [[01-foundations/02-audience/01-icp/icp.md]]
- The rows and the bands of the Account Score: [[02-wiki/04-revenue-operations/01-context/02-scoring/account-scoring.md]]
- The Fit Explainer bar: [[.claude/skills/icp-qualifier/worked-examples/fit-explainer.md]]
- The company fields of the CRM and their slugs: [[02-wiki/04-revenue-operations/01-context/01-data-model/company-record.md]]
- The matrix the Tier is written from: [[02-wiki/04-revenue-operations/01-context/02-scoring/account-tiering.md]]
- The anchors, the matching order and the birth conditions: [[03-entities/CLAUDE.md]]
- The roles of the tools: [[.claude/tools/connections.md]]
- The entity and CRM write: [[.claude/skills/sync/SKILL.md]]
- Memory, learnings and STOP records: [[.claude/skills/icp-qualifier/memory.md]]
