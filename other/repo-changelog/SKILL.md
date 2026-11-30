---
name: repo-changelog
description: Analyze repository history and produce or maintain a trustworthy CHANGELOG.md plus human-readable release notes. Use for requests such as "generate a changelog," "what changed since the last release," "write release notes," "summarize shipped features," "catch up the changelog," or "audit version history." Support local Git repositories and the connected GitHub connector, including commits, diffs, merged PRs, tags, GitHub Releases, and deployment evidence. Separate tagged, published, merged, deployed, and unreleased changes; never assert that a merge or tag was deployed without verification.
---

# Repo Changelog

Turn implementation history into a release-centered record of *what actually changed*, with traceable evidence and honest delivery status. Produce **both** an updated `CHANGELOG.md` and reader-friendly release notes unless the user asks for only one.

## Workflow

1. **Choose repository and scope.** Use the repo/branch/environment named by the user. Otherwise use an unambiguous repository already in context, its default integration branch, and the period since the last credible release boundary. If the user asks for a full history, cover every reachable release boundary rather than just the most recent tag. Do not silently substitute staging for production or assume a branch name means an environment is deployed. Obtain the missing repo identifier only when essential.
2. **Read existing records first.** Check `CHANGELOG.md`, release-note files, existing GitHub Releases, release tags, version manifests, and documented conventions. Preserve historical/manual text unless specifically asked to correct it. Determine the report's audience and whether technical-only changes belong in the public notes.
3. **Collect complete Git evidence.** For a local worktree run `python3 scripts/collect_git_history.py --repo PATH --since LAST_TAG --until TARGET_REF --output /tmp/changelog-evidence.json`. Omit `--since` to analyze all reachable history; `--until` defaults to `HEAD`. This helper only reads committed history and returns JSON with explicit coverage/warnings. For an existing remote repo, also fetch releases, merged PRs, and relevant deployment records through GitHub. See [references/github-connector.md](references/github-connector.md) for exact connector actions and pagination. Use either source independently when the other is unavailable, **stating the coverage limitation**.
4. **Reconcile sources.** Resolve local/remote SHA differences, shallow history, pagination limits, force-pushes, cherry-picks, squashes, merges, reverts, and tags on alternative branches. Never treat a bounded search result as complete history. Stop short of completeness claims if the necessary evidence is unavailable. For ambiguous commits inspect `git show`/changed files and PR descriptions/diffs; do not classify by filename or Conventional Commit prefix alone.
5. **Establish release windows.** Prefer confirmed published GitHub Releases and their associated tags, then reachable Git tags, then explicitly documented release milestones. Confirm that successive boundaries form a valid ancestry chain on the chosen ref. Define a window as **previous boundary exclusive -> current boundary inclusive**. Version names do not by themselves establish release order. Tags on a parallel release branch need their own lineage. If tags are absent, keep work under `Unreleased` or label clearly documented milestones; never invent a version/date. GitHub `published_at` is evidence of *GitHub release publication*, not production deployment. Annotated tagger date and commit date are not automatically publication dates.
6. **Separate unreleased.** Changes reachable from target branch after the last applicable release boundary are `Unreleased` until there is positive evidence for a release. A published GitHub Release may be called published, but not production deployed without separate verification. If a newer untagged release was deployed, require independently documented revision/time/environment before treating it as a release boundary.
7. **Synthesize feature-level entries.** Group multiple commits/PRs about one user-facing outcome into one item. Identify Added, Changed, Fixed, Security, Deprecated, Removed, Performance, Infrastructure, Documentation, and Internal only when evidence supports the classification. Use plain language describing the resulting behavior and user impact; omit mechanical commit noise and guesses. Track an evidence mapping (SHA/PR/file) for each substantive bullet. Explicitly call out breaking changes, upgrade steps, configuration changes, and any unresolved uncertainty. Use [references/writing-standard.md](references/writing-standard.md) for formats/examples.
8. **Write the two artifacts.** Default to `CHANGELOG.md` with dated release headings only when verified, plus `release-notes/<version>.md` for documented releases and `release-notes/UNRELEASED.md` for substantive unreleased work. Use the repo's existing location/naming conventions instead when present. If working without filesystem/remote write access, return complete copy-ready drafts. Only modify the user's repository when asked; for GitHub remote, do not create commits, tags, releases, PRs, or deployments without explicit authorization. Never push, publish, or mark anything live as a side effect of writing notes.
9. **Check before delivery.** Verify every included item against its evidence, every release window against ancestry, and each date/status against its actual source. Ensure no change appears twice in overlapping release sections, no reverted work is celebrated as shipped, no issue/PR that never merged is reported as implemented, and no existing historical entry was removed accidentally. Review `git diff -- CHANGELOG.md release-notes/` after local edits. Report commit/tag coverage, source discrepancies, deployment verification status, and any unresolved gaps.

## Local Git commands

Run the bundled script from this skill's directory, adjusting the script path when the skill is installed elsewhere:

```bash
python3 scripts/collect_git_history.py --repo /path/to/repo --until main --output /tmp/repo-history.json
python3 scripts/collect_git_history.py --repo /path/to/repo --since v1.2.0 --until v1.3.0 --output /tmp/v1.3.0-evidence.json
python3 scripts/collect_git_history.py --repo /path/to/repo --since v1.3.0 --until main --output /tmp/unreleased-evidence.json
```

For unclear items, inspect `git -C /path/to/repo show --stat <sha>` and `git -C /path/to/repo show --format=fuller <sha>`. To validate a window use `git -C /path/to/repo merge-base --is-ancestor <older> <newer>`; a nonzero exit rejects that release sequence. Check `git status` and an existing `CHANGELOG.md` before editing. If the helper reports truncated commits/files/tags, rerun with larger limits or split windows; **do not publish from partial coverage as though complete**.

## Source and safety rules

- **Merged != tagged != GitHub release published != staged != production deployed.** Label each status separately. Prove a production deployment with target environment and revision from trustworthy deployment records/live revision where available. A green CI run, successful tag, production-named branch, or unverified deployment claim is not proof that the current production application runs that revision.
- **Repository evidence beats prose.** Commit/PR titles describe intent; inspect resulting code paths, tests, feature flags, config, and downstream removals before asserting externally observable behavior. A feature behind a disabled flag is not generally available. A migration file existing does not prove a production migration ran.
- **Don't leak sensitive material.** Summarize security work without publishing exploit instructions, credentials, private customer data, or sensitive diff excerpts; redact private links when writing public notes.
- **No accidental release actions.** This skill creates documentation, not code changes to product features or deployments. Preserve unrelated local work, don't reset/rebase/rewrite history, and don't overwrite manual changelog sections.

## Completion report

Deliver file paths or drafts and a compact coverage statement: repository/ref/SHA, release windows, number of commits/PRs evaluated, completeness warnings, the latest unreleased range, and which deployment statuses were actually verified. If nothing relevant changed, say so rather than inventing entries.
