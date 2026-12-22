---
name: git-visual-squash-summary
description: >
  Use when the user wants a read-only, ready-to-paste grouped squash-and-merge or PR branch summary from a commit range or the current feature branch. Do not use to mutate history, write changelog or release notes, execute commits, or summarize a single commit message.
---

# Git Visual Squash Summary

![Git Visual Squash Summary](https://raw.githubusercontent.com/codebeltnet/agentic/main/assets/skills/git-visual-squash-summary/hero.jpg)

This skill turns a stack of commits into a curated grouped summary without touching the index, the worktree, or git history. It is the wording companion to `git-visual-commits`: same emoji-first language, with conventional prefixes only when the user explicitly asks for that combo, optimized for the grouped summary shown beneath a PR title or in a squash-and-merge description field.

This skill is non-mutating: it inspects history and diffs with read-only `git` commands, then returns grouped summary lines only. Keep inspection output in the terminal; never create repo-local scratch files to capture diffs, logs, notes, or intermediate summaries. If persistence is genuinely required, use an absolute path under the operating system's temporary directory or session storage outside the repository.

This skill answers one question: **What would this branch effectively do if it were squashed into one commit now?** The default scope is the full current feature branch; a narrower range applies only when the user names one. Full means every distinct surviving change from every contributor. There is no total line limit; the 72-character limit applies to each line only.

## Start Here: The First Response Is the Summary

A bare invocation such as `git-visual-squash-summary` or `/git-visual-squash-summary` is itself a complete request, and so is any squash-summary request. The skill mutates nothing and the scope is derivable with `git`, so act directly: run the Step 1 commands first and make the finished summary the first thing the user sees. The summary is the acknowledgment. `yolo` and `auto` approve mutating workflows and play no part here.

A response from this skill is one of exactly four things:

1. The grouped summary lines. This is the normal case and covers nearly every invocation.
2. `No branch changes to summarize.` when every safe base-branch comparison is genuinely empty.
3. One direct question naming the missing base branch or range, asked only after every Step 1 fallback has failed.
4. A concise blocker identifying inaccessible diff evidence when complete inspection is impossible.

Anything else, such as restating these instructions, announcing a plan, or offering to generate the summary that was just requested, is a failed invocation. When a drafted sentence starts with "I will" or "Would you like", replace it with the next `git` command.

## Deterministic Reduction Model

Use this model for every resolved scope:

```text
Result = semantic_delta(Base, HEAD)
History = provenance used to explain Result
```

History is evidence; the resulting state is truth. Reduce first, interpret second, summarize last:

```text
resolve scope
    ↓
compute cumulative delta
    ↓
eliminate reverted / cancelled / superseded work
    ↓
identify surviving semantic outcomes
    ↓
consult history for intent and terminology
    ↓
group related surviving outcomes
    ↓
render and validate grouped summary lines
```

Classify the cumulative result. Do not classify commit 1, then commit 2, then commit 3 and merge duplicate prose afterward. That approach preserves contradictory intermediate states.

## Rules

These hold throughout the workflow; each step below owns its own details.

- Use only read-only `git` commands. Never stage, commit, amend, rebase, or otherwise mutate git state.
- Read `references/commit-language.md` before choosing any emoji or optional prefix. Read it whole, once, in the same turn as the Step 1 commands.
- Treat branch topology as the scope source of truth. Include commits from every author/contributor in the selected range. Filter by author only when the user explicitly asks for an author-filtered summary.
- Every commit on the branch is in scope by default, including late changelog, version-bump, and release-finalization commits.
- Account for every distinct surviving change in the output. Importance, contributor, recency, and size are never reasons to omit one.
- Back every claim with inspected diff evidence. Do not invent unsupported changes.

## Workflow

### Step 1: Resolve the commit set

Resolve the commit set silently, in this order:

1. If the user explicitly provided a commit range, branch comparison, PR branch, or base branch, use that.
2. Otherwise compare the current branch to the repository's base branch: prefer the remote default branch (`origin/HEAD`, for example resolving to `origin/main`), then try `origin/main`, `origin/master`, local `main`, and local `master`.
3. A same-named tracking branch such as `origin/<current-branch>` only proves sync with the remote copy of the feature branch. Use it as the base only when the user explicitly requested that comparison.
4. If a comparison is empty but the current branch is not the base branch, try the remaining fallbacks before concluding there is nothing to summarize.
5. If every safe base-branch comparison is genuinely empty, say `No branch changes to summarize.` and stop.
6. If no safe comparison point exists after all fallbacks, ask for the range or base branch in one direct question.

Helpful read-only commands:

```bash
git status --short --branch
git rev-parse --abbrev-ref HEAD
git rev-parse --abbrev-ref --symbolic-full-name @{upstream}
git symbolic-ref refs/remotes/origin/HEAD --short
git merge-base HEAD origin/main
git merge-base HEAD origin/master
git merge-base HEAD main
git merge-base HEAD master
```

### Step 2: Inspect the cumulative branch delta

For an ordinary branch comparison, resolve `<base>` to the merge-base commit of the selected base branch and `HEAD`, not the base branch's current tip. Use `<range>` as `<base>..HEAD`. For an explicitly supplied narrower range, preserve its requested endpoints. Keep the resolved endpoints fixed throughout inspection so unrelated changes on an advancing base branch stay out of the summary.

Build an internal coverage inventory from the complete `--name-status` output. It holds one row per changed path, including documentation, tests, CI, configuration, dependencies, release files, binary assets, file modes, and submodule updates. Commit subjects and diff statistics locate changes; only the diff itself establishes them. For non-text changes, inspect the available metadata and describe only what it establishes.

```bash
git diff --name-status -M -C <base>..HEAD
git diff --shortstat <base>..HEAD
git diff --stat=200 <base>..HEAD
git log --reverse --format="%h %an <%ae> %s" <range>
```

Read the diff in path batches sized from `--stat`:

- Read `git diff -M -C <base>..HEAD` whole only when `--shortstat` reports about 1,500 changed lines or fewer.
- Otherwise read `git diff -M -C <base>..HEAD -- <path> [<path> ...]` in batches of roughly 400 changed lines, in `--name-status` order. Read a larger file alone.
- If any output is truncated, retrieve the missing content in bounded batches: rerun with fewer paths, or read the persisted output by line ranges, until the whole batch has been read.

Read every path the same way, whatever its size, age, or author. A row is read only when its whole diff has passed through your context; samples, `head` excerpts, and hash or pattern comparisons can locate changes but never complete a row. Keep log count or date limits and `--first-parent` off the evidence, because merged contributors' surviving work belongs in the cumulative diff too.

For each row, record its surviving outcomes. A file can hold several unrelated outcomes, and one outcome can span several files; track both, so that reading every filename is never mistaken for covering every change. Keep this inventory internal.

**Step 2 is done when** every path in `git diff --name-status` has an inventory row, every row's diff has been read in full, and every row lists its surviving outcomes. Draft nothing until then.

### Step 3: Collapse to semantic intent

Reduce the inventory into complete, non-repetitive groups. For every file, dependency, version pin, config value, API, or behavior, ask: Does this exact change survive from base to `HEAD`?

- Omit what left no cumulative change: features added and later removed, behavior changed and reverted exactly, files or APIs deleted and restored identically, temporary files, and experiments abandoned before `HEAD`.
- Describe a capability absent at base and present at `HEAD` once, in its final form. Intermediate fixes, repeated fixes, redesigns, and follow-ups fold into the outcome they affected.
- Fold typo corrections, fixups, and trivial follow-ups into an accurately described parent outcome; give independent surviving corrections their own line when no parent covers them.
- Describe a rename or move as one outcome when the cumulative diff supports it. Describe a delete-and-recreate-differently as one modification or replacement unless the evidence clearly shows a different entity.
- Keep surviving dependency and version changes in their own groups, separate from build-system, configuration, project-structure, or refactor work that landed beside them. A dependency or version that returns to the base value does not deserve a retained line.
- Keep surviving documentation-only work, even small corrections. Merge it with related documentation only when the line still describes the correction accurately.
- Cover late changelog, version-bump, and release-finalization changes in a parent group whose line explicitly names their outcome, or give them their own line.
- Highlight distinct meaningful efforts instead of forcing one dominant umbrella theme.
- Use chronological history after this reduction to confirm rename intent, extract accurate terminology, and understand bug context. When a commit message contradicts the final diff, trust the final diff.

Then ask: "Which surviving changes are still missing from these groups?" Add groups until every outcome in the inventory is represented. Reduction removes duplicate descriptions and cancelled history, never independent final changes.

### Step 4: Draft the grouped summary

Use this exact output shape:

```text
<emoji> <lowercase short summary line>
<emoji> <lowercase short summary line>
<emoji> <lowercase short summary line>
```

- Return grouped lines only, never a title or body. Bullets, numbering, rationale paragraphs, and chronology recaps belong nowhere in the output.
- Use one line per distinct surviving group, adding lines when a group needs more than one to cover its outcomes.
- Keep every output line at or below 72 characters.
- Default to emoji plus description only. Use `<emoji> <prefix>: ...` only when the user explicitly asked to mirror conventional-commit prefixes.
- Start each description with a lowercase imperative verb such as `add`, `update`, `refresh`, `preserve`, `split`, or `remove`. Keep original casing only when the first word is a case-sensitive identifier: `🧪 add ValidateSkillTemplates coverage`, or `📝 refresh README.md install steps`.
- Preserve technical identifiers exactly: commands, types, files, APIs, flags, paths, and names such as `Directory.Packages.props`.
- Use strong concrete verbs and specific nouns; "various improvements", "misc cleanup", and "updates" name no outcome.
- Write each line as one complete intent. Do not append weak glue like "with", "plus", or "and" just to force several top-level intents into one line.
- Favor readable GitHub and terminal output over cleverness.
- Do not treat the result as a changelog entry or a dump of commit subjects. Write a curated, human-condensed history that fits naturally beneath a PR title or in compact GitHub and terminal views.

#### Emoji choice

Choose each emoji from `references/commit-language.md` by what the change actually does:

- ✨ is only for a capability that did not exist before. Updates to an existing skill or feature, bug fixes, documentation or description clarifications, refactors, and tests for existing code take 📝, ♻️, 🐛, 🩹, ⚡️, ✅, or 🧪 instead. For example, `📝 clarify git-keep-a-changelog skill description`, not `✨ update git-keep-a-changelog skill description`.
- If a retained line is primarily dependency or version-alignment work that survives in the final diff, prefer `⬆️`, `⬇️`, `➕`, `➖`, or `📌`.
- If a retained line is mainly changelog, community-health, or release-status communication, prefer `💬` rather than a generic docs emoji.

### Step 5: Validate and return

Before running any `dnx` command in this skill, read [references/sdk-launcher.md](references/sdk-launcher.md) and apply it.

Pass each drafted line as its own `--line` argument, in output order:

```text
dnx Codebelt.Agentic.Cli --yes -- validate-commit summary --line '<line 1>' --line '<line 2>'
```

Add `--prefix-mode Required` only when the user explicitly requested the conventional-prefix combo. The validator checks each line's shape: one Unicode emoji sequence, one ASCII space, a lowercase start or leading case-sensitive identifier, the opt-in prefix contract, and at most 72 characters. It prints a JSON result on stdout and each problem as `Line <n>: ...` on stderr. Correct every reported line and validate the whole revised draft again in one call. If the validator cannot run, return only a concise blocker that names the failure: a manual check never replaces it. The validator checks structure, not meaning; emoji meaning still comes from the reference.

Then reconcile the validated lines against the coverage inventory. Every changed path and each distinct surviving outcome must map to an accurate output line. An umbrella such as "update tooling" does not cover unnamed independent tool changes. Check the reverse mapping too: every claim needs inspected diff evidence. If evidence remains inaccessible, return the blocker instead of a partial summary.

Return only the exact lines accepted by the last successful validation, in order, and stop. A line changed during reconciliation is validated again with the whole draft. This skill never runs `git commit`, `git bot commit`, `git add`, or any other mutating command.
