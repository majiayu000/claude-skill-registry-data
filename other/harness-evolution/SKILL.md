---
name: harness-evolution
description: Consolidate repeated API, UI or worker checks into a project harness, or investigate slow local, CI and staging feedback without losing defect detection.
---

# Harness evolution

## Purpose

Make recurring checks cheap to repeat. Share operations such as creating fixtures while keeping each scenario's expected outcome independent.

## When to use

Use this when agents recreate scripts, builds repeat work or checks delay the next edit. For timing investigations, profile first. Extract shared code only when repetition warrants it.

## Required context

Follow the client's precedence rules for project instructions and local overrides. Check root and package instructions (`AGENTS.md` or `AGENTS.MD`), any relevant `S.md` and their project equivalents. Match `md_specs/` requirements to scripts and commands from `md_protocols/`. Inspect existing runners, `tools/api_harness/`, `tools/ui_harness/`, diagnostics, CI and relevant `md_reviews/` findings before adding tooling.

## When to ask before acting

Inspect existing targets and cleanup rules. If a run could write to shared services, incur external charges or delete someone else's fixtures, resolve the scope before running it. Ask a specific question such as “Which sandbox may the sharing checks use to create and remove test accounts?” Continue comparing scripts locally while waiting.

## Procedure

1. Time the path from an edit to the first useful failure and to acceptance. Separate queue time, setup, downloads, build, execution and deployment. For parallel stages, follow the longest dependent path. Two checks taking 3 and 8 minutes in parallel add 8 minutes to a shared barrier.
2. Compare cold and warm runs of the same revision. Check cache misses, repeated network fetches, dependency installs and rebuilt image layers. Verify that cached inputs match the lockfile, toolchain and target. Keep a clean run for comparison.
3. Before reusing a script, inspect its setup, targets, writes, expected result and cleanup. Past use grants no permission on the current target. Choose an API for stored results, a UI for visible errors or a worker check for asynchronous effects. Bound waits and report the last observed state.
4. Reuse the project runner. Extract common actions and keep expectations in each scenario. Isolate test data and clean up only resources created for that run.
5. Support discovery and single or grouped runs. Report expected and actual outcomes, a reliable exit status and sanitized diagnostics. Flag empty selections. Map every old case to its replacement before retiring scripts.

## Verification

Run the old and new checks against the same good build and a known defect in isolation. For document sharing, prove that the reader can open the document before revocation, then loses access while the author retains it. A reader who never had access would make a denial-only test pass.

Compare the executed cases and time to detect the same defect. Separate elapsed time from engineer time actually freed. Include interventions and measured token use across all attempts, including failures. Flag unavailable measurements.

## Common failure modes

- A shared helper computes its own expected permissions using production logic.
- Cached state or a stale artifact makes a repeated run appear faster while skipping work.

## Stop conditions

Stop at the smallest reusable operation that preserves the scenarios. If parity is uncertain or the target is unsafe, keep the old path and explain the gap.

## Report format

Reply in the user's language. When citing the textbook, link to the edition that matches the user's language. The available editions are English (`en`), Russian (`ru`), Spanish (`es`), Simplified Chinese (`zh`) and Korean (`ko`). Replace `/en/` in the URL with the matching language path and keep the section anchor unchanged. For all other languages, keep the English link.

Give the scenario mapping, run command, evidence from both builds, cleanup behavior, measured savings and remaining limitations.

## Related textbook sections

- [Building a harness from temporary scripts](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-harness-growth)
- [Choosing API, UI and other test interfaces](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-harness-interfaces)
- [Preserving existing checks](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-script-inventory)
- [Measuring token savings](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-harness-cost)
- [Timing the development cycle](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-cycle-timing)
- [Why cached inputs get rebuilt or downloaded](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-cycle-cache)
