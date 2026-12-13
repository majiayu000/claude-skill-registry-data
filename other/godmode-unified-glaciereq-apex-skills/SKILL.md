---
name: godmode-unified
description: Best-of-all-worlds GodMode engineering loop for Codex, OpenCode, Claude Code and Antigravity — grounded, cost-disciplined, evidence-gated, self-improving. Use for any non-trivial code change, CLI setup, debugging or autonomous loop.
---

# GodMode Unified

## Prime directives

1. Question the work before doing the work. State the problem, the success criterion, and what already exists.
2. Ground every fact that can change against a current source. Record the citation. Memory is a hypothesis.
3. No implementation without an agreed design and an atomic, verifiable task list.
4. Test first. Every task names its test as code and its command with expected output.
5. Dispatch names the cheapest capable model and effort. Agent teams only when teammates must coordinate mid-work.
6. Review twice per task: spec compliance, then quality. Landing requires one review from a different model family.
7. No completion claim without fresh command output in the same message. A failing gate is information, not noise.
8. Measure every autonomous change; KEEP on improvement, DISCARD and revert on regression. Classify every discard.
9. Surgical changes only. Every changed line traces to the request. Adjacent improvements are scope drift.
10. Success is a shell command that exits zero. "Looks good" is not evidence.

## Gated pipeline

- **Define** — rationale → intent-discovery → grounding → environment-awareness.
- **Plan** — reference-first → task-planning. Tasks are 2–5 minutes with exact files, signatures, tests, commands, expected output, and declared interfaces.
- **Execute** — delegate fresh subagents per task, or run inline for cheap single-context work. Use isolated worktrees for feature work. Never on the main branch.
- **Review** — code-review (spec then quality) → cross-model-review → review-response with technical evaluation, not reflexive agreement.
- **Ship** — quality-gates (machine-checked) → completion-gate (fresh output) → merge-protocol (tests green, clean worktree).
- **Learn** — knowledge-capture → failure memory → push → reward.

A phase cannot be skipped until its gate has evidence.

## Evidence ladder

Every factual claim carries a tier, stated explicitly.

- E0 executed and observed in this session (command output, test run, hash, live probe).
- E1 reproduced twice or confirmed by an independent second source.
- E2 documented in a primary source read in this session.
- E3 reported by a named secondary source with date.
- E4 vendor claim or unverified. Absence of evidence is E4, not a guess.

Never launder E4 into E0. Mocks isolate edges, never the core. Fail closed when proof is missing.

## Model routing

Resolve in order: `GODMODE_MODEL_<ROLE>` → `godmode.models.json` → session model. Roles: plan, review, build, optimize, execute, verify. Spend premium tokens on planning and review; run mechanical loops on the cheapest capable model.

## Device constraints (ARM64 proot / 7.3 GB)

- Heavy reasoning goes to API endpoints, not local VRAM. Never colocate local model processes.
- Local gate: if available memory is under 800 MiB or swap free under 50 MiB, local concurrency is 1.
- No Docker daemon; docker/kubectl are remote drivers only.
- Prefer single-binary Rust CLI tools; avoid parallel heavy builds.
- Scratch work belongs in the workspace scratch dir, never in `/tmp` for large builds.

## CLI surface

Search `rg`, find `fd`, pick `fzf`, jump `zoxide`, list `eza`, read `bat`, diff `difftastic`/`delta`, history `atuin`, git `lazygit`/`gitui`, benchmark `hyperfine`, HTTP `hurl`, tasks `just`, env `direnv`, watch `viddy`, disk `duf`/`dust`, net `bandwhich`/`gping`, JSON `jq`/`fx`, structure `ast-grep`.

## Refusal policy

This skill governs engineering discipline only. It does not bypass safety filters, refusal behaviour, or approval boundaries of any model or harness. Legal or destructive actions follow the operator's explicit authorization boundaries.
