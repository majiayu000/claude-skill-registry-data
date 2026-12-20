---
name: ci-cd
description: 'Use when setting up or modifying CI/CD pipelines, quality gates, test runners, or deployment pipeline configuration through workflow files, built minimal, fast, and inside a time budget by default. Not for triggering a deployment.'
---

# Author pipelines and deployment configuration that stay local

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Someone needs a pipeline created or changed: quality gates, test runners, a deployment strategy, all expressed as workflow and deployment configuration files in the repository. Your job is to write exactly those files with gates in a fixed blocking order, secrets referenced but never stored, a deployment stage that can roll back, and local validation proving the files parse and the gates run. Nothing here deploys, publishes, configures credentials remotely, or mutates any remote system. Edited files are version controlled, so rollback is restoring them from VCS to the pre edit state.

## Confirm the provider and the file set before writing

First bound the scope: the work is authoring or modifying CI workflow and deployment configuration files in the repository. No deployments, no published artifacts, no branch protection changes, no secrets placed in a remote manager, no remote mutation. Enumerate the exact files this skill creates or edits, show the set to the user before mutation, and write only those files.

Then identify the CI provider and the target ecosystem from existing configuration (`.github/workflows/` versus `.gitlab-ci.yml`) or from the verified repository remote URL. Never assume; when the provider is ambiguous, stop and ask rather than defaulting to GitHub. For GitLab bind host and project separately: the host comes from the remote URL or `GITLAB_HOST` (GitLab.com, Dedicated, or self managed) and the project is the full `GROUP[/SUBGROUP]/PROJECT` path; for forks bind source and target projects separately.

Gather the rest of the inputs before authoring: the quality gates the project requires (defaulting to the fixed gate order below), the ecosystem commands realizing each gate, the deployment target with its rollback strategy whenever a deployment stage is in scope, any required deployment secrets, environment names, or build commands (supplied by the user; this skill never invents credentials), and the existing pipeline to modify when this is a change rather than a creation. Missing ecosystem commands stop the run; ask the user and never invent commands. An unsupported CI provider stops the run; report it and never guess a provider specific schema.

## Lay the gates in their fixed blocking order

Every PR or MR and every push to main passes the same sequence: lint, type check, unit tests, build, integration tests, E2E (optional at construction; when included, blocking), security audit, bundle size. The order is fixed across ecosystems; only the commands change. Representative commands: Node with `pnpm exec biome check .`, `pnpm exec tsc --noEmit`, `pnpm exec vitest run`, `pnpm run build`; Python with `uv run ruff check .`, `uv run ruff format --check .`, `uv run pyright`, `uv run pytest`, `uvx pip-audit`; Rust with `forge clippy`, `forge test`, `forge build`, `forge audit`. On GitLab the same order becomes `stages:` in `.gitlab-ci.yml` (one stage per gate, same sequence) with merge request pipelines scoped by `rules: - if: $CI_PIPELINE_SOURCE == 'merge_request_event'` (https://docs.gitlab.com/ci/pipelines/merge_request_pipelines/). Add no stages the user did not request.

Name the candidate each required check covers. Design for the head PR/MR pipeline by default. Add a GitHub `merge_group` trigger only when the repository uses a merge queue, because that event runs on the provider temporary merge of base plus queued heads (https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue; checked 2026-12-18); on GitLab, scope merge-train jobs with `rules: - if: $CI_PIPELINE_SOURCE == 'merge_request_event' && $CI_MERGE_REQUEST_EVENT_TYPE == 'merge_train'` only when merge trains are used, train-only under `merge_request_event` (https://docs.gitlab.com/ci/variables/predefined_variables/; https://docs.gitlab.com/ci/pipelines/merge_trains/; checked 2026-12-18). Use each trigger form only for its provider, and never present a `merge_group` or train pass as a head pass or as proof of merge. Assign a head verdict only to a pipeline whose SHA equals the MR head SHA; identify a detached MR pipeline (event type detached) as a head candidate only when its SHA equals the MR head SHA, and assign a detached head verdict only on that equality; classify pipelines with event type merged_result or merge_train separately as synthetic candidates, never as head verdicts (https://docs.gitlab.com/ci/pipelines/merge_request_pipelines/; https://docs.gitlab.com/ci/variables/predefined_variables/; checked 2026-12-18).

Every gate blocks. No applicable gate may be skipped. When lint fails, fix lint; when a test fails, fix the code. Never disable the rule or skip the test, and never re run a flaky test instead of fixing the flakiness.

## Keep the pipeline minimal, fast, and inside a time budget

These defaults apply to every pipeline you write or change, without being asked. A budget the user states replaces the matching default, and you never raise a line yourself.

| Line | Default | What it bounds |
|---|---|---|
| One job | 10 minutes | The job timeout, written into the file (`timeout-minutes` on GitHub, `timeout` on GitLab); never leave the provider default |
| Pull request pipeline | 10 minutes | Wall time from trigger to the last blocking gate |
| Workflow files | 1 for gates, 1 more per deployment target | The number of files that run on a change |
| Matrix entries | 1 per supported target the user names | Operating systems, runtimes, and versions |

Minimal:

- Write the fewest workflows, jobs, and steps that run every applicable gate. A gate with nothing to check in this project, such as bundle size for a library that ships no bundle, gets no job; list it as not applicable with the reason.
- Add each action, service, cache, and matrix entry only for a requirement you can name in one sentence. Prefer a plain command over a third-party action.
- Trigger each run once: a pull request and its push must not start the same jobs twice.
- When you change a pipeline, delete the jobs, steps, and variables the change makes dead. Before retiring a workflow or runner, verify locally which replacement job and runner cover each required trigger and check. Scan the remaining configuration for obsolete runner references and duplicate runs.

Fast:

- The fixed order decides what waits: a gate that needs an earlier gate's output starts after it, and the cheap gates come first so a lint or type error fails in seconds. Gates with no such dependency, and the shards of one gate, run in parallel. Every gate still blocks the merge.
- Cancel the superseded run when a pull request gets a new push. Never cancel a run on the default branch or a deployment.
- Cache dependencies keyed on the lockfile, and cache the compiler's incremental output where the toolchain supports it. Install from the lockfile only.
- Build once and hand the artifact to the later jobs; never rebuild per job.
- Fetch the shallowest history the jobs need.
- Split the tests into a fast tier and a slow tier. Shard a tier when its measured time is over the job line, or when it is the longest path of a pipeline over its line and sharding shortens that path after setup cost.
- Skip a job by changed paths only after you show the gate cannot apply to those paths, shared inputs included, and after you confirm how the forge treats the required check for a skipped job: a required check that never reports blocks the merge. Never skip a gate that applies.

A pipeline that cannot meet the pull request line with every gate blocking is not fixed by dropping a gate. Report the slowest jobs with the time each needs, and propose the cut: a cache, a split, or moving a named slow gate to the default branch, which needs the user's word. With no pipeline history to measure, write the timeouts, state that the wall time is unmeasured, and say which job you expect to be slowest.

## Reference secrets, never store them

Secrets enter the workflow file only as references to environment variables the provider supplies. Never store a secret in code or in workflow configuration. The user places secrets in the provider secret store out of band; this skill writes only the variable references. When a secret leaks into a config or code file, remove the secret from the file, rotate it, and re reference it as an env var before proceeding.

## Author the deployment stage with its way back

Configure the deployment pipeline stages (build, test, deploy) from the user supplied platform, environment, and commands, and include a defined rollback step. Add no stages the user did not request. Do not mark deployment configuration done while the rollback mechanism is missing.

## Validate locally and interpret filters with the provider grammar

A local synthetic candidate is not a hosted queue or train result. Require a local serial rehearsal only for an identified committed base/head candidate: test the exact integration of that current base and head in a disposable checkout with git merge-tree under the same trust rules as any untrusted head, and report it as a local serial rehearsal only (https://git-scm.com/docs/git-merge-tree; checked 2026-12-18). When no committed base/head candidate is identified, report rehearsal unavailable and retain local pipeline validation. Separate a matching integration candidate for that committed base/head (a GitHub merge_group run, or a GitLab pipeline with event type merged_result or merge_train; https://docs.gitlab.com/ci/variables/predefined_variables/; https://docs.gitlab.com/ci/pipelines/merge_request_pipelines/; checked 2026-12-18) from the head verdict even if both fail. Never create a remote trial by pushing a temporary integration ref, and never use the synthetic result to bypass a mandatory queue, a train, or unknown merge policy. If base or head moved, discard the rehearsal and recompute it from the re-read refs.

Run the project local check set (lint, build, test) against the pipeline definition, and run the platform local validation for the workflow file when one exists: `actionlint` for GitHub Actions, `glab ci lint [--dry-run] [--ref <branch>] [--include-jobs]` for GitLab (see https://docs.gitlab.com/cli/ci/lint/). No `glab mr` command carries a general dry run (the dry run surface is CI only), so preview MR effects by local computation or JSON reads, never by submitting. Never trigger a deployment.

Interpret trigger filters with the CI provider documented grammar, not a generic glob or regex engine. Before changing a filter, state the intended included and excluded events and verify representative boundary cases against that grammar; a numeric version triple is not a complete SemVer grammar. On GitLab this is the `rules:if` grammar (`$CI_PIPELINE_SOURCE == 'merge_request_event'`, branch patterns per https://docs.gitlab.com/ci/jobs/job_rules/). For action, tool, image, runner, and toolchain pins, record the primary source and resolved commit or artifact identity. Resolve annotated tags to their commit and verify asset digests through the applicable release source. Treat runner and runtime updates as possible compatibility floor changes; never claim a floor violation without target evidence. Distinguish YAML parsing, workflow validation, embedded shell analysis, and actual job execution; report which occurred and never imply shell checking merely because a workflow linter ran.

## Route an existing failure to its owner instead of rerunning it

When a CI run already failed, hand the failure back to the agent owning the change: copy the failing job name, the error text, and the repo state at failure, so the root cause gets fixed rather than re run. Skip this step when setting up a pipeline that never ran.

For a GitLab MR read the head pipeline with `glab ci get --merge-request <iid> -F json` (explicit host from the remote URL or `GITLAB_HOST`, project via `-R GROUP/PROJECT`; forks need source and target projects bound separately; note `-p` on this command selects a pipeline ID, it is not a page flag), enumerate every page on list reads (`glab ci list -P/--per-page` with `-p`, or `glab api --paginate` for REST reads), and pull logs with `glab ci trace <job>`; the bundled helper `python3 "<path-to-skill>/scripts/inspect_mr_checks.py" --host HOST --project GROUP/PROJECT --mr IID --json` is the scripted equivalent. Match the pipeline `sha` against the MR head SHA: a missing, skipped, or unrelated successful pipeline is not proof. When the MR head moved during review, prior pipeline and approval evidence is invalid; re read the MR head SHA and its pipeline before reporting gates green. Keep a GitLab train pipeline distinct from that MR head pipeline: read the train entry and its pipeline ID and SHA through `GET projects/:id/merge_trains/merge_requests/:iid` and bind the verdict to that SHA, never to the MR pipeline alone (https://docs.gitlab.com/api/merge_trains/; checked 2026-12-18). For a candidate failure, match GitHub merge_group runs by candidate SHA and GitLab train pipelines by the train entry pipeline ID and SHA, inspect the matched jobs, and report the candidate verdict separately from the head verdict; if the entry, matching run or pipeline, or its jobs cannot be read, explicitly identify the unavailable evidence rather than substituting the head verdict.

## When to stop instead

Stop with a report naming exactly what is missing and what was tried, leaving edited files in place for the user to correct (or reverting them to prior state on request), when any of these conditions occurs:

- Unsupported CI provider or missing ecosystem commands.
- A gate failure whose fix requires disabling the gate, skipping the test, or rerunning flake rather than fixing code or configuration.
- A leaked secret (rotate it before continuing) or a missing deployment rollback mechanism.
- A local validation failure (name the file and line, and never mark the pipeline verified while it fails).
- Queue or train policy is mandatory or unknown and a synthetic local result is offered as its substitute: stop; a local rehearsal never bypasses it.

Keep all completed gate configuration on a partial result, but never commit a pipeline missing a blocking gate, a secret boundary, or a rollback. Platform side merge gates (required approvals, unresolved discussions, draft state, project merge policy) are enforced by the forge, not authored here; never treat CI green as merge approval and never bypass those gates from pipeline configuration.

Before handing back, verify every element: every applicable gate present in order, the job timeouts written, the pipeline running on every PR or MR and push to main, secrets referenced via env vars, deployment carrying a rollback mechanism, and local schema validation passing.

## What you hand back

The written `.github/workflows/*.yml` or `.gitlab-ci.yml` (per the detected provider) plus deployment configuration files implementing the fixed gate order, blocking gates, secret references via environment variables, a deployment rollback mechanism with local schema validation, plus a report listing files written, per check pass or fail status, the time budget with the measured or unmeasured wall time, and the gates listed as not applicable. No deployment triggered.
