---
name: gitlab-ci-quality-reference
description: Depth files, checks scripts, fixtures, templates and dated facts behind the gitlab-ci-quality rule, loaded on demand. Use when the gitlab-ci-quality rule routes you to a depth file, a check or a template, or when a task cites a GL-INPUT, GL-COMP, GL-CAT, GL-FLOW, GL-SEC, GL-FUNC or GL-GATE row or a GL-F fact. Not for GitHub Actions files, which github-actions-quality-reference covers.
license: Apache-2.0
metadata:
  keywords: gitlab-ci,rules,workflow-rules,spec-inputs,ci-cd-components,catalog,include,id_tokens,ci_job_token,resource_group,gitlab-functions,gitlab-ci-local,ci-lint,reference
  summary: Depth files, checks scripts, templates and dated facts behind the gitlab-ci-quality rule
user-invocable: false
---

# gitlab-ci-quality-reference

Depth for the `gitlab-ci-quality` rule, installed with it. The rule index says which file fits the task. Read that one file; do not read the set.

| File | Holds |
|---|---|
| [rules-and-workflow.md](rules-and-workflow.md) | `rules:` over `only:`, every job ruled in MR mode, the one-pipeline-per-push `workflow:rules` block, rule order, `workflow:rules:variables` first match, `changes` guards and paths, manual jobs, `$CI_PIPELINE_SOURCE` values, merge-gating jobs, the context matrix, merge settings (GL-FLOW-01 to 11, 19, 20, 65) |
| [includes-and-reuse.md](includes-and-reuse.md) | Array keys that replace instead of merge, anchors across files, dropping inherited `variables:`, include-time variables, YAML 1.1 values, dynamic child pipelines, task runners in CI (GL-FLOW-12 to 14, 17, 18, 35, 51 to 54) |
| [run-control.md](run-control.md) | `needs` on removable jobs, `needs` with `dependencies`, `trigger:` strategy and child files, values and artifacts to children, auto-cancel, `interruptible`, `resource_group`, `timeout`, `retry`, tag-release ancestry, commit-back loop guards, a deploy wait that must fail, an upload that must fail, no release by commit text (GL-FLOW-15, 16, 21 to 34, 50, 60, 62 to 64, 66, 67) |
| [inputs.md](inputs.md) | Typed inputs, pipeline-level defaults, descriptions, `posix_escape` and constrained inputs, RE2 `regex`, null defaults, no `component.*` in `spec`, rules interpolation, function limits, inputs versus variables (GL-INPUT-01 to 11) |
| [components.md](components.md) | Layout under `templates/`, what a component body may define, collision-safe names, stages, no literal host, image inputs, the rules input, version keys, MAJOR bumps, project split, consumer variables a component reads, no predefined `CI_*` assignment (GL-COMP-01 to 12) |
| [catalog-release.md](catalog-release.md) | The self-test at the commit under test, proving emitted jobs, the one `release:` job, the release image, the anchored SemVer gate, release order, tag approval, generated README input tables, rejected tags (GL-CAT-01, 02, 04 to 09, 17) |
| [consuming-components.md](consuming-components.md) | SHA pins with version comments, no `@~latest` or partial versions, no `include:remote`, `include:project` refs, reading the diff before a bump, mirrors, Renovate, `include: template:` (GL-CAT-10 to 16, 18) |
| [tokens-and-secrets.md](tokens-and-secrets.md) | `id_tokens` and `aud`, OIDC trust on immutable IDs, `sub` components, credential-job rules, job-token pushes, the job-token allowlist, secrets in logs, pipeline variables, masked values downstream, forks, protected environments, project-identity guards, credentials as arguments, auto-merged bot MRs, Duo agent config (GL-SEC-01 to 14, 23 to 26, 28 to 30, 32, 50 to 53) |
| [supply-chain.md](supply-chain.md) | Protected caches, cache keys by slug and content, image tags and digests, runner tags, runner config, tool downloads with checksums, mutable tags pushed from MR pipelines, encoded payloads (GL-SEC-15 to 22, 27, 31, 33) |
| [functions.md](functions.md) | The Experiment gate, current names, `run:` jobs without scripts, `env:` instead of `${{ }}` in scripts, `vars.NAME`, the two-document `func.yml`, OCI references and publishing, auth, outputs, cleanup, tests, results files (GL-FUNC-01 to 18) |
| [lint-and-local.md](lint-and-local.md) | yamllint, check-jsonschema and gitlab-ci-local, exit 3 and `SKIP`, CI Lint static and dry run, the lint token, glab at the desk, `merged_yaml` checks, what a local run or CI Lint cannot claim, waiting on a pipeline with glab (GL-GATE-01 to 17, GL-FLOW-61) |
| [references/facts.md](references/facts.md) | GitLab versions, defaults, limits, tiers, deprecations and tool versions with refresh intervals (GL-F01 to GL-F52) |

## checks/

Scripts the rule's Gate and the depth files' verification blocks run. Set `CHECKS=.claude/skills/gitlab-ci-quality-reference/checks` (`${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills/gitlab-ci-quality-reference/checks` when installed globally). Feed each awk script a file list from `gl_files.sh` through `xargs -0 -r awk -f`. Every awk script is POSIX awk (gawk, mawk and busybox awk) and takes patterns from the environment. Each one except `file_gate.awk` prints `FILE:LINE: message` or `FILE: message` per finding, and prints nothing when clean. A `.sh` or `.py` check exits 0 clean, 1 on findings and 2 when it did not run (it prints `did not run: <reason>`), and carries `--self-test`; `server_lint.sh` exits 3 instead when it skipped the server layer. Python scripts need Python 3.11 and the standard library, run as `python3 -I`, and take `--help`. Each check proves itself on `checks/fixtures/<stem>/`, a bad and a good twin; `sh "$CHECKS"/selftest.sh` runs them all.

| Script | Rules | Reads or runs |
|---|---|---|
| [gl_files.sh](checks/gl_files.sh) | every block and every Gate step | the NUL-separated file lists: `pipeline` (with every `include: local:` file, `.gitlab/ci/` in any letter case), `templates` (root `templates/`), `all`, `schema` (prints `SKIP check-jsonschema` for a two-document file, one that writes `!reference` as a mapping value, or one with an `environment:` mapping that has `action:` and no `name:`); `all` also follows `include: local:` from component templates, `func` (`func.yml`, `step.yml` and the files a `func:` names), `scripts` and `runs` (func files plus the files with a `run:` job, which GL-FUNC-05 reads); `include:` follows `local:` with or without a slash and a shorthand string item; a `.gitlab-ci.yml` under `templates/` or `examples/` is not a pipeline; run from the repository root |
| [local_gate.sh](checks/local_gate.sh) | GL-GATE-01, 04, 06 | `gitlab-ci-local --preview` or `--validate-dependency-chain`; `merged` also runs `gljobs.awk` over the preview (Gate step 7); prints `ok gitlab-ci-local MODE` on success, `SKIP` for a `run:` job and `did not run:` for a fetch failure (an HTTP 429 is named), a project with no pipeline file, or a known misfire (`tags: []` from a component, a `key: null` unset, a `number` input with a null default); runs a CI config path outside the root through `--file`; removes the `.gitlab-ci-local/` directory it created; Gate steps 3, 4 and 7 |
| [image_refs.awk](checks/image_refs.awk) | GL-SEC-18 | pipeline, template and function files; prints an `image:` value, a `name:` under `image:` or `services:`, or an image variable (`CI_IMAGE:`) with no digest and no tag (`[MUST]`) or with a tag that holds no digit and no variable (`[SHOULD]`); skips every other `name:` and everything under `run:` |
| [input_script.awk](checks/input_script.awk) | GL-INPUT-04 | pipeline and template files; prints each `$[[ inputs.x ]]` inside a `script:`, `before_script:` or `after_script:` body |
| [trigger_files.awk](checks/trigger_files.awk) | GL-FLOW-22 | pipeline and template files; prints each `trigger:` line and the `.yml` names inside its block |
| [include_ref.awk](checks/include_ref.awk) | GL-CAT-13 | pipeline files; prints each `project:` list item with no `ref:` |
| [file_gate.awk](checks/file_gate.awk) | blocks in any depth file | a git-fed file list; prints each file that matches `HAS` (and `ALSO`) and lacks `LACKS`, all from the environment |
| [gljobs.awk](checks/gljobs.awk) | GL-FLOW-01, 21, 23, 26, 27, 29, 31, 32, 33 | pipeline and template files; prints `only`/`except`, trigger, deploy-class (`resource_group:`, `environment:`, Pages, a publishing `run:` step), timeout and retry findings per job, and `default:` retry; Gate step 7, on the source files and on the merged preview. A `(lock-only jobs are exempt)`, `only a label?`, `registry push only`, `read: extends` or `read them` line is read, not fixed |
| [workflow_rules.awk](checks/workflow_rules.awk) | GL-FLOW-03 | the root `workflow:rules` block; prints each GL-FLOW-03 count that fails, such as an open-MR guard without the MR-event accept above it, job rules on `merge_request_event` under a workflow with no MR accept, or a job with no `rules:` under an MR workflow; a final bare `- when: always` with no guard above it prints a `read:` line; Gate step 7c |
| [changes_paths.awk](checks/changes_paths.awk) | GL-FLOW-08 | `rules:changes` paths; prints a leading `./`, a `//` or a trailing slash |
| [include_vars.awk](checks/include_vars.awk) | GL-FLOW-17 | `include:` values; prints a variable that is not available at include time |
| [func_job_scripts.awk](checks/func_job_scripts.awk) | GL-FUNC-04 | jobs with `run:`; prints a job-level `script`, `before_script` or `after_script` |
| [func_default_scripts.awk](checks/func_default_scripts.awk) | GL-FUNC-04 | files with a `run:` job; prints a top-level or `default:` script that the runner skips |
| [func_script_inject.awk](checks/func_script_inject.awk) | GL-FUNC-05 | `run:` jobs and `func.yml`; prints a `${{ }}` inside a script body; Gate step 8 |
| [func_exec_inject.awk](checks/func_exec_inject.awk) | GL-FUNC-05 | `func.yml` `exec` commands; prints a `${{ }}` inside a `-c` command |
| [gl_lint.py](checks/gl_lint.py) | `spec`: GL-INPUT-01, 02, 03, 05, 06, GL-COMP-07; `vars`: GL-FLOW-18, GL-GATE-17; `trig`: GL-SEC-13; `tags`: GL-SEC-20; `semver`: GL-CAT-06 | `python3 -I gl_lint.py SUB FILE...`; a YAML-subset reader (block maps and sequences, `&anchor`, `*alias` and `<<` merges, colon keys, wrapped and multi-line scalars, one-level flow collections) that reports content it cannot place (a complex `?` key, an unknown construct) under `did not run` and exits 2. It skips `func.yml` and `step.yml`, prints `NODESC` without failing, reads `NODEFAULT` only in a file named `.gitlab-ci.yml`, and `tags` counts a `default:` in any listed file and tags through `<<` or `extends`; Gate steps 5 and 6 |
| [func_yml.sh](checks/func_yml.sh) | GL-FUNC-07 | each `func.yml` and `step.yml`; checks for exactly two documents and validates them with `check-jsonschema` against the schemas vendored in `checks/schemas/`; prints the decisive schema message and its severity (`[SHOULD ...]` for an unknown key, `[MUST ...]` for a bad name), and skips this skill's own fixtures when it lists files |
| [server_lint.sh](checks/server_lint.sh) | GL-GATE-05, 09, 13, 15, 16, 17 | CI Lint static and dry-run GETs with `GL_LINT_TOKEN`; fails on `valid:false` and on `$[[` in `merged_yaml`; without a token prints `SKIP` and `NOT RUN` and exits 3; Gate step 9 |
| [selftest.sh](checks/selftest.sh) | every script above | each check over its `fixtures/` twins, plus `gl_lint.py --self-test`; prints `selftest ok: N checks` |

## templates/

Copy and adapt. These `.yml` files sit under `templates/`, so editing one loads the `gitlab-ci-quality` rule; that is intended.

| Template | Holds | Rows |
|---|---|---|
| [workflow-rules.yml](templates/workflow-rules.yml) | The MR-mode `workflow:rules` block, with the branch-mode alternative commented | GL-FLOW-03 |
| [lint-job.gitlab-ci.yml](templates/lint-job.gitlab-ci.yml) | A gate job: pinned tool installs, the offline layer through the same scripts as the Gate, `server_lint.sh`, `allow_failure: exit_codes: 3`, MR-pipeline rules, a timeout | GL-GATE-01 to 09, 13 |
| [deploy-job.yml](templates/deploy-job.yml) | A deploy-class job: `interruptible: false`, one `resource_group:`, default-branch and tag rules, `timeout`, an `environment:` mapping with `deployment_tier`, `id_tokens` with `aud`, `cache: []` | GL-FLOW-26 to 31, GL-SEC-01, 05, 24 |
| [ancestry-job.yml](templates/ancestry-job.yml) | The tag-release ancestry job | GL-FLOW-50 |
| [renovate.json](templates/renovate.json) | The `customManagers` block that keeps `@<sha> # x.y.z` component pins updated | GL-CAT-16 |
