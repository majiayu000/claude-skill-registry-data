---
name: git-keep-a-changelog
description: >
  Use when the user wants to create or update `CHANGELOG.md`, follow Keep a Changelog, or finalize a versioned changelog. Treat `ready to release` or `rtr` as triggers only with version context. Do not trigger for GitHub releases, NuGet package notes, commit execution, or bare `yolo`/`auto`.
compatibility: >
  Requires Git and the .NET 10 SDK or newer for deterministic branch-scope resolution.
---

# Git Keep A Changelog

![Git Keep A Changelog](https://raw.githubusercontent.com/codebeltnet/agentic/main/assets/skills/git-keep-a-changelog/hero.jpg)

Before running any `dnx` command in this skill, read [references/sdk-launcher.md](references/sdk-launcher.md) and apply it.

This skill creates or updates `CHANGELOG.md` directly using the Keep a Changelog 1.1.0 structure.

## Writing contract

Explain what changed for the reader using verified differences between the release base and final state. Establish facts before choosing release language. A plausible description is insufficient: every factual clause in a bullet or highlight must be supported by inspected evidence.

For each surviving outcome, establish the entity and scope, its before and after state, the evidence location, and the supported effect. Keep this record in working context or, for a large scope, in the checkpoint from `references/large-releases.md`; never in the repository. Draft from it and review the written text against it. Existing changelog prose and commit messages are claims to check, not facts to carry forward.

Use the most specific wording the evidence supports. When a reason, identity relationship, or user impact is unknown, describe the observed change without it, investigating further only when the missing fact affects classification. Do not fill gaps from naming similarities or familiar migration patterns.

Before drafting prose, build a complete evidence ledger in working context: every changed and included pending path gets a base state, final state, user-facing outcome or evidence-backed omission, and proposed section; every package identity gets its own row; changed source and public documentation split into user-facing sub-outcomes instead of one broad label. Do not start writing until this inventory is reconciled against the final state.

Read `FORMS.md` when pending worktree changes require user confirmation; it defines native controls and the plain-text fallback. Yolo/auto mode does not use it.

## Completion contract

The deliverable is a verified `CHANGELOG.md`, not a report explaining why it is unchanged. Stop only after the verified edit (or a verified no-op), when the user pauses the run, at a genuine blocker that survives reasonable recovery, or at an unavoidable host execution limit.

- A large scope, many commits or entities, and an incomplete or unverified draft are workload, not blockers. A coverage count below its denominator means continue processing. A progress report is not a terminal result.
- Correct or remove each draft claim the evidence does not support, and continue with every independent outcome.
- Genuine blockers stop before any edit: a `blocked` or `conflict` scope, a `published` or `unknown` target, yolo/auto without a version, and `[Unreleased]` content that cannot be reconciled. Ordinary mode pauses only for the Step 3 and scope-size questions.
- When the work does not fit in working context, or a run resumes after an interruption, read `references/large-releases.md`. At a host limit, keep its checkpoint current and report where the next run resumes.

## Yolo / Auto Mode

Only after this skill has been selected by explicit changelog or release-note intent, `yolo` or `auto` in that same request (case-insensitive) enables full-autonomy mode. Bare `yolo` / `auto`, `git bot commit yolo`, and other commit-execution requests do not activate this skill:

- **Skip Step 3's confirmation.** Do not present the `Yes / No / Custom` gate, but still discover and inspect every pending change in Step 4.
- **Include all pending changes automatically.** Staged, unstaged, and untracked files all join the release scope.
- **Keep published history closed.** Continue without asking only on a `resolved` scope. Otherwise stop and report. Never touch tags or releases.
- **Omit `[Unreleased]` in yolo/auto mode.** Write a concrete release entry without a `## [Unreleased]` heading or `[Unreleased]:` footer link, in new and existing changelogs and on subsequent runs. Both keywords have identical behavior.
- **Make all scope decisions independently.** Do not pause for input at any point in the workflow, including the scope-size gate.
- All other rules, gates, and quality checks remain in force.

## Non-Negotiable Rules

- Create or update `CHANGELOG.md` directly, then stop for user review.
- If `CHANGELOG.md` does not exist, create a compliant one before populating it.
- Read full commit subjects and bodies before writing the changelog.
- Inspect the net diff too; do not infer the release from subjects alone.
- Classify each user-facing release entity from whether it existed at the resolved base before considering intermediate commits or individual files.
- Treat branch or range topology, not author identity, as the scope source of truth. For branch-derived scope, run `resolve-release-scope` and use its emitted ranges without widening them; a merge-base is a boundary, not a release commit.
- For every path-backed release entity, run `resolve-release-entity` with the emitted `merge_base` and `head_commit`; use its classification instead of inferring `Added`, `Removed`, or `Changed` from commit verbs.
- Before writing each path-backed outcome, rerun that resolver with `--section <proposed-section>` and require success. Its `allowed_sections` bind the final bullet, including on subsequent runs.
- Include commits from every author/contributor in the selected scope unless the user explicitly asks for an author-filtered changelog.
- If the current branch starts with a version hint such as `v0.3.0/`, use that to target a concrete release heading.
- A Git tag identifies a revision; it does not, by itself, establish that a release has been published. The resolver's `release_state` decides that, not a tag, merge, heading, or branch name.
- If a concrete target heading already exists and the resolver reports `planned` or `prepared`, treat that heading as an unreleased draft: its bullets are claims to verify, git state is the baseline, and unverified bullets are never a second baseline.
- Otherwise, target `## [Unreleased]` unless yolo/auto mode is active; follow Step 2's concrete-version requirement instead.
- Never silently drop an existing draft bullet; each one is kept, rewritten, or dropped with a reason you report.
- Always write a release highlight immediately below the target heading.
- For concrete releases, use `version_transition.class` in the highlight. Assess compatibility independently from verified outcomes.
- Use the standard Keep a Changelog section order: `Added`, `Changed`, `Deprecated`, `Removed`, `Fixed`, `Security`.
- Explicitly name removed dependencies under `Removed`, including test/build tooling, even when `Changed` explains their replacement. Read `references/dependency-removals.md` for classification and verification.
- Classify each package identity independently of its containing manifest: an incoming identifier absent at the base is `Added`, an outgoing direct identifier absent from the final declarations is `Removed`, and only an identity-preserving version change is `Changed`. One manifest can carry all three. A switch between identifiers is not proof of a rename or upgrade; do not collapse it into a generic `Changed` switch.
- An included untracked configuration file is an `Added` outcome when it is absent at the base and present in the final state. Read its contents and describe the behavior it configures; do not omit it because it has no committed diff.
- Omit empty sections instead of emitting placeholders.
- Always maintain the Keep a Changelog compare-link footer at the bottom of the file.
- **Never hard-wrap changelog prose.** Keep every paragraph and bullet item on one physical line, regardless of length or column width. Break lines only between Markdown structures, and rejoin wraps in prose you touch.
- End each bullet with `,` and end the last bullet in each section with `.`.
- A `blocked` or `conflict` scope (resolver exit code 2) stops every mode before any edit. Never substitute another range.
- Yolo/auto never widens committed history or includes the comparison boundary.
- Do not dump commit subjects verbatim into the changelog.
- Do not invent unsupported changes, risks, or migration guidance.

## Mandatory Checkpoints

These checkpoints cannot be skipped or bypassed, even when the user's opening request sounds like a shortcut.

1. Step 3 confirmation gate: if pending worktree changes exist for a concrete release such as `## [1.2.3]`, present the confirmation question before drafting or writing the changelog entry. **Bypassed in yolo/auto mode — all pending changes are included automatically.**
2. Release isolation: for branch-derived scope, every Step 3b check passes before any history or diff is read.
3. Release highlight contract: every concrete release entry must include a release highlight paragraph that names its version class and summarizes verified changes (Step 5).
4. Bullet punctuation: all bullets must end with `,` except the final bullet in each populated section, which must end with `.` Do not finish the edit until this is consistent.
5. Factual review: reread the written target entry and verify every factual clause against the before/after evidence, including clauses retained from an existing draft. Section validation alone does not establish that the prose is true.
6. Scope-size gate: before replacing an existing concrete draft, compare the resolved scope with what the draft covers (Step 2). A much larger scope pauses ordinary mode for one user decision about how to rebuild; unverified draft bullets are verification work, never a trigger. **In yolo/auto mode, take the recommended rebuild without pausing.** Either way, continue to the verified edit and report the kept, rewritten, and dropped bullets.
7. Coverage proof: print the Step 6 coverage line before writing. Mismatched counts block the write.

## Deterministic Reduction Model

When the comparison scope is resolved, use this model:

```text
Result = semantic_delta(Base, HEAD [+ approved pending changes])
History = provenance used to explain Result
```

History is evidence; the resulting state is truth.

When pending changes are included, every `HEAD` endpoint below means the effective final state: committed content overlaid with the selected pending changes, which can also undo committed outcomes. An empty committed diff does not mean an empty release draft.

The current contents of the target heading are cached output, not a release baseline. They are still claims worth checking, so do not discard them unread. When rerunning on an unpublished target version, regenerate the heading from the resolved base-to-`HEAD` result and verify each prior bullet against that scope. Carry forward every outcome the final tree supports, reclassified from git state so later refinements to a new capability stay in its `Added` outcome. Rewrite or drop only what the evidence contradicts or cannot support, and report each drop. A draft written from a narrower range is incomplete, not wrong.

Reduce first. Interpret second. Summarize last.

Establish the classification baseline at the user-facing release-entity boundary, not per changed file. A repo-managed skill's entity includes its dedicated files and inseparable registration, catalog, documentation, validation, and eval wiring. If that entity is absent at the base and present at `HEAD`, its introduction is `Added`; intermediate commits that refine, fix, document, or validate it cannot create `Changed` or `Fixed` outcomes for that same new entity. A change to a separately pre-existing shared capability remains its own outcome and is classified from its own base state.

### Layered Capability Classification

Do not use a top-level directory or the first framework commit as the only release entity. Classify at the smallest independently selectable user-facing boundary. For layered eval tooling, the protocol/framework and each selectable runner, CLI, TUI, or harness adapter can have different release states; `references/section-validation.md` gives the adapter rules.

Step 4 orders the work: manifests, cumulative diff, and pending changes first, then surviving outcomes, then history as explanation. Do not summarize commits one by one and deduplicate the prose afterward. Classify only surviving release outcomes.

Reconciliation rules:

- Base absent and `HEAD` absent -> omit it.
- Release entity absent at base and present at `HEAD` -> one surviving `Added` outcome in its final form. Do not emit `Changed` or `Fixed` outcomes for refinements within that same introduction cycle.
- Base present and `HEAD` absent -> one surviving `Removed` outcome. This applies to a whole entity; content removed from a file that survives is a `Changed` outcome of that file.
- Base present and identical `HEAD` state -> omit it.
- Base present and changed `HEAD` state -> one surviving modification whose section is derived from the final delta.
- Equivalent entity at path A in base and path B in `HEAD` -> treat it as a rename or move when the cumulative diff supports that, not `Added` plus `Removed`.

Worked reduction examples, including draft rewrites and pre-release refinements, are in `references/section-validation.md`.

## Release Highlight Contract

Summarize the populated sections in one short paragraph using the full commit bodies and net diff (Step 5). In any release class, explicitly identify each verified breaking change, state the concrete failure separately from the remedy (for example, existing calls fail because the method is gone) and give any necessary migration steps supported by the evidence. Omit statements that there are no breaking changes and equivalent backward-compatibility assurances. When nothing breaks, stop after describing what changed. Delete assurances about unchanged APIs, additive-only changes or unnecessary migration, including "no migration required".

Example for initial development

```md
## [0.3.0] - 2026-03-16

This minor release adds grouped Git summaries. Removing `legacy-summary` is a breaking change. Scripts calling it will fail until they switch to `summary --grouped`.

### Added
...
```

Only when the commits or diff show migration risk, add an advisory block such as:

```md
> [!WARNING]
> Upgrading to this release requires ...
```

## User Intent vs. Mandatory Gates

Explicit instructions such as `staged only` or `exclude untracked` refine scope only after the Step 3 gate has been presented and answered. Hints such as `include everything`, `all changes`, `commit manually`, or `don't ask` do not skip Step 3, the release highlight, or its classification. The Step 3 confirmation gate exists to prevent silent inclusion of worktree changes in a permanent release entry.

**Exception:** `yolo` or `auto` within an explicit changelog or release-note request grants full autonomy: skip Step 3 and include all pending changes.

## Workflow

### Step 1: Resolve the source range

Use the most explicit scope the user gave you.

- If the user named a complete range, use both of its endpoints exactly: pass the range start as `--base-ref` and the range end as `--head-ref`. Do not silently add `^`, move either boundary, or reinterpret inclusivity. Without `--head-ref` the resolver ends the range at `HEAD`, which would add later commits. For a concrete target, still run the resolver, because a range does not settle publication.
- If the user named a base branch or PR target, pass it as `--base-ref` to the resolver.
- If the user named a version, pass it as `--target-version`. Otherwise the resolver reads the branch prefix.
- Otherwise, run the resolver without `--base-ref`. It derives the remote's default branch from the current branch's tracking remote, then falls back to `origin/main`, `origin/master`, `main`, or `master` only when those refs exist locally.
- Never use the current feature branch's same-name tracking ref as its comparison base. For example, `origin/v1.2.3/service-update` tracks delivery of the feature branch; it is not the branch the PR changes are measured against.
- Do not fetch, pull, or contact a remote while resolving scope. Use local refs. If the correct PR target is not available locally, stop and ask for the base branch instead of guessing. Only a publication check that the resolver asked for is exempt.

Never add `--author`, `--committer`, or other identity filters to ordinary branch-level scopes, and do not ask whether the latest, release-prep, or another contributor's commit "should count": every commit on the selected branch or range is in scope unless the user explicitly narrows it.

For a branch-derived scope, run:

```text
dnx Codebelt.Agentic.Cli --yes -- resolve-release-scope --repository .

# When the user named the PR target or base branch:
dnx Codebelt.Agentic.Cli --yes -- resolve-release-scope --repository . --base-ref origin/release/1.x
```

The JSON output separates two evidence surfaces. `history_range` (SHA-pinned `<comparison-ref>..HEAD`) is for commit logs: it selects every branch-unique commit, including the earliest PR commit and every contributor. `diff_range` (SHA-pinned `<merge-base>..HEAD`) is for manifest and net diffs: it measures the branch's resulting file changes without treating later base-only work as removals.

The comparison boundary is always excluded from a branch-derived release, even when it is tagged or the changelog target is a concrete version. An unpublished tag of the target version itself is not a boundary.

#### Corrective release continuation

A version can be merged, tagged, and documented without being published. Corrections then belong to that same release, and `origin/main..HEAD` would drop the rest of it. The resolver detects this, checks publication evidence, and returns the complete scope from the preceding effective release boundary (`scope_mode: corrective-continuation`).

Read `references/release-lifecycle.md` for that mode and for exit code 2. When publication evidence is missing, collect it and rerun; otherwise report `decision_reason` and `required_input`.

### Step 2: Resolve the changelog target

In yolo/auto mode, use the version explicitly supplied by the user, otherwise the current branch's version prefix. If neither provides a concrete version, stop without editing and report that yolo/auto requires an explicit version or a version-prefixed branch. Do not invent a version or fall back to `[Unreleased]`.

- If the branch name starts with a version prefix such as `v0.3.0/feature-name`, target `## [0.3.0] - YYYY-MM-DD` (today's date). Release-intent words ("finalize", "ready to release", "rtr", "release", "publish", "ship") use the same extraction.
- Strip the leading `v` from the visible changelog heading, but keep tag comparisons in `vX.Y.Z` form. An existing `## [X.Y.Z]` section is a draft when `release_state` is `planned` or `prepared`, and closed when it is `published` or `unknown`. Never increment the version on your own.
- If no version hint exists, target `## [Unreleased]` only outside yolo/auto mode.
- If the target heading already exists, update it in place instead of duplicating it.

#### Scope-size gate (existing concrete draft)

A rebuild that starts from a few files can quietly erase most of a release. Once the Step 4a inventory exists and before drafting, measure what a populated draft covers against the resolved scope: `selected_commit_count`, how many selected commits are newer than the last commit that edited the draft (`git log -1 --format=%H <history_range> -- CHANGELOG.md`), and the Step 4a path entities no draft bullet mentions.

Outside yolo/auto, ask the user once when the resolved scope is much larger than the draft (for example, commits after the draft change entities it never mentions, or it names fewer than half of the resolved entities). Show the counts and offer: **Rebuild from the full scope, keeping verified draft outcomes (Recommended)**, **Keep the draft and add only missing outcomes**, or **Stop**. In yolo/auto mode, do not pause: take the recommended option. The gate chooses how to rebuild, not whether to finish: Step 6 still verifies every existing bullet, and the handoff lists each as kept, rewritten, or dropped with its reason. Unverified bullets never trigger the question.

### Step 3: Confirm Pending Worktree Changes (MANDATORY GATE)

This is a required checkpoint. Do not proceed to Step 4 until this step is complete.

After resolving the target heading, check the worktree for uncommitted changes.

**If yolo/auto mode is active: skip the confirmation gate.** Include all pending changes (staged, unstaged, untracked) automatically and proceed to Step 4's complete inventory and content inspection.

- Count staged, unstaged, and untracked changes separately. With none, continue normally.
- If there are pending changes and the target is a concrete release heading such as `## [1.2.3]`, you must ask a direct confirmation question before drafting the changelog entry.
- Present this question:

```text
I found pending changes not yet committed for release 1.2.3: 4 staged, 2 unstaged, 1 untracked. Include them in the changelog draft? Yes / No / Custom
```

- Do not skip this question.
- Keep the prompt short and concrete, without commit-range jargon unless the user chooses `Custom` or asks.
- `Yes` means include the pending changes in addition to the committed range.
- `No` means use committed history only.
- `Custom` means let the user narrow the scope, for example `staged only` or `exclude untracked`.
- Wait for the user's explicit response before proceeding to Step 4.
- For `## [Unreleased]`, use the same prompt when pending changes are relevant, unless the user explicitly asked for current worktree coverage.

Count them with `git status --short --branch` and `git ls-files --others --exclude-standard`.

### Step 3b: Verify Release Isolation

For branch-derived scope, inspect the resolver output before reading history or diffs:

1. Require `scope_status` to be `resolved`.
2. Require `base_history_bleed` to be `false`.
3. Confirm `excluded_boundary_commit` is absent from `selected_commits`.
4. Confirm `comparison_ref` is the intended PR target or default branch, not the current feature branch's tracking ref. In a corrective continuation it is the boundary named by `base_source`.
5. Record `history_range` and `diff_range` exactly as emitted. Do not append `^` or widen either range for a concrete release.

If any check fails, stop without editing `CHANGELOG.md`, report the resolved refs, and ask for the correct base branch instead of guessing another range.

### Step 4: Read the cumulative result before the chronology

Follow these sub-steps in order; manifests come before commit bodies.

**4a — Discover the complete changed-file inventory, then detect manifests.** Start with `git diff --name-only <diff_range>`. When pending changes are included (automatically in yolo/auto), union it with the selected staged, unstaged, and untracked paths, keep deletions, and read included untracked files. This inventory is the `M` denominator of the Step 6 coverage line. If any dependency or version manifest appears, proceed to 4b before reading commit bodies.

**4b — Diff each touched manifest.** Read `references/dependency-removals.md` for every dependency delta, including pending-only changes, and follow its manifest procedure: cumulative per-manifest diffs across `diff_range`, base-to-working-copy comparisons for included pending changes, and per-identity records before classifying `Added`, `Changed`, or `Removed`.

**4c — Inspect the cumulative diff before history.** Use the emitted `diff_range`:

```bash
git diff --name-status -M -C <diff_range>
git diff --stat <diff_range>
git diff <diff_range>
```

Resolve cumulative deltas from base to `HEAD`; never accumulate labels from individual commits.

**4d — Inspect approved pending changes when they are in scope.** Inspect the selected deltas (`git diff --cached`, `git diff`, included untracked contents) against the same base; with all pending changes included, `git diff <merge_base> --` shows the net tracked result. Pending changes overlay committed state and never widen `history_range` or `diff_range`.

**4e — Determine the surviving outcomes at the final state.**

- For each path-backed entity, run the classifier. Pass `--include-worktree` on classification and `--section` validation whenever the entity's full pending state is included (always in yolo/auto); for a custom subset, verify that subset's effective state separately:

```text
dnx Codebelt.Agentic.Cli --yes -- resolve-release-entity --repository . --base-commit <merge_base> --head-commit <head_commit> --entity-path skills/dotnet-test
```

- For more than a few entities, use one `--entities-file <file>` run (a path per line, optionally a tab and a proposed section) instead of per-path calls; exit code 2 means some `section_valid` is `false`.

- Treat the emitted `classification` as authoritative for the path entity's own existence (`Added`, `Removed`, `Changed`, or `Unchanged`). The resolver classifies whole paths, not manifest entries or source symbols. A `Changed` path can therefore carry `Added` or `Removed` sub-outcomes at package or capability level; validate those from their own before/after evidence (see both references). Use semantic analysis to group paths into user-facing entities and to choose `Fixed` or `Security` for entities that existed at the base.
- Eliminate exact reversions and churn that returned to the base value, and merge intermediate add/change/fix churn into the final surviving outcome.
- A new behavior introduced inside an existing source file is still an `Added` capability when that behavior was absent at the base. Validate the containing file itself as `Changed` via the resolver; place the new capability bullet under `Added` from symbol-level before/after evidence. For every changed source file, account for newly introduced public members, types, endpoints, headers, protocol constants, examples, and validation branches; `references/section-validation.md` covers keeping integral validation with the capability and naming configuration types.
- Before calling a repair `Fixed`, confirm the repaired behavior existed at the base. A repair to behavior introduced on the same branch stays inside that capability's `Added` outcome.
- A pre-existing file that changes, including by losing content, is `Changed` at the path level; see `references/section-validation.md`.
- Preserve rename/move as one surviving outcome when the cumulative diff supports it.
- Do not place one surviving outcome under multiple changelog sections merely because its lifecycle crossed several verbs during development.

**4f — Read the full branch-unique commit log.** Use the emitted `history_range`:

```bash
git log --reverse --format=medium <history_range>
git log --reverse --stat --format=medium <history_range>
```

Read every selected contributor's full subject and body. Read a large range in bounded batches (`references/large-releases.md`) without skipping any commit.

Use history only to explain the surviving outcomes: investigate rationale, terminology, and intended relationships, then check those claims against the resulting files and relevant metadata. A commit that calls something a rename, upgrade, fix, or optimization does not establish that outcome. Never let an intermediate commit override contradictory final-state evidence.

### Step 5: Classify the release

Determine two independent properties; read `references/version-classification.md`.

- **Version class** (concrete targets only): the resolver's `version_transition.class`, read from the step to the target version under SemVer 2.0.0. Never infer it from the changes or change the target version. `[Unreleased]` has no transition, so summarize the verified outcomes without a class.
- **Compatibility impact**: breaking changes, additions, or fixes only, decided from the surviving outcomes, not commit wording.
- Report an impact outside `allowed_changes`, or a transition `problem`, as an incompatible versioning decision. 0.y.z releases allow breaking changes in any class.

### Step 6: Curate the changelog content

Draft the populated sections from the verified outcomes, then write the release highlight to summarize them. Place the highlight before the sections in the file.

Read `references/section-validation.md` and validate every path-entity boundary with `--section` matching its own path classification before writing. Do not require the resolver to list `Added` for a `Changed` file's new-capability sub-outcome; validate the containing file as `Changed` and place the semantic capability under `Added` from symbol-level evidence. Apply the same distinction to removals. A deleted public method belongs under `Removed` even when its file and class survive and the file validates as `Changed`. Reuse the complete branch baseline on subsequent runs and consolidate each outcome once across all sections.

**Coverage proof.** Skipped steps look identical to completed ones in the final prose, so prove coverage before writing. Print this line in the conversation:

```text
Commits read: N of N; entities resolved: M of M; section validations passed: K of K.
```

`N` is `selected_commit_count`, counted from the Step 4f log you actually read. `M` is every Step 4a path entity passed through `resolve-release-entity`. `K` is every path cited in the draft, validated with `--section` (a `Changed` container of an `Added` sub-outcome validates as `Changed`). With an existing draft, add `Draft bullets: kept X, rewritten Y, dropped Z.` Do not edit `CHANGELOG.md` until every pair matches. A short count means a skipped step: do it and continue, never lower the denominator or stop there.

- Map only the surviving outcomes into `Added`, `Changed`, `Deprecated`, `Removed`, `Fixed`, and `Security`.
- Keep bullets curated and human-written.
- Merge overlapping commits into one bullet when they describe the same real outcome.
- Supporting catalog, documentation, validator, and eval changes whose sole purpose is introducing that new capability stay with its `Added` outcome. Classify a shared-file change separately only when it changes a pre-existing capability independently of the new introduction.
- A capability, file, or dependency change that returned to the base state stays out of the changelog entirely.
- Drop low-signal churn such as typo-only commits, trivial fixups, or mechanical follow-ups unless they materially change the release story.
- Choose each change verb from the verified before/after facts. Remove any unsupported qualifier, explanation, or effect.
- Before finalizing, reconcile the written entry against the evidence ledger: every included untracked file, every same-identity package version delta, every outgoing direct dependency, and every user-facing source-level addition must either appear in the appropriate section or have a recorded reason for omission. A broad summary is not a substitute for those surviving outcomes.

### Step 7: Update CHANGELOG.md carefully

Preserve the file's existing structure while editing.

- If `CHANGELOG.md` is missing, create it with the standard title, intro paragraph, and compare-link footer before inserting release content. Include `## [Unreleased]` only outside yolo/auto mode.
- Keep the introduction and existing release history intact. Insert a concrete release above older releases and below a retained `## [Unreleased]` heading (immediately after the introduction in yolo/auto mode).
- In yolo/auto mode, remove an existing `## [Unreleased]` heading and its `[Unreleased]:` footer link. Before removing a populated section, reconcile its entries against the selected release evidence and incorporate supported outcomes into the concrete target without duplication. If any entry belongs to unrelated work or cannot be safely accounted for, stop without editing and report the unresolved content rather than silently deleting it or assigning it to the wrong release.
- If writing to `## [Unreleased]`, keep the heading and update only its content.
- When updating an existing target heading, rebuild the release highlight and populated sections from the newly resolved surviving outcomes. Delete or rewrite only bullets that verification shows are stale or unsupported, rather than patching around them, and list them in the handoff. When nothing needs a change, leave the section and its date as they are.
- On every edit, verify that the compare-link footer exists at the bottom of the file. If it is missing or incomplete, insert or repair it instead of leaving the changelog without diff ranges.
- When adding or updating a concrete version, that version should compare from the previous version tag to the new tag. Outside yolo/auto mode, `[Unreleased]` should compare from the newest released version to `HEAD`; in yolo/auto mode, omit that footer link while maintaining concrete-version compare links.
- Preserve valid historical compare links and entries; repair only links that are missing, incomplete, or wrong, and remove nothing else except the yolo/auto `[Unreleased]` removal described above.

### Step 8: Stop after the edit

Reread the target entry from disk, including its highlight and retained text, and tie each factual clause to its supporting evidence, checking identity, versions, scope, behavior, and causal explanations independently. A valid section or successful resolver run does not validate these claims. Correct unsupported wording and repeat this review before handing the file back.

Check the saved highlight against Step 5. For each break, use the words "breaking change" in the paragraph itself, name the consequence and include the evidenced migration. Otherwise remove any sentence reassuring readers that existing APIs still work, are retained or need no migration. Apply the same omission to the handoff. For a stable patch or minor break, the handoff must name the exact required major version (for example, `2.0.0` from `1.4.0`) while retaining the chosen target and class.

In yolo/auto mode, verify that neither a `## [Unreleased]` heading nor an `[Unreleased]:` footer link remains, and that the concrete target, reconciled outcomes, historical releases, and version compare links are intact.

Inspect the entry's physical line layout and rejoin every arbitrary wrap. Any hard-wrapped paragraph or bullet means the edit is incomplete.

After updating `CHANGELOG.md`, stop and let the user review the file. Do not commit, tag, push, or create a release unless the user asks.
