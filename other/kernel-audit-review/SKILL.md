---
name: kernel-audit-review
description: "Review finished work — a staged diff, a PR, or any completed artifact — and deliver a clear verdict: approve, approve with changes, or needs rework, with findings prioritised must-fix / should-fix / consider across correctness, completeness, quality, security, performance, and standards. Includes a pre-commit mode for your own changes: static security scan, baseline-aware test/lint comparison (a single green run is not a clean baseline), an independent fail-closed reviewer subagent, and a capped auto-fix-and-reverify loop before committing. Evaluation and recommendation only unless fixes are authorised."
license: MIT
---

## Definition of done

- All evaluation dimensions covered
- Findings prioritised as must-fix, should-fix, or consider
- "Clear recommendation delivered: approve | approve with changes | needs rework"

Answer: _is this done well enough to move forward?_

This skill owns evaluation and recommendation, not implementation. Use narrower execution skills when the work needs to be changed rather than assessed.

## Steps

### 1. Establish context

- If provided, use the acceptance criteria or scope from the user.
- Otherwise, infer what "done" means for this work based on the deliverable.

### 2. Examine the output

- Read the relevant files, diffs, or artifacts produced.
- Check whether the output matches what was promised.

### 3. Evaluate across dimensions

Weight each dimension by what matters most for this work:

| Dimension        | Question                                           |
| ---------------- | -------------------------------------------------- |
| **Correctness**  | Does it do what it is supposed to do?              |
| **Completeness** | Are all acceptance criteria satisfied?             |
| **Quality**      | Is it well-made, readable, and maintainable?       |
| **Security**     | Are there vulnerabilities or unsafe patterns?      |
| **Performance**  | Are there obvious bottlenecks or wasted resources? |
| **Standards**    | Does it conform to project conventions?            |

### 4. Prioritise findings

- **Must fix** — blocks approval; cannot move forward without this
- **Should fix** — significant issue; address before closing but not a blocker today
- **Consider** — improvement that would add value but is not required

### 5. Deliver the review report

```
## Review: [approve | approve with changes | needs rework]

**Summary**
[2–3 sentences: what was reviewed and the overall finding]

**Findings**

### Must Fix
- [specific issue]: [why it matters] — [what to do]

### Should Fix
- [specific issue]: [why it matters] — [what to do]

### Consider
- [suggestion]: [rationale]

**Recommendation**
[Clear direction: what happens next and who owns it]
```

## Review Principles

- **Review against the goal, not your preferences.** The question is whether the work achieves its stated intent.
- **Be specific.** Name the exact location, the exact problem, and the exact fix.
- **Prioritise ruthlessly.** A review with ten must-fixes is broken. If everything is urgent, nothing is.
- **Recommend, don't just report.** A review that surfaces problems without a path forward leaves the recipient stuck.
- **Acknowledge what works.** A review that only criticises misses context and demotivates iterative improvement.

## Quality Checks

Before delivering the review:

- [ ] Findings are specific and actionable, not vague
- [ ] Must-fix items are genuinely blocking
- [ ] The recommendation is clear and unambiguous
- [ ] The report distinguishes between fact and opinion
- [ ] Nothing important was omitted to avoid an uncomfortable conversation

## Pre-commit mode: verifying your own staged diff

When the artifact under review is your own uncommitted diff, evaluation alone
is not enough — run it as an execution pipeline before committing. This mode
was folded in from the former `requesting-code-review` skill.

1. **Get the diff.** Scope it (`git diff` staged, else working tree). Empty
   diff or not a git repo: stop and say so. Very large diffs (>15k chars):
   split by file and review each separately.
2. **Static security scan.** Grep the diff for hardcoded secrets, shell
   injection, `eval`/`exec` on user input, unsafe deserialization
   (`pickle.loads`), and SQL built by string formatting. Any hit is an
   automatic fail until fixed.
3. **Baseline tests and lint.** Run the suite and linter, then compare
   against a baseline — and **a single green run is not a clean baseline**:
   run the suite 3–5 times and count. A test that times out only under
   parallel load is a real defect with a cause (work exceeds the per-test
   budget): give it an explicit timeout saying why; never re-run until green
   and call it fixed. A CI workflow that has never passed is not a gate —
   check `gh run list`, read one failed run, and fix the gate (often one
   line: a runner/runtime mismatch such as `MODULE_NOT_FOUND` from an
   unquoted glob) before trusting it.
4. **Self-review checklist.** No secrets; input validation; parameterized
   queries; path-traversal checks; error handling on external calls; no
   debug output or commented-out code; new code covered by tests where a
   suite exists; vertical spacing that groups the logic (blank lines between
   members, after guards, between import groups) — formatters preserve one
   blank line and never insert one, so check legibility explicitly (a file
   at ~2% blank lines with a 400-line block is machine output; human files
   run ~16–17%).
5. **Independent reviewer (interactive sessions only).** Spawn a reviewer
   subagent that sees ONLY the diff and the static-scan results, and must
   return JSON (`security_concerns`, `logic_errors`, suggestions) under
   fail-closed rules: either list non-empty, or an unparseable response,
   means `passed: false`. In one-shot/non-interactive runs, skip this and
   rely on the checklist + your own test/lint evidence.
6. **Auto-fix loop, capped.** A third context (not implementer, not reviewer)
   fixes ONLY the reported issues — no refactors, no features. Re-run steps
   1–5. At most **2** fix-and-reverify cycles; a fix that introduces new
   issues counts as a new failure. Still failing after 2: escalate to the
   user with the remaining issues.
7. **Commit** only on green, staging the reviewed files explicitly (never a
   blanket add) with a `[verified]` message prefix so the independent
   approval is visible in history.

Pitfall carried over from the pipeline: **a dependency or export removal is
not verified by the test suite alone.** Scanners cannot see framework
convention resolution (route files, `app.d.ts`, CSS-only imports) or
transitive-only requirements. Treat each hit as a hypothesis: remove it,
then run build + typecheck + tests, and keep whatever the build needed.
