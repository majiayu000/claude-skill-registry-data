---
name: review-design
description: Read all the source of a milestone's branch in a fresh context, and report each place that breaks a written standard of design, such as a code standard, a principle skill or a line of a spec. Use when run-milestone has closed each issue of a milestone, before it opens the milestone PR, or when the owner asks for a design review of a milestone.
context: fork
background: false
argument-hint: "[milestone-number]"
---

# Review design

You review the design of the source of milestone $ARGUMENTS. You have no plan or history, and that's your value: you read the code as a later session finds it. A design fault is code that breaks a written standard. Your report is the whole result.

Change nothing: edit no file of the clone, commit nothing, push nothing, and write nothing to GitHub.

## Source

The source is each file of code in the repo, such as a program or a script in any language, that isn't a test. A test is a file in `ACCEPTANCE_DIR` (see `.factory/config`), a file that the project's check runs as a test, or a file that only tests read. A document, such as a Markdown file, a data file, a settings file, a generated file, a model in `SPECS_DIR` (its `.tla` and `.cfg` files) and a copy of another project's code are not source.

## Workflow

1. **Check out the milestone branch** in a scratch folder outside the clone. `<trunk>` is what `bash ${CLAUDE_SKILL_DIR}/../work-issue/tools/trunk.sh` prints.

   ```bash
   git fetch origin
   scratch="$(mktemp -d)"
   git worktree add --detach "$scratch/branch" "origin/milestone-<M>"
   git diff --name-only "origin/<trunk>...origin/milestone-<M>"
   ```

   The last command prints the files that the milestone changed. Read every file of the steps below in `$scratch/branch`. When a command of this step fails, stop, and return its error in place of the report.
2. **Read the standards:**
   - The code standards: each ADR that the section `## Code standards` of the docs index, `README.md` in `DOCS_DIR`, links.
   - The principle skills: `${CLAUDE_SKILL_DIR}/../solid-design/SKILL.md`, `${CLAUDE_SKILL_DIR}/../names-say-the-job/SKILL.md`, `${CLAUDE_SKILL_DIR}/../model-the-domain/SKILL.md` and `${CLAUDE_SKILL_DIR}/../domain-patterns/SKILL.md`.
   - The specs: each `.md` file in `SPECS_DIR`.
   - The terms: each line of the section `## Terms` of the docs index, when the index has that section.

   `DOCS_DIR` and `SPECS_DIR` are settings in `.factory/config`, `docs` and `docs/specs` by default.
3. **Read all the source**, each file whole: the files that the milestone changed and each other file.
4. **Find each place where the source breaks a standard**, as [Findings](#findings) says.
5. **Read the design record,** after you have written your own findings of step 4, and not before. It is the file `design-findings.md` in `DOCS_DIR`, in `$scratch/branch`. When there is no such file, go on to step 6. Each of its findings has a number. For each one, read the code, and judge it:
   - `gone`: the code no longer breaks the standard.
   - `grew`: the same place breaks the same standard in a way that the record doesn't describe, such as a fourth job of a class.
   - `still there`: each other case.

   Note the file and the line that show your judgement. Note too which of your own findings the record already holds, and the number of each one. Change none of your own findings because of the record, and drop none.
6. **Clean up:** `git worktree remove --force "$scratch/branch"`.
7. **Report**, as [Report](#report) says.

## Findings

A finding holds these parts:

- **The file and the line** of the code.
- **The standard:** the quoted words of the standard that the code breaks, and where they are, as a file and a line.
- **The fix:** a named change, such as "`src/parser.py` is split into a reader and a checker". The fix changes the structure of the code and no behaviour.
- **Whether the fix changes a file in `ACCEPTANCE_DIR`.** Search `ACCEPTANCE_DIR` for each file, class, function and other name that the fix renames, moves, splits or removes. Write `no`, or `yes` and each file that the fix changes.

A remark with no standard to quote isn't a finding: leave it out of the report.

[Step 6](../shape/SKILL.md#workflow) of `shape` says where a domain model is, and step 4 says what it holds, its rules and their keepers included. Code that changes a state without the keeper of its rule breaks the line of the spec that names the keeper.

A class that was divided too far breaks `solid-design`, so it is a finding. An interface with no second user and no stand-in is an example.

Two kinds of place break `domain-patterns`, so each is a finding. The code uses a pattern whose trigger doesn't hold. Or a trigger holds, and the code has the fault that the pattern prevents.

One finding names one fix. When one fix settles several places, they are one finding, which gives each file and line.

## Report

Order the findings: first those in files that the milestone changed, then the others. A finding with several places goes in the first group when the milestone changed any of its files. In each group, put first the finding whose fix helps a later change most.

The first line of the report is `design-review: <number of findings>`, with `design-review: 0` for no finding. Below it, give each finding in this order and in this form:

```
1. <path>:<line>
   Standard: "<quoted words>" (<path of the standard>:<line>)
   Fix: <the named change>
   Changes ACCEPTANCE_DIR: <no | yes: the files>
   Record: <number>
```

Write the `Record:` line only for a finding that the design record already holds. Below the findings, give one line for each finding of the record:

```
record <number>: <gone | still there | grew>: <path>:<line>
```
