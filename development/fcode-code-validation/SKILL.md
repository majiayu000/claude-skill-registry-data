---
name: fcode-code-validation
description: Pre-production review of a Factorial Code app — clone the workspace read-only, run the static check catalog, classify findings as Blocker/Warning/Suggestion, and write APP_VALIDATION_REPORT.md with a ✅/❌ promotion verdict. Use when validating, reviewing, or auditing a Factorial Code (fcode) app or workspace before a release, or when asked whether an app is ready to ship; or headless on a release candidate tag, writing a JSON report as well.
license: MIT
metadata:
  category: factorial-code
---

# Factorial Code — App validation

A pre-flight for the platform's own release validation (its criteria are in
`fcode-ama` references/journey.md §8), run locally before the release is
requested, adding the review dimensions a human gatekeeper would: forms and
lifecycle, i18n, logging hygiene, security, email abuse.

It serves two audiences with the same procedure: an app developer
self-checking before requesting a release, and a platform reviewer gating
one. Either way the input is a workspace ("team") slug and the output is
`APP_VALIDATION_REPORT.md` in the cloned workspace plus a ✅/❌ verdict in
chat.

Given a **candidate tag** as well, the review runs headless on that release
candidate instead of on the live workspace — see *Reviewing a candidate tag*.

This skill owns only the procedure, the check catalog, the severities, and
the report format. Every *rule* it checks is owned by another skill and
cited on the catalog row — read the owner when a finding needs context.

## Gotchas

- **This review is read-only.** The only permitted writes are the clone
  itself and `APP_VALIDATION_REPORT.md`. Never `fcode push`, never
  `--force`, never `settings:versions:create` / `settings:aliases:set`, never edit
  workspace files, never `fcode add` the report.
- **Never `fcode run` during the review.** Processes may call real APIs
  with credentials inherited from parent workspaces
  (`fcode-core-concepts`). This is a *static* review of code and config.
- **The clone slug is an encoded `dev-…` token, not the app's UUID** from
  the browser URL — copy it from the app's "How to build locally" guide on
  its Development tab (see `fcode-cli`). A UUID-shaped slug will not clone.
- **Any Blocker → ❌.** Warnings and Suggestions never flip the verdict.
- **Ambiguity blocks the review.** If the user names a development team
  with several apps, or it's unclear which workspace (`dev-` / `deploy-` /
  `prod-`) to review, list the candidates and ask before cloning. `dev-` is
  the normal review target.
- **`********` placeholders in pulled variables are normal** — a masked
  secret is never a finding, and the review never needs real secret values.
  Never ask for them.
- **A failing `fcode clone`** usually means UUID confusion or missing
  access — point at the access flow in `fcode-ama`; don't retry blindly.
- **A mixed JS/Python workspace is fine** — review each process with its
  own language's rules and note the mix in the report header.
- **Review only what the workspace owns.** Inherited resources — modules,
  processes, and variables from `parentTeams` parents,
  `variables.inherited.env`, `i18n/<locale>.inherited.yaml` — were already
  validated when their owning workspace was published. Don't audit their
  content; findings may only concern how *this* workspace uses them.

## Reviewing a candidate tag

The platform runs this skill on every release candidate, without a person:
the input is the `dev-` workspace slug plus the candidate's tag (for example
`1.2.0-rc.2.ab12cd`). Without a tag, nothing below applies.

- **Never ask.** No disambiguation, no install, no question about
  divergence. Anything that would need a person is a failed run: a missing
  `fcode` CLI or one older than 3.3.0 (`fcode --version`; older ones do not
  pull the processes and modules deleted live, so the review would miss
  them), a failed `fcode clone` or `fcode pull`, or a tag that no
  process or module has under `versions/<tag>/`. In that last case, `error`
  names the global CLI setting `ignoreProcessVersions=true` as a possible
  cause: it makes `fcode pull` skip the process version folders.
- **The candidate is what the tag holds.** A tag covers every process and
  module the workspace owned when it was created, each in
  `processes/<slug>/versions/<tag>/` and `modules/<slug>/versions/<tag>/`;
  dependency manifests are in `dependencies/versions/<tag>/`. Take the list
  of processes and modules from those folders, never from live: a live
  process without the folder was created after the tag and is out of the
  review. A process or module deleted from live after the tag is still in
  the clone, read-only, with its `versions/<tag>/` folder: it ships with the
  candidate, so review it like the others, and never report the deletion
  itself as a finding.
- **Read code at the tag, the rest from live.** The tag holds a process's
  source, `README.md` and `parametersSchema.json`, and a module's source.
  Everything else is not versioned, so read it from the live working copy:
  `metadata.json` (webhook, form, UI trigger, `factorial` block),
  `settings.json`, the variables files, `variables.meta.json`, `i18n/`, and
  process-scoped dependency files. Report which side each finding's evidence
  comes from (`references/checks.md` lists the checks that read live).
- **Locations name the logical file.** Cite `processes/<slug>/index.js:12`,
  not the `versions/<tag>/` path. Line numbers come from the side the
  evidence was read from: the tag's for code, live for the rest.
- **Write both reports.** `APP_VALIDATION_REPORT.md` as usual, and
  `APP_VALIDATION_REPORT.json` next to it in the shape
  `references/report-template.md` defines. On a failed run, write the JSON
  with `"status": "failed"` and the reason whenever the workspace folder
  exists; the caller treats a missing JSON as failed too. The Markdown report
  is optional on a failed run: the caller reads only the JSON.

## Severity model

| Severity | Meaning | Effect on verdict |
|---|---|---|
| Blocker | Breaks at runtime, mishandles credentials, exposes the platform's mail domain to abuse, or fails a criterion the platform release gate checks | Any one → ❌ |
| Warning | Violates a documented rule; expect reviewer pushback or future breakage | Advisory |
| Suggestion | Improvement aligned with platform conventions | Advisory |

## Procedure

1. **Resolve the workspace.** Confirm the slug is the encoded token (see
   Gotchas) and which workspace kind it is; disambiguate with the user when
   needed. Record the kind in the report header. With a candidate tag, the
   workspace is the given `dev-` slug and nothing is asked.
2. **Acquire.** Missing CLI: ask the user, then
   `pnpm install -g @factorialco/fcode-cli` — the one permitted install.
   Fresh copy: `fcode clone <workspace-slug> --skipSkillsSetup`. Already
   cloned: `fcode pull`; on divergence never `--force` — ask whether to
   review the local state as-is and record the answer in the report header.
   With a candidate tag, any of these that needs a person is a failed run,
   and the tag must have pulled under `versions/<tag>/`.
3. **Inventory** (read-only). Detect the language per process (`index.js`
   vs `main.py`). List processes, modules, lifecycle slugs, and webhook/form
   settings from each `processes/<slug>/metadata.json`; read `settings.json`,
   the three variables files, `variables.meta.json`, and `i18n/`. Run
   `fcode status`, `fcode variables:status`, `fcode settings:status`, and
   `fcode i18n:status`. Separate owned from inherited as you go — the
   catalog applies to owned resources only (see Gotchas). With a candidate
   tag, the processes and modules are the ones under `versions/<tag>/`, their
   code is read there, and the status commands are skipped.
4. **Run the check catalog.** Read `references/checks.md` and evaluate
   every check against the inventory, recording `file:line` evidence.
   Whether step 2 was a fresh clone or a pre-existing local workspace
   decides if the STRUCT layout checks run fully or are marked
   "N/A — fresh clone". With a candidate tag, follow `references/checks.md`
   *Reviewing a candidate tag* instead: it says which checks are N/A and
   which read live.
5. **Classify.** Apply each catalog row's severity; deviate only where the
   row allows it, and say why in the finding.
6. **Write the report** to `<workspace>/APP_VALIDATION_REPORT.md` following
   `references/report-template.md`, overwriting any previous run. With a
   candidate tag, also write `<workspace>/APP_VALIDATION_REPORT.json`.
7. **Print the verdict in chat**: the ✅/❌ line, per-severity counts, and
   the Blocker titles. With a candidate tag, end with the path of the JSON
   report and its `status`.

## Check categories

`STRUCT` · `LANG` · `FORM` · `I18N` · `SEC` · `MAIL` · `REUSE` · `LOG` ·
`LIFE` · `REL` — the full catalog, with per-check severities and owner
citations, is in `references/checks.md`.
