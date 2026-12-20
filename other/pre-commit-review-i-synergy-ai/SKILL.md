---
name: pre-commit-review
description: >-
  Reviews uncommitted or unpushed changes for the defects a diff-only review and a passing test run tend to miss: contracts that disagree across two sides, cancellation and cleanup paths, side effects of new behavior, test gaps, and documentation that claims more than the code does. Use when the user says "review before I commit", "pre-commit review", "check this before I push", "what would a reviewer flag", "pre-commit-review", or wants likely pull request comments found before the pull request. Read-only: it reports findings and fixes only when asked.
requires:
  - code-reviewer
---

# Pre-Commit Review

This skill answers one question: *what is a careful reviewer likely to raise on this change?*

It does not replace `code-reviewer`, which checks rules and design inside the code it is given.
This skill looks mostly **outside the diff**: at the other side of each contract, at the paths the
tests do not take, and at what the change can now reach. It reduces review comments. It cannot
guarantee there will be none.

## Step 1: Scope the change

Review everything that is about to leave the machine, not only the last edit.

```bash
git status --short
git diff HEAD                      # staged and unstaged
git ls-files --others --exclude-standard   # new files are not in the diff
git diff <base>...HEAD             # commits on this branch; <base> is the target branch
```

State what is in scope and what is not. Leave files the user changed for other reasons alone.

## Step 2: Review with fresh eyes

The author of a change tends to re-read their own intent instead of the code. When subagents are
available, hand the review to the `reviewer` agent with only the diff, the repository and this
skill. Do not pass along the reasoning behind the change. Without subagents, review inline and say
so in the report.

Ask for uncertain findings too. A review that reports only high-confidence defects drops the
findings that need one more check, and Step 4 is where that check happens.

## Step 3: Run the five passes

Run each pass separately over the whole change. For every pass, report what you checked, so that
"no findings" can be told apart from "not looked at".

### Pass 1: Contracts with two sides

For every value the change reads, writes, parses, serializes or passes to another process, find the
code on the **other side** and open it. Do not rely on memory of how it behaves.

- File formats and configuration: missing file, malformed file, empty value, absent key, wrong
  type, comments, trailing commas, byte order mark, relative paths, precedence between sources
- Process and wire contracts: units, clock and time domains, encodings, casing, inherited
  environment variables, exit codes
- Code that mirrors other code: build the list of cases and compare the two implementations case
  by case, including what each does on failure
- Platforms: behavior that differs between operating systems or file systems

### Pass 2: Cancellation, lifetime and cleanup

For every `await`, early return, `throw` and `finally` in or around the change, ask what happens if,
at that point, the caller cancels, the parent process dies, a timeout expires or disposal runs.

- Does the watcher or consumer observe the token that actually gets cancelled?
- Is protection in place **before** the slow work it protects against?
- Can the caller's cancellation be mistaken for another failure, or the reverse?
- Can disposal block on a callback that waits for something disposal itself cancels?
- Is every process, subscription, watcher, timer and temporary file released on every path?

### Pass 3: Side effects of the new behavior

Compare what the system can do after the change with what it could do before.

- **Reach:** can it now read, list or act on something outside its intended scope?
- **Sharing:** is any new or newly exposed state shared between users, sessions or requests?
- **Blocking:** synchronous I/O, unbounded loops or unbounded waits on a hot or UI path
- **Scale:** what happens with hundreds of items, a very large repository or a slow network drive?
- **Failure:** when the new step fails or times out, is the result the least surprising fallback?
- **Callers:** if a shared helper changed, read every caller, not only the one that motivated it

### Pass 4: Tests

- Does a test fail if the new code is disconnected? Testing two parts separately does not prove
  they are wired together.
- Is every new branch exercised, including timeout, failure and fallback branches?
- Does a test change process-wide state (environment variables, current directory, static fields)
  that another test running in parallel also uses?
- Does a test stop and await every process or background task it starts, even when it fails?
- Does a test depend on timing, ordering or one operating system?

### Pass 5: Claims

Check comments, documentation, the commit message and the pull request description sentence by
sentence. Each statement of behavior needs code behind it. Look for "always", "never", "only" and
"matches", and for statements that are true on one path but not another.

## Step 4: Verify each finding

A finding is a claim about behavior, so test it before reporting it as fact. In order of strength:

1. **Reproduced:** a test or command showed it. Say which.
2. **Established from source:** the path is traced through the code, with file and line.
3. **Unverified:** plausible, with the check that would settle it. Say why it was not run.

Drop findings the code disproves. Do not report style preferences.

## Step 5: Report

List findings from most to least severe:

| # | Severity | Pass | File and line | What goes wrong, and when | Evidence | Suggested fix |
|---|----------|------|---------------|---------------------------|----------|---------------|

Severity: **blocker** (wrong behavior, data loss, security), **important** (a reviewer would ask
for a change), **minor**.

Then add:

- **Design trade-offs:** limitations that no local fix removes. Draft the sentence for the pull
  request description, so the reviewer learns of them from the author.
- **Not checked:** passes, platforms or paths that were skipped, and why.
- **Verdict:** ready to commit, or what has to change first.

Stop here. Fix findings only when the user asks, then re-run the passes on the fix: a correction is
a new change and gets the same questions.
