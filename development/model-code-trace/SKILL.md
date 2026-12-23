---
name: model-code-trace
visibility: public
category: model-dev
description: Trace a claim about how a model behaves to that model's source, then confirm it in the run's own output, and record it with the grade of evidence it has. Use whenever a statement about model behaviour is about to go into a log, a diagnosis, a figure caption, a knowledge-store entry or a question to the model's developers — "does the model do X when Y is set", "which value does this routine read", "is this switch ever reset", "is this default really applied", "is this still so upstream". Covers the tree the run was built from, the run's resolved inputs, every writer and reader of the quantity, the order within a step, restart and one-time logic, the guards that route around the code, comparison with upstream, confirmation in output, and the evidence grade. For any onboarded model. DISTINCT from query-knowledge-base (which comes first and finds the route) and phase3-diagnosis (a whole round's diagnosis, which routes a mechanism claim here to confirm it).
modes:
  requires_fates: false
  nutrient_pathway: any
  scope: [analysis, model-dev]
  summary: "Per-claim source trace with an explicit evidence grade (code-read, measured, intervened), for any onboarded model."
---

# model-code-trace — from a claim about the model to evidence for it

A wrong statement about model behaviour usually comes from reading one line of code and stopping. Three kinds recur: a behaviour stated as fixed that holds under one configuration only; a default read from a file that nothing applies; and a defect claimed from the code and withdrawn when a run showed the code does what it should. Each is caught by one more step below. **A claim is only as strong as its weakest step, so the record says which steps were done.**

The knowledge base comes first (`query-knowledge-base`): it finds the route from a parameter to an output and what calibration already learned. This skill is the confirmation that follows, and it is also where the evidence grades are defined.

## Step 0 — name the tree every line number belongs to

- Establish the model and its checkout from the case's config, never from a literal path: `source <the case's site config> && python tools/describe_mode.py`.
- Record the commit before reading: `git -C "$A2MC_MODEL_PATH" rev-parse --short HEAD`.
- **The tree to read is the one the run's binary was built from.** A case's runs are bound to an archived binary, and the checkout's head may have moved since. Read which source a round ran from in the case's `config/calibration_rounds.yaml` and its binary manifest, and read that commit: `git -C "$A2MC_MODEL_PATH" show <commit>:<path>`.
- **Every `file:line` in the record names its commit.** A line number with no commit will be cited later against a different tree.
- **Search with the index, not a filesystem walk:** `git -C "$A2MC_MODEL_PATH" grep -n -i '<term>'`, with `--recurse-submodules` where the model nests one. A recursive search of a shared filesystem is forbidden, and a search that stops at a submodule returns nothing without saying so.

## Step 1 — state the claim precisely, with its configuration

"The model stops doing X after the spin-up" is not a claim. A claim names the switches and inputs it depends on, because a sentence true under one configuration is routinely false under another. Write it as: with these settings, in this routine, this happens.

## Step 2 — read what the run actually used

The inputs the run read, in the run's own folder: its run file, namelist or deck as materialized, the parameter files as written for that case, and the forcing and management files it names. Not the template, not the site config, not a default. Each model's run skill says where these are and how to validate them; a parameter may live in one of several files, and the model's `models/<model>/spec.py` says which.

## Step 3 — find every writer

Search case-insensitively where the language is, and include setter routines and assignments to a component of a derived type. For each writer, note the routine and whether it runs under this configuration.

## Step 4 — find every reader, and classify each

- Is it active under this configuration?
- Does it use the quantity the way the claim assumes: units, per area or per plant, one layer or the column?

List them all before choosing. A quantity can have many readers of which only a few, active here, do what the claim turns on. **Cite the routine, not only the line,** when a configuration selects the branch. A parameter's description and units are not evidence of its use: they can be wrong, and the equation is what counts.

## Step 5 — establish the order within a step

Read the call sequence of the model's driver. The order decides whether a reader sees this step's value or the previous one's, and whether an override runs before or after the thing it overrides.

## Step 6 — check persistence and one-time logic

- Is the variable written to the restart or checkpoint file? One that is not re-initialises at every job start.
- Is it evaluated once and frozen?
- What happens at a resume, where module variables re-initialise?

## Step 7 — check the guards that route around it

"Under this mode the routine is never called" has to be a quoted condition, and that is all it establishes. It does not show that the other mode handles the quantity correctly.

## Step 8 — where a default matters, find what applies it

A value in a defaults file, a template or a table is a default only if code reads it and nothing overrides it. Find the read, and find every later assignment. The run's own inputs (Step 2) and, where the model writes one, its echo of the values it used settle it.

## Step 9 — compare with upstream, without fetching unless asked

When the claim may go to the model's developers, or may already be fixed, read upstream at a pinned commit (`git show <upstream-ref>:<path>`). Do not fetch into a shared checkout on your own initiative; ask. Cite upstream by commit, never by branch. Nothing is sent upstream without the user's approval (`model-evolution`).

## Step 10 — confirm in the run's own output

Pick output fields that would differ if the claim were false, and read them across the boundary in question, over the full record and not one date. If no written field can show it, say so; do not substitute reasoning. Check first that the field was written on the path in question and is finite: missing or non-finite output is a failed run, not evidence. Where the model computes its own balance or residual, read that before reconstructing one from output with assumed constants.

## Step 11 — grade the claim where it is recorded

| Grade | Meaning |
|---|---|
| **code-read** | Steps 0 to 9 |
| **measured** | plus Step 10 |
| **intervened** | a paired or variant run changed only this and the predicted effect followed (`phase5-testing`; for a source change, `model-evolution`'s paired verification) |

**Words kept for a measured or intervened grade,** in a heading, a summary or a table as much as in the body: "verified", "confirmed", "root cause", "ruled out", "refuted", and "likely" or "probable" before "cause". A code-read claim is a hypothesis or a candidate, written with what would decide it.

- **A claim whose deciding run is still queued or running is pending that run,** whatever its grade so far: say which run decides it.
- **A run that cannot test the claim gives no verdict on it.**
- **A mechanism found in diagnosis is not curated knowledge until a test verifies it** (`curate-knowledge`).

## When the trace contradicts an earlier record

In a case's log or report, correct the statement in place. Then find every other record that repeated the claim (logs, captions, the case's knowledge store, the model's curated seed, a skill) with one `git grep` first, and bring the set to the user before changing a skill or curated knowledge.

## Footguns

- Reading the template or the site config as what the run used. The run's own folder is.
- A line number with no commit.
- Reading the checkout's head for a run built from an earlier commit.
- Treating a defaults-file entry as the default without finding what applies it.
- "Under this mode it is not called", stretched into "this mode handles it".
- Recording a code-read claim as "confirmed", heading a hypothesis "likely cause", or writing "ruled out" before the deciding run has reported.
- Carrying one model's fact into another: a name, a unit or a layout shared by two models is not evidence about the second.

## Cross-references

- `query-knowledge-base` — first; its Step 3 sends a mechanism here to confirm.
- `phase3-diagnosis` and `diagnose-forensics` — route a mechanism claim here for the confirmation half.
- `model-evolution` — once a trace shows the code must change, and for anything sent upstream.
- `phase5-testing` — the intervention that lifts a claim from measured to intervened.
- The model's run skill — where a run's resolved inputs and outputs are.

## Notes

- **Branch fit:** the non-CIME line, any onboarded model. The CIME line has a skill of the same name written around ELM and FATES; the steps and the grades are the same, the examples and tools are each line's own.

