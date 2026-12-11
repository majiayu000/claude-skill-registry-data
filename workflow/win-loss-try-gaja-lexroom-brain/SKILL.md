---
name: win-loss
description: "Read the deals that already closed and test the brain against them, in two variants resolved at stop 0. deal reads closed deals one by one, from the CRM or an export, one deal at its close or the last N, and files one read per deal in 06-learning/win-loss/, win-reasons/ or loss-reasons/ by its outcome; cohort reads every closed deal at once from the audit tables. Over ten closed deals or more, both answer six questions in order, which segments actually win, which stage deals die in, what the lost reasons say, how the deal was sourced, which signals in hindsight predicted the outcome, what the transferable criterion is, and give one verdict per claim they tested, never an edit to the page. Not for: processing the call that closed the deal (process-call). Not for mining what buyers SAID (call-mining). Not for building a segment's ICP from the wins (icp-builder). Not for re-weighting the scoring engine, which waits for volume. Not for writing the pages (brain-fill)."
when_to_use: "'fai una win-loss', 'analizza i deal chiusi', 'perche' abbiamo perso questo deal', 'perche' l'abbiamo vinto', 'cosa dicono i nostri deal chiusi', 'quali segmenti vincono davvero', 'testa l'ICP contro la pipeline', 'win-loss sul CRM intero', 'testa le claim sui deal chiusi dell'audit', '/win-loss'. Fires at C4 of the your-crm ticket of the complete-your-brain project the moment a CRM is read or a closed-deal export arrives, at stop 5 of the deal chain when a deal closes, and on the cadence in the desk RHYTHM.md once the brain is running."
goal: "Each closed deal leaves its read, and the claims written from the public web are tested against what actually closed, one verdict each."
outcome: "resolved at stop 0 by the variant: deal writes 06-learning/win-loss/win-reasons/YYYY-MM-DD-{account}.md or 06-learning/win-loss/loss-reasons/YYYY-MM-DD-{account}.md, one per closed deal, dated by its close, and with ten closed deals or more 09-sources/research/{YYYY-MM-DD}-win-loss-deal.md · cohort writes 09-sources/research/{YYYY-MM-DD}-win-loss-cohort.md. Each verdict file with its row in 09-sources/research/register.md. Or a STOP record in chat and in .claude/skills/win-loss/memory.md"
inputs:
  required: [closed-deals]
  recommended: [crm-connection, public-sources-report, deal-record]
tier: shared
validation: verifiable
status: draft
mcps_used: [crm]
feeds_into: [distil/learning, brain-fill, slack]
version: 3
last_updated: 2026-11-22
model: sonnet
---

# win-loss

**The pages written from public sources say what a company says about itself. This skill reads what its market actually did.** Every claim on the ICP, the segments and the signals arrived from a website and carries the weight of a claim. A closed deal is an outcome: one of them leaves a read the learning loop counts, and ten or more are the cheapest evidence a new brain can get against its claims.

## How it works

### Stop 0, memory, then the variant

Read [[.claude/skills/win-loss/memory.md]] first: a field a previous run found missing in this CRM is a gap this run does not rediscover.

| Variant | The run | File |
|---|---|---|
| `deal` | closed deals read one by one, from the CRM or an export: one deal at its close, or the last N | [[.claude/skills/win-loss/variants/deal.md]] |
| `cohort` | every closed deal at once, read from the tables of the `audit` skill, an aggregate run | [[.claude/skills/win-loss/variants/cohort.md]] |

**The variant is resolved ONCE, here**, from what arrived: the tables `derived/tables.json` of an audit make it `cohort`, closed deals pulled or exported make it `deal`. Open only that file. Neither arrived, and the CRM and the export hold no closed deal: `STOP: no closed deals`, the normal state of a company before its first close.

### Stop 1, the verdict per claim, in both variants

Each page the six questions test gets ONE verdict, never a rewrite: **confirmed**, **contradicted** or **untested**. A verdict never edits the page it tested.

- **confirmed**: the corpus agrees. The count behind it raises that claim's weight when `brain-fill` next reads it.
- **contradicted**: the corpus disagrees. Record the claim and what the deals say, with the counts.
- **untested**: the corpus cannot reach it. The commonest verdict on a first run, and a result.

A claim written from the public web and contradicted by closed deals is not automatically wrong. A cohort is one era of one company, and the website may describe where the company is going. The verdict is evidence handed to the operator.

**Under ten closed deals there is no verdict**: `STOP: corpus too small`, with the count. A pattern read off six deals is a story about six deals. The `deal` variant still files the read of each deal it read; the `cohort` variant writes nothing.

### Stop 2, the boundary

**Nothing else is written.** No page is edited, no proposal is filed, no weight is changed. The reads and the verdicts are the output, and `brain-fill` decides what it does with them, at the moment the operator says so. Re-weighting the scoring engine waits for volume, and the threshold is the operator's to set.

## Output

- **One read per closed deal**, `deal` only: `06-learning/win-loss/win-reasons/YYYY-MM-DD-{account}.md` for a win, `06-learning/win-loss/loss-reasons/YYYY-MM-DD-{account}.md` for a loss, dated by the close, `{account}` the slug of `03-entities/org/{slug}/`. The shape is in [[.claude/skills/win-loss/variants/deal.md]] and the kind in [[06-learning/win-loss/README.md]].
- **The verdicts**, ten closed deals or more: `09-sources/research/{YYYY-MM-DD}-win-loss-{variant}.md`, its row in [[09-sources/research/register.md]]. The count line `Confirmed: N. Contradicted: M. Untested: K.` sits under its opening paragraph.

**STOP records**, in chat and as a dated row `YYYY-MM-DD | corpus | reason` under `## STOP records` of [[.claude/skills/win-loss/memory.md]]:

- `STOP: no closed deals` when neither the CRM nor an export holds any.
- `STOP: corpus too small` with the count, when under ten closed deals are reachable: no verdict file.
- `STOP: no outcome field` when won and lost cannot be told apart in what arrived.
- `STOP: ambiguous deal` when the deal named matches two records, or none, and nothing says which.
- `STOP: duplicate read` when the read of this deal already exists in `win-reasons/` or `loss-reasons/`: shown, never written twice.

## References

- This skill's memory: [[.claude/skills/win-loss/memory.md]]
- The two variants: [[.claude/skills/win-loss/variants/deal.md]], [[.claude/skills/win-loss/variants/cohort.md]]
- The kind the reads land in, and how it is counted: [[06-learning/win-loss/README.md]], [[06-learning/CLAUDE.md]]
- Where the verdict file lands and is registered: [[09-sources/CLAUDE.md]], [[09-sources/research/register.md]]
- The input of the cohort variant: [[.claude/skills/audit/SKILL.md]]
- Its twin on the other half of the evidence: [[.claude/skills/call-mining/SKILL.md]]
- The chains it sits in: [[.claude/sops/onboarding-chain.md]], [[.claude/sops/deal-chain.md]]
