---
name: github-hardening
description: Hardens a GitHub repository and its workflows (branch rulesets, secrets, Actions permissions, third-party actions, supply chain). Use when setting up or reviewing repository security settings and CI.
---

# GitHub hardening

> Sources, checked 2026-12-20: GitHub Docs, "Secure use reference" for GitHub Actions (docs.github.com/en/actions/reference/security/secure-use), and GitHub's repository security features.

## Repository
1. Default branch and release tags protected by rulesets: required status checks, no force push, no deletion, pull request or review where a second person exists.
2. Security features on: secret scanning with push protection, Dependabot alerts, security updates and version updates (also for the `github-actions` ecosystem), code scanning with CodeQL (it also scans workflows), dependency graph and dependency review on pull requests, private vulnerability reporting, a SECURITY.md.
3. `CODEOWNERS` covering `.github/workflows/`, so workflow changes need a designated reviewer.
4. Disallow Actions from creating or approving pull requests unless needed.
5. OpenSSF Scorecards can flag risky workflow and supply chain practices.

## Workflows
1. **Token:** default `GITHUB_TOKEN` to read-only; set `permissions:` per workflow or job to the minimum.
2. **Secrets:** least privilege (anyone with write access can read repository secrets); never plaintext in workflow files; mask derived values (`::add-mask::`); no structured data (JSON, XML, YAML) as one secret; register transformed values (Base64, JWTs); delete the log and rotate any secret that reached a log; review logs after tests; audit and rotate periodically; use environment secrets with required reviewers for deploys.
3. **Script injection:** never put untrusted context (`github.event.pull_request.title`, issue bodies, branch names) inside `run:`. Pass it through an `env:` variable and quote the shell variable, or use an action with `with:` inputs.
4. **Untrusted code:** avoid `pull_request_target` and `workflow_run` unless the privileged context is needed, and never check out or execute untrusted pull request code in them; treat artifacts from other workflows as untrusted.
5. **Third-party actions:** lock workflow dependencies with a lockfile where available; otherwise pin to a full-length commit SHA from the action's own repository (not a fork); pin to a tag only for creators you trust. Audit the source for secrets sent to other hosts or logged.
6. **Cloud access:** OpenID Connect with short-lived tokens, not long-lived keys.
7. **Runners:** prefer GitHub-hosted (ephemeral). Self-hosted runners almost never on public repositories; if used, ephemeral or just-in-time runners, separated groups, no sensitive data on the machine.
8. **Releases:** build in CI, publish checksums, add build provenance attestations.

## Working rules
- Read first (`gh api`, the settings pages); changing settings, rulesets, visibility or secrets needs the owner's explicit approval.
- Never weaken a control to make a check pass.
