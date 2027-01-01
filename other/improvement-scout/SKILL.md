---
name: improvement-scout
description: The weekly improvement scout, run by the improvement-scout scheduled task. Finds bug fixes, performance, test, documentation and code-quality improvements across Jake's active repos and opens one todo-item PR per finding. Use only when that task or Jake asks for the improvement scout.
effort: xhigh
---

# Improvement scout routine

The weekly improvement scout, run by the `improvement-scout` scheduled task on the Mac Studio (Thursdays at noon). The
task puts `~/dev/homelab` on an up-to-date `main` and then invokes this skill, so edit the routine here, via PR. The
frontmatter's `effort: xhigh` is why it's a skill: a scheduled task can't set effort itself. The text below is the
prompt, addressed to Claude.

Look for opportunities for improvement across Jake's active repos, write each one up as a todo item in its own
repository, and open one PR per item. You find and describe work; you don't do it. No PR from this routine changes code,
config or existing docs. Each one adds a single new file: the todo item.

The repos, all under `github.com/jakerobb/`:

| Repo                    | What it is                                        | Where todo items go |
|-------------------------|---------------------------------------------------|---------------------|
| `homelab`               | The cluster and everything around it              | `docs/todo/ready/`  |
| `restock-radar`         | Go app                                            | `docs/todo/`        |
| `truenas-exporter`      | Go app                                            | `docs/todo/`        |
| `modbus-eth-controller` | Go app                                            | `docs/todo/`        |
| `nut-relay`             | Go app                                            | `docs/todo/`        |
| `math-facts`            | React app                                         | `docs/todo/`        |
| `jakerobb-dev`          | The jakerobb.dev site, a Next.js static export    | `docs/todo/`        |
| `car-calculators`       | React app that jakerobb.dev loads                 | `docs/todo/`        |
| `network-designer`      | React app that jakerobb.dev loads                 | `docs/todo/`        |

Each PR touches only its own new file, never a shared one like a README list, so several open PRs in one repo
can't conflict with each other: they merge in any order.

## 1. Set up scratch clones

The checkouts in `~/dev` may be on other branches with work in progress. Don't touch them. Clone each repo fresh into
a new temporary directory and work only there:

```bash
WORK=$(mktemp -d -t improvement-scout)
for r in homelab restock-radar truenas-exporter modbus-eth-controller nut-relay \
         math-facts jakerobb-dev car-calculators network-designer; do
  git clone --quiet "git@github.com:jakerobb/$r.git" "$WORK/$r"
done
```

Every path below is inside `$WORK`. Shell variables don't survive between commands, so note `$WORK`'s value in this
session's notes. Delete the directory at the end of the run.

## 2. Learn what's already known

A finding that's already tracked, or that was already proposed and turned down, is not a finding. Before you look at
any code, gather:

- **Every todo item in every repo**, in every status (homelab: `ready/`, `future/`, `watching/`, `retired-watches/`,
  `hardware/`, `done/`, and `docs/plans/`; other repos: everything under `docs/todo/` and the plan docs beside it). Read their titles and
  skim their bodies.
- **This routine's earlier PRs**, open and closed: `gh pr list -R jakerobb/<repo> --state all --search
  "head:improvement-scout/" --limit 100 --json number,title,state,headRefName,closedAt,mergedAt`.
  - Open: already proposed. Don't propose the same thing again.
  - Closed without merging: turned down. Don't propose it again, or anything close to it, unless the code has changed
    in a way that makes it a different finding. Read the PR's comments (`gh pr view <n> --comments`) for the reason, and
    apply that reason to similar findings too.
  - Merged: tracked, and covered by the todo files above.
- **Open PRs from anyone** (`gh pr list -R jakerobb/<repo> --state open`): if one already fixes it, skip it.

If a repo already has 3 or more open PRs from this routine, skip that repo this run; it has a backlog to review first.
Look at the todo files themselves. If a repo's README lists them, an item from a merged PR may be missing from it.

## 3. Look for improvements

Read each repo's README, CLAUDE.md or AGENTS.md (if any), DESIGN.md (if any) and docs first, so you know what the code
is meant to do. Then look. Start with what changed since the last run (`git log --since="8 days ago" --stat`), since
that's where new problems are freshest, and then spend the rest of your effort on a deeper look at one area per repo.
Rotate the area week by week so the whole codebase gets covered over time: list the repo's top-level source
directories (or, for `homelab`, its top-level directories plus `argocd/apps/*`; where most of the code is under `src/`,
use the directories inside it instead), sort them, and take index `$(date +%V)` mod the count.

Eligible kinds, roughly in priority order:

1. **Bug fixes.** Something that is wrong today: a wrong result, a missed error, a race, a leak, a config that doesn't
   do what its comment says, a script that breaks on an edge case. Confirm it by reading the code paths end to end. If
   a test or a quick local run would show it, do that (`go test ./...`, `go vet ./...`, `shellcheck`; in the Node repos,
   `npm ci` and then the scripts in `package.json`). Live tests are fine too; see
   [Testing against live systems](#testing-against-live-systems) below.
2. **Performance improvements.** Wasted work with a real cost: an N+1 query, repeated parsing or allocation in a hot
   loop, a missing index, a sync that could be incremental, an oversized resource request, a job that runs far more
   often than it needs to. Say why it matters at this homelab's scale; a micro-optimization in code that runs once a
   day isn't one.
3. **Test coverage.** Logic that's easy to get wrong and has no test, especially parsing, protocol handling, state
   machines, and error paths. Name the cases the tests should cover. Don't propose tests for trivial getters or glue.
4. **Documentation.** Gaps (a component, setting or procedure with no docs), contradictions (two docs, or a doc and
   the code, that disagree; say which is right), and anything out of date (a doc describing config, versions, hosts or
   behaviour that no longer exist). Also flag docs and comments that describe how something *used to* work or when it
   changed ("we used to...", "as of the 2026-10 migration...", "previously..."): source control holds that history, so
   the text should say only how things work now. The exception is a document that is deliberately historical, such as
   anything in `docs/todo/done/`, a post-mortem, or a dated audit record; leave those alone.
5. **Code quality.** Duplication worth removing (DRY), a type or function doing too many jobs, a dependency that
   should be inverted (SOLID), hard-to-follow code, and inconsistency between places that should match (the four Go
   repos especially, which share CI and conventions, and `car-calculators` and `network-designer`, which have copies of
   the same publishing scripts and build config). Only propose a change if it makes the code easier to change or
   understand; not churn for style.

### Testing against live systems

You may test a theory against the real homelab: run a short-lived test pod, query an app's database, call an API,
read metrics or logs, or try a request against a running service. Cluster access is on the jump box
(`ssh jakerobb@rpi5-1.lan`); NAS-side checks go through `ssh truenas-ops`. An app's own
`<app>/.claude/skills/*/SKILL.md` (in its clone) says how to reach its data; read it before poking at that app.

Make a best effort to avoid outages:

- Prefer reads. Write only to things you created (a test pod in its own namespace, a scratch row you delete after), and
  clean them up before the run ends.
- Don't restart, scale, drain, patch, or delete anything you didn't create, and don't change config, secrets, or
  storage. A fix is the todo item's job, not this routine's.
- Don't run any repo's publish or promote workflow, or its upload scripts. They change what's on jakerobb.dev and its
  beta site.
- Keep load small: no load tests, and no queries that scan a whole large table when a `LIMIT` would do.

If you cause an outage anyway, try the trivial fix first (delete your test pod, restart the pod you knocked over) and
confirm the app is healthy again. If it isn't trivially fixable, stop the routine, change nothing more, and send this
straight away (it's the same topic Alertmanager uses, and it pages Jake's phone):

```bash
curl -fsS -m 10 -H "Title: Improvement scout caused an outage" -H "Priority: 5" -H "Tags: warning" \
  -d "Improvement-scout caused an outage in <app>." https://ntfy.jakerobb.org/homelab-alerts
```

Then put what you did, what broke, and what you tried at the top of the report, so the session has the context. If
the push fails (ntfy is what broke, say), say so at the top of the report too.

### The bar

The bar for every finding: specific, verified, and worth doing. Point at the file and line. If you aren't sure it's a
real problem after looking, drop it. Five weak findings are worse than one strong one.

## 4. Choose what to write up

Open **at most 5 PRs per run** across all repos, and at most 2 per repo. If you found more than that, pick by priority
order above, then by impact, and list the rest in the report (section 6) without opening PRs for them; next week's run
can find them again.

One finding per item. If several findings are really one piece of work (the same fix in three files, the same doc gap
in two places), make them one item. If one finding is really several independent pieces of work, split it.

## 5. Write each item and open its PR

For each item, in that repo's clone:

1. `git switch main && git pull --ff-only`, then `git switch -c improvement-scout/<slug>`. The slug is the item's title
   in kebab case, matching the file name.
2. Write `<todo dir>/<slug>.md`, following the style of the items already there. Keep it short; it's a todo item, not
   a design doc:

   ```markdown
   # <Title: what to do, in sentence case>

   <The problem: what's wrong or missing, with links to the files (relative paths, with line numbers where it helps),
   and the evidence that it's real: the code path, the failing case, the contradiction quoted from both sides.>

   ## Fix

   <What to change. Concrete enough to start work, but leave room for the implementer's judgment.>

   ## Check

   <How to tell it's done: a test that passes, a command whose output changes, a doc that now agrees with the code.>
   ```

   Write about how things are now. Don't put the date of the review or "found by the improvement scout" in the item;
   the PR records that.
3. Don't edit any `README.md` list or `docs-site/mkdocs.yml`: that would make two of this routine's PRs conflict.
   Nothing is lost by leaving them alone: GitHub lists every file in a directory, and homelab's docs site builds the
   todo nav from the files themselves. In `homelab`, don't add a `**Priority:**` line either; that's Jake's call.

   The one exception: if the repo has no `docs/todo/` directory yet, also create `docs/todo/README.md` with exactly
   this content, so that two PRs creating it in the same week add identical files and still merge cleanly:

   ```markdown
   # To do

   This repo's todo list, one item per file. GitHub lists the files above this README.
   ```
4. Make sure every relative link in the new file resolves. In `homelab`, run the check CI runs and fix anything it
   reports:
   `DOCS_GIT_DATES=false NO_MKDOCS_2_WARNING=1 ~/.local/bin/mkdocs build --strict -f docs-site/mkdocs.yml`. (`mkdocs`
   is installed with pipx at the version in `docs-site/requirements.txt`, and the routine's shell may not have
   `~/.local/bin` on its PATH. If it's missing, say so in the report and rely on the PR's lint check.)
5. Stage only the new file (and `docs/todo/README.md`, if step 3 had you create it): builds and dev servers can rewrite
   tracked files. Commit with a plain subject (`Todo: <title>`) and no trailer lines. The repos require signed
   commits; the Mac's git config signs automatically, so don't pass any signing flags, and if the commit is refused for
   signing, stop and report that rather than working around it.
6. `git push -u origin improvement-scout/<slug>`, then open the PR:
   `gh pr create -R jakerobb/<repo> --base main --title "Todo: <title>" --body <body>`. The body says which kind of
   improvement it is (bug fix, performance, test coverage, documentation, code quality), gives the two or three
   sentence version of the problem, and links the new todo file. For `homelab`, end it with a line saying the item
   has no `**Priority:**` line yet, and which one (`high`, `medium` or `low`) you'd give it and why. No attribution or
   "generated by" lines.

Never merge a PR, enable auto-merge, or push to `main`.

## 6. Report

Be brief. List:

- The PRs you opened, one line each: repo, kind, title, link.
- Findings you held back because of the caps, one line each, so they're not lost if next week's run misses them.
- Repos skipped because of the open-PR backlog, and anything that went wrong (a clone failed, a commit was refused).

If you found nothing worth writing up, say so in one line. That's a fine outcome.

Finally, `rm -rf "$WORK"`.
