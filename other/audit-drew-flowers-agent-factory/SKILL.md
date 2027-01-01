---
name: audit
description: Read a skill's text lazily, against the standards for editing skills, in one cheap call to a small model, and list the traps in it, such as an escape hatch or a hedged duty. Use only when the owner asks for an audit of a skill's text by name. No step of the factory runs it, and its findings never fail a PR.
argument-hint: "--base <base> [--case <case file>] <file>..."
---

# Audit

[The standards for editing skills](standards.md#the-standards-for-editing-skills), in `standards.md` beside this file, say what a trap is. `tools/audit.sh` gives the text and the standards to a small model, in one call with no tools, and prints the traps that it finds.

## When to run it

Run it only when the owner asks for an audit of a skill's text. Run from the root of the checkout that holds the text. `<base>` is the remote ref of the branch that the change goes into, such as `origin/<branch>`. Give the owner its findings as notes: they never fail a PR.

```bash
bash ${CLAUDE_SKILL_DIR}/tools/audit.sh --base <base> <file>...
bash ${CLAUDE_SKILL_DIR}/tools/audit.sh --base <base> --case <case file> <file>...
```

- `--base <base>` audits the change from `<base>` to `HEAD`. `audit.sh` chooses the text that it sends, so give no range.
- `--case <case file>` also sends a lazy-reading case: a file with a `## State` section and a `## Criterion` section. The criterion says what a reader that keeps to the letter of the text does in that state.
- `FACTORY_AUDIT_MODEL` in the environment names the model. It is Haiku when it is unset.

Run it once on a version of the text, for each case. A second run on the same text is not a second opinion: take the first answer. After you change the text, run it again.

## How to read the output

- `audit: none`, exit 0: the reader found no trap.
- `audit: finding <file>:<line>: "<the exact words>": <why>`, exit 1: one line for each trap. `<line>` counts in the whole file. The words are in the text, so find them there and read the reason.
- Exit 2: an error, with the reason on standard error. There is no result. Give the error to the person or the step that asked for the audit.

Each finding stands until the standard that it names shows that the quoted words don't break it. Fix the text for each finding that stands. For each finding that you judge false, quote the finding and give the reason where the change is reviewed, so the reviewer judges it too.
