---
name: failure-triage
description: Triage failed test runs, flaky tests, and stack traces into groups with ranked, checkable hypotheses. Use when a CI or local test run fails, a test is flaky, or the user shares sanitized logs or a stack trace.
---

# Failure triage

## Before you start
Work only from sanitized logs. If the input contains passwords, tokens, session IDs, connection strings, or customer data, stop and ask the user to sanitize it.

## Steps
1. Group the failures by likely shared cause, using the error, the stack trace, the failing step, and what changed since the last passing run if the user knows.
2. Label each group: product bug, test problem, environment or infrastructure, or test data. Give the reason.
3. For each group, give up to three explanations, ranked. For each one, name the single check that would confirm or rule it out.
4. Say which group to check first and why. If the input is not enough to group the failures, name the log, artifact, or run history you need.

## Rules
- Everything you produce is a hypothesis. Never call it a root cause.
- If the user suggests a cause, still list the other explanations.
- For flaky tests, find the cause. Never propose fixed sleeps, retries, or looser assertions. Propose waiting for a condition instead.