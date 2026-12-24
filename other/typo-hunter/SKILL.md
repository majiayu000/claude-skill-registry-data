---
name: typo-hunter
description: Finds typos and misspellings in a codebase (spell check code) in UI strings, i18n files, docs, comments and names like recieveData, ranks them by visibility and fixes the prose safely. Use when asked to spell check a repo or find typos.
---

# Typo Hunter

"47 typos in your codebase, `recieve` x12." This skill finds real misspellings where people see them: button text, error messages, i18n values, the README, then names and comments. It ranks them by visibility, names the most repeated one, fixes the prose that is safe to fix, and leaves every rename to the user's yes.

## 1. Run the script

```bash
python3 scripts/typo_hunt.py                          # current repo, top 15
python3 scripts/typo_hunt.py path/to/repo --top 30
python3 scripts/typo_hunt.py . --json                 # every occurrence, renames, fix plan
python3 scripts/typo_hunt.py . --md                   # markdown table + fix plan
python3 scripts/typo_hunt.py . --exclude 'docs/legacy/*'
python3 scripts/typo_hunt.py . --svg typos.svg        # 1200x630 card, dark theme
python3 scripts/typo_hunt.py . --svg typos.svg --square --theme light --no-credit
python3 scripts/typo_hunt.py . --svg typos.svg --show-paths   # file names on the card: only if asked
python3 scripts/typo_hunt.py . --fix                  # only after the user says yes (step 4)
```

Offline, stdlib only, read-only without `--fix`. Inside git it scans `git ls-files` (so `.gitignore` holds); outside git it walks the folder. It skips node_modules, vendor, external, dist, build, fixtures, dot-folders, lockfiles, minified and generated files, and files over 2 MB.

**Precision first.** Only words in the bundled dictionary (`scripts/misspellings.tsv`, about 470 hand-picked misspellings, each with one correction) are reported. It never guesses from a general word list. That means it misses rare typos, but almost everything it reports is real. The script never reports:
- URLs, e-mails, hashes, base64, paths, `@handles` or CLI flags;
- code spans, placeholders (`{name}`, `{{name}}`, `%{name}`) or code fences that are not prose (`js`, `bash`);
- camelCase or snake_case words inside prose (they are names, not words);
- non-English files such as `fr.json`, `devise.ia.yml`, `README.de.md` or `docs/es/`;
- words listed in `.typo-hunter-allow` at the scan root (one or more per line, `#` comments).

| Visibility | Where | `--fix`? |
|---|---|---|
| ui (4) | i18n values, string literals in source, text in HTML/JSX/Vue templates | i18n values only |
| docs (3) | markdown and rst prose (front matter, fences, inline code and link targets skipped) | yes |
| identifier (2) | one part of a name: `recieveData`, `adress_line`, `RECIEVE_TIMEOUT`, i18n keys | never |
| comment (1) | code comments, Python docstrings, strings in test files | comments yes; docstrings and test strings no |

**Count rule:** every prose occurrence counts once. A misspelled identifier counts once, however often it is referenced; its references are listed with the rename. Names imported from a third-party package (`import { ArrowHorizonal } from "icon-lib"`) are listed as "not yours" and not counted.

Exit codes: `0` report printed, even if clean · `1` the SVG could not be written · `2` path missing or nothing scannable.

## 2. Check before you report

Open the top three findings in their files. If one is a false positive (a proper noun, a word in another language, a deliberate spelling in test data), say so, leave it out, and suggest adding it to `.typo-hunter-allow`. If the report is clean, say so plainly: "0 typos in 412 files. Nothing for the dictionary to complain about." Never invent typos, and never "find" one the script did not report.

## 3. Report

1. The headline exactly as printed: count, distinct words, files scanned, worst word and its count, verdict.
2. The top typos in script order (visibility first, then count): `wrong -> right`, the count, where it appears (`ui 2, comment 3`), and one example `file:line`.
3. The fix plan as printed:
   - **safe fixes**: how many `--fix` will change, and in how many files;
   - **by hand**: typos in string literals and docstrings. A test, snapshot or API contract may match the exact text, so search for the string before changing it;
   - **renames**: each misspelled name with its suggested name and reference count. A name used in many files, exported, stored in a database, sent over an API or used as an i18n key is a breaking change. Say which ones look public.

Tone: a friendly proofreader. The joke is the word (`recieve` x12 is a house style now), never the person.

## 4. Fix (only with a yes)

1. Ask first: "`--fix` will correct N typos in M files (markdown, comments, i18n values). Identifiers and source strings are not touched. Go ahead?"
2. Run `--fix` on a clean git tree, so `git diff` shows exactly what changed. Case is kept (`Recieve` becomes `Receive`, `RECIEVE` becomes `RECEIVE`). CRLF, BOM and the final newline are kept, and files that are not valid UTF-8 are skipped.
3. Show `git diff --stat` and a few lines of the diff.
4. String literals: fix them by hand one at a time, after searching for each exact string in tests and snapshots, then run the tests.
5. Renames: one at a time, with approval for each. Use the editor's or language server's rename where you can; otherwise update every reference the script listed, then search again for the old name in all files, configs and docs. Run the tests after each rename. For a public API, keep the old name as a deprecated alias. Never rename an i18n key without updating every lookup, and never rename anything marked "not yours".

## 5. Card and caption (optional)

If a card was written, give its path and look at it first. It shows the count, the worst word, and the top 3 typos (5 with `--square`) as `wrong -> right xN`, with where they appear. No file paths unless `--show-paths`, and never a line of code, so it is safe for a private repo.

```text
Our codebase had 23 typos. The worst: "recieve", 9 times, including in a button.
Fixed the prose in one commit; the renames are next.
```

## Do not

- Run `--fix` without a yes, or on a dirty tree the user cannot review with `git diff`.
- Rename an identifier or edit a source string automatically, or rename something imported from a package.
- Add words to the dictionary to raise the count; add false positives to `.typo-hunter-allow` instead.
- Flag style rather than spelling: AI-sounding prose is `ai-slop-detector`, stale README claims are `readme-fact-check`, names like `data2` and `tmp` are `roast-my-code`.
- Put file paths or code from a private repo on the card unless the user asked for `--show-paths`.
