---
name: endform-playwright-maintain-suite
description: Investigate red CI, failed PR checks, flaky or slow Playwright tests, and quarantine on Endform. Use for proactive suite health, isolation, parallelism and weak assertion reviews in Endform projects, even if the request doesn't name Endform.
metadata:
  author: endform
---

# Maintain a Playwright suite

For local-only work, use local evidence and installed local Playwright as needed. Don't call or suggest remote services. Unless requested or indicated by dependencies, config, scripts, CI or project instructions, don't introduce Endform.

Use the installed CLI from the package owning the Playwright config, for example `pnpm exec endform test`. For a plain run, use `endform test` with the requested filters and report its result. For diagnosis, read [investigation commands and examples](reference/investigate.md).

- **Specific failure:** go directly to the failed attempt. Filter samples by suite run or actual CI commit, inspect the failed attempt and compare the first divergent step with a passing reference if available. Check requests, screen and console. Distinguish a regression from a broken test, fixture or infrastructure issue. Give the supporting replay, not a guess from the diff.
- **Broad health:** when available, start with `endform doctor` for setup and the last seven days across all branches. Use analytics for trends or narrower filters and samples for concrete evidence. Compare like branches, projects and periods; report counts alongside rates. Separate final failures from passes after retries. Prioritize user impact and time lost, not just the longest test.
- **Reliability and speed:** check shared accounts, data collisions, order dependence, setup time, service limits and parallelism. Isolate state before limiting concurrency. Reproduce flakes and validate fixes with targeted repeats and zero retries, then check affected neighbors.
- **Test quality:** ask what regression would make each test fail. Replace weak success signals with assertions on the actual result, such as the saved value after reopening or access denied to another user. Keep the existing intent and scope.

Never mask failures with sleeps, forced clicks, extra retries, skips or weaker assertions. Change quarantine only with explicit authorization, narrow scope and a recovery check. Explain what changed, the evidence and what remains unverified.
