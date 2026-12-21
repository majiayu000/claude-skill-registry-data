---
name: ci-setup
description: Create or improve a continuous integration pipeline that runs the project's real checks on every pull request, fast and with least privilege. Use when a project has no CI, when CI is slow, or when a new check should block merges.
metadata:
  stage: operate
---

# Set up CI

CI runs the same commands people run locally. It is not a second, different build.

1. **Read** `.agents/project.md`, package scripts and any existing workflows. Run every command
   locally first. A check that fails today is fixed first, not added red.
2. **Choose the checks,** cheapest first: format and lint, types, unit tests, build, then a
   small end-to-end run. Add secret and dependency scanning.
3. **Write the workflow:**
   - Trigger on pull requests and on pushes to the main branch.
   - `permissions: contents: read`. Grant more only to the job that needs it.
   - Pin tool versions and install from the lockfile. Pin third-party actions to a full commit
     hash.
   - Run independent jobs in parallel, and cache dependencies by lockfile.
   - Cancel outdated runs of the same pull request. Set a timeout on every job.
   - Use more than one operating system only if the product ships on them.
4. **Protect secrets.** Pull requests from forks must not see them. Do not run untrusted code in
   `pull_request_target`. Never print secrets.
5. **Prove that it can fail.** On a scratch branch, break one thing per check and see it go red.
   A check never seen failing proves nothing.
6. **Make it count.** Propose branch protection: required checks, one human approval, no direct
   pushes. This changes repository settings, so the user applies it or approves it.

Aim for results in under ten minutes. Split or parallelize before removing a check.

Deployment is separate: see `release`. Failing checks: `fix-ci`.

## Output

The workflow, the time it takes, evidence that each check can fail, and the settings the user
still has to change.
