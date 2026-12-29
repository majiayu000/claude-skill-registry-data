---
name: tri-decide
description: "Decide a hard-to-reverse technical question with Claude, OpenAI Codex and Google Gemini each proposing an approach blind, then cross-examining the others without names. Produces a decision record: options, what each bets on, the open questions that matter, a recommendation and a revisit trigger. You decide. Lets you pick the Codex and Gemini models first. Use when the user says 'tri decide', 'triple decide', 'decide with all three', or faces a choice of datastore, framework, protocol, architecture, or build versus buy."
---

# Tri decide (Claude + Codex + Gemini)

Three models propose an approach to the same problem blind, then question
each other's proposals without knowing whose is whose. The output is a record
for the user to rule on, never a verdict.

**Agreement is not evidence here.** A design question has no ground truth,
and three models trained on overlapping text saying "use Postgres" is one
opinion sampled three times. When they agree, ask what all three are missing.
When they differ, that is the product: it shows where the user's judgement is
needed. Never score options with numbers; the precision would be invented.

## Before step 0: read the shared files

Only this file is loaded for you. `<shared dir>` is the absolute path of
`<this skill's base directory>/../../crosscheck-shared`; write it out in full in every
command, because commands run from the target repo. If
`../../crosscheck-shared/gate.md` is missing, stop: the install is incomplete (README,
"Install"). Read these in full now; their rules are part of this skill:

- `<shared dir>/gate.md`
- `<shared dir>/options.md`
- `<shared dir>/run.md`
- `<shared dir>/codex.md`
- `<shared dir>/gemini.md`
- `<shared dir>/egress.md`

Installed as a plugin, the other skills named here are
`/crosscheck:<name>`; as plain copies, `/<name>`.

## 0. Is this worth three models?

Do the gate check (gate.md). Then take the first line that fits, and say
which one out loud:

1. **It rests on an unchecked claim** about what a platform, vendor or
   subsystem can do. Check it now, before any brief: the vendor's own docs
   (never memory), the code, the real data shape, read-only. An app having a
   feature does not mean its API does. Then start this list again. Many
   questions dissolve here. If it cannot be checked, tell the user and stop,
   or go on with it written in the brief as an open assumption.
2. **Hard to reverse:** a data shape, a queue or message contract, a public
   API, vendor lock-in, a migration, anything other repos build on. Do every
   step.
3. **Medium:** undone within a sprint, but touches revenue, a data shape or
   more than one repo. Skip step 4 and say so.
4. **Cheap to reverse:** say so and stop. Pick one and move.

For 2 and 3: preflight, then the menu or the stated choices (options.md).

## 1. The brief

Make the run folder (run.md) and record `<repo root>`. Write one brief,
`<run folder>/brief.src.md`, the same for all three: different briefs create
false disagreement. First line `# <title>`. Then: the decision as a scoped
question; hard constraints (stack, team, time, what was tried and why it
failed); pointers into the code; what "this worked" looks like in six months.
A brief without constraints gets three blog posts back.

If it needs revenue, customer counts or customer quotes, list the exact
figures and quotes and get one yes from the user before anything is sent
(egress.md). Record `<base>` (`git -C "<repo root>" rev-parse HEAD`); with no
repo, or a tree the user wants judged with its uncommitted edits, leave the
last two arguments out here and in the check, and say so in the record. Then
freeze and scan it:

```bash
bash "<shared dir>/bin/freeze.sh" "<run folder>/brief.src.md" "<run folder>/brief.md" "<repo root>" "<base>" && bash "<shared dir>/bin/scan.sh" "<run folder>/brief.md"
```

## 2. Blind proposals, in parallel

`<prompts>` is `<shared dir>/prompts`. Fill `gemini-read-preamble.md` with the
brief's path as `gemini.head.md`.

| `<name>` | Parts for `join.sh` | Receipt | `--verdict` |
|---|---|---|---|
| `codex` | `<prompts>/decide-propose.md` `@brief.md` | none | `PROPOSED` |
| `gemini` | `gemini.head.md` `<prompts>/decide-propose.md` | `brief.md`, prefix `READ: ` | `PROPOSED` |

Launch both from `<repo root>` (run.md; with no repository, from two empty
directories in the run folder); Gemini also gets
`--read "<run folder>/brief.md"`. Then write Claude's own proposal, answering
the same prompt, to `<run folder>/private/claude.md` before opening theirs, from
the brief and the repository alone (egress.md, "Equal evidence").
Afterwards run
`freeze.sh --check "<run folder>/brief.md" "<repo root>" "<base>"`.

## 3. Find the questions that matter

For each real difference, write the **crux**: the factual question that would
settle it. Answer the cheap ones with the tools at hand (vendor docs, a
read-only query, a code search, usage data). A crux nobody can answer is a
finding: the decision rests on something unknown. Carry it forward.

## 4. Cross-examination, one round

For each outside leg write `x-codex.src.md` and `x-gemini.src.md` in the run
folder. First line `# <title>, cross-examination`. Then, under these headings:
THE BRIEF; YOUR ORIGINAL PROPOSAL (that leg's own: each call starts fresh);
APPROACH A and APPROACH B (the other two, with every hint of who wrote them
removed); FACTS VERIFIED SINCE (step 3; a new first-party figure needs its own
yes, egress.md). With only
two proposers there is only an APPROACH A: say so in the file. Freeze each to
`x-codex.md` and `x-gemini.md`, and scan them. Fill the Gemini preamble with
that path as `x-gemini.head.md`.

| `<name>` | Parts | Receipt | `--verdict` |
|---|---|---|---|
| `x-codex` | `<prompts>/decide-crossexam.md` `@x-codex.md` | none | `CHANGED\|UNCHANGED` |
| `x-gemini` | `x-gemini.head.md` `<prompts>/decide-crossexam.md` | `x-gemini.md`, prefix `READ: ` | `CHANGED\|UNCHANGED` |

Gemini also gets `--read "<run folder>/x-gemini.md"`.

Claude does the same against the other two, in
`<run folder>/private/x-claude.md`, before opening the replies. One round,
then stop: there is nothing to converge on, and a second round only drifts.

## 5. The decision record

Run the gate check again. Write the record in the run folder:

1. The decision and its class from step 0.
2. The options: approach, what it bets on, its worst downside in the
   proposer's own words.
3. Where they agreed, marked as an unexamined default, and what all of them
   may be missing.
4. The cruxes: settled (evidence and source) and open (what would settle
   them).
5. Who changed their mind in step 4, and over what.
6. A recommendation, saying which option is Claude's. Check that one hardest:
   Claude wrote it and ran the comparison.
7. The first step: the smallest thing to do now that would show the bet is
   wrong, before the expensive part starts.
8. A revisit trigger: something observable ("a second customer asks for X"),
   never only a date.
9. The models and efforts used, and any leg missing or retried.

Show it to the user and ask for their ruling and where to save it: the
repo's own place for decision records if it has one. Add their choice and
reasons, save it there, and do not commit it unless asked.

## 6. Close

Clean up (run.md), and write the run-log line if there is a log. If this
leads to a build, /tri-plan is next, then /tri-review.

**A leg missing after its retry:** go on with two, call it a two-model
decision, and say that two proposers have no tiebreaker. **Facts from step 3
are checked by Claude alone:** when several public ones carry the decision,
run /tri-research on them; re-derive internal ones by a second route.
