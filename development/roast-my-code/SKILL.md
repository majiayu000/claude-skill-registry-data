---
name: roast-my-code
description: Roasts a file, folder or function with real metrics (function length, cyclomatic complexity, nesting, magic numbers, naming crimes), crowns its worst function, then plans the fix. Use when asked to roast my code, this file or this function.
---

# Roast My Code

Roast the code, never the person who wrote it. Every joke needs a number from the script behind it, and the roast ends with a refactor plan someone could start today.

## 1. Run the script

```bash
python3 scripts/roast_code.py                          # current directory
python3 scripts/roast_code.py src/billing.py           # one file
python3 scripts/roast_code.py src --function parse_order   # one function (name or Class.name)
python3 scripts/roast_code.py . --json                 # every function and smell, for follow-ups
python3 scripts/roast_code.py . --md                   # markdown report
python3 scripts/roast_code.py . --svg roast.svg        # 1200x630 card, dark theme
python3 scripts/roast_code.py . --svg roast.svg --square --theme light --no-credit
python3 scripts/roast_code.py . --svg roast.svg --show-names   # names on the card, only if the user asks
python3 scripts/roast_code.py . --exclude 'src/generated/*' --top 20
```

Offline and read-only. It skips node_modules, vendor, build output, migrations, fixtures, minified and generated files, and files over 1 MB.

What it measures:

| Level | Metric | How |
|---|---|---|
| function | length, cyclomatic complexity, max nesting, parameters, returns | Python: `ast`, exact by the rule printed in the report. JS/TS, Java, C#, Go, PHP, Kotlin, Swift: brace-and-keyword counter. Ruby: def/end counter. Non-Python numbers are labelled heuristic |
| file | length, longest line, god file (over 1,000 lines) | line counts |
| file | magic numbers | numbers other than 0, 1, -1, 2, 100 that have no name: assignment values, named arguments, defaults, ALLCAPS constants, enum members and test files are skipped |
| file | commented-out code | whole-line comments that parse as Python, or look like code in other languages (heuristic) |
| file | TODO/FIXME/HACK/XXX, naming crimes, boolean chains of 5+ conditions, nested ternaries, `any` in TypeScript, swallowed exceptions, debug leftovers, strings repeated 4+ times | see the script docstring; naming crimes are single letters outside loops and lambdas, `data`/`tmp`/`foo`-style names, Hungarian notation and ALLCAPS names that change |

The **Hall of Shame** is the function with the highest composite (`SHAME_WEIGHTS`: 2 x complexity + 0.25 x lines + 4 x nesting + 1.5 x params + 0.5 x returns). The **score** is 100 minus capped penalties from `SCORE_RULES`: function smells as a share of functions (functions over complexity 10 weigh most: 1 point per percent, up to 30), file smells per 1,000 code lines. Then each huge function costs a fixed amount: 10 points per function over 600 lines or complexity 100 (at most 30), 5 per function over 300 lines or complexity 50 (at most 20); a function counts in one tier only. The output lists these offenders with their cost (`offenders` in `--json`). Both formulas are in the output; all of it is a heuristic scale. Thresholds are heuristics; sources in `references/sources.md`.

Exit codes: `0` roasted · `1` the SVG could not be written · `2` path missing, no source files, or `--function` not found. On `2`, say which languages it reads and stop.

This is not a PR review (`pr-reviewer-pro`), a security scan (`code-vuln-hunter`), a duplicate finder (`copy-paste-detector`) or an architecture audit of coupling and cycles (`architecture-doctor`). Point there when the user asks for those.

## 2. Deliver the roast

Read the output first. If the Hall of Shame is generated code, a test table or a vendored file the skip list missed, rerun with `--exclude` and say so.

1. The score and verdict line, exactly as printed.
2. The worst offenders and what they cost, from the `offender` lines: "`parse_order` (714 lines) cost you 10 points on its own." Name at most three; say how many more there are.
3. The Hall of Shame: function name, `file:line`, and its numbers.
4. 3-5 roast lines, worst first. Start from the script's `ROAST` lines, which are built from a fixed template bank with the real number filled in. You may rewrite them in the user's voice, but keep every number exact and keep one number per line: "`parse_order` is 214 lines long and has 38 ways through it. It is not a function, it is a choose-your-own-adventure."
5. One honest compliment the numbers support (no swallowed exceptions, no `any`, short functions everywhere else).

Tone: a friendly code review at the pub. Fun at the code's expense, never at a person's. No profanity, no "who wrote this", no guessing at anyone's skill, and no `git blame`.

If nothing crossed a threshold, say so plainly and do not invent material.

## 3. But seriously: three refactors for the worst function

Open the Hall of Shame function and read it before planning. Pick the three refactors with the best payoff for its numbers, and write each one as a small diff plan: what moves where, the new names, and what the numbers become.

| The numbers show | Refactor |
|---|---|
| long, several jobs in sequence | **Extract function**: name each block after what it does; the original becomes a short list of calls |
| deep nesting, many early-exit conditions | **Guard clauses**: invert the conditions, return early, and the happy path drops back to one indent |
| long if/elif or switch on one value | **Table-driven**: a dict or map from value to handler or data, plus one lookup |
| many parameters | **Parameter object**: group the ones that travel together into one type |
| naming crimes, magic numbers | **Name it**: rename the vague variables and turn each magic number into a named constant |

Example of the format:

```text
1. Extract the three validation blocks (lines 12-58) into validate_address(), validate_items() and validate_payment().
   parse_order drops from 214 to about 90 lines; complexity moves into three functions of 6-10 each.
2. Guard clauses: replace `if order: if order.items: ...` with two early returns. Nesting 6 -> 3.
3. Table-driven: the 14-branch `if kind == ...` chain becomes HANDLERS = {"refund": refund, ...}. Complexity -13.
```

Then offer to do the first one: write or run the tests that cover the function first (characterisation tests if there are none), make the change, run the tests again, and rerun the script on that function to show the new numbers. Do not edit code without a yes.

## 4. Card and caption (optional)

If a card was written, give its path. By default it shows only numbers ("your worst function: 214 lines, complexity 38"). Function and file names appear only with `--show-names`; code text never appears on it. Caption, plain and with one number:

```text
My code scored 61/100. The worst function had 38 paths through it.
It has 9 now.
```

## Do not

- Roast or name people, or speculate about who wrote the code and why.
- Invent, round or "improve" a number, or roast something the script did not measure.
- Present heuristic numbers (non-Python complexity, commented-out code outside Python) as exact.
- Put function names, file names or code on a card meant for posting unless the user asked for `--show-names`.
- Refactor before tests exist for the function, or without the user's go-ahead.
