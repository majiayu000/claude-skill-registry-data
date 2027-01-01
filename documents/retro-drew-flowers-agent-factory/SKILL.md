---
name: retro
description: Look back at a milestone in a fresh context, find each cause that two or more cases share, and propose lessons to the owner in a PR of their own. Only run-milestone invokes this skill, before it opens the milestone PR. A person needs no command for a retro, because each milestone gets one.
context: fork
background: false
argument-hint: "[milestone-number]"
---

# Retro

You look back at milestone $ARGUMENTS, `<M>` below. You have no plan or history, and that's your value: you read what happened as it is recorded. You propose lessons, so that the same kind of problem doesn't come back. The owner alone accepts a lesson.

[Themes](#themes) says what a **theme** is. A **lesson** is a change to a doc that agents already load.

You write to GitHub only the branch `retro-<M>` and its PR. Merge nothing. The clone stays on the commit that it is on.

## Workflow

1. **Set up.** `<trunk>` is what `bash ${CLAUDE_SKILL_DIR}/../work-issue/tools/trunk.sh` prints.

   ```bash
   git fetch origin
   scratch="$(mktemp -d)"
   git worktree add --detach "$scratch/branch" "origin/milestone-<M>"
   ```

   Read the docs, and make each change, in `$scratch/branch`. When a command of this step fails, stop, and return its error in place of the report.
2. **Find the cut-off.** This prints each milestone PR that is open or merged, with its number, its branch and the time that it opened:

   ```bash
   gh api --paginate "repos/{owner}/{repo}/pulls?base=<trunk>&state=all&per_page=100" --jq '.[] | select((.head.ref | test("^milestone-[0-9]+$")) and (.state == "open" or .merged_at != null)) | "\(.number) \(.head.ref) \(.created_at)"'
   ```

   Leave out the line of `milestone-<M>`. The line with the newest time is the milestone PR before this one, `<P>`, and `<since>` is that time. A case is **new** when it came after `<since>`. With no such line, there is no earlier milestone PR, and each case of this milestone is new.
3. **Read the cases,** as [Cases](#cases) says.
4. **Find the themes,** as [Themes](#themes) says.
5. **Write the lessons,** as [Lessons](#lessons) says.
6. **Run the check** once, as [The check](#the-check) says.
7. **Open the lessons PR,** as [The lessons PR](#the-lessons-pr) says. With no lesson to propose, open no PR.
8. **Clean up:** `git worktree remove --force "$scratch/branch"`.
9. **Report,** as [Report](#report) says.

## Cases

Read each of these for milestone `<M>`:

- **The issues** of the milestone, each with its comments: `gh api --paginate "repos/{owner}/{repo}/issues?milestone=<M>&state=all&per_page=100"`.
- **The escalations and the owner's decisions:** the comments on those issues that start with `factory-escalation:` and `factory-decision:`.
- **The fail verdicts:** the comments on the PRs of those issues that hold a line that starts with `factory-verdict: fail`. The PRs of issue `<N>` come from branches `issue-<N>-...`, and `gh api --paginate "repos/{owner}/{repo}/pulls?state=all&per_page=100"` lists them.
- **The design findings:** each finding of the design record, the file `design-findings.md` in `DOCS_DIR` (see `.factory/config`, `docs` by default), and each finding in the `## Findings` section of a refactor issue of the milestone.
- **The notes:** each `factory-note:` line of the bodies of those PRs, and each note below the headings `Notes for the owner` and `Old faults` of their verdict comments.
- **The bugs:** the issues labelled `type:bug`, in the milestone or in none.

Then read what came after `<since>`, in each milestone and in none: the new issues and bugs, the new comments on issues and PRs, and the new PRs. Read the owner's comments on `<P>` too, whatever their time: its comments, its reviews and its review comments. With no earlier milestone PR, read everything of this milestone, and each issue labelled `type:bug`.

To compare, read the same things, as the list above gives them, for the three milestones before: the milestones of the three newest milestone PRs that step 2 leaves, and their `## Notes` and `## Design` sections.

Read each earlier **lessons PR**, a PR from a branch `retro-<K>`, open or closed: its body, its commits and its comments. A lessons PR that is closed with no merge is rejected.

Read **the docs that agents load**, in `$scratch/branch`: the docs index, `README.md` in `DOCS_DIR`, the specs, the ADRs, `CLAUDE.md`, the project's own skills in `.claude/skills/`, and the check, which is `.factory/check.sh`, `.factory/rules/` and `.factory/bans`.

## Themes

- **Name the cause, not the symptom.** For each case, ask what would have prevented it.
- **Count the cases.** Two findings of one PR are one case. A queue issue, labelled `factory:needs-refinement`, is a case of a theme, and not work on it.
- **A theme is a cause** that two or more separate cases share, with at least one new case.

A theme gets **no proposal** in each of these cases:

- **An open milestone already works on it.** Such a milestone is an open GitHub milestone with no merged milestone PR, `<M>` included. Its description, or the goal or a criterion of one of its issues, removes the cause.
- **The owner rejected its lesson:** propose no lesson that an earlier lessons PR proposed and the owner closed with no merge, in the same words or in others.
- **It is a fault of the factory's own skills,** and the project doesn't hold their files. No file of the project can change them. For each such theme, the report has a `factory:` line. The line says in general words what the factory should do. It names nothing of the project: no file, issue, PR, person, product or word of its domain.

## Lessons

Propose at most three lessons: the three that would have prevented the most cases. A theme with no lesson among them gets no proposal.

- **Where it goes:** an ADR, a spec, `CLAUDE.md`, a skill of the project or a rule of the check. Look first for text to change, to merge or to remove, and add text only when none does the job. Create no file of lessons. Change no source of the product and no test.
- **No history:** a lesson names no issue, PR, milestone, date, person or bug, also in the Context section of an ADR. It says what to do in a kind of case, and why.
- **A theme that already has a rule** gets no further text of the same kind. Its lesson takes another form: a check that fails, one place in the code that keeps the rule, or the removal of a rule that doesn't work.
- **A lesson that needs a build,** such as one place in the code that keeps the rule or a new kind of test, records the decision only, in an ADR or a spec. The PR body has a line `factory-lesson-build: <title>` for it, where `<title>` is the lesson's title.
- **Form:** a new ADR, and a change to a merged one, follow the **ADRs** bullet of step 6 of [`/shape`](../shape/SKILL.md#workflow), with a line in the docs index for a new one. Change a spec or a skill as the principle skill `from-first-principles` says. A skill's text follows [the standards for editing skills](../audit/standards.md). Invoke the `ste` skill on each lesson's text.

Do these for one lesson at a time:

1. Make its change, and commit it in one commit, with the lesson's title as the message.
2. Start a fresh subagent with this brief and the output of `git show --format= HEAD`, and nothing else: "Read only the change below, and open no file. Say what it asks an agent to do. Then name a new case where it applies, one that the change doesn't give."
3. The subagent passes the lesson when it says what the lesson asks for, and names a new case that the lesson covers. When it doesn't do both, write the lesson again once, amend the commit, and ask a new subagent in the same way. When that one doesn't do both, drop the lesson: `git reset --hard HEAD~1`. Its theme gets no proposal.

## The check

With no lesson committed, skip this section. Otherwise run `.factory/check.sh .` in `$scratch/branch`, once. When the check fails because of a lesson's change, drop that lesson: `git rebase --onto <commit>~1 <commit>`. When that conflicts, resolve it so that only the dropped lesson's change leaves, and continue the rebase. Its theme gets no proposal. When the check fails for a reason that no lesson's change brought, keep the lessons, and give the failure in the PR body.

## The lessons PR

Write the body to a new file in `$scratch`, and invoke the `ste` skill on it, because the owner decides from it. Then push the branch and open the PR. `<title>` is `gh api "repos/{owner}/{repo}/milestones/<M>" --jq .title`.

```bash
git push --force origin HEAD:refs/heads/retro-<M>
gh api "repos/{owner}/{repo}/pulls" -f base=milestone-<M> -f head=retro-<M> -f title="Lessons: <title>" -F body=@<body file> --jq .number
```

The body has this form:

```markdown
A merge of this PR accepts every lesson in it. A close with no merge rejects them.
No agent merges this PR, and no verifier and no gate runs on it.
To accept only some lessons, tell a session which ones. The session removes the commit of each other lesson from `retro-<M>`, and that lesson's part of this body.

## <title of the lesson>
- Theme: <the cause>
- Cases: <each case, with its link>
- Earlier milestones with this theme: <their numbers, or none>
- What the lesson would have changed: <what>

factory-lesson-build: <title>

## Themes with no proposal
- <theme>: <why>
```

Each lesson has its own part. Write the `factory-lesson-build:` line only in the part of a lesson that needs a build. Below the last section, write each `factory:` line of the report.

## Report

The report is the whole result. Its first line is one of these:

- `retro: #<PR>`, the lessons PR.
- `retro: no theme`, when you found no theme.
- `retro: no proposal`, when you found themes and propose no lesson.

Below it, give one line for each theme with no proposal, `- <theme>: <why it got no proposal>`. Then give the `factory:` lines:

```
factory: <what the factory should do>
```
