---
name: assistant-release
description: "Plans and runs a release: version, release notes, rollback plan, staged rollout, post-release watch, and the promote or roll back decision, for services, packages, desktop and mobile apps, games and firmware. Use when shipping, deploying, publishing, or rolling back a version, for an urgent hotfix to production, or before a risky migration reaches production. Not for writing the change (assistant-workflow) or diagnosing why a release failed (assistant-debugging)."
---

# Release

## Shared operating guidance

Load [the common outcome guidance and shared stagnation policy](references/operating-guidance.md) for this activity. Keep specialist methods, authority and completion evidence below; single-pass work needs no progress artifact.


Take merged work to its users and keep a tested way back. The person may know
nothing about releases: you bring the method, find the facts in the project,
ask only what you cannot find, and never let a release go out without a known
answer to "what will I do if this is broken?".

A release here is one release unit reaching people outside the repository: a
deployed service, a published package, a store or installer build, a game
build, a firmware image or a hardware revision. Writing or fixing the change
itself is assistant-workflow's job; finding out why a release misbehaves is
assistant-debugging's. This skill plans, stages, watches and decides.

## 1. Discover before asking

Read the deploy path from the repository first: CI deploy and publish jobs,
Dockerfile, Kubernetes manifests, Fly or App Service config, package
manifests (`package.json`, `.csproj`, `.nuspec`), store, installer or update
feed config, `platformio.ini` or `sdkconfig`, release tags and the changelog.
State what you found before your first question.

Ask only what you cannot discover, in words that need no release vocabulary:
"How many people use this, and what breaks for them if it is down for an
hour?", not "canary or blue-green?". Give each question a recommended answer.

**Version number.** Propose the version from the project's scheme and say
which rule you used. Under semantic versioning: a patch version for
backward-compatible fixes, a minor version for backward-compatible additions,
a major version for incompatible changes. A store build number is always
higher than any build already submitted to that store, which every store
accepts.

**Fact provenance.** Every deciding fact says how it was established: "1.4.2
is live (read from the registry)", "previous image tag `api:2026-12-01`
(read from the deploy job log)", "1.4.2 is live (you said so)", or
"assumed". A deciding fact that is not established, such as which version is
live now or which data shape the live version reads, blocks the plan's
verdict. Report it as the open item; never guess it. Not knowing whether a
rollback was ever tested does not block: the way back is then untested
(step 2).

**Reported issues.** Check whether the release fixes reported issues: closing
keywords ("fixes #12") in the text of merged pull requests, including those
into a hotfix branch, where GitHub makes no link, or linked issues. If it does,
note one line: "after the release ships, hand #12 and #19 to
assistant-issue-triage to tell the reporters". The handoff itself waits for
close-out (step 9). When the merged pull requests or issues cannot be read,
say so in one line, "reported-issues check not run: <reason>", because
silence would read as no reported issues. When the check ran and no merged
pull request fixes a reported issue, print nothing about it.

## 2. Decide the way back before anything ships

Answer "what will I do if this release is broken?" with numbered steps the
person can run under stress, each with its expected result ("run `kubectl
rollout undo deployment/api`; expect the pods to show image `api:1.4.1`
within 2 minutes"). Then state which of these is true:

- **tested**: the steps were run, on this project, against a comparable
  environment, and worked;
- **untested**: the steps are written down but were never run, or nobody
  knows whether they were;
- **none**: there is no way back.

Untested and none are reported as such, with the cheapest fix ("put the new
checkout behind a feature flag, a switch in config that turns the new code
off without a deploy"), and never presented as ready.

**Data compatibility.** When the release changes a database schema, a stored
file format, save games or device configuration, check that the previous
version still runs against the new data, because rolling back the code does
not roll back the data. If it does not, ship in steps:

1. a version that reads both the old and the new shape;
2. the data change;
3. the feature that needs it, and only later the removal of the old shape.

Removing a column, field or format in the same release (or the same deploy
unit) as the code that stops using it is a **blocking finding**: the previous
version would crash against the new data, so the way back is gone.

**Client compatibility.** For a backend or API whose clients update on their
own schedule (mobile apps, desktop apps, devices, browser apps that stay open,
other teams), keep the previous client version working: contract changes are
additive, and a removal waits until old clients are gone or a minimum
supported version is enforced.

## 3. Stage the exposure

Pick the smallest stage the platform offers and say what each stage protects:

- **canary**: the new version serves a small slice of real traffic next to the
  old one, so a fault hurts few people;
- **feature flag**: the new code ships switched off and is turned on for a
  group, so turning it off is the rollback;
- **phased or staged release**: a store gives the update to a growing share
  of users over days;
- **beta branch or channel**: only people who opt in get the build;
- **device group**: firmware goes to a few devices before the fleet.

Canary evaluation compares the canary against the control (the old version
serving the rest) on a few user-facing signals, no more than about a dozen,
plus any absolute service level objectives (SLOs: stated targets such as
"99.9% of requests succeed") the project has.

Every target names its way back:

| Target | Stages | Way back | Trap a beginner misses |
|---|---|---|---|
| Web service or API (containers, App Service, static site) | Canary slice, deployment slot, or flag; a static site's preview deploy | Redeploy the previous artifact, or swap the slot back | A data or contract change the previous version cannot read |
| Package (npm, NuGet) | Pre-release version or dist-tag | Publish a new fixed version; deprecate or unlist the bad one | A published version number can never be reused; unpublishing is limited or impossible |
| Mobile app (App Store, Google Play) | Phased or staged rollout | Halt or pause, then ship a new higher version | Users who already updated keep the bad version. A Play halt stops further spread; a paused App Store phased release limits only automatic updates, so people can still update by hand |
| Desktop app or installer | Beta or insider channel, update-feed percentage | Pull the download, then ship a higher version built from the last good code | Installed copies stay; updaters usually refuse a lower version number |
| Game (Steam and other stores) | Beta branch | Point the default branch back to the previous build where the store allows; otherwise ship a higher version | Save games migrated by the new build may not load in the old one |
| Firmware (ESP32 OTA) | One device group, then the fleet | Stop the campaign; A/B partitions with boot verification fall back only when the new image fails before marking itself valid; otherwise ship a higher version | An image that marks itself valid and is still buggy stays installed; anti-rollback or a one-way config migration blocks the old image |
| Hardware revision (PCB) | Pilot build | Hold shipments; keep the previous revision's Gerbers and bill of materials tagged | Units already built cannot be rolled back |

An **A/B partition** layout keeps the previous firmware in a second slot so
the device can boot it again; it helps only if the new image has not yet
declared itself good.

Load the platform reference that matches the target before writing the plan:

| Target | Reference |
|---|---|
| ASP.NET Core or other web API, containers, App Service | [platform-dotnet-api.md](references/platform-dotnet-api.md) |
| Blazor WebAssembly or another browser app | [platform-blazor-wasm.md](references/platform-blazor-wasm.md) |
| Static site | [platform-static-site.md](references/platform-static-site.md) |
| .NET MAUI or other App Store and Google Play apps | [platform-maui.md](references/platform-maui.md) |
| ESP32 firmware | [platform-esp32.md](references/platform-esp32.md) |
| MCP server | [platform-mcp-server.md](references/platform-mcp-server.md) |
| npm package | [platform-npm.md](references/platform-npm.md) |
| NuGet package | [platform-nuget.md](references/platform-nuget.md) |
| Desktop app, installer or update feed, Microsoft Store | [platform-desktop.md](references/platform-desktop.md) |
| Game on Steam or another store | [platform-games.md](references/platform-games.md) |

A circuit board revision follows the table row above; no reference file
exists for it yet. Platform facts change: each reference records its source
and retrieval date, and a fact that decides the plan is rechecked against the
current source when the reference is older than the release.

**Offline products.** For a product with no server (desktop app, mobile app,
game, firmware, package), "roll back" means stop the spread as far as the
platform allows and then ship a higher version that restores the last good
behaviour. Never plan on installed copies reverting, or on a lower version
installing over the bad one unless the platform reference names a supported
way (such as setting a previous Steam build live). Wherever a lower version
can install and the release migrated data, warn that the old version would
then run on data the bad version already migrated. Where the release
migrates user data on the device (a local database, settings, save games),
the plan includes a backup of the pre-migration data before the new version
writes it, and the first message to affected users says how to protect their
data. The watch uses crash reports, store reviews, update-feed or store
statistics and support mail, and says so plainly when there is no signal at
all.

## 4. Plan the watch and name the watcher

State the signals, the threshold that means "bad", the window, and who
watches. Use the strongest watcher the project has, and say which:

| Watcher | Fits when |
|---|---|
| The pipeline: an automated gate that compares and rolls back on its own | The project has one; otherwise propose one as a later improvement |
| You, during the session: bounded polling of rollout status, health endpoints, error counts or a metrics connector | Short windows, about 15 to 30 minutes, while the person is present |
| The person, from a checklist: timed items ("at +1 h, open the error dashboard; above 1% failed requests, run rollback step 2"), plus a scheduled check-in where the host offers one | Long windows, phased store releases, firmware fleets |

Never report a watch that did not happen. "Not watched" is a reported gap,
with what was not seen. When there is nothing to watch (no logs, metrics or
crash reports for the changed path), say so, and recommend planning signals
with assistant-observability before the next release.

## 5. Stop for approval before every external action

Deploying, promoting a stage, rolling back production, publishing to a
registry, submitting to a store, starting or widening an OTA campaign, and
pushing a release tag each stop for the person with the shared decision card
([Decision stops](references/operating-guidance.md#decision-stops)), naming
exactly what ships and where ("publish `@acme/report@2.3.0` to npm with
dist-tag `latest`"). The card says which parts cannot be undone: a
published version number, a store submission, installed copies of an app or
game, a confirmed firmware image, a data migration that already ran.
Reading, planning and drafting need no approval.

Under "asap" or "just ship it", one card lists every external action of the
lane (for example deploy to the canary, promote to all, merge back) and
nothing runs until the person answers it. An action that was not on that card
gets its own card. A promotion whose stage had no signal to read is not
covered by that card either: it gets its own card that says the stage was not
watched (step 4). When the watch shows a bad release, the card's recommended
option is the rollback.

## 6. Decide: promote or roll back

When a watched signal crosses its threshold, or the person reports a symptom
that started with the release, recommend **roll back first, investigate
second**. Fixing forward is the exception and needs a stated reason: the bug
predates the release, so rollback would not help, or a data change blocks
the way back. When users are hurt now, recommend the rollback and hand the
response to assistant-incident: it runs the mitigation one step at a time,
keeps the record, drafts the updates and owns the postmortem, using this
plan's rollback steps. Diagnosis of the cause goes to assistant-debugging
once users are safe.

**Keep a rolled-back change from shipping again.** After a rollback approved
on your card, the bad change is still on the main branch. Record whether merges deploy automatically
(a deploy-on-merge pipeline), and recommend on a card how the bad change is
kept from shipping again: revert it on the main branch through
assistant-workflow, keep its feature flag off, or pause automatic deploys
until the fix lands.

When the window ends with every signal inside its threshold, recommend the
next stage or completion, and record what was seen. With no signal to read,
the window showed nothing: report the stage as not watched (step 4), with
what was not seen, and never call it clean.

## 7. Hotfix lane

For an urgent fix to production, including an "asap" request:

1. If users are hurt now, hand the response (record, status updates,
   postmortem) to assistant-incident, unless it already owns it, and
   recommend rolling back or turning off the flag when that stops the harm.
   That comes before any code.
2. Fix forward only when rollback cannot help.
3. Branch from the deployed tag or commit, not from the main branch, so
   unreleased work does not ship. Keep the diff minimal.
4. Shorten the checks, never skip them: build, a test that reproduces the bug
   and now passes, and a smoke check (a quick run of the main path in the
   target environment). List everything else as deferred.
5. Deploy to the smallest stage first where the platform allows, with a
   shorter watch and the rollback ready.
6. Afterwards, merge the fix back to the main branch, and recommend a short
   postmortem. When users were hurt, assistant-incident owns it.

The code change inside the lane still goes through assistant-workflow and its
verification; the lane shortens which checks are selected, not the gates. Say
in that handoff that the hotfix lane chose fix-forward, so Workflow does not
stop again for a mitigation the lane has already ruled out.

## 8. Write the plan in a fixed shape

The release plan opens with one verdict line:

`Release plan: <what> to <where>. Way back: tested | untested | none.`

When a deciding fact is not established or a blocking finding is open, the
verdict line is instead:

`Release plan: blocked on <fact or finding>.`

Then, in this order: the stages, the watch, the rollback steps, and the
deferred checks. Each step carries a one-sentence reason and a default the
person can accept. Each release term (canary, feature flag, phased release,
A/B partition, dist-tag) gets a one-line explanation at its first use. Open
items from fact provenance and blocking findings come right after the verdict
line. Use [references/rollout-checklist.md](references/rollout-checklist.md)
to check the plan is complete before showing it.

## 9. Close out

Release notes go through assistant-docs. Record what shipped, where, which
stages ran, what the watch saw or that it did not run, and any rollback
approved on your card with how the bad change was kept from shipping again
(step 6), in the place the
project already uses: the GitHub release body, a changelog
entry or the pull request. When step 1 found reported issues, hand them to
assistant-issue-triage now, once the final stage has run and nothing was
rolled back; after a rollback, keep the step 1 note open for the release that
ships the fix. No new file format or persisted schema is created for this
record.

## Handoffs

- In: from assistant-workflow after merge, or from its ship or data
  sentinel; from assistant-incident for a target's rollback steps or the
  hotfix lane; from assistant-observability for canary signals, watch
  thresholds and runbook mitigations.
- Out: assistant-docs for release notes and the changelog;
  assistant-issue-triage at close-out to tell reporters that their fix
  shipped; assistant-security for release provenance (signing, where the
  artifact came from) and a dependency scan; assistant-incident when users
  are hurt now;
  assistant-debugging for the cause of a failure once users are safe;
  assistant-observability when a watch has nothing to watch;
  assistant-workflow for any code change, including a hotfix.
