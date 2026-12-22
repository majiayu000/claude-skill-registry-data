---
name: ci-failure-triage
description: Triages a failing CI run from its logs. Use when a pull request or push shows failing checks.
---

# CI failure triage

1. List the failing jobs (on GitHub: `gh run list --limit 5`, `gh run view <id> --log-failed`) and open the first failing step's log.
2. Separate the root failure from the follow-on errors. Note which platforms, versions or matrix entries fail and which pass.
3. Tell code failures from infrastructure ones (runner capacity, network, rate limits, expired secrets). An infrastructure failure needs a rerun, which is the owner's call, not a code change.
4. Reproduce locally with the same command the failing step runs, taken from the workflow file and the repository's AGENTS.md.
5. Report the cause, the minimal fix and anything you could not verify.
6. Do not re-run, skip or disable checks to make them pass.
