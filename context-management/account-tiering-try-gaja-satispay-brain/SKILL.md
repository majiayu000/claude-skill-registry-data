---
name: account-tiering
description: "Tier every account by fit and engagement: cross the Account Score icp-qualifier wrote, cut by the account-scoring bands, with the awareness stage of the newest engagement-tracker run, place each account on the matrix of the account-tiering page by script, show what moved tier since the previous run and which reading moved it, and hand the changed tiers to sync, variant crm, after the operator's ok. A killed account carries no tier and an unscored one goes back to icp-qualifier. With no scored engagement run, engagement is read by the page's own fallback: a trigger signal inside its window, or a reply, a meeting, an inbound or a referral. Not for: computing the fit score (icp-qualifier), counting the touches (engagement-tracker), what each tier gets (the account-prioritization page, read with query), a CRM write on its own (sync)."
when_to_use: "'account tiering', 'dammi i tier degli account', 'ritiera gli account', 'quali sono i miei tier 1', 'chi e' passato di tier', 'su quali account mi concentro questa settimana', 'aggiorna i tier nel CRM', '/account-tiering'. Fires after icp-qualifier has scored a list, after each engagement-tracker run, and on the weekly cadence of the desk rhythm."
goal: "Every account in scope with its tier, the two readings behind it, and what moved."
outcome: "12-workspace/01-workstreams/gtm/02-prospecting/{YYYY-MM-DD}-tiering.md, then the changed tiers handed to sync variant crm after the operator's ok, or a STOP-record in .claude/skills/account-tiering/memory.md"
inputs:
  required: [accounts, fit-scores]
  recommended: [engagement-run, previous-tiering, crm-access]
tier: shared
validation: verifiable
status: draft
mcps_used: [crm]
feeds_into: [sync/crm]
version: 1
last_updated: 2026-11-22
model: sonnet
---

# account-tiering, how much selling time each account gets

Reads two readings other skills already made, the fit score and the engagement stage, and crosses them on the matrix the account-tiering page defines. It computes neither reading and it moves neither: it places, reports and hands the tier on.

## How it works

### Stop 0, memory and the previous run

- Read [[.claude/skills/account-tiering/memory.md]] first: its learnings patch the stops below.
- Find the newest `{YYYY-MM-DD}-tiering.md` in `12-workspace/01-workstreams/gtm/02-prospecting/`. It is the baseline the moves are read against; with none, every account is `new`.
- A file dated today already exists: say so and ask whether to reuse it or run again, `STOP: already run today` until the operator answers.

### Stop 1, the matrix and its cuts

Open [[02-wiki/04-revenue-operations/01-context/02-scoring/account-tiering.md]] and copy into `cuts.json`, in the shape of [[.claude/skills/account-tiering/schemas/inputs.md]]: the fit score at and above which fit is high, the stages that make engagement high, the tier in each of the four cells and their order. Every value is the page's.

The page carries no matrix: the run sorts the accounts by fit, then engagement, assigns no tier, and its last line names the page.

### Stop 2, the fit, read and never recomputed

Open [[02-wiki/04-revenue-operations/01-context/02-scoring/account-scoring.md]] for the bands and the provisional rule. Then, per account in scope, in this order of what the operator gave: a list in `12-workspace/01-workstreams/gtm/02-prospecting/lists/`, a CRM view or owner, or every CRM company with an owner.

- **The score**: the Account Score field, its slug read from the judgment fields of [[02-wiki/04-revenue-operations/01-context/01-data-model/company-record.md]], or the score column of the list. A score the record marks provisional stays labelled.
- **The verdict**: the list's verdict column, or the newest `[decision]` row of the entity page under `03-entities/org/{slug}/`. `kill` and `outside` carry no tier, [[01-foundations/02-audience/01-icp/exclusion-rules.md]].
- No list, no view and no CRM: `STOP: no accounts`. Not one account in scope carries a score: `STOP: no fit score`, and the route is `icp-qualifier` on the same list. Some unscored: they are listed apart with that route.
- Up to 200 accounts per run; past that, `STOP: blast radius` with the count.

### Stop 3, the engagement

The newest `{YYYY-MM-DD}-engagement.md` beside the tiering files, written by `engagement-tracker`:

| What it holds | Reading per account | Basis |
|---|---|---|
| a `scored` run | its stage, cut by the stages the page calls high | `stage` |
| a `ranked` run, or no run | the page's fallback: high when somebody at the account replied, took a meeting, wrote in or came by referral, from the run's touches from their side or the CRM's activities | `touch` |
| either, plus a trigger signal | high when a signal of [[02-wiki/02-demand-generation/01-context/02-signals/signal-taxonomy.md]] fired inside its window, from the CRM's signal fields | `signal` |

- The newest run is older than seven days: the report header says so with its date, and the chat offers to run `engagement-tracker` first.
- No reading of any kind for an account: engagement is low and its basis is `none`, never guessed.

### Stop 4, the placement, by script

Write `accounts.csv` (domain, name, verdict, fit score, fit state, engagement reading, basis), then:

    python3 .claude/skills/account-tiering/scripts/tiering.py --accounts accounts.csv --cuts cuts.json --today <YYYY-MM-DD> [--previous <last tiering file>] [--payload payload.json]

The script cuts each reading, places the cell, sorts by tier and score, says which reading moved an account since the previous file, and lists the accounts left untiered with their route. Its placements are never redone by hand. Exit 2: its words verbatim, and the input it names is fixed before a rerun.

### Stop 5, the report

Write `12-workspace/01-workstreams/gtm/02-prospecting/{YYYY-MM-DD}-tiering.md`:

1. A header: the date, the accounts in scope, the engagement run read and its date, the share of scores still provisional.
2. The script's body, unchanged.
3. One line pointing at what each tier gets, [[02-wiki/02-demand-generation/01-context/01-motion/account-prioritization.md]], never restated.
4. When engagement came from the fallback for every account, the last line names the page that would sharpen it: `Engagement reads the fallback until 02-wiki/04-revenue-operations/01-context/02-scoring/awareness-stages.md carries its thresholds and points.`

Then print in chat the moves and the Tier 1 accounts, with the path.

### Stop 6, the tiers to the CRM, after the ok

Show in chat the accounts whose tier changed, before and after, and the Tier field with the option each tier takes, read from [[02-wiki/04-revenue-operations/01-context/01-data-model/company-record.md]]. No Tier field found: no payload, and the report names that page.

WAIT for the ok. Then hand `payload.json` to `sync`, variant `crm`, one company per item, the tier and nothing else: the fit score and the stage belong to the skills that made them. No ok: the CRM is untouched, `STOP: no ok`.

## Output

Declared home: `12-workspace/01-workstreams/gtm/02-prospecting/{YYYY-MM-DD}-tiering.md`, dated because each run is read against the one before it. The CRM receives only the tiers the operator approved, through `sync`.

**STOP record**, printed in chat and written as a dated row `YYYY-MM-DD | scope | reason` under `## STOP records` of [[.claude/skills/account-tiering/memory.md]]:

- `STOP: already run today`: a file for today exists and the operator has not chosen to reuse or rerun.
- `STOP: no accounts`: no list, no view, no CRM.
- `STOP: no fit score`: no account in scope carries an Account Score; run `icp-qualifier` first.
- `STOP: blast radius`: more than 200 accounts, with the count.
- `STOP: no ok`: the tier changes were shown and not approved; the report stands and the CRM is untouched.

## References

- The matrix, the two cuts, the fallback and what a tier may never do: [[02-wiki/04-revenue-operations/01-context/02-scoring/account-tiering.md]]
- The fit score, its bands and the provisional rule: [[02-wiki/04-revenue-operations/01-context/02-scoring/account-scoring.md]]
- The stages engagement-tracker places accounts on: [[02-wiki/04-revenue-operations/01-context/02-scoring/awareness-stages.md]]
- The signal windows of the fallback: [[02-wiki/02-demand-generation/01-context/02-signals/signal-taxonomy.md]]
- The gate a tier never overrides: [[01-foundations/02-audience/01-icp/exclusion-rules.md]]
- The Account Score and Tier fields: [[02-wiki/04-revenue-operations/01-context/01-data-model/company-record.md]]
- What each tier gets: [[02-wiki/02-demand-generation/01-context/01-motion/account-prioritization.md]]
- The inputs of the script, column by column: [[.claude/skills/account-tiering/schemas/inputs.md]]
- The placement: [scripts/tiering.py](scripts/tiering.py)
- The only writer of the CRM: [[.claude/skills/sync/SKILL.md]]
- Memory, learnings and STOP records: [[.claude/skills/account-tiering/memory.md]]
