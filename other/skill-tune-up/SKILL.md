---
name: skill-tune-up
description: Reviews one existing agent skill and its evals, then reports a short ranked list of small improvements. Use it whenever the user asks to improve, tune, tighten, review, or audit a skill, make a skill more deterministic or reliable between runs, make its evals cheaper or faster, or check whether its evals test real use, even if they don't say "tune-up". To create a new skill or run a full eval loop, use skill-creator instead.
license: MIT
---

# Skill tune-up

A short review of one existing skill and its evals.
It reports a ranked list of small changes and edits nothing until the user picks from the list, because the user already relies on how the skill behaves today.

## Working style

1. Ask one question before you read anything: "Do you want the report as text in the chat, or as an HTML dashboard file?" Skip the question when the request already names one. Use text when nobody can answer, as in a headless or scheduled run, because text needs no file and no second turn.
2. Find the files. Read the skill's `SKILL.md`, list its `scripts/` and `references/`, and find its evals: an `evals/` folder inside the skill, or a folder named after the skill elsewhere in the repo. Read the repo's `AGENTS.md` or `CLAUDE.md` when it has one, and let its rules for skills and evals win over this skill, because the user already settled them.
3. Count before you judge. Note the lines in `SKILL.md`, the number of evals and assertions, and how many assertions a program grades today. When past run results exist (grades, timing, token counts, a benchmark), read them and cite their numbers. Leave the evals unrun unless the user asks, because a run costs far more than this review.
4. Run the three passes below in order. When the skill has no evals, say so, skip passes 2 and 3, and name the two or three evals most worth writing.
5. Quote the evidence for every finding: the line of the skill, or the name of the eval and its assertion. A finding without a quote is a guess, and the user cannot check it. Open a fixture before you call it clean or large, for the same reason.
6. Report at most five findings per pass, ranked by benefit for the work. For text, fill in the report template below. For HTML, follow **HTML dashboard** below. In both, a row is a change to make: what you checked and found fine goes in one sentence of notes for that pass, so the counts stay true. Then ask which ones to apply.
7. Apply each chosen finding as its own small change, and run the skill's own checks after it, so one bad change is easy to find and undo.

## Pass 1: make the skill more deterministic

A step is deterministic when two runs of it give the same result. Look for these and propose the fix:

| In the skill                                                     | Propose                                                                                     | Why                                                                    |
| ---------------------------------------------------------------- | ------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| Several commands the model types on every run                    | One script the skill ships, with `--help`, structured output, and a nonzero exit on failure | A script runs the same way each time and costs one turn                |
| Prose that restates what a linter, schema, or CLI already checks | Run the tool and cite its rule id                                                           | The tool's verdict never changes between runs                          |
| An output whose shape matters, described in words                | A literal template or one full example to copy                                              | The model copies a template more closely than it follows a description |
| A soft word: "appropriately", "as needed", "consider", "usually" | The condition and the action: "if X, do Y"                                                  | A soft word leaves the decision to chance                              |
| A fact recalled from memory: a version, a flag, an id            | A dated reference file, or the command that looks it up                                     | Memory differs by model and goes out of date                           |
| A choice with several valid answers                              | A named default, and the case that departs from it                                          | Without a default, each run picks its own                              |
| No clear end                                                     | A "done when" list, checked by one validation command                                       | The model stops at the same point every time                           |

## Pass 2: make the evals cheaper and more deterministic

The cost of an eval is turns times context, for the run and again for the grader. Look for these:

| In the evals                                                                       | Propose                                                                    | Why                                                          |
| ---------------------------------------------------------------------------------- | -------------------------------------------------------------------------- | ------------------------------------------------------------ |
| A model grades what a regex, a parsed key, a file test, or an exit code can decide | Move the assertion into a grading script; the model grades only the rest   | A program is free and never flips its verdict                |
| An assertion written as a paraphrase                                               | Rewrite it as the literal a program tests: the key, the value, the heading | A literal needs no interpretation                            |
| An assertion that mixes a check with a judgment                                    | Split it in two                                                            | The program takes the first, the model reads only the second |
| A grader that reads the whole transcript or every output file                      | A script that hands it only the excerpts it needs                          | Grader context is paid on every run                          |
| A fixture larger than the assertions need                                          | Trim it to the smallest input that still fails without the skill           | Every run reads the whole fixture                            |
| A prompt that asks for more output than is graded                                  | Ask for the graded artifact only                                           | Ungraded output is paid for and proves nothing               |
| Several evals that prove the same rule                                             | Keep the cheapest one                                                      | A duplicate adds cost and no signal                          |
| Setup the executor repeats in every run, or a need for network or installs         | A setup script, a vendored fixture, or a stub tool                         | Setup turns add cost and are a source of flaky runs          |
| No record of tokens and time for each run                                          | Record both when each run ends                                             | The next tune-up needs numbers to rank by                    |

When you propose a script, name its file, its inputs, and its output in one line each, so the user can judge its size before anyone writes it.

## Pass 3: find evals that test no real-world use

Ask of each eval: would a real user type this prompt, with this input, and care about this result? Flag an eval when:

- The prompt names the skill, the rule, or the expected answer. It tests reading, and the skill passes without being useful.
- The prompt is a quiz, and the skill exists to do work. Real users bring a task and want a file or a change back.
- The fixture is already clean, or is a toy no project would hold. An input with nothing wrong shows nothing about the skill.
- The assertion checks wording or layout that no user would notice, and leaves the result unchecked.
- The assertion passes without the skill in the recorded runs. The skill adds nothing there.
- The eval exists to cover a line of the skill, and no use case needs it.

For each flagged eval, recommend one of two things. Either write the improved prompt in full, as a real user would say it, with the input it needs. Or recommend removal and say which rule loses its only proof. Prefer the rewrite when the eval is the only one that covers a rule.

## Report template

```markdown
# Tune-up: <skill-name>

Read: SKILL.md (<n> lines), <n> scripts, <n> references, <n> evals with <n> assertions (<n> graded by a program, <n> by a model).

## 1. Determinism

| #   | Where | Change | Why | Size |
| --- | ----- | ------ | --- | ---- |

## 2. Eval cost and determinism

| #   | Where | Change | Why | Size |
| --- | ----- | ------ | --- | ---- |

## 3. Evals with no real-world use case

| #   | Eval | Problem | Rewrite or remove |
| --- | ---- | ------- | ----------------- |

## Do first

The three findings with the most benefit for the least work, by number.
```

Size is S for one edit of a few lines, M for a new script or fixture, and L for a restructure.
Write "None found" in a pass with no findings, because an empty pass is a result too.

## HTML dashboard

The dashboard holds the same findings as the text report, so the script draws the page and you write only the data.

1. Run `scripts/dashboard.py --example` to see the input shape. A finding id is the pass number, a dot, and the row number.
2. Write the findings to `tune-up-<skill-name>.json` in the system temp directory, so the user's repo gains one file and not two.
3. Run `scripts/dashboard.py <that-json> tune-up-<skill-name>.html` from the user's current directory. Exit code 2 names the key to fix; fix the JSON and run it again.
4. Answer in the chat with the path of the HTML file and the "Do first" list only, because the dashboard holds the rest.
