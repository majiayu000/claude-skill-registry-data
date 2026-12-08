---
name: ai-edits-review
description: >
  Run the AI edits review phase of the weekly Board Sweep: read what people changed, kept and
  dismissed in Frapp Intelligence's suggestions over the last week (the ai_suggestion_changes
  record on staging and production, codes only), find the suggestions Frapp keeps getting wrong,
  and file or refresh one issue per pattern with the eval case and prompt fix it needs. Use when
  the Board Sweep reaches this phase, or when asked how Frapp is learning from people's edits.
---

# AI edits review (Board Sweep phase 3)

Paul asked on 2026-12-01 how Frapp learns from the changes people make to its suggestions, and
picked two answers: a weekly review that turns them into eval cases and prompt fixes for every
chapter (this phase), and prompts that read their own chapter's recent changes live
([`spec/behavior/ai.md` § Stored AI text](../../../spec/behavior/ai.md#stored-ai-text)). This
phase finds the patterns. It changes no code: each pattern becomes an issue that `/next` builds,
eval case first.

The record and its columns: [`docs/ops/ai-suggestion-changes.md`](../../../docs/ops/ai-suggestion-changes.md).

## Rules

- **Codes only.** Read the `select`s below and nothing else. Never select `words_sealed`, and
  never open sealed words: that is done by hand, on a team member's own machine, by the doc's
  [§ Reading the words](../../../docs/ops/ai-suggestion-changes.md#reading-the-words). The repo is
  public, so no chapter id, member id, suggestion id or name goes into an issue. Counts, kinds,
  field names, verdicts, reasons and minute shifts do.
- **Read-only.** Supabase `execute_sql` with these `select`s, on `frapp-staging`
  (`hnoyzpidbmizhbqaiity`, where Paul's chapter really uses the app) and `frapp-prod`
  (`unttyvyfezddlyafcydh`). Write nothing there.
- **Issues** follow the Board Sweep's shared rules: the [`issue-curator`](../issue-curator/SKILL.md)
  ownership boundary and net-growth budget (this phase files at most 2 net-new issues a run, and
  refreshing an open one comes first), the `triage` label plus `suggestion`, and a visible marker
  line `` `agent-suggestion: v1 fp=ai-edits/<kind>/<source_type>/<signal>` `` where `<signal>` is a
  field name, `dismissed` or `expired`. This phase owns the `ai-edits/` namespace.

## 1. Read

Per kind and source over the last 28 days, with the last 7 apart:

```sql
select kind, source_type, decision, via, reason,
       count(*) as n,
       count(*) filter (where decided_at > now() - interval '7 days') as last_7
from ai_suggestion_changes
where decided_at > now() - interval '28 days'
group by 1, 2, 3, 4, 5
order by 1, 2, 3, 4, 5;
```

Field by field on accepted suggestions, with Frapp's guess apart from what was stored:

```sql
select c.kind, c.source_type, f.key as field,
       coalesce((f.value->>'guessed')::boolean, false) as guessed,
       f.value->>'verdict' as verdict,
       count(*) as n,
       round(avg(abs((f.value->>'delta_minutes')::numeric))) as mean_shift_minutes
from ai_suggestion_changes c, jsonb_each(c.fields) f
where c.decision = 'accepted' and c.decided_at > now() - interval '28 days'
group by 1, 2, 3, 4, 5
order by 1, 2, 3, 4, 5;
```

Rows decided before 2026-12-01's deploy have no `reason` and no `guessed`: a guessed person on
those reads as `added`, and a dismissal as no reason given. Until the reason picker ships (#6500), Ask's and the minutes' cards send no reason, so read their dismissal rate, not their reasons.

## 2. Find the patterns

Judge each kind and source on both environments together. A pattern needs at least 5 decisions
in the 28 days, so one officer's bad night isn't a trend. File or refresh when one of these holds:

| Signal | Threshold |
| --- | --- |
| Dismissed | 40% or more of the decisions, or one reason given for 3 or more |
| Expired untouched | 50% or more: nobody found the suggestion worth deciding |
| A field changed | `changed` or `removed` on 40% or more of the accepts that had the field |
| A guess overridden | `guessed` with `changed` 2 or more times: the card's guess is wrong |
| A field always added | `added` (not guessed) on 60% or more of accepts: the suggestion keeps leaving it out |

A field the card can't edit always reads `kept` (a minutes task's title on the card), so `kept`
there says nothing about quality: read its dismissals instead.

## 3. File or refresh

Search open issues for the marker first. When one is open, edit its body's numbers (one dated
line per week under **Weeks**) and comment nothing. When the pattern has dropped under its
threshold for two weeks running, close it `completed` with the numbers. Otherwise file, within
the budget:

- **Title:** what goes wrong, in a member's words: "Suggested tasks from minutes are dismissed
  more often than kept", "Ask's event cards invite the wrong roles".
- **Body:** the numbers (both environments, 28 days and the last 7), what the signal means, and
  where the suggestion is made:

  | Kind and source | Where it is made |
  | --- | --- |
  | `task` from `meeting` | The minutes drafter's action items (`apps/api/src/domain/utils/minutes-draft.ts`), turned into tasks by `minutes-task-proposals.ts`; the card's guess of who and when is `packages/validation/src/task-suggestion-guess.ts` and `suggestTaskDue` |
  | `task`, `new_event`, `points` from `request` | Ask's agent (`apps/api/src/application/services/ask/agent/ask-agent-prompt.ts`) and the kind's handler (`ai-suggestion-*-kind.ts`) |
  | `event` (this time last year) | `apps/api/src/application/services/last-year-suggestions.service.ts` |

- **Agent brief:** write the eval case first, from the shape of the miss and never its words
  ([`apps/api/test/ai-evals/README.md` § Turning a miss into a case](../../../apps/api/test/ai-evals/README.md#turning-a-miss-into-a-case)),
  see it fail, then change the prompt or rule until it passes without breaking the others. When
  the shape can't be told from codes, the brief asks a team member to open the words by the doc's
  § Reading the words and describe the shape, with invented names.
- **Priority:** propose P2; P1 when Paul's own chapter dismisses more than it keeps on a
  suggestion he has asked about.

## Report

The phase's section of the Board Sweep report: one table, a row per kind and source (decisions,
accepted, dismissed with the top reason, expired, the most-changed field), both environments,
then the issues filed, refreshed and closed. When the record is empty, say so in one line.
