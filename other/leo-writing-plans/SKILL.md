---
name: leo-writing-plans
description: Use when you have a spec or requirements for a multi-step task, before touching code.
---

# Writing Plans

**Adapted from:** Superpowers `writing-plans` (MIT, https://github.com/obra/superpowers).

**Adapter:** read `.agents/leo.md` first; if it is missing, run `leo-setup`.

## Overview

Write the plan for a skilled engineer with zero context on this codebase, its toolset, or good test design: the whole plan as bite-sized tasks with files to touch, code, tests, and how to run them. DRY, YAGNI, TDD, frequent commits.

**Save plans to:** the `plans` directory from `.agents/leo.md`, as `YYYY-MM-DD-<feature-name>.md`. Plans are working notes that rot once code and requirements move; when `specs-plans-tracked` is `no`, keep the plans directory gitignored and uncommitted.

## Before Writing

A plan follows a spec. If none exists (the `specs` directory has nothing for this work and the ticket's acceptance criteria are the only description), invoke `leo-brainstorming` first. If the change touches a `Risk areas` entry, or its success criterion cannot be stated in one sentence, invoke `leo-grilling` first: a plan written before grilling gets rewritten.

If the spec covers multiple independent subsystems, suggest one plan per subsystem; each plan should produce working, testable software on its own.

## File Structure

Before defining tasks, map the files to create or modify and what each is responsible for.

- Give each file one clear responsibility and well-defined interfaces. Split by responsibility, not technical layer; files that change together live together. Prefer small focused files.
- In existing codebases, follow established patterns. Do not restructure on your own, but include a split in the plan when a file you modify has grown unwieldy.

## Task Granularity

Each task makes self-contained changes. Each step is one action (2-5 minutes): write the failing test; run it to see it fail; write the minimal code to pass; run it to see it pass; commit.

## Plan Document Header and Task Structure

Every plan starts with the header, and every task follows the structure, in `templates.md` (read it before writing). Write each Run line from the `test`, `typecheck`, and `lint` commands in `.agents/leo.md`, narrowed to the task's files where the command allows.

## No Placeholders

Every step has exact file paths, complete code for any step that changes code, and exact commands with expected output. These are plan failures:

- "TBD", "TODO", "implement later", "fill in details"
- "Add appropriate error handling" / "add validation" / "handle edge cases"
- "Write tests for the above" without test code
- "Similar to Task N": repeat the code, since tasks may be read out of order
- Steps that describe what to do without showing how
- References to types, functions, or methods not defined in any task

## Self-Review

Check the plan against the spec yourself; do not dispatch a subagent.

1. **Spec coverage:** Can you point to a task for each spec requirement? Add a task for any gap.
2. **Placeholder scan:** Run the `leo-writing` skill's `scripts/prose-lint` on the plan file, then search for the "No Placeholders" patterns. Fix them.
3. **Type consistency:** Do types, signatures, and property names in later tasks match earlier ones? `clearLayers()` in Task 3 but `clearFullLayers()` in Task 7 is a bug.

Fix issues inline; do not re-review.

## Execution Handoff

After saving the plan, continue only after the user approves it or has already asked for execution. Then hand the saved plan to `leo-executing-plans`.

**Subagent model:** see `leo-setup` (Subagent model).

A plan with a single task may be executed in the main thread; still invoke `leo-tdd` first.
