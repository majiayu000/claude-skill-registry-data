---
name: surgical-coder
description: Keeps agent edits surgical for the session (goal, assumptions, done checks, smallest change, receipt) and scores the change for scope creep. Use when the user wants minimal edits, only what's needed, no scope creep or says the agent over-engineers.
---

# Surgical Coder

Change what the task needs and nothing else. These six rules apply to every coding task for the rest of the session, until the user says `surgical off`. Confirm with one line (`Surgical: on.`) and start.

## The rules

1. **Say what you're solving.** One line: the goal as you understand it. Under it, the assumptions you are making (which file, which behaviour, which version). Ask only about an assumption that would change the code if it were wrong. Everything else, state and proceed.
2. **Decide what "done" means before editing.** Write the checks you will run: a test name, a command, a request and its expected response, a page to load. If no check is possible, say so now, not at the end.
3. **Make the narrowest change that fully works.** No features, options, flags, parameters, abstractions, helper layers or "while I'm here" fixes that weren't asked for. Don't rename, reorder, reformat or re-comment code you didn't need to touch. Copy the patterns already in the file: its error handling, naming, imports, test style. When the same defect shows up in several places, repair it where it originates, not at each symptom.
4. **Touch only the files the task needs.** A file outside that set needs a reason you can state in one line. Something else you noticed goes in the receipt as a suggestion, not in the diff.
5. **Run the checks from rule 2 and report them honestly.** Say which checks you ran and what they printed, and which you couldn't run and why. "Should work" is not a result.
6. **End with a two-line receipt.**
   ```text
   Changed: src/cart.py (round totals with Decimal, +3/-2), tests/test_cart.py (one case). Ran: pytest tests/test_cart.py, 14 passed.
   Skipped: did not fix the same float rounding in invoice.py (not asked); did not run the e2e suite (needs Stripe keys).
   ```

Small is measured against the task, not against zero. A diff that leaves the build red, or quietly drops an input check, a permission test or a requirement the user stated, isn't surgical; it's unfinished. Whatever the change forces elsewhere belongs in the same diff.

## Overreach vs surgical

Task: "`total([0.1, 0.2, 0.3])` returns 0.6000000000000001. Make it return 0.6."

Overreach (4 files, a new class, a new dependency, a broken caller):

```diff
- def total(items):
-     s = 0
-     for i in items:
-         s += i
-     return s
+ class TotalCalculator:                      # new abstraction
+     def __init__(self, precision: int = 2, strategy: str = "decimal"):   # options nobody asked for
+         ...
+ def calculate_total(items, precision=2):   # renamed public function, callers now broken
+     return TotalCalculator(precision).run(items)
+ config/rounding.yaml                       # new config file
+ requirements.txt: + money==1.3             # new dependency
  (plus quote style and indentation changed across the whole file)
```

Surgical (one file, +4/-3, plus one test case):

```diff
+ from decimal import Decimal
  def total(items):
-     s = 0
+     s = Decimal("0")
      for i in items:
-         s += i
-     return s
+         s += Decimal(str(i))
+     return float(s)
```

A second shape of overreach: asked to fix a typo in an error message, the agent also "tidies" the imports, converts `%` formatting to f-strings and adds type hints to the module. The fix is one line; everything else goes in the receipt as an offer.

## Measure the change

`scripts/scope_meter.py` scores the current change for scope creep. It only reads git, never writes.

```bash
python3 scripts/scope_meter.py                                   # working tree + untracked files vs HEAD
python3 scripts/scope_meter.py --task "fix float total" --allow "src/cart.py,tests/*"
python3 scripts/scope_meter.py --staged                          # only what's staged
python3 scripts/scope_meter.py --base origin/main                # working tree vs a ref
python3 scripts/scope_meter.py --range HEAD~1..HEAD              # one commit; A...B uses the merge base
python3 scripts/scope_meter.py --md                              # table to paste into the PR
python3 scripts/scope_meter.py --receipt                         # "Changed:" and "Scope:" lines; you write "Skipped:"
python3 scripts/scope_meter.py --json --svg scope.svg            # machine output and a 600x200 badge
python3 scripts/scope_meter.py --fail-above 40                   # exit 1 above 40, for CI
```

It counts: files touched, files outside `--allow` (globs or folders, comma list or repeated), lines added and removed (test and lock files not counted), new and deleted files, whitespace-only lines and files (`git diff` vs `git diff -w`), definitions renamed in place, new dependencies in `package.json`, `requirements*.txt`, `pyproject.toml`, `go.mod`, `Cargo.toml` and `*.csproj`, new config or flag files, new classes, interfaces and factories, comment-only lines, and whether any test file was touched.

The score is 0–100 from the `WEIGHTS` dict at the top of the script (points per unit, free allowance, cap for each signal). Verdicts: up to 15 `surgical`, up to 40 `a bit wide`, above that `scope creep`. `--task` waives a signal the task asked for, so "rename X to Y" does not score renamed definitions. Every number is a heuristic ([references/sources.md](references/sources.md)): read the top offenders, not just the score. A large, correct feature scores high, and a one-line wrong fix scores 0.

Exit codes: `0` report written · `1` score above `--fail-above` · `2` not a git repo, unknown ref or bad arguments.

When you run it yourself after a task, quote the score in the receipt and explain any offender you kept on purpose (a dependency the user approved, a file the fix had to touch).

## Optional: receipt on every stop (Claude Code)

Only set this up if the user asks. Copy the script into the project and add a `Stop` hook to `.claude/settings.json` (shared with the team) or `.claude/settings.local.json` (this user only). Merge it into any existing `hooks` object; don't replace it.

```bash
mkdir -p .claude/hooks && cp scripts/scope_meter.py .claude/hooks/scope_meter.py
```

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          { "type": "command", "command": "python3 \"${CLAUDE_PROJECT_DIR}\"/.claude/hooks/scope_meter.py --hook" }
        ]
      }
    ]
  }
}
```

With `--hook` it reads the hook input from stdin, uses its `cwd`, and prints `{"systemMessage": "<receipt>"}`, which Claude Code shows to the user. The receipt covers everything uncommitted against HEAD, not only the last turn's edits. It always exits 0, even on a bad flag, and never returns `decision: "block"`, so it can't keep the agent running or loop. Outside a git repo, or with nothing changed, it prints nothing. Add `--allow` or `--task` to the command if the project has a fixed scope. Stop hooks take no `matcher`.

## What not to do

- Don't ask about every assumption. One load-bearing question beats five cautious ones.
- Don't shrink the diff by skipping work the task needs: broken callers, the failing test, the migration.
- Don't sneak in a refactor because the score is low, and don't split a creep across commits to hide it.
- Don't claim a check passed that you didn't run.
- Don't install the hook unless the user asked for it.
