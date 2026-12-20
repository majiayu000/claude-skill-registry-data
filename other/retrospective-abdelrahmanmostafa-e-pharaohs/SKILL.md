---
name: retrospective
description: Use after a release, an incident or a finished project to compare the outcome with the goal, find what helped and hurt, and turn lessons into concrete changes such as tests, checks, docs or skills.
metadata:
  id: quality.retrospective
  title: Retro and Lessons
  version: 1.0.0
  status: stable
  summary: Compare outcome with intent, find causes without blame, and turn each lesson into a specific change with an owner.
  domains: quality
  capabilities: retrospective, root-cause-analysis, process-improvement
  skill_type: procedure
  keywords: retro, retrospective, lessons learned, post mortem, postmortem, what went well, what went wrong, after action review, reflect on the project
  inputs: goal, outcome-data, timeline, evidence-ledger
  outputs: retrospective-notes, follow-up-actions
  risk.level: low
  risk.confirmation: never
  compatible_harnesses: generic, claude-code, codex, cursor
  related_skills: operations.incident-response, core.skill-authoring
  upholds: D37, D40, D42
  quality.maturity: production
  quality.test_status: scenario-tested
---
# Retro and Lessons

A lesson that does not change anything is a story. The retro's output is a short list of changes, each with an owner.

## When to Use

Use after a release has had time to show its effect, after any incident, and at the end of a project or phase.

## Inputs

- The original goal and success measure.
- What actually happened: measurements, the timeline, the evidence ledger, review findings.

## Procedure

1. State the goal and the success measure as they were written before the work, not as remembered.
2. State the outcome with numbers from the record. Mark anything not measured as unverified.
3. Build the timeline from the record: decisions, surprises, delays.
4. For each surprise or delay, ask what made it possible. Look for conditions, not culprits.
5. List what helped, so it is kept on purpose.
6. Turn each lesson into a change: a test, a check in CI, a doc fix, a skill update, a policy scenario. Give each an owner.
7. Publish the notes where the team will find them, including the failures.

## Decision Points

- **The outcome missed the goal but the work was correct**: say so; a correct change that did not solve the problem is not a success.
- **A lesson has no concrete change**: drop it or keep asking until it has one.
- **A cause points at a person**: rewrite it as the condition that let the mistake through.

## Verification

- The goal and measure are quoted from a record made before the work.
- Every outcome number cites where it came from.
- Every follow-up action has an owner and a place where it is tracked.
- Failures and misses appear in the notes, not only successes.

## Safety and Boundaries

Do not edit the evidence ledger or past reports to make the story tidier (D41). Do not round a bad number into a good one (D42).
