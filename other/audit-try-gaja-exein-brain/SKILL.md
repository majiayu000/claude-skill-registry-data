---
name: audit
description: "Read what the company's own systems hold, read only, in three variants resolved at stop 0. crm reads a HubSpot CRM through a read-only key: the scope proposed from its schema and confirmed, the records extracted into a snapshot outside the repository, then by script the data quality, the starting numbers, the cohort tables, the CRM analysis source, the KPI file and the audit report, every number recomputed by a fresh subagent. data-model reads how the CRM is built, fields, option sets, pipelines, stages, lifecycle stages, into the data model, the three record pages and the awareness stages. sends reads a mailbox export and the LinkedIn archive for the messages the team sent that got a reply, written as sent into our best emails and DMs. Not for: testing claims on closed deals (win-loss), any write to the CRM (sync, variant crm), entity pages (sync, variant entity), the LinkedIn contacts (list-build), a deal export with no key (ingest, then win-loss)."
when_to_use: "'fai l'audit del CRM', 'analizza il nostro CRM', 'leggi il CRM e dammi i numeri di partenza', 'quanto sono puliti i dati del CRM', 'scrivi il data model dal CRM', 'che campi e che stage ha il CRM', 'trova le nostre email migliori', 'quali DM hanno avuto risposta', '/audit'. Fires at C2 and C3 of the your-crm ticket once the CRM key is in the environment, at N3 of the your-contacts-and-outreach ticket once an export is in 09-sources/raw/, and at each later review. Not a trigger: 'il nostro ICP regge sui deal chiusi?' (win-loss), 'aggiorna il CRM' (sync)."
goal: "What the company's own systems hold, read once and read only, landed in its declared home with every number and every list from a script."
outcome: "resolved at stop 0 by the variant: crm writes 09-sources/research/{date}-{crm}-crm-analysis.md, 10-data/kpis/{date}-crm-baseline.md and 05-projects/complete-your-brain/03-artifacts/{date}-crm-audit-report.md · data-model writes 02-wiki/04-revenue-operations/01-context/01-data-model/data-model.md, company-record.md, contact-record.md and deal-record.md, and 02-wiki/04-revenue-operations/01-context/02-scoring/awareness-stages.md or its question in 05-projects/complete-your-brain/02-tickets/06-your-answers.md · sends writes 02-wiki/02-demand-generation/01-context/03-outbound/our-best-emails.md and our-best-dms.md. Or a STOP record in .claude/skills/audit/memory.md"
inputs:
  required: [source]
  recommended: [scope-confirmation, client-slug, earlier-scope-json, snapshot, team-addresses]
tier: shared
validation: verifiable
status: draft
mcps_used: []
feeds_into: [win-loss, brain-fill, slack]
version: 3
last_updated: 2026-12-02
model: sonnet
---

# audit, what the company's own systems hold, read once

Three sources the company already owns, each read without changing it: the CRM's records, the CRM's structure, and the messages the team sent. The `source` a run needs is the CRM key for `crm` and `data-model`, a mailbox export or the LinkedIn archive for `sends`. Every number and every list the skill hands on is computed by a script in `.claude/skills/audit/scripts/`, Python standard library, run from the brain's root.

## How it works

### Stop 0, memory, then the variant

Read [[.claude/skills/audit/memory.md]] first: the run ledger says which scope the last CRM read used and what its number check found, and the STOP records say what stopped a run before.

| Variant | The run | File |
|---|---|---|
| `crm` | the CRM's records read once through a read-only key: scope, extraction, data quality, starting numbers, the CRM analysis source, the KPI file and the audit report | [[.claude/skills/audit/variants/crm.md]] |
| `data-model` | how the CRM is built, read through the same key: objects, fields and option sets, pipelines and stages, lifecycle stages, written into the data model, the three records and the awareness stages | [[.claude/skills/audit/variants/data-model.md]] |
| `sends` | the messages the team sent that got a reply, read from the mailbox export and the LinkedIn archive, written into our best emails and DMs | [[.claude/skills/audit/variants/sends.md]] |

**The variant is resolved once, here**, from what the request names and what arrived. Numbers, data quality or an audit report: `crm`. The objects, fields, stages or record pages of the CRM: `data-model`. Sent emails, DMs, an `.mbox` or the LinkedIn archive in `09-sources/raw/`: `sends`. A request for both CRM variants runs `crm` first and `data-model` after it, on the same day folder. Two variants fit and nothing in the request decides: `STOP: variant unresolved`, naming both and the question that settles it. Open only the variant's file.

**The CRM**, for `crm` and `data-model`. [[.claude/skills/audit/scripts/hs.py]] is the one adapter, and HubSpot is the only CRM the API route reads. Any other CRM is `STOP: connector unsupported`, naming it, before any script runs.

**The key never enters a file, a command line or the chat.** [[.claude/skills/audit/scripts/hs.py]] reads it from the variable `token_env` names, `CRM_API_KEY` by default as [[.env.example]] declares it, else from the macOS Keychain item `keychain_service` names. Export it into the shell from `.env` (`set -a; . ./.env; set +a`) and never echo it. A run that finds neither: `STOP: no key`, naming the variable, never a value.

### What every variant keeps

- **Read only.** Nothing is written into a CRM or a mailbox. The CRM receives read requests only, the batch reads included, which are `POST` requests that read. A write to the CRM is `sync`, variant `crm`.
- **What is read stays out of git.** The CRM snapshot and its schema, `derived/` and the output of the sends reader live under `~/Desktop/{client_slug}-data/`, outside the repository, and an export dropped into `09-sources/raw/` is read only once git ignores it. Only what a variant declares as its output enters the brain.
- **No personal contact data reaches a page**: no private email, no phone, the business identity only, [[.claude/rules/security-baseline.md]] section 3. The scripts drop or redact it before a page is written.
- **Every count is a script's.** A number written into the brain is copied from a script's output, never typed or edited by hand.
- **Ground on every page written in `02-wiki/`**, by [[.claude/rules/knowledge-format.md]] section 4, each claim born `trust: candidate`, our readings marked `[HYPOTHESIS]`.

## Output

The home is resolved at stop 0 by the variant:

| Variant | Declared home |
|---|---|
| `crm` | `09-sources/research/{date}-{crm}-crm-analysis.md` with its row in [[09-sources/research/register.md]], `10-data/kpis/{date}-crm-baseline.md`, `05-projects/complete-your-brain/03-artifacts/{date}-crm-audit-report.md`, all three by the same run, `{date}` the snapshot date |
| `data-model` | [[02-wiki/04-revenue-operations/01-context/01-data-model/data-model.md]], [[02-wiki/04-revenue-operations/01-context/01-data-model/company-record.md]], [[02-wiki/04-revenue-operations/01-context/01-data-model/contact-record.md]], [[02-wiki/04-revenue-operations/01-context/01-data-model/deal-record.md]], [[02-wiki/04-revenue-operations/01-context/02-scoring/awareness-stages.md]], and the questions the schema cannot answer in [[05-projects/complete-your-brain/02-tickets/06-your-answers.md]] |
| `sends` | [[02-wiki/02-demand-generation/01-context/03-outbound/our-best-emails.md]], [[02-wiki/02-demand-generation/01-context/03-outbound/our-best-dms.md]], and the row of each export in [[09-sources/raw/processing-log.md]] |

Each run writes its [[log.md]] line and commits its bundle through [[.claude/hooks/git-bundle.sh]], as its variant's last stop says.

**STOP record**, in chat and as a dated row `YYYY-MM-DD | variant | reason` under `## STOP records` of [[.claude/skills/audit/memory.md]]:

- `STOP: variant unresolved`: two variants fit, both named with the question that settles it.
- `STOP: connector unsupported`, `crm` and `data-model`: the CRM is not HubSpot, until its adapter exists beside [[.claude/skills/audit/scripts/hs.py]].
- `STOP: no key`, `crm` and `data-model`: the variable `token_env` names is empty and no Keychain item answers.
- `STOP: scope not confirmed`, `crm`: the operator has not confirmed the scope, an unanswered choice between two pipelines included. Nothing is extracted.
- `STOP: analysis exists`, `crm`: the CRM analysis of this snapshot date is already in the brain and no new run was asked.
- `STOP: pages already written`, `data-model`: a page no longer carries its guidance block and no correction was asked. Nothing is overwritten.
- `STOP: no export`, `sends`: no `.mbox` and no LinkedIn archive at the root of `09-sources/raw/`.
- `STOP: export not ignored`, `sends`: the export would enter git. The record names the file and the `.gitignore` line it needs.
- `STOP: sent mail only`, `sends`: the mailbox export holds no message the team received, so no reply can be read.
- `STOP: no reply`, `sends`: nothing the team sent got a reply from its recipient. The pages keep their guidance.

## References

- This skill's memory: [[.claude/skills/audit/memory.md]]
- The three variants: [[.claude/skills/audit/variants/crm.md]], [[.claude/skills/audit/variants/data-model.md]], [[.claude/skills/audit/variants/sends.md]]
- What a CRM's numbers show that its fields do not say: [[.claude/skills/audit/schemas/crm-patterns.md]]
- The number-check brief: [[.claude/skills/audit/prompts/number-check.md]]
- The scope and its keys: [[.claude/skills/audit/scripts/scope.py]]
- The one CRM adapter: [[.claude/skills/audit/scripts/hs.py]]
- The scripts of `crm`: [[.claude/skills/audit/scripts/schema.py]], [[.claude/skills/audit/scripts/extract.py]], [[.claude/skills/audit/scripts/crmprofile.py]], [[.claude/skills/audit/scripts/baseline.py]], [[.claude/skills/audit/scripts/winloss.py]], [[.claude/skills/audit/scripts/people.py]], [[.claude/skills/audit/scripts/tables.py]], [[.claude/skills/audit/scripts/report.py]], [[.claude/skills/audit/scripts/kpis.py]]
- The digest of `data-model`: [[.claude/skills/audit/scripts/datamodel.py]]
- The reader of `sends`: [[.claude/skills/audit/scripts/sends.py]]
- The page rules the two page-writing variants follow: [[.claude/skills/brain-fill/SKILL.md]]
- Where the source lands, and its register: [[09-sources/CLAUDE.md]], [[09-sources/research/register.md]]
- Where the KPI file lands: [[10-data/CLAUDE.md]]
- The reader of the tables: [[.claude/skills/win-loss/SKILL.md]]
