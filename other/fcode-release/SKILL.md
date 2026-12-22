---
name: fcode-release
description: Release a Factorial Code app to production — validate it, then request the release with `fcode app:releases:request` (or the console's Request release dialog), which tags a candidate on the dev workspace for review until a second person promotes a candidate into prod. Use when releasing, promoting, or deploying a Factorial Code (fcode) app's dev workspace to production, requesting, updating, discarding or checking a release, or pushing a dev- workspace's code to its prod- counterpart.
license: MIT
metadata:
  category: factorial-code
---

# Factorial Code — Release

A release works like a pull request. The release under review is the pull
request, and each **candidate** is a push to it: a tag of the App's `dev-…`
workspace in the cloud. A second person promotes one candidate into the
App's `prod-…` workspace from the release's review page in the dashboard.
Nobody pushes code to `prod-…` by hand: no `remote:add`, no clone pointed at
prod.

| git | fcode |
| --- | --- |
| `gh pr create` | `fcode app:releases:request 1.2.0` opens the release with candidate 1 |
| `git push` to the pull request | `fcode app:releases:request` adds the next candidate |
| `gh pr view` | `fcode app:releases:view` |
| `gh pr close` | `fcode app:releases:discard` |
| `gh pr merge` | **Promote** on the review page in the dashboard |

Requesting a release, for version `X`:

1. records the release `requested` (under review) and a candidate of it;
2. tags the dev workspace as that candidate, `X-rc.N.<id>` (a workspace
   version, see `fcode-core-concepts`). It does not touch production.

The tag job runs in the background and retries on its own when the platform
fails. When it gives up, the candidate stays untagged and can never be
promoted: request the version again to add a new candidate.

**Promotion** is a separate step on the review page: a second person
copies one tagged candidate into `prod-…`, and the requester of a candidate
cannot promote it. Release statuses: `requested` (under review),
`deploying` (being promoted), `deployed`, `failed`, `discarded`. The
lifecycle, the copy, and who may promote or discard: `fcode-ama`
(`references/journey.md` §8).

Gate every release with `fcode-code-validation` — see the procedure.

## Gotchas

- **A ✅ validation is required before requesting.** Run
  `fcode-code-validation` on the dev workspace first; while the report has
  Blockers, refuse to request. Only an explicit user override ("release
  anyway despite the Blockers") proceeds — record that the gate was
  overridden. The same gate applies before you add a candidate.
- **A candidate tags the cloud, not your files.** It tags dev as it is in
  the cloud. Changes only in a local checkout are not in the candidate: push
  them to dev (`fcode push`) and validate again first.
- **Requesting never reaches production.** The request only tags a
  candidate on dev. Production changes when a second person promotes a
  candidate. Never tell the user the code is live after a request.
- **Variables and workspace settings are never copied.** Promotion takes
  processes, modules, locales and dependency manifests. A variable dev owns
  that prod lacks must be set in prod by hand, in the prod workspace's
  variables page; the request lists them, so tell the user before they
  confirm. Settings such as the App's description for Factorial One are
  prod's own: edit them in the prod workspace's **Settings › Factorial** tab
  (`fcode-cli` §Workspace settings).
- **Promotion overwrites and deletes in prod.** The candidate's version of
  every process, module and locale replaces prod's, so a fix made only in
  prod is lost: port it to dev first. Every one prod has and the candidate
  doesn't is deleted, including a hotfix that only ever existed in prod. The
  request lists the deletions, not the overwrites; read the list to the user
  before they confirm.
- **The request's lists are a preview.** They compare dev with prod when
  the candidate is requested. Prod can change before promotion, for example
  with a hotfix made in prod. The review page diffs each candidate against
  prod as it is: tell the user that whoever promotes must check the
  deletions there, or run a fresh `--dry-run` first.
- **Prod's settings can name a deleted process.** Settings are not copied, so
  prod's can still point at a process on the deletion list (an error
  handler, `errorHandlerConfig.processSlug`). When the list has one, ask the
  user to check the prod workspace's Settings before confirming.
- **"Could not check production" means unknown, not empty.** When the request
  cannot read prod, it says so and still lets you request: the deletions and
  missing variables are unknown. Retry the dry run; request only if the user
  confirms knowing that. With `--json`, `preflight` is `null` and
  `preflightError` says why.
- **One release in progress per App.** While a release is under review
  (`requested`), `fcode app:releases:request` without a version, or with the
  same version, adds a candidate to it. Another version is refused: add a
  candidate, or discard the release with `fcode app:releases:discard` and
  then request the other version. While a release is `deploying`, every
  request is refused: wait for the promotion to finish. A `failed` release
  is not in progress and blocks nothing.
- **`--notes` against `--release-notes`.** `--notes` is the candidate's note,
  like a commit message. `--release-notes` is the release's note, like a pull
  request description; it appears in `CHANGELOG.md`. When the request opens
  the release without `--release-notes`, the release takes `--notes`. When
  it adds a candidate, the release notes change only with
  `--release-notes`.
- **Versions are semver, without `v`,** and higher than the last deployed
  release (`1.4.0`). A deployed version is refused. A `failed`
  or `discarded` version can be requested again, which adds a candidate to
  it, while it is still higher than the last deployed release. Without a
  version and with no release under review, the command suggests the next
  patch in a terminal and fails elsewhere.
- **Translations ship with the release.** Each candidate is checked for the
  copy it changes against the locales the `dev-` workspace's `settings.json`
  requires (`requiredLocales`, own or inherited); a blocking check stops
  Promote for everyone but operators. Translate before you request
  (`fcode-i18n` §Translating for a release). The request shows the check but
  never refuses on it.
- **Always confirm before requesting.** Summarize what promoting the
  candidate would change in prod (the deletions and the missing variables)
  and wait for an explicit yes — prod code serves live installations. Also
  confirm before you discard a release.

## Procedure

1. **Find the App folder.** The release commands run from a development
   team checkout (`fcode team:clone`, see `fcode-cli`): the App's folder, or
   anywhere inside its `app/`. Without one, clone the team first, or have the
   user use the console's **Request release** dialog (App page → Production
   tab), which shows the same checks.
2. **Validation gate.** Ensure a current ✅ `APP_VALIDATION_REPORT.md` exists
   for the dev workspace — run `fcode-code-validation` when it is missing or
   stale. On ❌, list the Blockers and refuse; proceed only on an explicit
   user override.
3. **Translations.** Run `fcode app:i18n:changes` inside the App's workspace
   (its `app/` checkout, or any `fcode clone dev-<app>`). When it lists
   copies for a required locale, translate them and push before you go on
   (`fcode-i18n` §Translating for a release). When neither `settings.json`
   nor `settings.inherited.json` sets `requiredLocales` and the App has copy,
   ask the user which languages it needs (`fcode-i18n` §Choosing the App's
   languages); if they want none, write `"requiredLocales": []` so later
   releases don't ask again, tell them what it lists, and carry on.
4. **Check the state:**

   ```sh
   fcode app:releases:view
   fcode app:releases:list
   ```

   `view` shows the release in progress, or else the newest one: its status,
   release notes, candidates newest first (number, tag, requester, note,
   tagged or failed to tag), whether the user can promote it or a second
   person must, and its review page. `list` reads the dashboard live:
   `deploying (copying)` means a promoted candidate is still being copied
   into prod. `CHANGELOG.md` shows the same releases but only changes on
   `fcode team:pull` or after a request.
   With a release in progress, follow the gotcha "One release in progress
   per App". Otherwise pick the version as the user wants it (patch, minor
   or major), within the gotcha "Versions are semver".
5. **Preview:**

   ```sh
   fcode app:releases:request <version> --notes "<what this candidate changes>" --dry-run
   ```

   Add `--release-notes "<what the release changes>"` when the release note
   differs from the candidate's. The command prints what promoting the
   candidate would do, and requests nothing:
   - **deleted from production**: processes, modules and locales prod has and
     dev doesn't;
   - **missing in production**: variables to set in prod by hand, with the
     link to prod's variables page;
   - **your local `app/` differs from dev**: local edits, or dev changes not
     pulled yet. Only the first matters, and they are not in the candidate;
   - **could not check production**: see the gotcha above;
   - **parents not pinned to `stable`**: every parent of dev that publishes
     `stable` must be pinned to it before a request. The summary names each
     one and how to pin it; with one listed, the request is refused, so fix
     it before you ask the user to confirm;
   - **translations**: the check of step 3 on the local `app/i18n/` files.
     When it says promotion is blocked, go back to step 3 unless the user
     wants an operator to promote past it.

   `Last change in dev` says when dev last changed and who changed it: check
   it matches what the user expects to release. When the request adds a
   candidate, the summary says which candidate number it adds.
6. **Confirm.** Show the user the version, whether the request opens the
   release or adds a candidate, the notes, and the lists from step 5. Wait
   for an explicit yes.
7. **Request:**

   ```sh
   fcode app:releases:request <version> --notes "<what this candidate changes>" --yes
   ```

   The command requests the release, waits up to five minutes for the
   candidate to be tagged on dev, and refreshes `CHANGELOG.md`. It does not
   pull `app/`: the version's own tag exists only once a candidate is
   promoted. Promotion tags prod with `X` and points the `X` alias on dev at
   the promoted candidate; run `fcode team:pull` then. It ends in one of three ways:
   - `✅ Release X requested: candidate N tagged on dev as X-rc.N.<id>.`
     (`updated` when it added a candidate; exit `0`), followed by the review
     page URL and `Run it on dev before promoting: fcode run <process>
     --version <tag>`.
   - `⚠️ … candidate N is still being tagged on dev` (exit `0`, or `1` with
     a `Could not follow the tagging…` prefix when the command stopped
     following it on a dashboard error): the tag job keeps retrying in the
     background. Follow it with `fcode app:releases:view`.
   - `Release X requested, but tagging candidate N on dev failed (<error>)`
     (exit `1`): read the error, fix the cause, and run
     `fcode app:releases:request` again to add a new candidate.

   `--json` (with `--yes` or `--dry-run`) prints the same as one JSON
   object: `action` is `opened` or `added`, `candidate` holds the candidate
   and its tag, `tag` is `tagged`, `running` or `failed`, `reviewUrl` is the
   review page, `i18n` is the translations check (null with `i18nError` when
   it could not run), and `followError` says why the command stopped
   following the tag job (exit `1`).
8. **Report the outcome:** the candidate tag, the review page URL, what
   promotion would delete from prod, and the variables the user still has to
   set there. Tell the user:
   - to try the candidate on dev before promotion with
     `fcode run <process> --version <tag>`;
   - that nothing is in production yet: a second person promotes a
     candidate from the review page, never its requester (`fcode-ama`);
   - to fix problems by pushing to dev and running
     `fcode app:releases:request` again, which adds the next candidate.

   After promotion, installations pinned to the `stable` alias get the
   release when it becomes stable: only the App's first deployed release
   does so on its own; a later one reaches them when an operator or a team
   admin moves `stable` to it. Installations that follow the
   prod workspace live, rather than `stable`, run the promoted code as soon
   as the copy ends.
9. **Discard, when asked.** To close a release without promoting it:

   ```sh
   fcode app:releases:discard [version] --yes
   ```

   Without a version it discards the release in progress. Confirm with the
   user first. `--json` prints the discarded release and needs `--yes`. The
   candidate tags stay on dev, and the version can be requested again. Who
   may discard which release: `fcode-ama` (`references/journey.md` §8).

## Errors

- **`Release X is under review, so Y cannot be requested`**: see the gotcha
  "One release in progress per App".
- **`Release X is being promoted into production`**: wait for the
  promotion; `fcode app:releases:view` shows it.
- **`Version X is not higher than Y`** or **`Release X is already
  deployed`**: pick another version; `fcode app:releases:list` shows the
  ones in use.
- **`You are not a member of this App`**: the user's session predates their
  team membership — `fcode login`, then retry.
- **`This App cannot be released`**: only an `active` or `published` App can
  be released; a suspended or archived one cannot.
- **`The dashboard does not know this App`**: the team folder is out of
  date — `fcode team:pull`, then retry.
- **`Release X cannot be requested`** after a summary that names parents not
  pinned to `stable`: pin each parent of dev that publishes `stable` to it,
  as the summary says, then request again.
- **`Release X not discarded: …`**: the user may not discard it; the
  message says who can.
