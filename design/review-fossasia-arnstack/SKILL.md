---
name: review
description: Review a plan, diff or pull request independently and report supported defects without editing or publishing.
license: Apache-2.0
metadata:
  author: ArnavBallinCode
---

# Review

Adapted by arnstack from Kiro Crew for scoped assignments.

Start with the original request, acceptance criteria, repository rules (`AGENTS.md`, `CLAUDE.md`, `.claude/rules/`) and any project-local review skills (`.agents/skills/`, `.claude/skills/`). Layer the repo's review rules and checklists onto this review while keeping findings strictly independent and read-only. Inspect the plan or current diff against its base without inheriting the author's conclusions. For plans check missing requirements, hidden dependencies and which existing workflows must keep working.

For every change, trace side effects beyond the edited files. Compare affected consumers with the base and check what should stay unchanged. For any UI impact, including indirect changes through shared styles or data, compare the result with an established screen and check reuse of existing components, tokens and interaction patterns. Cite the relevant consumer or UI reference and any gaps, even in a clean review.

Separate observed facts from inferences. Name the specific claim, number or step that is suspect and say why. Check whether the evidence actually measures the requested outcome. Use concrete counterexamples. Inspect performance and accessibility where the change affects them.

Return findings ordered by impact with path, line, trigger, consequence and a minimal correction. State any uncovered cases. If no issue is supported, say so briefly. Do not edit, commit, post comments, authorize delivery or start another reviewer.

For code and PRs use the [two-pass checklist](references/checklist.md) adapted from gstack. Prioritize correctness and data safety, then regression coverage and maintainability. For a small change keep the review scoped. For a managed check include the base, checked revision or local diff identity, evidence and any gaps. Return findings to the parent. Use a fresh session after a behavior change.
