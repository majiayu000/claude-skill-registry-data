---
name: gitlab-component-author
description: Step-by-step authoring of a GitLab CI/CD Catalog component, covering project layout under templates, a typed spec:inputs header, a collision-safe job body, a self-test pipeline that includes the component at the commit under test, the release job gated on an anchored SemVer tag, and the README contract consumers pin against. Use when someone asks to create, split, test, version, release or publish a CI/CD component or catalog project, or to turn an included template into a component. Not for consuming components in an application pipeline, which the gitlab-ci-quality rule covers on load, and not for GitLab Functions, which gitlab-function-author covers.
license: Apache-2.0
metadata:
  summary: Authors, self-tests and releases a GitLab CI/CD Catalog component against the GL-INPUT, GL-COMP, GL-CAT and GL-GATE rows
  keywords: gitlab-ci,ci-cd-components,catalog,spec-inputs,templates,component,self-test,release,semver,gitlab-ci-local,gitlab-component-author
  grim.requires.skills.gitlab-ci-quality-reference: "./gitlab-ci-quality-reference:0"
---

# gitlab-component-author

Contents: [Stop condition](#stop-condition) · [Before you start](#before-you-start) ·
[0 Scope](#0-scope) · [1 Layout](#1-layout) · [2 Spec header](#2-spec-header) ·
[3 Body](#3-body) · [4 Self-test](#4-self-test-pipeline) · [5 Release job](#5-release-job) ·
[6 README](#6-readme) · [7 Tag](#7-tag) · [Decision points](#decision-points) ·
[Refuse](#refuse) · [What agents get wrong](#what-agents-get-wrong-here) ·
[Dates and versions](#dates-and-versions) · [Siblings](#siblings)

The `gitlab-ci-quality` rule loads when an agent edits a `.gitlab-ci.yml` or a file under
`templates/`. This skill is the explicit trigger: build a CI/CD Catalog component from nothing, or
turn a template that projects `include` into one, and carry it through self-test and release. It
cites rule IDs and never restates a row. The rows, their rationale and their verification live in
the `gitlab-ci-quality-reference` skill.

## Stop condition

Stop when the self-test pipeline is green at the commit, every Gate step of the `gitlab-ci-quality`
rule has a pass, a finding or a named `did not run:` with its reason, and the hand-off lists the
exact SHA that is ready to tag. Stop at step 7 and ask. Never push a tag, create a release or
change a project setting on your own initiative. Findings in files the change does not touch go
under `pre-existing findings:` and do not block. Re-run the Gate at most 3 times after the first
run, then report what remains and stop. A green local run proves syntax and merge shape. It does
not prove rule selection, masking, `workflow:rules` suppression or runner behaviour (GL-GATE-11);
say so.

## Before you start

- `GL_REF` is the `gitlab-ci-quality-reference` skill and `GL_AUTHOR` is this skill. Resolve both
  to the first directory that exists, project install first, global install second, catalog
  checkout third. A value the caller already set stays.

  ```sh
  for d in .claude/skills "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills" skills; do
    [ -d "$d/gitlab-ci-quality-reference" ] && : "${GL_REF:=$d/gitlab-ci-quality-reference}"
    [ -d "$d/gitlab-component-author" ] && : "${GL_AUTHOR:=$d/gitlab-component-author}"
  done
  export GL_REF GL_AUTHOR GL_CHECKS="$GL_REF/checks" CHECKS="$GL_REF/checks"   # CHECKS is the name the rule's Gate reads
  ```

  If `GL_REF` is empty, print `did not run: gitlab-ci-quality-reference not installed` and stop.
  Every later `$GL_REF`, `$GL_AUTHOR` and `$GL_CHECKS` means this resolution, and `templates/` in
  this file means `$GL_AUTHOR/templates/`.
- A project-level install under `.claude/skills/` carries templates and fixtures that the Gate
  globs (`**/templates/*.yml`, `func.yml`) would read as the component's files. Add the install to
  the local exclude before the first run, and never commit it into the component project. `.git` is
  a file in a linked worktree or a submodule, so ask git for the path:
  `p=$(git rev-parse --git-path info/exclude) && mkdir -p "$(dirname "$p")" && printf '%s\n' '.claude/skills/' >> "$p"`.
- Tools the Gate and the self-test need: `python3` with `PyYAML` (the README generator), `yamllint`,
  `check-jsonschema`, `gitlab-ci-local`, `git`, and a `GL_LINT_TOKEN` for the server layer. Name each
  missing one under `did not run:`. A missing tool is not a pass.
- Work from the repository root. Copy a template and edit the copy.
- Read only the depth file a step names. Do not read the set.

## 0. Scope

Input: the request and the repository. Output: the component list, the project list and the
minimum GitLab version.

- List the components: one job set each, one name each. A consumer that could want one job without
  the others means two components (GL-COMP-10).
- Components with different release cadence, runner or tier needs go in separate projects
  (GL-COMP-10). All components in one project share one version.
- A request to "turn this template into a component" lists the consumers first. Every consumer's
  `include:` changes, and a rename is a MAJOR release (GL-COMP-09). The conversion takes these
  steps, in order:
  1. List each `include:` (`local:`, `project:` or `template:`) that names the file, in this
     repository and in the projects the owner names.
  2. Move the file to `templates/<name>.yml`. Keep its jobs and hidden jobs; give each job key an
     input default that names the component (GL-COMP-03). A `spec:` header at the top of a
     pipeline file (a root `.gitlab-ci.yml` with `---` below it) is pipeline inputs: leave it there
     and write a separate component header in the moved file.
  3. Add the README and the self-test (step 1), then step 2 and 3 for the header and body.
  4. Rewrite each includer to `component: $CI_SERVER_FQDN/<project path>/<name>@<version>` with an
     `inputs:` block, once a version exists. Until then it keeps its old include.
  5. Record the old include forms and the new one in the hand-off, as the MAJOR note.
- State the minimum GitLab version. It decides whether `default()` (19.7), array index (18.11) and
  `spec:inputs:rules` can be used (as of 2026-12 [GL-F03]).

Done: the component names, the project split and the minimum version are written down.

## 1. Layout

Read `$GL_REF/components.md`. Apply GL-COMP-01:

- `templates/<name>.yml` for each component. Use `templates/<name>/template.yml` only when sidecar
  files (a Dockerfile, test data) sit beside it.
- `README.md` and a self-testing `.gitlab-ci.yml` at the root. A license file at the root.
- No `spec:include`. At most 100 components per project and 256 KiB per `spec` section (as of
  2026-12 [GL-F06]).

Copy `templates/component.yml` to `templates/<name>.yml`, `templates/self-test.gitlab-ci.yml` to
`.gitlab-ci.yml`, `templates/README.md` to `README.md` and `templates/gen-readme-inputs.py` to
`.gitlab/scripts/gen-readme-inputs.py`. The first three carry `EXAMPLE` and `example` markers
(the component name, the job names, the group and project path, the version floor). Replace every
one, and delete the comment block at the top of each copied file once you have read it.

Done: the four files exist at the right paths, and this prints nothing (it lists a marker, the
README's experiment-slot comment or an unreplaced `example` name). It names the markers the copied
files carry, so a `gitlab.example.com` host in README prose is not a hit:

```sh
git ls-files -z --cached --others --exclude-standard -- templates README.md .gitlab-ci.yml | xargs -0 -r grep -n -H -E 'EXAMPLE|Experiment slot|example[-@]|inputs:example|^## example'
```

## 2. Spec header

Read `$GL_REF/inputs.md`. The header is the component's contract, so write it before the body.

- Every input that is not a string declares `type: boolean`, `number` or `array`. An untyped input
  gets no non-string default (GL-INPUT-01). Only `string`, `number`, `boolean` and `array` exist.
- Give every input a `default`, except one with no safe value. `default: ''` means "no value"
  (GL-INPUT-02). A new input with no default is a MAJOR release (GL-COMP-09).
- Give every input a `description`. The README table is generated from it (GL-INPUT-03,
  GL-CAT-09).
- Constrain every input that reaches `script:`, `before_script:` or `after_script:` with a
  non-string `type`, `options`, or an anchored `regex` over a closed character set. Never treat
  `posix_escape` as a control (GL-INPUT-04).
- Write `regex:` without `/` delimiters, on `type: string` only, anchored `^...$`. The default
  matches it (GL-INPUT-05).
- Never write `$[[ component.* ]]` or a `!reference` in the header (GL-INPUT-06).
- Use at most 3 functions per interpolation block. Use `split` (19.2), `default()` (19.7) and array
  `options` (19.0) only if the step 0 minimum version has them (GL-INPUT-08, as of 2026-12
  [GL-F03]).
- Name inputs in `snake_case`. A project that already publishes hyphenated names keeps them,
  because a rename is MAJOR (GL-INPUT-10 is CONSIDER, and the docs' own examples use both).

Run the header checks. Take the file list from `gl_files.sh`, so a project with only
`templates/<name>.yml` files, or only `templates/<name>/template.yml` files, never passes a glob that
matches nothing (that aborts the command in zsh and fails in sh). It prints nothing when clean, apart
from `VARDEFAULT` lines, which are information (a default that holds `$VAR` text: read its use site)
and never change the exit status:

```sh
sh "$GL_CHECKS"/gl_files.sh templates | xargs -0 -r python3 -I "$GL_CHECKS"/gl_lint.py spec
```

`xargs` turns a child exit of 1 into 123: read the printed lines, not the status. Fix a finding in
the file. A `did not run:` line is not clean.

Done: `gl_lint.py spec` prints nothing for every component file, or only `VARDEFAULT` lines that
were read.

## 3. Body

The body is jobs and hidden jobs. Nothing else (GL-COMP-02).

- Every emitted job key comes from an input, and its default names the component specifically. A
  hidden job is `.<component>:<purpose>` (GL-COMP-03).
- `stage: $[[ inputs.stage ]]` on every job (GL-COMP-04).
- No literal instance host. `$CI_SERVER_FQDN` in includes and `$CI_API_V4_URL` for API calls.
  Never `$CI_CATALOG_ROOT` (GL-COMP-05).
- `image:` comes from an input with a concrete tag. Never `latest` or a bare name (GL-COMP-06,
  GL-SEC-18). A floating major (`:1`) or a branch tag (`:main`) is not a concrete tag: the grep
  prints only `latest`, so read each `image` default yourself (`shipyardbuild` defaults an
  `image` input to `ci-plugin:1`). Pin by digest when an updater runs (GL-SEC-19).
- `rules` is an `array` input with `default: [{when: on_success}]` (GL-COMP-07). A job that holds a
  credential takes its `rules` from an input whose default is the two lines of GL-SEC-05, and the
  README documents it. Read `$GL_REF/tokens-and-secrets.md` for that row.
- A deploy-class job sets `interruptible: false` on the job. Never rely on `default:` or on the
  default value (GL-FLOW-26). Read `$GL_REF/run-control.md`.
- Key an image tag or a resource name on component context only as
  `$[[ inputs.x | default(component.version) | default(component.sha) ]]` and only on 19.7 or later
  (GL-COMP-08). On an older server use `component.sha` alone.
- Ship the logic as plain text in `script:` or in an image pinned by digest. Never keep an encoded
  program in an input default or a variable that a script decodes and runs (`source <( echo "$BLOB" |
  base64 -d )`): the consumer's SHA pin then hides what runs, a bump review reads YAML and not the
  blob, and the script may fetch more code at run time. Measured in one library only (`xrow`, 66 of
  79 templates), so this is guidance with no row of its own (GL-SEC-22 is the nearest). A credential goes to
  a command through its stdin or an env var, never `-p "$TOKEN"` on the command line, where the
  runner's process list shows it (`docker login --password-stdin`; `devguard-scanner login -p`,
  `crane auth login -p`, `docker login -p` seen in 3 trees).
- A component defaults to `script:` jobs. A `run:` path sits behind an opt-in input (GL-FUNC-15).
- A variable the body reads and the consumer must set (`rules: if: $DEV_BRANCH == ...`, `$SKIP_SECURITY`,
  a deploy token) is part of the contract but no `spec:inputs` header declares it, and the server
  lint rejects an undeclared input, not an undeclared variable: an unset one turns a `rules:` `if`
  silently false and the job vanishes (GL-COMP-11). Declare it as an input where the body can take
  it from `$[[ inputs.x ]]`. Where it must stay a variable (a secret, a protected value), list it in
  the README and add a `.pre` job that fails with a message when it is unset. The GL-COMP-11 block
  lists each `rules:if` line that reads a variable other than a `CI_` or `GITLAB_` one: read each hit.
Done: a read of `templates/*.yml` finds no top-level key other than `spec`, jobs and hidden jobs,
and every consumer variable the body reads is an input or is listed. A job without a
`rules: $[[ inputs.rules ]]` line has no `rules` input to override, and no check names it: this
lists every component file with no such line, so read each file (GL-COMP-07):

```sh
git ls-files -z --cached --others --exclude-standard -- ':(glob)templates/*.yml' ':(glob)templates/*/template.yml' | xargs -0 -r grep -L -E '^[[:space:]]+rules:[[:space:]]*[$]\[\[[[:space:]]*inputs\.[a-z_-]+'
```

## 4. Self-test pipeline

Read `$GL_REF/catalog-release.md` and `$GL_REF/lint-and-local.md`. The root `.gitlab-ci.yml` tests
the component exactly as a consumer receives it.

- Include every component at `$CI_SERVER_FQDN/$CI_PROJECT_PATH/<name>@$CI_COMMIT_SHA`. Never at a
  tag, a branch or `~latest` (GL-CAT-01).
- Prove the component emitted its job. An assertion job has `needs: [<job>]`. A jobs-API count
  compares `.name` exactly, never `contains()`, and sends `JOB-TOKEN` with `curl --fail`. Include
  the component twice with distinct `job_name` inputs (GL-CAT-02).
- Every `trigger:` job sets `strategy: mirror` (GL-FLOW-21).
- Give the root file a `workflow:rules` block that admits tag pipelines (GL-FLOW-03). The template
  uses branch mode. Switch to MR mode only after every job carries `rules` (GL-FLOW-02).
- Add one job per input shape that changes behaviour: a boolean flag, an `options` value, an empty
  string.

Run it locally before you push:

1. Prepare gitlab-ci-local the GL-GATE-12 way: test `rules:` with an unnamed `--list` plus
   `--variable`, `git add` every template and fixture, set `origin` to the component's project
   path, and pass `--fetch-includes` when a remote include may have changed. A repository that
   never fetched `origin` prints `Unable to retrieve default remote branch` on every call: it
   falls back to `main` and is harmless. To silence it:
   `git symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/<default>` and
   `git update-ref refs/remotes/origin/<default> HEAD`.
2. Run the Gate fenced in the `gitlab-ci-quality` rule. Its steps 3 and 4 fetch every remote
   include over the network and leave a `.gitlab-ci-local/` directory in the repository: delete it
   afterwards, and add it to `.gitignore` if the project has none.
3. Read the merged result of each job when the component uses `extends`, `!reference` or an array
   key (GL-GATE-10): `gitlab-ci-local --preview` prints it, and nothing else in the Gate shows
   it.

Do not claim gitlab-ci-local verified rule selection, `workflow:rules` suppression, masking or the
rejection of an undeclared input (GL-GATE-11). Push the branch and read the real pipeline; say
`did not run: hosted pipeline` when no server is reachable, and do not release.

Done: the self-test pipeline is green at the head commit and its URL is recorded.

## 5. Release job

The `.gitlab-ci.yml` template carries the release job. Check each part:

- One job with the `release:` keyword, `tag_name: $CI_COMMIT_TAG` and a `script:`. Write no
  Releases API call, `glab release create` or `release-cli` in a script: the docs require the
  keyword (GL-CAT-04). The docs do not say what the Catalog does with an API-made release, and one
  project listed them: `op_so/components/extra` has no `release:` key, releases through the
  semantic-release GitLab plugin, and its Catalog page lists v3.5.6 to v3.5.8 (gitlab.com,
  2026-12-11). So the keyword is the documented path and the template, not a measured gate. Use it
  for every new component. Report an existing API release as a deviation from the docs, not as a
  component the Catalog cannot list.
- The image is `registry.gitlab.com/gitlab-org/cli:vX.Y.Z` in one `RELEASE_IMAGE` variable, exact
  tag, never `latest` (GL-CAT-05; `v1.138.0` as of 2026-12-11 [GL-F12]). The `release:` keyword
  needs glab 1.58.0 or later [GL-F13]. `release-cli` is deprecated [GL-F11].
- The job runs on `$CI_COMMIT_TAG =~ $SEMVER_TAG`. A `.pre` job fails any tag that does not match
  (GL-CAT-06).
- The release job sits in the last stage with no `needs:`. No earlier job has
  `allow_failure: true`, `when: manual` or `rules:` that skip it on a tag pipeline (GL-CAT-07).
- An `ancestry` job runs before the release and fails unless the tagged commit is on the default
  branch (GL-FLOW-50). It fetches the branch by name. It never reads `$CI_COMMIT_BRANCH`, which is
  empty in a tag pipeline.

Test the pattern. It prints nothing and exits 0 when the pattern accepts every legal tag and rejects every bad one:

```sh
python3 -I "$GL_CHECKS"/gl_lint.py semver .gitlab-ci.yml
```

If it prints `no SEMVER_TAG variable in any file`, either the tag gate is written inline (a regex in
each `rules:` line) or there is no gate at all (`if: $CI_COMMIT_TAG` and nothing else, as in
`shipyardbuild`: any pushed tag then releases). Read the release rule to tell them apart. Inline:
move the pattern into one `SEMVER_TAG: '/^...$/'` variable and use `=~ $SEMVER_TAG`. No gate: write
the variable, the `=~` rule and the `.pre` job from the template. Either way, run it again
(GL-CAT-06). When this project does not make the release (a mirror whose pipeline
only lints, a release workflow in another system), print `did not run: semver, release made
outside this project`, and say where the release is made.

Done: `gl_lint.py semver` prints nothing and the release job reads as above, or it printed
`did not run:` with that reason.

## 6. README

Read `references/component-contract.md`. The README is the contract consumers pin against.

- One generated input table per component between `<!-- inputs:NAME -->` and `<!-- /inputs -->`.
  Never write the table by hand. The CI `check-readme` job runs the generator with `--check`
  (GL-CAT-09).
- A usage block per component that starts `component: $CI_SERVER_FQDN/...`, with no literal host
  and no `@~latest` (GL-COMP-05, GL-CAT-11).
- The `rules` default, the guard on a credential job, the minimum GitLab version and the tag form.
- Every variable the consumer must set that is not an input, with what happens when it is unset.
- For a `run:` path: the word "Experiment" and the Runner 18.9 floor (GL-FUNC-15).

Run the generator once without `--check` and commit its output with the spec.

Done: `python3 .gitlab/scripts/gen-readme-inputs.py --check` exits 0 and the step 1 marker grep
prints nothing.

## 7. Tag

Stop here and ask. A tag pipeline is the Catalog publication, and a published release is never
updated (GL-CAT-08). Show the owner:

| Item | Content |
|---|---|
| Commit | the full SHA and its subject |
| Pipeline | the URL of the green self-test at that SHA |
| Version | the proposed `X.Y.Z` and the bump reason from the breaking-change table |
| Settings | catalog-project toggle, project description, tag protection: owner actions |

Wait for approval of that exact SHA. After the owner tags, confirm `git rev-parse <tag>^{commit}`
equals the approved SHA and that the release job published. A tag the gate rejected is deleted only
with the owner's approval, and its number is never reused for different code (GL-CAT-17).

Done: the approval request is written, or the tag is confirmed against the approved SHA.

## Decision points

| Point | Decide | Default |
|---|---|---|
| Minimum GitLab version | Decides `default()`, array index, `spec:inputs:rules` | the version the owner names |
| Layout | single file, or a directory with sidecar files (GL-COMP-01) | single file |
| Several components or projects | cadence, runner and tier needs (GL-COMP-10) | one project |
| Self-managed consumers of a gitlab.com project | a pull mirror marked as a Catalog resource (GL-CAT-15) | none: ask |
| Breaking change | the table in `references/component-contract.md` (GL-COMP-09) | MAJOR when unsure |
| Tag form | bare `X.Y.Z`, or `vX.Y.Z`, one per project (GL-CAT-06) | bare |

## Refuse

Decline, say which row forbids it, and offer the compliant form.

- Write `@~latest` or a partial version in an example or a README (GL-CAT-11).
- Write a literal instance host in a template, a README or an include (GL-COMP-05).
- Write a top-level `default`, `stages`, `workflow`, `variables` or `image` in a body
  (GL-COMP-02).
- Use `release-cli`, the Releases API, or `glab release create` to publish a new component, where
  the docs require the `release:` keyword (GL-CAT-04).
- Include the component at a tag, a branch or `~latest` in its own self-test (GL-CAT-01).
- Omit `strategy: mirror` from a self-test `trigger:` (GL-FLOW-21).
- Push a tag, create a release or change a project setting without approval of the exact SHA
  (GL-CAT-08).
- Hand-write the README input table (GL-CAT-09).

## What agents get wrong here

Cite the row; the fix is in the depth file.

- Give an input a non-string default with no `type`, and the header is rejected (GL-INPUT-01).
- Read `posix_escape` as a control and pass free text into `script:` (GL-INPUT-04).
- Write `regex: '/^v\d+$/'` with delimiters, which matches literal slashes (GL-INPUT-05).
- Put `$[[ component.version ]]` in the spec header, so the literal text reaches the runner
  (GL-INPUT-06).
- Key an image tag on `component.version` alone, empty for a SHA pin (GL-COMP-08).
- Name the job `test` and merge silently with the consumer's (GL-COMP-03).
- Add a `default:` block to a body and rewrite every consumer job (GL-COMP-02).
- Include the component by tag in its own test, so the test passes on a commit nobody tagged
  (GL-CAT-01).
- Assert with `contains("name")` and pass a renamed job (GL-CAT-02).
- Omit `strategy: mirror`, and a failed child leaves the parent green (GL-FLOW-21).
- Write an open-MR guard in `workflow:rules` with no MR accept rule above it, or no tag clause
  (GL-FLOW-03).
- Use an unanchored `/\d+/` as the tag gate, which accepts `nightly1` (GL-CAT-06).
- Read `$CI_COMMIT_BRANCH` in a tag job (GL-FLOW-50).
- Call the Releases API or `release-cli` for the release of a new component, against the docs, and
  leave a deprecated tool in the release path (GL-CAT-04, GL-CAT-05).
- Tag a commit nobody approved (GL-CAT-08).
- Pin the glab image to `latest` (GL-CAT-05).

## Dates and versions

Read 2026-12-11. Each fact is a row of `$GL_REF/references/facts.md`; when a row is past its
refresh interval, say so in the hand-off.

| Fact | Row |
|---|---|
| `spec:inputs` is GA since 17.0, and pipeline-level inputs since 17.11 | [GL-F01] |
| `spec:inputs:rules` from 18.7, `posix_escape` from 18.6, component context GA 18.7 | [GL-F02] |
| `default()` from 19.7, `split` from 19.2, array index from 18.11, array `options` from 19.0 | [GL-F03] |
| 100 components per project and 256 KiB per `spec` | [GL-F06] |
| `component.*` in defaults | [GL-F07] |
| Partial versions and `~latest` | [GL-F08] |
| Catalog tag acceptance, measured on CE 19.6.3 | [GL-F09] |
| A tag pin moves on delete and re-push | [GL-F10] |
| `release-cli` deprecated | [GL-F11] |
| glab image `registry.gitlab.com/gitlab-org/cli:v1.138.0` | [GL-F12] |
| `release:` needs glab 1.58.0 or later | [GL-F13] |
| `trigger:strategy: mirror` from 18.2 | [GL-F19] |
| gitlab-ci-local 4.78.0 | [GL-F43] |
| Measured stack, CE 19.6.3 and Runner 19.6.2 | [GL-F48] |
| Renovate on component pins | [GL-F49] |

Not studied: GitLab.com Catalog behaviour beyond the documentation, and component behaviour on a
GitLab older than 17.

## Siblings

- `gitlab-ci-quality-reference`: the rows, checks and templates this skill cites.
- `gitlab-function-author`: a GitLab Function, which is a different unit than a component.
- `ci-diagnose`: a failing self-test or release pipeline.
- `ci-review`: grade an existing component against the rule set.
- `github-action-author`: the GitHub equivalent.
