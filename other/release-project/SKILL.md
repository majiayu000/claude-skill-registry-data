---
name: release-project
description: Plan, prepare, verify, and publish an evidence-bound software release with the project's litai release policy. Use when an agent is asked to bump a project version, prepare release notes, run release gates, create or inspect a release tag, publish a release, or recover from a partially completed release.
metadata:
  author: Literate AI maintainers <literate-ai-maintainers@users.noreply.github.com>
---

# Release project

Inherits `../SKILL.md`. Treat a release as a state transition over one exact
project revision. Run `litai project guidance --operation release`; obey its
requirements and exact argv, and report every named failure or skip. The Python
CLI owns mechanics; do not re-derive them.

## Wrap `litai release`

Follow nested deltas instead of inventing Git or CI: `backport/`,
`evidence/`, `advance/`, `ci-status/`, `verify-published/`,
`notify-descendants/`. Landing on the trunk is
`develop-in-production-workflow/staging/dev/land/`.

When the release policy declares `qualification`, run `litai worker align --all`
first, then `litai release qualify`. It covers each platform and action on this
host, then on aligned `workers.json` workers, and uses CI only for what those
cannot cover or when CI is mandatory. For complex projects this is the
fastest-turnaround path; do not wait on hosted CI that the record makes optional.
When rebasing or re-stacking an already-qualified candidate onto an unrelated base
commit, qualification lane reuse is permitted **only** when cryptographic
patch-equivalence (`git patch-id --stable` over the normalized candidate diff),
built artifact SHA-256 digests, base-dependency/caller/lockfile/toolchain/TCB
closure, and exact `(platform, action, policy, security-gate, receipt-tier)`
identity all match a passing, non-expired prior lane verdict. Any mismatch,
changed base dependency or toolchain, wrong base lineage, or missing proof
fails closed into fresh qualification execution; reuse never weakens mandatory CI
or security gates.

1. Follow `ci-status/SKILL.md`, inspect the projected plan, and follow
   `skills/agent/associate-release-jira/SKILL.md` for this major/minor.
   Begin with `litai release contributions sweep` (pass `--classify-base-checks`
   when open PRs have failing CI checks): inspect every open issue and
   review plus every unmerged branch and attached worktree. Classify failing PR
   checks against the exact base commit SHA into `candidate_introduced` (PR
   blocker) vs. `pre_existing_on_base` (tracked as base-line health and never
   misattributed as a PR regression; unavailable base evidence fails closed to
   `candidate_introduced`, and pre-existing base failures still block final
   release publication until repaired on the release line). For each open tracker
   item, decide `include` or `defer`, then use `litai release contributions
   disposition` with explicit external-write authorization so its milestone and
   machine-readable comment agree. Included items remain release blockers until
   merged, tested, commented, and closed with the authority the project requires.
   Deferred items name their next or maintenance milestone and reason; when a
   release train is scope-frozen, route non-P0 mid-cycle discoveries to the next
   minor milestone (`N+1`) by default. Repeat the sweep after every merge or scope
   change and immediately before planning; never infer an empty queue from an
   earlier snapshot.
   Treat the policy-declared roadmap goal manifest as immutable release scope: every
   current-release goal must exist in the roadmap with the exact release target and
   a completed parent checkbox before planning or publication. Enforce configured
   `release_train.max_blocking_goals` WIP caps and `release_train.scope_freeze`
   lists: once frozen, new blocking goals require an explicit directing-user
   override (`approved_by: "user"`, `approval_reference`, and `reason`). An agent
   may propose deferral or scope addition, but may not unilaterally move or add a
   goal. Only explicit user approval permits one atomic change that retains the
   source-release deferral record, names the future release, records the approval
   reference, moves the roadmap target, and adds the goal to the future release
   manifest. No patch-content judgment overrides this boundary.
   For the first stable initial, major, or minor cut, the candidate release line must
   contain the current remote default branch at plan, prepare, check, and publish,
   unless `release_train.parallel_release_lines` is enabled and the default branch
   has already advanced its `version_authority` to a strictly newer minor/major
   train (`N+1`) while `release/<N>.x` converges independently. Patch releases
   remain selective and do not inherit unrelated later default-branch work.
   Never commit pre-bumped future `version_mirrors` onto an active `release/<N>.x`
   stabilization branch; keep `version_authority` and all `version_mirrors` isolated
   per release branch. Use `litai release plan --dry-run` to validate scope-freeze,
   WIP-cap, and cross-branch isolation without mutating state; dry-run plans are
   refused by `prepare` and `check`.
   Any checked-in package version exercised by release gates must be a declared version
   mirror so `prepare` can update it inside the planned atomic write; never pre-stage a
   future package version merely to work around prepared-scope enforcement.
2. For any release where policy-declared collateral is required (by `required_for`,
   defaulting to `major`, or explicitly opted-in via `opt_in_releases` or
   `release_train.collateral_opt_in_releases` for a `minor` introducing user-visible
   architectural or narrative changes), regenerate and visually inspect every
   required terminal document pair. Run the publication preflight with the
   explicitly intended account before any mutation. If `gcloud` has no active
   account, stop and tell the operator to run `gcloud auth login ACCOUNT` and
   `gcloud config set account ACCOUNT`; never select an account for them. Publish
   both stable resource IDs, export both back, verify them, and retain the exact
   release-bound receipt before `litai release plan`. Routine minor and patch trains
   without opt-in collateral skip deck/narrative regeneration and keep README
   citations pointing at the latest published edition.
3. Before preparation, inventory every current user-facing surface on the selected
   release line: release notes and changelog, root and user READMEs, introductions,
   getting-started and installation guides, tutorials and examples, website/download
   copy, videos and scripts, captions, slide decks and speaker notes, and other linked
   collateral. Refresh each from the final candidate's actual behavior and release
   status; regenerate rendered media and presentations from reviewed sources. Treat
   these files as release source: review their claims, commands, links and version
   references in the same change and qualification cycle as code. Replace prior-release
   or event-specific framing on current surfaces; keep historical material only when
   clearly labeled and linked as history. Do not relabel an old recording or deck as a
   new release artifact. Require a reviewable inventory with a disposition and exact
   validation evidence for every surface before marking this gate complete. Prepare
   only after the plan is accepted and this refresh is complete. Review the diff,
   finish truthful human-authored notes, validate, and commit on the selected line. Before
   prepare can complete, follow `skills/agent/package-artifacts/SKILL.md`
   (`litai package`) for every Component tagged with a package Flavor.
4. `litai release check PLAN` from the exact clean prepared commit on the
   named release line. On gate failure follow `evidence/SKILL.md`. A repaired
   checkpoint completion exits 2 after clearing repair state; repeat the same check and
   continue only when a fresh evaluation from gate one exits 0. On that same prepared
   revision, verify documentation rendering, media and presentation output, captions,
   installation examples and public links against the inventory; stale current-release
   claims or missing collateral block publication even if the software gate passes.
5. Run the contribution sweep again, requiring ready state. `litai release publish
   PREPARED --authorize-external-write` only after check
   produces a current prepared-release identity. Then follow
   `skills/agent/associate-release-jira/SKILL.md` in this session to associate
   or record `institutional_channels.jira_issue`. Do not re-post author
   envelopes; `litai` already fan-out on mutagenic success.
6. Follow `verify-published/SKILL.md` with that same prepared record. On the first
   post-publication read-back, require its tag, branch, provider, notes, asset and
   collateral checks to pass. Keep the README-only check pending until step 7;
   a named README-only finding does not block that corrective update, while every
   other verification failure does. This first read-back is not final release
   completion. Repeat the contribution sweep so arriving work remains recorded.
7. After those publication checks succeed for a stable release, update the root
   `README.md` latest-release or download section to that release. Take the tag
   link, release title, and every user-facing asset name, size and SHA-256 from
   the verified published provider release (`draft=false`). Never take them from
   local build outputs, the prepared record alone, or a draft or unpublished
   release. Obtain SHA-256 from the provider's published asset digest, or hash the
   downloaded published asset when the provider omits it. Remove or demote any text
   that still calls the previous release
   "latest" or "current", for example by moving it under previous releases.
   A prerelease does not replace the stable entry unless the release policy
   says so. Land the change on the default branch through
   `develop-in-production-workflow/staging/dev/land/`. Then repeat
   `verify-published/SKILL.md` and require every check, including README, to pass
   before reporting final release completion.
8. Follow `advance/SKILL.md` when the default branch still reports a shipped
   version. Then follow `notify-descendants/SKILL.md` for operator-named
   children.

## Judgment the CLI does not encode

- Humans decide *when* the next minor or major ships. Agents decide *what*
  goes in a patch on the current `release/<major>.<minor>.x` line. Record that
  patch-content decision in the queue and execute it, but never remove a recorded
  release goal without the explicit user-approved deferral procedure above; do not
  wait for the human to pick cherry-picks unless they override.
- A patch is already-landed (or landing now on the default branch)
  correctness, safety, or reliability work with a bounded blast radius. It is
  not a catalog-wide identity re-pin, protocol/schema version bump, Flavor
  directory rename, overview regeneration, or a significant feature (ADR 0006).
  Those wait for the next human-scheduled minor or major.
- A significant feature discovered mid-release does not go straight to
  implementation. Draft a project ADR, obtain explicit human acceptance, then follow
  `skills/agent/record-user-directed-work/SKILL.md`. Ordinary fixes skip a new ADR.
- Never mix branches inside one plan → prepare → check → publish sequence. When
  operating parallel release branches (for example, `release/1.4.x` converging
  alongside `1.5.0` development on `main` or `release/1.5.x`), keep each branch's
  `version_authority`, `version_mirrors`, release plans, and `release-goals.json`
  validation strictly isolated so open `N+1` goals never block `N` and `N+1`
  version bumps never contaminate `release/<N>.x`.
- When the project declares a terminal `literate-ai.document-pair` Component and
  the target release requires it (every `major` cut plus explicitly opted-in
  `minor` cuts), regenerate that pair (follow its authoring-package skill) after
  all code and specification changes have landed but before `prepare` — the pair
  is derived from current authority and must reflect the final release content,
  not a planning-stage snapshot. Routine non-opted-in minor cuts and patch cuts
  do not regenerate; they keep README citations on the last published edition of
  the presentation and narrative. A skipped minor is recovered on the next
  published cut of that line rather than by retagging.
- Prefer a clean upgrade path between consecutive minor releases. Run an
  installed-wheel upgrade smoke from the previous minor's latest published patch
  when the project policy or release queue makes compatibility a gate. A human
  release owner may explicitly defer that proof for a cut; record that decision,
  do not claim direct compatibility, and retain the migration or compatibility-patch
  follow-up. Major releases may break compatibility at the developers' discretion.

## Preserve authority

Never infer the version from an ambient tag. Never rewrite Component,
Flavor, skill, workflow, routing, schema, or protocol versions merely because
the distribution version changed. Never generate product claims from commit
messages. Never hide a remote race by rewriting history. Never store credentials
in project authority. A local tag is not proof of a successful push.
