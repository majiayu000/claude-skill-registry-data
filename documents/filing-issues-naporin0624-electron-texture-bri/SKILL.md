---
name: filing-issues
description: Use when you notice a problem during work that is outside the current task's scope — a bug, a test gap, doc drift, a tooling or CI issue, a Quint counterexample or mutator survivor, a side topic — and are tempted to fix it inline, just mention it, or ask whether to work on it. Also when starting work on a filed issue (fork session), and when grouping several related problems under one parent issue with GitHub sub-issues.
---

# Filing issues

A problem or side topic outside the current task, found mid-session, is filed as a GitHub issue **first**: not fixed inline, not left in chat, and without asking the user whether to work on it. Fixing it inline mixes unrelated changes into the current PR; only mentioning it loses it.

File when the problem is **out of scope** for the current task: bugs, test gaps, doc / comment drift, flaky or slow tooling, CI problems. If it also blocks the current task, file it and tell the user. If you then fix it, do so on a separate branch / PR off `origin/main` that links the issue, and stack the current work on top.

When work on a filed issue starts, start it in a **fork session** automatically, without asking. The current session keeps its own task.

## 1. Check for duplicates

```bash
gh issue list --state all --search "<key identifier or file name>" --limit 20
```

Search by the symbol or file (`PreviewManager`, `shared-texture-receiver`), not by a full sentence. If an open issue covers it, add a comment with the new evidence instead. If a closed one covers it, check whether the fix regressed before filing a new one that links to it.

## 2. Title

- One sentence stating the behavior, not the fix: `PreviewManager: close() then open() orphans the new preview window …`.
- Prefix with the tool that found it: `[quint] …`, `[mutator] …`. No prefix when found by reading code or running the app.

## 3. Body

Match the existing issues (e.g. #114, #121). Write in English; keep only the sections that have content.

```markdown
### What happens / Summary
One paragraph: the observable problem and its consequence.

### Where
`packages/<pkg>/src/<file>.ts`
- L81: what this line does wrong.
- L88-92: …

### Found by Quint / mutator   (only when a tool found it)
Counterexample trace, or a table of surviving mutants (line | mutant | untested behavior).

### Reproduction
Minimal steps or a vitest snippet, and the commit it was checked against (`main <sha>`).

### Expected
What should happen instead (bullets).

### Suggested direction
How to fix or which tests to add. A direction, not a full patch.
```

```bash
gh issue create --title "<title>" --body-file <scratchpad>/issue.md
```

## 4. Big problems: parent issue + sub-issues

A problem is "big" when it needs several independent fixes, spans several PRs or packages, or one tool run produced many findings (e.g. one mutator run → #119–#130). Then:

1. Create a **parent** issue: the overall problem, scope, and why the pieces belong together. Keep it short; GitHub shows the sub-issue list and progress on the parent, so a checklist in the body is optional.
2. Create one **child** issue per independently fixable piece (each one PR), using the body template above.
3. Attach the children as GitHub sub-issues.

When `gh issue create --help` lists `--parent` (verified on gh 2.103.3):

```bash
gh issue create --title "<child title>" --body-file <scratchpad>/child.md --parent <parent-number>
gh issue edit <parent-number> --add-sub-issue 123,124      # attach existing issues
gh issue edit <child-number> --parent <parent-number>      # same, from the child side
gh issue view <parent-number>                              # shows sub-issues / progress
```

Fallback with the REST API (older gh). `sub_issue_id` is the child's numeric **id**, not its issue number:

```bash
id=$(gh api repos/{owner}/{repo}/issues/<child-number> -q .id)
gh api -X POST repos/{owner}/{repo}/issues/<parent-number>/sub_issues -F sub_issue_id="$id"
gh api --paginate repos/{owner}/{repo}/issues/<parent-number>/sub_issues -q '.[] | "#\(.number) \(.state) \(.title)"'
```

`gh api` fills in `{owner}/{repo}` from the current checkout. `-F` (not `-f`) sends the id as an integer. Add `-F replace_parent=true` to move a child that already has a parent. Limits: 100 sub-issues per parent, 8 levels of nesting ([docs](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues)).

Reference: <https://docs.github.com/en/rest/issues/sub-issues>

## 5. Report

Tell the user, in Japanese, the issue number(s) and URL(s) you filed (parent first), then continue with the original task. Work on the issue itself happens in a fork session, not here.
