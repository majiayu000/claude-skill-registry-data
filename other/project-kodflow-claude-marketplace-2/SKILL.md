---
name: project
description: >-
  Open or create the workspace of a project: adopt the current repository, or
  find where the user keeps code, then clone or create it on its forge (GitHub or
  GitLab). Then record
  each decision as a numbered, checkable constraint in the project's CLAUDE.md.
when_to_use: >-
  Use at the very start of work on a project — "let's work on X", "start a new
  project", "clone X and set it up" — and again whenever a discussion settles a
  rule the project must follow from now on.
argument-hint: "[name] | --constraint \"<rule>\" | --sync | --status | --owner <org> | --forge github|gitlab"
model: inherit
effort: medium
allowed-tools:
  - "Bash(git:*)"
  - "Bash(gh:*)"
  - "Bash(glab:*)"
  - "Bash(ROOT_OK=1 git -C:*)"
  - "Bash(ROOT_OK=1 gh repo create:*)"
  - "Bash(bash:*)"
  - "Bash(uname:*)"
  - "Bash(ls:*)"
  - "Bash(mkdir:*)"
  - "Bash(cat:*)"
  - "Bash(sed:*)"
  - "Bash(grep:*)"
  - "Bash(wc:*)"
  - "Bash(date:*)"
  - "Bash(command -v:*)"
  - "Bash(xdg-user-dir:*)"
  - "Read(**/*)"
  - "Glob(**/*)"
  - "Grep(**/*)"
  - "Edit(.gitignore)"
  - "Edit(README.md)"
  - "Edit(CLAUDE.md)"
  - "Edit(.claude/**)"
  - "mcp__github__*"
  - "mcp__gitlab__*"
  - "Agent(*)"
  - "AskUserQuestion"
  - "Skill(*)"
---

# /project — workspace resolution + constraint ledger

Typed as `/kodflow-workflow:project`; the bare `/project` is a Claude Code command.

<request>
$ARGUMENTS
</request>

Two jobs, always in this order:

1. **Put the session in the right directory** — an existing checkout, a fresh
   clone, or a brand-new repository on its forge.
2. **Make the conversation durable** — every rule agreed in chat becomes a
   numbered constraint with a verifier in the project's `CLAUDE.md`.

Job 2 is the point. A constraint that only exists in this conversation is lost
at the next `/clear`; a constraint in `CLAUDE.md` is re-read by every future
session and by `kodflow-workflow:warmup`, `kodflow-workflow:plan`,
`kodflow-workflow:refine` and `kodflow-review:review`.

---

## Arguments

| Pattern | Action |
|---------|--------|
| *(none)* | Resolve the workspace, then capture constraints from this conversation |
| `<name>` | Skip the name question; use `<name>` as the project/repository name |
| `--owner <org>` | Force the owner (GitHub organisation or GitLab group) instead of asking |
| `--forge github\|gitlab` | Force the forge instead of detecting it (`github.md`, § Which forge) |
| `--private` / `--public` | Force visibility on creation (default: `--private`) |
| `--constraint "<rule>"` | Append ONE constraint to the ledger and stop |
| `--sync` | Re-scan this conversation for un-recorded decisions and append them |
| `--status` | Print the resolved workspace + the constraint ledger, change nothing |
| `--no-github` | Local git only — never create or contact a remote |
| `--help` | Print the help block below and stop |

## --help

```
════════════════════════════════════════════════════════════════
  /project — workspace resolution + constraint ledger
════════════════════════════════════════════════════════════════

Usage: /kodflow-workflow:project [name] [options]

  (none)               Resolve workspace, then capture constraints
  <name>               Use <name>, do not ask
  --owner <org>        Owner or group (default: asked, or your login)
  --forge github|gitlab  Forge (default: detected, see github.md)
  --private|--public   Visibility on creation           (default: private)
  --constraint "<r>"   Append one constraint, then stop
  --sync               Harvest un-recorded decisions from this session
  --status             Show workspace + ledger, change nothing
  --no-github          Local git only
  --help               This help

Resolution order:
  in a git work tree ........ ADOPT it
  repo exists on its forge .. CLONE it on its default branch
  neither ................... CREATE it, then clone

Constraints live in  CLAUDE.md  (spilling to .claude/constraints.md
past 200 lines, with one line per active rule left in CLAUDE.md).

Workflow:
  /kodflow-workflow:project → /kodflow-workflow:warmup → /kodflow-workflow:search
  → /kodflow-workflow:plan → /kodflow-workflow:challenge (arguable)
  or /kodflow-workflow:refine (settled) → /goal
════════════════════════════════════════════════════════════════
```

**If `--help` is one of the options (not inside the quoted text of
`--constraint`):** print the block and STOP.

---

## Phase map

| Phase | What | Module |
|-------|------|--------|
| 0 | Locate: git work tree? where does this user keep code? | `locate.md` |
| 1 | Name + owner + visibility | `github.md` |
| 2 | Resolve: ADOPT \| CLONE \| CREATE \| CONFLICT | `github.md` |
| 3 | Bootstrap the workspace skeleton | `github.md` |
| 4 | Capture constraints from the conversation | `constraints.md` |
| 5 | Pin architecture patterns as constraints | `architecture.md` |
| 6 | Move the session, hand off to `kodflow-workflow:warmup` | this file |

Read a module only when you reach its phase.

---

## Who writes

If the main thread may not write in this repository (kodflow-hooks refuses
with [motif:root], or the session context says that code in a repository goes
to a subagent, in whatever language), do not retry. Hand the exact text, the
file names and the commands to the running subagent of the epic, or dispatch
one with its own worktree. The text goes in the pull request of the change it
explains; only a text with no change under way gets its own. Otherwise write
directly, on a branch.

The main thread may write notes itself in `.claude/contexts`, `.claude/plans`
and `.claude/goals`, nowhere else in a repository.

| Case | Who writes the skeleton, the ledger, the manifest |
|------|-----------------------------------------------------|
| **CREATE** | The main thread, after one `AskUserQuestion` that shows the repository, the files, the constraints and the first push (*Créer et pousser (recommandé)* · *Autrement*). Phases 4 and 5 run before that question, so that the initial commit holds the confirmed ledger. After the yes it writes the files through the Bash tool (a redirection, not Write). Every Bash call that holds a `git` command of this case starts with `ROOT_OK=1`, as its very first word; after `&&` it has no effect. That prefix is the user's exception: never use it without that yes. The repository is empty, so the first push cannot wait for a subagent. |
| **ADOPT**, **CLONE**, `--constraint`, `--sync` | ONE subagent (code worker, well specified, sonnet, medium effort) in its own worktree. It delivers the confirmed entries, `.gitignore` and `docs/manifest.json` in one pull request, running `docs.sh init` in that worktree and not in the main checkout, which it would leave dirty. The main thread reports its link. With no remote or no forge, it commits on its branch, stops and says so; the main thread gives the branch name instead of a link. |
| hooks not installed | Write directly, on a branch. |

Say in the report that a constraint binds only once its pull request is merged.

---

## Phase 0 — Locate

Run the locator once and keep its output; it answers both questions in one shot
and is the only source of truth for paths. `locate.md` holds the decision table;
the decision rule below holds even when that file is not opened.

```bash
bash "${CLAUDE_PLUGIN_ROOT}"/skills/project/scripts/locate-code-home.sh
```

- `IN_REPO=1` and `REPO_CWD_IS_ROOT=1` → the workspace is `REPO_ROOT`. Go to
  Phase 2 case **ADOPT**.
- `IN_REPO=1` and `REPO_CWD_IS_ROOT=0` → the working directory sits *inside* a
  repository that may not be the project (a monorepo, a dotfiles checkout, a
  code home that is itself a git repository). `AskUserQuestion`: adopt
  `REPO_ROOT`, or create the new project under `CODE_HOME`. Never adopt a
  parent by default. The answer is the **Phase 0 decision**: *adopt* continues
  as `IN_REPO=1`; *create* continues exactly as `IN_REPO=0` would (Phase 1,
  then Phase 2 with `CODE_HOME`), whatever the locator printed.
- `IN_REPO=0` → the code home is `CODE_HOME`. Go to Phase 1.

`CODE_HOME` is picked by evidence (the candidate holding the most git
repositories, `<owner>/<repo>` included), not by hardcoding a folder; on macOS
the TCC folders (`~/Documents`, `~/Desktop`, `~/Downloads`) are never guessed —
only an explicit `CLAUDE_CODE_HOME` can select one.
See `locate.md` before overriding it, and never invent a path the script did
not print.

**If `CANDIDATE_COUNT=0`** the user has no recognisable code directory: ask where
projects should live, and create that directory.

## Phase 1 — Name and owner

Needed when `IN_REPO=0`, or when the Phase 0 decision was *create*.

- Name: the first word of the request that is neither a flag nor the value of
  `--owner`, `--forge` or `--constraint`. None: **ask with `AskUserQuestion`** (one question,
  header `Project`, offering the derived candidates plus free text). Never guess a
  project name from the conversation without confirming it.
- Forge, owner and visibility: `github.md`.

## Phase 2 — Resolve the workspace

Exactly one of four outcomes. `github.md` holds the commands and the
preconditions for each.

| Case | Condition | Outcome |
|------|-----------|---------|
| **ADOPT** | `IN_REPO=1` with `REPO_CWD_IS_ROOT=1`, or the Phase 0 decision was *adopt*, or `CODE_HOME/<name>` is a checkout of the target | fetch; pull only when clean and on the default branch (`git -C`, never `cd`) |
| **CLONE** | remote exists, no local copy | clone into `CODE_HOME/<name>` on its default branch |
| **CREATE** | neither exists | create it on the forge, clone, initial commit on `main` |
| **CONFLICT** | `CODE_HOME/<name>` exists but is not that repo | STOP and ask — never overwrite |

## Phase 3 — Bootstrap

Create only what is missing; never overwrite a file that already exists.

```
<workspace>/
├── CLAUDE.md              # constraint ledger  (Phase 4 fills it)
├── .gitignore             # language-appropriate, + .claude/goals/
└── .claude/
    ├── contexts/          # kodflow-workflow:search output
    ├── plans/             # kodflow-workflow:plan output
    └── goals/             # kodflow-workflow:challenge or :refine output   (gitignored)
```

Then, on every case including ADOPT, the documents manifest (`docs/manifest.json`,
the list of the project's documents, which ones live elsewhere or are ignored):

```bash
(cd "<absolute workspace>" && bash "${CLAUDE_PLUGIN_ROOT}"/skills/docs/scripts/docs.sh init)
(cd "<absolute workspace>" && bash "${CLAUDE_PLUGIN_ROOT}"/skills/docs/scripts/docs.sh compute)
```

Who runs this and writes each file: § Who writes. On ADOPT and CLONE it is the
subagent, in its own worktree. Every file is written by its absolute path.
`init` never touches an existing manifest. Keep the `missing` ids of `compute`
for Phase 6.

## Phase 4 — Capture the constraints

This is the phase that must never be skipped, including on an ADOPT of a mature
repository. Read `constraints.md` and apply it to the whole conversation so far.

The short version: every settled decision becomes

```
### C-007 — Errors carry context
- **Category:** quality
- **Rule:** MUST wrap every returned error with `fmt.Errorf("...: %w", err)`.
- **Verify:** `golangci-lint run --enable=wrapcheck ./...` exits 0
- **Origin:** 2026-09-08 — agreed after the silent-failure incident in worker.go
```

An ID, a MUST/MUST NOT/SHOULD rule, a command that proves it, and where it came
from. A "constraint" with no verifier is a preference — record it as `SHOULD`
and say so, rather than dressing it up as a rule.

## Phase 5 — Architecture patterns as constraints

Read `architecture.md`. Patterns from `~/.claude/docs/` are proposed as
constraints, confirmed by the user, then pinned into the ledger with the doc
path as their reference — so `kodflow-workflow:plan` and `kodflow-review:review` enforce the same architecture
the project chose, instead of re-litigating it every session.

## Phase 6 — Move the session, hand off

Print the resolved workspace, the case taken, and the constraint count (and the
link of the pull request when a subagent delivered, § Who writes), then:

```
/kodflow-workflow:project → /kodflow-workflow:warmup → /kodflow-workflow:search <topic>
  → /kodflow-workflow:plan → /kodflow-workflow:challenge (approach arguable or risk high)
  or /kodflow-workflow:refine (approach settled) → /goal
```

If the workspace is not the session's directory, end with one line to type,
alone on its line: `/cd <absolute workspace>`. Say that the project's
CLAUDE.md, settings, hooks and MCP servers load only then. `/cd` exists only in
Claude Code; in Codex, the line is `codex -C "<absolute workspace>"`, in a new
terminal. Only the user types it: do not try to run it, and do not call
`kodflow-workflow:warmup` before the move.

If the workspace is the session's directory, call
`Skill(skill="kodflow-workflow:warmup")` when it was ADOPTed or CLONEd (there is
existing context to load). Skip it on CREATE — an empty repository has nothing
to warm up.

When Phase 3 found missing documents, name them and propose
`/kodflow-workflow:docs <id>,… --mode both` with `AskUserQuestion`:
*Les rédiger maintenant (recommandé)* · *Plus tard*. On CREATE, `--mode ask`
instead: there is nothing in the repository to read yet.

---

## Guardrails (absolute)

| Action | Status | Reason |
|--------|--------|--------|
| Hardcode a folder instead of reading `CODE_HOME` | **FORBIDDEN** | breaks on macOS/Windows and localized desktops |
| Put code under `~/Documents`, `~/Desktop` or `~/Downloads` on macOS unless `CLAUDE_CODE_HOME` says so | **FORBIDDEN** | TCC can deny git and the shell every read there |
| `git init` inside an existing work tree | **FORBIDDEN** | creates a nested repository |
| Overwrite a directory that already holds a different repo | **FORBIDDEN** | data loss; ask instead |
| Create a public repository without being told to | **FORBIDDEN** | default is `--private` |
| `git push --force` on the default branch | **FORBIDDEN** | never during setup |
| Commit `.claude/goals/` or `.env` | **FORBIDDEN** | transient / secret |
| Skip Phase 4 because "nothing was decided" | **FORBIDDEN** | say the ledger is empty; do not skip the phase |
| Invent a constraint the user never agreed to | **FORBIDDEN** | the ledger is a record, not a wish list |
| Rewrite or renumber an existing constraint | **FORBIDDEN** | supersede it (see `constraints.md`) |
| Write a secret, token or PAT into `CLAUDE.md` | **FORBIDDEN** | it is a committed file |
| Report the session as moved when only a `cd` was run | **FORBIDDEN** | a `cd` loads neither the project's settings nor its CLAUDE.md |
| `ROOT_OK=1` without the user's yes to the CREATE question | **FORBIDDEN** | the prefix is the user's exception to the delegation rule |

---

## Related

- `../warmup/SKILL.md` — reads the ledger back at session start
- `../plan/SKILL.md` — plans must satisfy the ledger
- `../refine/SKILL.md` — turns a plan into a verifiable goal contract
- `/kodflow-review:review` — reviews cite constraint IDs when a change violates one
