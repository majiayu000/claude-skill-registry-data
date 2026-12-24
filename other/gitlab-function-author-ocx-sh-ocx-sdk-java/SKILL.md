---
name: gitlab-function-author
description: Step-by-step authoring of a GitLab Function (formerly a CI/CD Step) behind an Experiment gate, from confirming the user wants an Experiment feature before any run or func keyword, writing func.yml as a typed spec plus one exec or run definition, passing inputs through env instead of textual expansion, testing with step-runner run, and publishing through the OCI build and publish builtins with exact pins. Use when someone asks to write, test, publish or call a GitLab Function, a func.yml or step.yml, or a run job, to migrate CI/CD Steps names, or wants a reusable step smaller than a job or a component on GitLab. Refuses to make Functions a production default without the user's consent. Not for script jobs or components, which gitlab-ci-quality and gitlab-component-author cover.
license: Apache-2.0
metadata:
  summary: Authors, tests and publishes a GitLab Function behind the Experiment gate against the GL-FUNC rows
  keywords: gitlab-functions,func.yml,step-runner,run,ci-cd-steps,oci,experiment,gitlab-ci,gitlab-function-author
  grim.requires.skills.gitlab-ci-quality-reference: "./gitlab-ci-quality-reference:0"
---

# gitlab-function-author

Contents: [Stop condition](#stop-condition) · [Before you start](#before-you-start) ·
[0 Experiment gate](#0-experiment-gate) · [1 Names](#1-names) · [2 func.yml](#2-funcyml) ·
[3 Inputs and cleanup](#3-inputs-variables-outputs-and-cleanup) · [4 Test](#4-test) ·
[5 Publish](#5-publish) · [6 Consume](#6-consume) · [7 Secrets](#7-secrets) ·
[8 Components](#8-components) · [Decision points](#decision-points) · [Refuse](#refuse) ·
[What agents get wrong](#what-agents-get-wrong-here) · [Dates and versions](#dates-and-versions) ·
[Siblings](#siblings)

The `gitlab-ci-quality` rule loads when an agent edits a `.gitlab-ci.yml` or a `func.yml`. This
skill is the explicit trigger: write, test, publish or call a GitLab Function. It cites rule IDs
and never restates a row. The rows, their rationale and their verification live in the
`gitlab-ci-quality-reference` skill.

## Stop condition

Stop when the owner has consented to an Experiment feature (step 0), the function passes its test
(step 4), and every Gate step of the `gitlab-ci-quality` rule has a pass, a finding or a named
`did not run:` with its reason. Stop at step 0 when consent is missing, and at step 5 until the
owner asks for a publish. Findings in files the change does not touch go under
`pre-existing findings:` and do not block. Re-run the Gate at most 3 times after the first run,
then report what remains and stop. gitlab-ci-local cannot run a `run:` job: it fails with
`<job> must have script specified` (GL-GATE-06), so Gate steps 3 and 4 are skipped by you with
`SKIP gitlab-ci-local: run: job (GL-GATE-06)`, and a green Gate says nothing about runner behaviour.
Say so.

## Before you start

- `GL_REF` is the `gitlab-ci-quality-reference` skill and `GL_AUTHOR` is this skill. Resolve both
  to the first directory that exists, project install first, global install second, catalog
  checkout third. A value the caller already set stays.

  ```sh
  for d in .claude/skills "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills" skills; do
    [ -d "$d/gitlab-ci-quality-reference" ] && : "${GL_REF:=$d/gitlab-ci-quality-reference}"
    [ -d "$d/gitlab-function-author" ] && : "${GL_AUTHOR:=$d/gitlab-function-author}"
  done
  export GL_REF GL_AUTHOR GL_CHECKS="$GL_REF/checks" CHECKS="$GL_REF/checks"   # CHECKS is the name the rule's Gate reads
  ```

  If `GL_REF` is empty, print `did not run: gitlab-ci-quality-reference not installed` and stop.
  Every later `$GL_REF`, `$GL_AUTHOR` and `$GL_CHECKS` means this resolution, and `templates/` in
  this file means `$GL_AUTHOR/templates/`.
- A project-level install under `.claude/skills/` carries `func.yml` fixtures and templates that
  the checks glob would read as the function's files. Add the install to the local exclude before
  the first run, and never commit it into the repository that holds the function. `.git` is a file
  in a linked worktree or a submodule, so ask git for the path:
  `p=$(git rev-parse --git-path info/exclude) && mkdir -p "$(dirname "$p")" && printf '%s\n' '.claude/skills/' >> "$p"`.
- Tools: `step-runner` and `jq` for the test, `check-jsonschema` for `func_yml.sh`, `git`, and a
  POSIX shell. Name each missing one under `did not run:`. A missing tool is not a pass.
- Work from the repository root. Copy a template and edit the copy.
- Read only the depth file a step names. Do not read the set.

## 0. Experiment gate

This step is a refusal, not a warning. Before any `run:` or `func:` keyword, state this to the
owner, with the date:

> GitLab Functions is an Experiment, subject to breaking changes. OCI loading needs Runner 18.9
> or newer. Runner 19.6.2 is the version this skill was measured on. (as of 2026-12, [GL-F37])

Then ask: "Do you want GitLab Functions in this project, knowing that?" (GL-FUNC-01).

| Answer | Do |
|---|---|
| Yes, in so many words, or the task text already asks for Functions | go to step 1 |
| No, or no answer | write one `script:` job in `.gitlab-ci.yml` that runs the same command, say why, and stop |
| The runner is older than 18.9, or its version is unknown | ask for the version. Below 18.9, write that `script:` job and stop |
| No human can answer (a headless run) and the task text does not ask for Functions | print the statement, write no file, report `consent: missing` and stop |

Record the consent as `consent: owner-yes` or `consent: task-text`, and the runner version, in the
hand-off. A task that only says "reuse this logic across jobs" does not ask for Functions: a
component, a hidden job or `extends` can serve it, so offer those first. A task that says "write a
func.yml" or "use the run: keyword" asks for Functions, but still gets the statement above.

Done: consent and the runner version are recorded, or a `script:` job replaced the function, or the
run reported `consent: missing`.

## 1. Names

Read `$GL_REF/functions.md`. Use the 2026 names only (GL-FUNC-02):

| Write | Never write |
|---|---|
| `func:` | `step:` |
| `func.yml` | `step.yml` |
| `${{ func_dir }}` | `${{ step_dir }}` |
| `${{ vars.X }}` | `${{ job.X }}` |
| `builtin://function/oci/build` and `/publish` | `builtin://step/...` |

The old names still parse, and no schema flags them, so an agent that copies an older example
ships them. Migrating a CI/CD Steps project means renaming each one and re-running the test.

Never write the `action:` step form (GL-FUNC-03). It always fetches at `main` and cannot be pinned.
Replace it with a function or a `script` step.

Never tell the owner that a feature flag or `gitlab-runner exec` is needed, and never print
step-runner 0.47.0 as available (GL-FUNC-16). The runner docker-executor page still names
`FF_USE_NATIVE_STEPS` (introduced 17.6.0, off by default, fetched 2026-12-11) and the step-runner
README says it is required, but a `run:` job ran on Runner 19.6.2 without it. Runner 18.9 to 19.5 is
not measured: when a `run:` job does nothing there, say that the flag is the first thing to try.
Take Functions facts from the Functions pages, the runner pages and the step-runner Releases API,
never from a changelog head.

Done: no old name remains in the files you touched.

## 2. func.yml

Copy `templates/func.yml`. A function is a directory with a `func.yml` of exactly two YAML
documents (GL-FUNC-07):

- Document 1 is `spec:` with `inputs:` and `outputs:`. Give every input and output a `type`:
  `string`, `number`, `boolean`, `struct` or `array`. Use only the keys `type`, `default` and
  `sensitive`. A `description`, `options` or `regex` key fails the published schema (`spec.json`),
  and a hyphenated name fails at load. step-runner 0.46.0, run locally on 2026-12-11, accepted a
  `description`, an `options`, a `regex` and an unknown key on an input, and GitLab's own example
  functions ship `description` on their inputs: so write none, but do not tell the owner the
  runtime refuses one, and do not rewrite a working function only for it. Document the inputs in a
  README.
- Document 2 is one `exec:` or `run:` definition. Name steps, inputs, outputs and env keys to match
  `^[a-zA-Z_][a-zA-Z0-9_]*$`.

Choose the definition:

| Use | When |
|---|---|
| `exec:` | the function runs one command and returns outputs. A `script` step has no outputs |
| `run:` | the function composes other steps, each with its own `script:` or `func:` |

A file that predates the rename has a `type: exec` or `type: steps` line in document 2 (and
`steps:` where `run:` now stands). Delete the `type:` line and name the key `exec:` or `run:`.
The schema error is `Additional properties are not allowed ('exec', 'type' were unexpected)`, and
`func_yml.sh` prints only `definition document fails step.json`: look for that `type:` line first.

Validate the file you wrote. With no argument the check lists every `func.yml` and `step.yml` git
knows (and prints `func_yml: no func.yml or step.yml listed` when there is none). Pass the path of a
function file that has another name. It prints nothing when clean:

```sh
sh "$GL_CHECKS"/func_yml.sh func.yml    # <dir>/func.yml for a function in a directory
```

A `description` key under an output prints `$.spec.outputs: {...} is not of type 'string'`: the
message does not name the key, so look for `description` there first.

Gate step 8b of the rule calls `func_yml.sh` too. A function file with another name is not listed
by it: run that one by hand and list it under `ran:`.

Done: `func_yml.sh` is clean.

## 3. Inputs, variables, outputs and cleanup

Read `$GL_REF/functions.md` for the rows. Expansion of `${{ }}` is textual and runs before the
shell starts, so a value becomes shell source.

- Inputs. Never put `${{ }}` that carries an input, a variable or a step output into a `script:`
  body or into an `exec` command that starts with `bash -c` or `sh -c`. Map the value to `env:` and
  read `"$VAR"`, or pass it as an argv element (GL-FUNC-05). A secret goes through `env:` only,
  never as an argv element: an argument is visible in the process list. The same holds inside a
  `script:` step: log in with `--password-stdin`, never `docker login -p "$TOKEN"` (`-p` seen in 3
  trees of one slice, 2026-12-11). The three credential
  functions GitLab publishes (`docker-auth`, `upload-to-package-registry`, `create-gitlab-release`)
  all take the secret through `env:` (GL-FUNC-18).
  The check lists every `${{ }}` in a script body except the runner paths (`export_file`,
  `output_file`, `func_dir`, `step_dir`, `work_dir`) and a short list of predefined variables that
  hold a number, a SHA or a fixed value (`vars.CI_PIPELINE_IID`, `CI_COMMIT_SHA`,
  `CI_DEFAULT_BRANCH` and the like, see the header of `func_script_inject.awk`). The old `job.`
  spelling, `CI_PROJECT_DIR` and an expression that combines two exempt values still print: read
  each, and clear a real one with an `env:` mapping (`EXPORT: ${{ export_file }}`, then `> "$EXPORT"`), which the check goes silent on.
  A step output is not exempt: one read from the repository's own file on a default-branch job is
  low in substance, and still a hit.
- Job variables. Read them only as `${{ vars.NAME }}`. Never `${{ env.CI_* }}`, and never `$CI_*`
  inside a script without an `env:` mapping (GL-FUNC-06). Job variables are not environment
  variables inside a function.
- Outputs. Declare every output in `spec.outputs`. Write each as one JSON line with `jq`, never
  `echo`, and export only scalars. Return outputs from `exec` functions (GL-FUNC-11).
- Cleanup. A step that creates a temp resource or logs in owns a `trap`. A later step never cleans
  up after a failed one (GL-FUNC-12).
- Jobs. A job with `run:` has no job-level `script`, `before_script` or `after_script`, and a
  top-level or `default:` `before_script` never runs in it (GL-FUNC-04). Put that setup in a
  `run:` step.

Run the checks. Each prints nothing when clean:

The lists include new, untracked files, because a plain `git ls-files` lists none of a function
that is not yet added and the checks then print nothing and read as clean:

```sh
git ls-files -z --cached --others --exclude-standard -- ':(glob)**/func.yml' ':(glob)**/step.yml' ':(glob)**/.gitlab-ci.yml' ':(glob).gitlab/ci/**/*.yml' | xargs -0 -r awk -f "$GL_CHECKS"/func_script_inject.awk
git ls-files -z --cached --others --exclude-standard -- ':(glob)**/func.yml' ':(glob)**/step.yml' | xargs -0 -r awk -f "$GL_CHECKS"/func_exec_inject.awk
git ls-files -z --cached --others --exclude-standard -- ':(glob)**/.gitlab-ci.yml' ':(glob).gitlab/ci/**/*.yml' | xargs -0 -r awk -f "$GL_CHECKS"/func_job_scripts.awk
git ls-files -z --cached --others --exclude-standard -- ':(glob)**/.gitlab-ci.yml' ':(glob).gitlab/ci/**/*.yml' | xargs -0 -r awk -f "$GL_CHECKS"/func_default_scripts.awk
```

A function file with another name, referenced as `func: ./steps/name.yml`, is read by hand with
the same rows: no list above names it.

Read each hit. A hit on a non-shell `-c` flag with argv input is a false hit.

Gate steps 3, 4 and 7b of the rule (gitlab-ci-local) cannot read a `run:` job, and the Gate
scripts print `SKIP gitlab-ci-local: run: job (GL-GATE-06)` for it themselves. Run them as written,
report the SKIP line under `did not run:`, and read the retry, deploy and trigger keys of the
classic jobs of that file by hand.

Never add a `script:` to a `run:` job to make it pass.

Done: the four checks print nothing, or each hit is read and explained.

## 4. Test

Read `references/step-runner.md`. Copy `templates/test.sh` beside the function, edit its five
settings (any of them can change; the self-test follows), and run its self-test first:

```sh
sh test.sh --self-test
sh test.sh
```

The self-test builds a stub step-runner and requires the good twin to pass and the three bad twins
(wrong output value, failed status, misspelt input accepted) to fail. A test script that never went
red on a bad twin proves nothing (GL-FUNC-13).

The test runs `step-runner run ./<dir> --inputs ... --step-results-file F`, asserts `status` and
`subStepResults[0].outputs`, runs a negative test with a misspelt input, and deletes `F` on every
exit path. Step-runner v0.46.0 rejects an undeclared input and checks no value types (as of 2026-12
[GL-F38]), so a real call per input shape is the only guard. Add one run per input type (a
number, a boolean, an array) by running `test.sh` again with the settings overridden:

```sh
INPUTS='name=bob
count=3
loud=true' OUT_VALUE='bob x3 loud=true' sh test.sh
```

A boolean reaches the command as `true` and an array as JSON text such as `["a","b"]`. A function in
a directory is tested with `FN_DIR=./<dir> sh test.sh`. `INPUTS=''` runs a function with no inputs.

A failed run prints step-runner's stderr under `FAIL run exits non-zero`: read it first. A function
whose `exec` runs a compiled binary from `${{ func_dir }}` (GitLab's `random` example runs
`${func_dir}/random`) fails with `fork/exec ./random: no such file or directory` until that binary
exists there. Run the project's build (`make build`) and copy the result next to `func.yml`, then
test; or test the published OCI image in a pipeline. Say which in the hand-off.

Do not pass `--write-steps-results` in a job that handles tokens (GL-FUNC-14).

Done: `test.sh` passes with a real `step-runner`. With no `step-runner` installed, report
`did not run: step-runner not installed` and do not publish.

## 5. Publish

Stop and ask unless the owner asked for a publish. A published `X.Y.Z` is never overwritten or
deleted (GL-FUNC-09).

Copy `templates/publish.gitlab-ci.yml`. It carries the shape of GL-FUNC-09, GL-FUNC-10 and
GL-FUNC-17:

- Two jobs, `build_function` then `publish_function`, with `function-image.tar` as the artifact
  between them, through `builtin://function/oci/build` and `builtin://function/oci/publish`.
  Never `docker push`, `crane`, `skopeo` or `oras` a function.
- Both jobs run only on a tag that is the version in strict semver: `X.Y.Z`, no `v` prefix, no
  `+build`. A release candidate is `X.Y.Z-rc1`. Fix a bad release by publishing the next patch.
  GitLab's own function repositories (5 of 5 read on 2026-12-11) instead publish
  `1.0.${{ job.CI_PIPELINE_IID }}` from the default branch behind a manual job, and the Functions
  docs example writes a literal `version`. Treat a manual default-branch publish as a deviation
  from this template, worth a line in the hand-off, not as a defect on its own. An automatic
  publish on any ref is a finding. A pipeline-IID version cannot be rebuilt from a tag, and a
  published number is never reused, so a wrong build locks it.
- An `ancestry` job gates the publish, as in the template: a tag filter selects by name only, so
  anyone who may push a tag would publish an unmerged commit with the registry credential
  (GL-FLOW-50). `PUBLISH_PASSWORD` is masked and protected, and the tag pattern is a protected tag.
  A protected variable reaches only protected refs, so an unprotected tag push cannot read it.
- A `builtin://docker/auth` step runs before the publish, with the password from a masked CI/CD
  variable through `${{ vars.X }}`. Never store `DOCKER_AUTH_CONFIG` as a File-type variable, and
  never rely on a bare `DOCKER_AUTH_CONFIG` variable on Runner 19.6.2: a pull and a publish fail with
  401 (GL-FUNC-10, [GL-F39]).
- `files:` maps the path in the repository to the path in the image, source first. A function at
  the root writes `func.yml: func.yml`. A function in `greeter/` writes `greeter/func.yml:
  func.yml`, and every sidecar file the same way. The reverse fails at build with
  `stat func.yml: no such file or directory`.
- `platforms`: a function that holds only scripts publishes once as `generic/generic`. A function
  that ships a native binary lists one key per `os/arch` its runners use (GL-FUNC-17).

Before the first real release, push an `X.Y.Z-rc1` tag and read the published tag. Passing
`version: ${{ vars.CI_COMMIT_TAG }}` is not measured in a pipeline, and the rc tag moves only its
own tag. The publish auth path on the runner is not measured either; say so in the hand-off.

Done: the pipeline shape matches, and the hand-off lists the variables the owner must set
(`PUBLISH_USER`, and `PUBLISH_PASSWORD` masked and protected), the protected tag pattern, and the
first tag to push.

## 6. Consume

Calling a function is the same rule set. A `func:` reference (GL-FUNC-08):

| Source | Form |
|---|---|
| Third-party OCI function | `registry.example.com/org/fn@sha256:<64 hex>` with the tag in a comment |
| Same-organisation function | `registry.example.com/org/fn:MAJOR.MINOR.PATCH`, exact |
| In this repository | `./path/to/fn`, `../x` or `.` |
| Built in | `builtin://function/oci/build`, `builtin://function/oci/publish`, `builtin://docker/auth` |

The Functions docs example writes `func: registry.gitlab.com/.../docker-auth:1`: that is a
floating `:MAJOR` reference, which this table forbids. Write the exact tag (`docker-auth:0.0.13` on
the day it was read) or the digest, and `builtin://docker/auth` where the runner carries it
(step-runner 0.46.0 contains the `docker/auth` builtin; the docs list only `oci/build` and
`oci/publish` as builtins, so read the runner's version before relying on it).

Always write the registry host. A reference without one falls through to deprecated Git loading.
Never write `:latest`, `:MAJOR`, `:MAJOR.MINOR` or an untagged reference, because each is
re-resolved on every run. Never write `func: ${{ inputs.* }}` or a step-output reference, because
it swaps code with no diff. Write `func: ${{ vars.X }}` only when this repository's own
`variables:` sets `X` to a compliant reference and the project restricts who may set pipeline
variables.

Before the first private `func:`, add the `builtin://docker/auth` step shown in the publish
template. When a function other than the builtin handles the login, pin it by digest, because it
receives the password.

Done: every `func:` line in the files you touched matches a row of the table.

## 7. Secrets

Read `$GL_REF/tokens-and-secrets.md` when a function handles a token (GL-FUNC-14).

- A steps-results file is a secret. Do not pass `--write-steps-results` in a job that handles
  tokens. If the file is kept, set `artifacts:access: developer` and `expire_in`.
- `sensitive: true` is not redaction. On Runner 19.6.2 a `sensitive: true` input and output printed
  in clear in the job log (as of 2026-12 [GL-F48]).
- Pass a secret to a function only from a masked CI/CD variable. Never print or return a value
  derived from it: reversed, sliced, case-changed or hashed. Only the masked value and its base64
  form were replaced in the log; a reversed copy printed in clear.

Done: every `sensitive: true` hit has a caller that passes a masked variable, and no step prints a
transform of it.

## 8. Components

A component published to other teams defaults to `script:` jobs (GL-FUNC-15). A `run:` job forces
Experiment status and the Runner 18.9 floor on every consumer. When a component carries one:

- Put the `run:` path behind an opt-in input whose default is off.
- State "Experiment" and the Runner 18.9 floor in the README, with the date.
- Read the component rules through `gitlab-component-author`.

Done: the opt-in input and the README sentence exist, or the component has no `run:` path.

## Decision points

| Point | Decide | Default |
|---|---|---|
| Consent | Experiment gate, step 0 (GL-FUNC-01) | none: refuse |
| Definition | `exec:` for one command with outputs, `run:` to compose steps | `exec:` |
| Contents | scripts only, or a native binary (GL-FUNC-17) | scripts only |
| Registry | the project registry, or a private one that needs `docker/auth` (GL-FUNC-10) | project registry |
| Pin | digest for a third party, exact semver for the same organisation (GL-FUNC-08) | digest |
| Version source | the tag is the version, `X.Y.Z` (GL-FUNC-09). A manual default-branch publish is a named deviation | tag |

## Refuse

Decline, say which row forbids it, and offer the compliant form.

- Make Functions a production default without the owner's consent (GL-FUNC-01).
- Write `step:`, `step.yml`, `${{ step_dir }}` or `builtin://step/...` (GL-FUNC-02).
- Write the `action:` step (GL-FUNC-03).
- `docker push`, `crane`, `skopeo` or `oras` a function (GL-FUNC-09).
- State that `FF_USE_NATIVE_STEPS` or `gitlab-runner exec` is required, or print step-runner
  0.47.0 as available (GL-FUNC-16).
- Put `${{ }}` into a script body or a `bash -c` command (GL-FUNC-05).
- Overwrite or delete a published `X.Y.Z` (GL-FUNC-09).
- Pass `--write-steps-results` in a job that handles tokens (GL-FUNC-14).
- Add job-level `script:` next to `run:` to satisfy a tool (GL-GATE-06).

## What agents get wrong here

Cite the row; the fix is in the depth file.

- Recall Steps as Beta or GA and ship an Experiment as a production default (GL-FUNC-01).
- Copy an older example with `step:` and `step.yml`, which still parse (GL-FUNC-02).
- Write `echo "hello ${{ inputs.who }}"`, so `$(id)` in an input runs (GL-FUNC-05).
- Read `$CI_COMMIT_SHA` in a script and get an empty string (GL-FUNC-06).
- Add `description:` or `options:` to a function input, carried over from component inputs
  (GL-FUNC-07).
- Reference a function as `registry/group/fn:1`, which floats, or with no registry host, which
  falls through to Git (GL-FUNC-08).
- Publish with `docker push`, and the build's tag lookup fails (GL-FUNC-09).
- Rely on `DOCKER_AUTH_CONFIG` and get a 401 (GL-FUNC-10).
- Build output JSON with `echo`, which breaks on a quote (GL-FUNC-11).
- Expect a later step to clean up after a failed one (GL-FUNC-12).
- Test only the happy path, and miss that a misspelt input is accepted by the caller (GL-FUNC-13).
- Trust `sensitive: true` to hide a secret (GL-FUNC-14), or pass a secret as an argv element
  (step 3).
- Publish on every tag with an unprotected password and no ancestry job, so any pushed tag
  publishes (GL-FLOW-50, GL-SEC-11).
- Copy the docs' `docker-auth:1` example and ship a floating reference (GL-FUNC-08).
- Build a per-architecture matrix for a script, or publish one architecture of a binary
  (GL-FUNC-17).
- Add `before_script` under `default:` next to a `run:` job, which is accepted and skipped
  (GL-FUNC-04).

## Dates and versions

Read 2026-12-11. Each fact is a row of `$GL_REF/references/facts.md`; when a row is past its
refresh interval, say so in the hand-off.

| Fact | Row |
|---|---|
| Functions is an Experiment. OCI loading needs Runner 18.9 or newer | [GL-F37] |
| step-runner v0.46.0 is the latest release. v0.47.0 is unreleased | [GL-F38] |
| Runner 19.6.2 bundles step-runner 0.46.0 | [GL-F39] |
| Measured stack: CE 19.6.3, Runner 19.6.2, docker executor, Linux amd64 | [GL-F48] |
| gitlab-ci-local 4.78.0 cannot run `run:` | [GL-F43] |

Not measured: GitLab.com, Runner 18.9 to 19.5, the Kubernetes, Shell and Windows executors, the
results file on the runner path and publish authentication on the runner.

## Siblings

- `gitlab-ci-quality-reference`: the rows, checks and templates this skill cites.
- `gitlab-component-author`: a Catalog component. A component that carries a `run:` path follows
  step 8.
- `ci-diagnose`: a failing `run:` job or publish pipeline.
- `ci-review`: grade an existing function against the rule set.
