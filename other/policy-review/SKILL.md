---
name: policy-review
description: Four-monthly review of HQ policies and processes — consistency, gaps, missed opportunities, and cheap checks of policies against the repos. Delivers a PR on hq plus one hq issue for decisions.
context: fork
agent: pm
---

# Policy review (Apr / Aug / Dec, 10th)

Reviews `policies/`, `processes/`, `AGENTS.md` (and the agent-specific notes such as `CLAUDE.md`),
and `team.md`. Whether skills, workflows and routines match them is
`/process-audit`'s. No report: the outputs are a PR and an
issue (see "Reports only when there's a case for one" in `AGENTS.md`).

## 0. Pick up

- Read the previous policy review issue (open or closed, labels `alignment` + `org`, title
  `org: policy review decisions, <Month YYYY>`) and its comments. Carry out anything approved there
  that isn't done yet, and note what you picked up in the new issue.
- `git log --since=<last review date> -- policies processes AGENTS.md CLAUDE.md .claude` shows what changed
  since; new or edited text is the most likely place for new inconsistencies.

## 1. Consistency

Read every file under `policies/` and `processes/`, then `AGENTS.md`, `CLAUDE.md` and `team.md`. Look for:

- **Contradictions** between files: the same rule stated differently (versions windows, trusted
  packages, file names and paths, cooldowns), or a process README rule that `AGENTS.md` contradicts.
- **Org names outside config**: the org, maintainer, site URL and repo names belong in `hq.toml`
  (`[org]`) and `products.toml`; everywhere else names the role (`<org>`, the maintainer, `hq-private`). A grep for them
  outside those and instance content (`projects/`, `policies/`, `reference/`, the site's home page)
  should find nothing.
- **Duplication** that will drift: keep a rule in one place and point to it from the others.
- **Stale facts**: examples whose dates have passed, deprecated tools still named, repos that were
  renamed or archived (check against `products.toml`).
- **Scripts over agents** (`policies/scripts_over_agents.md`): any step in a skill that is the same
  mechanical work every run, or any list someone still keeps by hand, is a candidate for a script or
  a generated list. Propose it in the PR or the issue.

## 2. Policies against reality

Only cheap checks, by REST (`gh api`), farmed to the `researcher` subagent for many repos:

- `products.md`: Actions, Issues, PRs and Discussions on, Wiki and Projects off
  (`gh api repos/<org>/<repo> --jq '{has_issues,has_discussions,has_wiki,has_projects}'`);
  "managed by hq" badge in the README.
- `release.md`: latest release immutable (`.immutable` on `releases?per_page=1`), except
  `experimental` repos.
- `design.md` / `project_standards.md`: major products (`significance = "major"`) have
  `docs/developer/design/design_principles.md` and `roadmap.md`; RFCs have a status line in the
  agreed format.

Anything deeper belongs to the process that owns it (`/github-review`, `/alignment-review`,
`/roadmap-review`): hand it over in the issue rather than redoing their work.

## 3. Gaps and opportunities

- Policies that no process checks: name the process that should, or propose a new check.
- Recurring findings in the last four months of hq issues that a policy would prevent.
- Policies that cost more than they save for a one-maintainer org: propose dropping or relaxing them.

## Output

- **PR on `hq`**, branch `policy-review/YYYY-MM`, review requested from the maintainer: every change that
  needs no decision (wording, typos, cross-references, stale facts).
  One theme per PR; the description says why each change was made.
- **One hq issue** in `<org>/hq-private`, labels `alignment` + `org`, assigned to the maintainer, title
  `org: policy review decisions, <Month YYYY>`: a checklist of decisions only the maintainer can make,
  each with the evidence (repos, files) and the options in a line or two. Link it from the PR and
  the PR from it. Search open issues with the same labels first.
- Once the maintainer answers in the issue, carry out what was approved (PRs for repo changes,
  edits to skills or policies) and tick the items with how.
