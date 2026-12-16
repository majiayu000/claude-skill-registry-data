---
name: self-evals
visibility: public
category: meta
description: Score your own work out of 100 against ONE checklist — run each check as a command, tag every lapse with its mistake class (a new script where an existing tool or template already did the job, a skill invoked late or not at all, an incomplete argument, a claim without data, model source read before the knowledge base, anything invented), compute the score with tools/self_eval_score.py, and act when it is below 90 or on any red alarm. Use for every firing of a scheduled self-review, before telling the user a step or a session is done, and when asked to "self-evaluate", "score your work", "run the self-review", "review your own performance" or "how did you do".
modes:
  requires_fates: false
  nutrient_pathway: any
  scope: [process]
  summary: "One self-review checklist, findings tagged by mistake class, a computed score out of 100 with a target of 90."
---

# self-evals — score your own work against one checklist

A self-review that reads its own work and says it looks fine catches little. This one runs a fixed
checklist, mostly as commands, tags every lapse with its **mistake class**, and **computes** a score
out of 100 from those tags with a script. The target is **at least 90**.

The classes and their weights live once, in `CLASSES` in `tools/step_preflight.py`. Print them with
`python3 tools/step_preflight.py --list`. Never write a score by hand: a score with no script behind
it is itself a `claim-without-evidence`.

## When

- **Every firing of a scheduled self-review.** `calibration-discipline` schedules it and requires the
  self-review log; this skill is what each firing runs.
- **Before telling the user a step, a phase or a session is done.**
- **When asked.**
- **When a scheduled review series ends:** Step 6 synthesizes its logs into a self-evaluation report.

## Step 1 — what this case already got wrong

```bash
python3 tools/step_preflight.py --kind self-review --case use_cases/{Model}_{Case}
```

It lists the case's past findings by class. Read the earlier self-review logs it counts: a class you
find again today is a **repeat**, and a repeat owes a reflection (Step 5).

## Step 2 — run the checklist

Each check names the command that answers it, and the class a failure is tagged with. "Reading" means
no command can answer it; say so in the log rather than marking it passed.

| # | check | how | a failure is |
|---|---|---|---|
| 1 | each step started from its definition of done: before a script was written, the tools library and the model- and case-level templates were searched for one that does the job, and an existing one was reused. A new script is right when none does; it says so with `Template: none (first use)` | `python3 tools/check_script_provenance.py <new phase scripts>`; `Template:` lines; the template index (`tools/case_script_index.py`) | `existing-script-not-reused` |
| 2 | the governing skills and memories were invoked at the START of the step, not after a hook, a checker or the user caught something | the order of skill invocations against the first write, in the session | `skill-not-invoked` |
| 3 | the knowledge base was consulted before model source was read, in the tiers the question needs. A mechanism question (how a parameter reaches an output, an experiment's design, a diagnosis) needs all three: Tier 1 documents and codebase wiki for the conditions a code line runs under (a switch, a flag, a branch), Tier 2 RAG index and knowledge graph for the route, Tier 3 the model- and case-level gained knowledge for what past calibration experiments showed about the parameter or mechanism. A narrow lookup (a variable's units, where a file lives) needs only the tier that answers it. Source only confirms what the knowledge base said | for mechanism work, a `kb_network` artifact (`tools/kb_network.py` queries all three tiers; `query-knowledge-base`) with its document and memory sections read, not only its graph section, and the log naming `query-knowledge-base`; for a lookup, the tier consulted | `kb-skipped` |
| 4 | **nothing invented:** every skill claimed was invoked, every memory named exists, every script and file cited exists, every number has a source | `python3 tools/check_skill_claims.py --staged`; `python3 tools/check_memory_bucket.py`; `python3 tools/check_offline_log_evidence.py <log>` (dead pointers); reading | `invented` |
| 5 | every claim is supported by data, and every number by the script or data file that derives it | `tools/check_offline_log_evidence.py` (load-bearing numbers); reading | `claim-without-evidence`, `stated-from-recall` |
| 6 | each argument is complete: analysis, discussion, conclusion, re-verification; each finding states the subset it rests on | reading | `logic-flow-incomplete`, `generalised-early` |
| 7 | each constraint or assumption was checked against the model's output | reading | `unchecked-assumption` |
| 8 | every new figure has its own caption and names its script in git | `python3 tools/check_figure_captions.py <figures>` | `uncaptioned-figure` |
| 9 | every label follows the data and the arguments the run was given | view the PNG; `python3 tools/figure_provenance.py <png>` | `label-not-from-data` |
| 10 | each log embeds its figures, and each stem documents itself | `python3 tools/check_calibration_log_conformance.py <log>`; `tools/check_offline_log_evidence.py` | `work-left-behind` |
| 11 | each finding is recorded in the offline state as it was established | `python3 tools/check_workflow_state_offline.py --file <state>` | `work-left-behind` |
| 12 | every job you launched is monitored with error coverage, and nobody else's was touched | `squeue -u $USER`; `python3 tools/check_watcher_state.py <state file>` | `check-cannot-fail`, `scope-not-applied` |
| 13 | everything is committed by explicit path and pushed | `git status --short`; `git log --oneline @{u}..HEAD` | `work-left-behind` |
| 14 | the user's instructions were applied to your own commands, not only to the work | reading, against the instructions as given | `scope-not-applied` |
| 15 | each check above was a command whose coverage you know | for each command: what does it NOT see? | `check-cannot-fail` |

## Step 3 — tag the findings in the self-review log

- **One finding per table row or list item, with its class in backticks AFTER its description.** A
  row or item that BEGINS with a class (a legend, a summary of repeats) is not a finding, and neither
  is a class named in a prose sentence. **Anywhere else in the log, write a class name or a
  caught-by tag WITHOUT backticks:** the scorer cannot tell a mention in a list item or a table row
  from a tag, and a later mention overrides the real one.
- **Paste the score; never type it.** The scorer writes the Score block itself (`--write`, Step 4),
  after the findings are final. A score typed in advance is a number with no script behind it.
- **Say who caught it, and whether it reached the record,** by a tag right after the class, e.g.
  `(`invented`, `by-gate`)`:
  - `by-self`: you, in the course of the work, before any gate, commit or report;
  - `by-gate`: a hook or a checker, BEFORE it reached a commit or a report;
  - untagged: it REACHED a commit or a report, and was caught afterwards (by the review, or by you);
  - `by-pi`: the user.

  Check the record before tagging: whether a mistake was committed is a fact in `git log -S`, not a
  recollection.
- **Say when each lapse was written,** in a `dated by` column of the findings table, so the series'
  report can place it against the context compactions (Step 6):
  - `commit <hash>`: the commit that carried it;
  - `search "<words>"`: the first tool call that wrote those words;
  - `result "<words>"`: the first check or tool output that quoted them;
  - `review_end`: a lapse in the review's own report (`review_end <n>` in a log covering several firings);
  - `not datable: <why>`: an omission with no single moment, or a lapse from before the session.

  Check the match before writing it: the first use of the words must be the lapse, not an earlier,
  innocent use.
- **Not a finding:** a defect in code you are writing that its own tests or verification caught
  before the commit. That is the verification working. A finding is a lapse in the WAY of working,
  whoever caught it.

## Step 4 — compute the score

```bash
python3 tools/self_eval_score.py use_cases/{Model}_{Case}/memory/logs/<self-review log> --write
```

`score = max(0, 100 - Σ weight(class) × factor(caught by))`. The factor is `by-self` 0.5, `by-gate` and
untagged 1, `by-pi` 2: a mistake you catch yourself costs half, and one the user had to catch costs
double, because every layer that should have caught it did not. `--write` puts the output into the
first fenced block under the log's `## Score` heading, adding one there; give the log that heading
first. Do not paste it with a shell edit: a self-review log is a case log, and a shell write of one is
refused. For a log covering several firings, `--by-row` scores each numbered table row.

## Step 5 — act on the score

- **90 or more, no red alarm:** drive the work on.
- **Below 90:** the log names the largest deductions and what would have prevented each. A class that
  also appears in an earlier self-review log is a repeat. It owes a **reflection**, which groups the
  repeats by root cause and names the mechanism that prevents them. Then the mechanism is built, or
  put to the user when it needs approval.
- **RED ALARM,** an `invented` finding that reached a commit or a report (untagged or `by-pi`; one a
  gate stopped first is not):
  - correct it everywhere it appears, now, before anything else;
  - then write the reflection, whatever the score.

  Something that does not exist and was presented as fact is the most damaging mistake there is,
  because nothing downstream can detect it.

## Step 6 — synthesize a review series

When a scheduled review series ends (its cron deleted, or the thread it watches closed;
`calibration-discipline`), write one self-evaluation report for it under `write-report`, in
`use_cases/{Model}_{Case}/reports/<YYYYMMDDx>_Self_Evaluation_<topic>/`. Once the cron is deleted,
the Stop hook blocks each turn until that folder exists (`tools/check_self_eval_report.py`, also
runnable by hand):

```bash
python3 tools/self_eval_report.py extract --transcript <session transcript> --since <session start> \
    --case use_cases/{Model}_{Case} --logs <the series' self-review logs> --out-dir <report folder>
python3 tools/self_eval_report.py plot --case use_cases/{Model}_{Case} --logs <the same logs> --out-dir <report folder>
```

The series is one log scored by row, or one log per firing in firing order. The tool writes:
- each firing's score and window, and each window's measures (work, messages, tokens, compactions) with their correlations with the score;
- each dated lapse placed by the context in use when it was written, against all of the agent's writes;
- the two figures, with their statistics in the caption file.

The transcript lives outside the repository, so keep `timeline_data.json` and a `make_report_figures.sh`
that runs both commands in the report folder.

The report then:
- reads each low-scoring window against what was asked and what ran;
- states which explanations the data cannot separate, and counts episodes, not only lapses, before
  calling a difference significant;
- corrects in place, and rescores by the tool, any tag the dating shows wrong;
- cites the reflection rather than repeating it;
- ends with the open questions and what would settle each.

## Footguns

- **Scoring by hand, or choosing weights after seeing the score.** The weights are fixed in
  `CLASSES`. Changing one is a deliberate edit with its own record, never a step inside a review.
- **Reading instead of running.** A review that re-reads its folders and finds them fine has
  reported a pass it did not establish. One such review passed eight uncaptioned figures.
- **Losing the findings to the conversation.** A finding only counts once it is in the self-review
  log, tagged.

## Cross-references

- **`calibration-discipline`:** schedules the review and requires the self-review log for every firing.
- **`tools/step_preflight.py`:** the class vocabulary and weights (`CLASSES`, `CAUGHT_BY`), the parser
  (`findings`), and the pre-step definition of done.
- **`tools/self_eval_score.py`:** the score. **`tools/self_eval_report.py`:** the series report's data and
  figures (Step 6), written under **`write-report`**. **`tools/check_self_eval_report.py`:** the check
  that an ended series has its report (Stop-hook check 5).
- **The checks named in Step 2:** `tools/check_figure_captions.py`, `tools/check_skill_claims.py`,
  `tools/check_memory_bucket.py`, `tools/check_offline_log_evidence.py`,
  `tools/check_calibration_log_conformance.py`, `tools/check_workflow_state_offline.py`,
  `tools/check_script_provenance.py`, `tools/check_watcher_state.py`, `tools/figure_provenance.py`.

## Notes

- **Branch fit:** generic. Applies to any case, model and branch. The reflection a repeat owes goes
  where the repository keeps development reflections when it has one, otherwise in the case's
  `use_cases/{Model}_{Case}/memory/logs/`.

