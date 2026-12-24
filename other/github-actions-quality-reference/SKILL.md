---
name: github-actions-quality-reference
description: Depth files, checks scripts, fixtures, templates and dated facts behind the github-actions-quality rule, loaded on demand. Use when the github-actions-quality rule routes you to a depth file, a check or a template, or when a task cites a GHA-SEC, GHA-TOK, GHA-CACHE, GHA-PIN, GHA-FLOW, GHA-UNIT, GHA-AGENT or GHA-GATE row or a GHA-F fact. Not for GitLab files, which gitlab-ci-quality-reference covers.
license: Apache-2.0
metadata:
  keywords: github-actions,workflow,action.yml,actionlint,zizmor,permissions,oidc,sha-pin,dependabot,cache-mode,concurrency,reusable-workflow,composite-action,agents,reference
  summary: Depth files, checks scripts, templates and dated facts behind the github-actions-quality rule
user-invocable: false
---

# github-actions-quality-reference

Depth for the `github-actions-quality` rule, installed with it. The rule index says which file fits the task. Read that one file; do not read the set.

| File | Holds |
|---|---|
| [untrusted-input.md](untrusted-input.md) | The four trust classes of a `${{ }}` value, `env:` indirection, action inputs the action evaluates, writes to `$GITHUB_ENV`, `$GITHUB_PATH` and `$GITHUB_OUTPUT`, bot-actor conditions (GHA-SEC-01 to 04) |
| [triggers.md](triggers.md) | `pull_request` versus `pull_request_target`, a PR-head checkout as data, `workflow_run` consumers, authorising comment-triggered handlers; `schedule` (minute, dispatch twin, alert job, heartbeat); the commit, branch and PR field per event (GHA-SEC-05 to 08, 10, 11, GHA-FLOW-29 to 39, 66) |
| [tokens-and-oidc.md](tokens-and-oidc.md) | Root and per-job `permissions:`, credential jobs, secrets by name and per step, environments with branch or tag policies, OIDC `aud` and `sub`, scope spelling, checkout credentials, registry tokens, tokens in URLs (GHA-TOK-01 to 12, GHA-SEC-09) |
| [supply-chain.md](supply-chain.md) | SHA pins and version comments, the lockfile tier, image digests, tool downloads, local `uses: ./`, updater cadence and cooldown, online zizmor, dependency vetting, platform enforcement, compromise response, updater auto-merge (GHA-PIN-01 to 14) |
| [cache-and-artifacts.md](cache-and-artifacts.md) | `cache-mode` on credential jobs and low-trust triggers, caller caps on reusable workflows, cache keys, matrix artifact names, upload paths, retention and the build digest (GHA-CACHE-01 to 07) |
| [run-control.md](run-control.md) | The gate job, required checks, path filters, merge queue, status functions, concurrency, timeouts, matrix outputs and `fail-fast`, runner labels, task runners in CI, reacting to `cancelled`, label-skippable gates (GHA-FLOW-01 to 16, 28, 57 to 60, 67, 69) |
| [expressions-and-yaml.md](expressions-and-yaml.md) | String outputs as conditions, `if:` shape, `outcome` versus `conclusion`, `contains` and `fromJSON`, context availability, filter-pattern quoting, version scalars, anchors, keywords a stale linter rejects (GHA-FLOW-18 to 27, 40, 41) |
| [reusable-workflows.md](reusable-workflows.md) | Choosing the unit kind, typed `workflow_call` inputs, outputs, declared secrets, the caller's permission ceiling (GHA-UNIT-01, 02, 04, 06, 07) |
| [actions.md](actions.md) | Action inputs, composite outputs, `$/` self-repository references, the Node runtime, composite `pre:` and `post:`, `github.action_path`, `deprecationMessage`, committed `dist/`, the Docker final stage, steps a composite cannot run (GHA-UNIT-03, 05, 09 to 15, 23, GHA-FLOW-17) |
| [releases.md](releases.md) | Tag-push ancestry, bot-made tags, dispatch releases, tag rulesets; self-tests, full `vX.Y.Z` releases, drafts and immutability, MAJOR bumps, no floating major below 1.0, release workflows on PR events (GHA-FLOW-50 to 53, 61 to 65, 68, GHA-UNIT-16, 18 to 22) |
| [agents-in-workflows.md](agents-in-workflows.md) | Prompts from identifiers, live write permission, bot and outsider lists, tool lists and turn limits, the agent's token, no PR code or cache, agent output as untrusted input, Copilot setup steps, gh-aw (GHA-AGENT-01 to 16) |
| [lint-stack.md](lint-stack.md) | actionlint, shellcheck, zizmor persona and online mode, the staleness shim, the `action.yml` schema layer, the report lines, generated workflow files, what `act` can and cannot claim (GHA-GATE-01 to 16, GHA-FLOW-54 to 56) |
| [references/facts.md](references/facts.md) | Tool versions, GitHub defaults, limits, retirements and incidents with refresh intervals (GHA-F01 to GHA-F47) |

## checks/

Scripts the rule's Gate and the depth files' verification blocks run. Set `: "${CHECKS:=.claude/skills/github-actions-quality-reference/checks}"` (`${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills/github-actions-quality-reference/checks` when installed globally; the line keeps a value you already set). Feed each awk script a git-listed file list through `xargs -0 -r awk -f`. Every awk script is POSIX awk (gawk, mawk and busybox awk). `file_gate.awk` takes its patterns from the environment, and `agent_prompt.awk` takes the agent-action list from `AGENT_ACTIONS` (default: the list in `agents-in-workflows.md`). Each one except `file_gate.awk` prints `FILE:LINE: message` or `FILE: message` per finding, and prints nothing when clean. A `.sh` check exits 0 clean, 1 on findings and 2 when it did not run (it prints `did not run: <reason>`), and carries `--self-test`. Each check proves itself on `checks/fixtures/<stem>/`, a bad and a good twin; `sh "$CHECKS"/selftest.sh` runs them all.

| Script | Rules | Reads or runs |
|---|---|---|
| [file_gate.awk](checks/file_gate.awk) | blocks in any depth file | a git-fed file list; prints each file that matches `HAS` (and `ALSO`) and lacks `LACKS`, all from the environment |
| [job_permissions.awk](checks/job_permissions.awk) | GHA-TOK-01; GHA-AGENT-05 | workflow files; prints each job without its own `permissions:` block with the root grant and the severity (`MUST` when the root is absent or wide, `SHOULD` under `{}` or a read root, for a single-job file whose root write holds no credential scope, and for a `workflow_call`-only file with no root), MUST lines first, at most 3 SHOULD lines per file and one count line, and a `SHOULD` line when the root is absent and every job has a block; reads quoted keys; Gate step 7 |
| [agent_prompt.awk](checks/agent_prompt.awk) | GHA-AGENT-01 | workflow files; prints event text and free-text `inputs.*` inside an agent step's prompt or arguments, under a listed agent action or any `prompt:` key that holds an expression, and names the operand that tripped it; Gate step 8 |
| [tag_release.awk](checks/tag_release.awk) | GHA-FLOW-50, 62 | workflow files on `push: tags` or `release:` that hold a credential; prints a missing ancestry job, a shallow fetch and a fail-open ancestry test, also across two lines; reads quoted keys; a namespace-only tag (`ciflow/*`) prints a `read:` line; a release-event hit names its trigger and credential lines; `tags-ignore:` alone is not a tag trigger and an `environment:` with `deployment: false` is not a credential |
| [run_expr.awk](checks/run_expr.awk) | GHA-SEC-01 | workflow and action files; prints each `${{ }}` inside a `run:` or github-script `script:` body with a class tag (`[event]` first, then `[input]`, `[output]`, `[other]`, `[secret]`, `[env]`, `[matrix]`); platform values, `github.event.number`, the boolean `head.repo.fork` and literal-arm ternaries excepted; a `matrix.*` hit prints only when the file's matrix holds a `${{ }}` or `fromJSON`, else one count line |
| [composite_outputs.awk](checks/composite_outputs.awk) | GHA-UNIT-05 | `action.yml` files; prints a composite output without `value:` |
| [composite_prepost.awk](checks/composite_prepost.awk) | GHA-UNIT-11 | `action.yml` files; prints a composite `pre:`, `post:`, `pre-if:` or `post-if:` |
| [copilot_setup.awk](checks/copilot_setup.awk) | GHA-AGENT-12 | `copilot-setup-steps.yml`; prints a second job, keys the agent does not honour, a permission other than `contents: read` and a missing or over-59 `timeout-minutes` |
| [docker_final_stage.sh](checks/docker_final_stage.sh) | GHA-UNIT-15 | `action.yml` files with `runs.image`, and the Dockerfile each names; prints a `USER` (other than root) or `WORKDIR` in the final stage |
| [local_actions.sh](checks/local_actions.sh) | GHA-PIN-06 | workflow and action files; prints each `uses: ./` (a bare `./` included) that names no git-tracked `action.yml`, and each one that runs a `path:` checkout (SHOULD for this repository, a literal `repository:` equal to origin or to `OWNER_REPO` included; MUST for another) |
| [credential_build.awk](checks/credential_build.awk) | GHA-TOK-02 | workflow files; prints each build, install, test or cache command inside a job that holds a credential, with the job name and the credential line |
| [job_missing.awk](checks/job_missing.awk) | GHA-FLOW-12, 28 | workflow files; prints each job with `runs-on:` and no `timeout-minutes` (`KEY` names another key), at any job indent |
| [selftest.sh](checks/selftest.sh) | every script above | each check over its `fixtures/` twins; prints `selftest ok: N checks` |

No script ships for the GHA-AGENT-10 precheck.

## templates/

Copy and adapt. A SHA placeholder is a literal `0000000000000000000000000000000000000000` with a comment: resolve the real SHA with `gh api` from the action's own repository when you copy it, never from memory (GHA-PIN-02). Names end in `.yaml` so that editing them does not load the GitLab rule.

| Template | Holds | Rows |
|---|---|---|
| [actionlint.yaml](templates/actionlint.yaml) | The staleness shim: new runner labels and one dated, keyword-named `ignore` per rejected keyword, each with its deletion trigger | GHA-GATE-03, GHA-FLOW-27 |
| [zizmor.yaml](templates/zizmor.yaml) | The three allowed `disable: true` audits and a commented `self-repository` exception stanza | GHA-GATE-06, 07 |
| [lint-workflow.yaml](templates/lint-workflow.yaml) | A complete `pull_request` lint workflow: least token, pinned checkout, verified actionlint download, the shellcheck check, online zizmor that fails closed, the schema layer, the `action.yml` greps and the three report lines | GHA-GATE-01 to 11, 15 |
| [gate-job.yaml](templates/gate-job.yaml) | The aggregate gate job that fails unless every `needs` result is `success` or `skipped` | GHA-FLOW-01 |
| [release-verify.yaml](templates/release-verify.yaml) | The tag-push verify job that proves the tagged commit is on the default branch | GHA-FLOW-50 |
| [dependabot.yaml](templates/dependabot.yaml) | A `github-actions` ecosystem block with an explicit cooldown and grouped updates | GHA-PIN-07, 08 |
