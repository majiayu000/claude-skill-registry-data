---
name: setup-project
description: Set a repository up for these plugins by creating .claude/project.env, AGENTS.md, the conventions docs and their rule loaders and the protective settings, filling them from the code and the user's answers.
argument-hint: "Optional focus, e.g. 'only the API conventions' or 're-run after adding a frontend'"
disable-model-invocation: true
---

# Set up the project

`claude-hooks init` creates the files no plugin can hold. This skill runs it, then fills them. A rerun is safe.

**Facts come from the code; decisions come from the user.** Never invent a convention, a rationale, or a security property. What the code cannot tell you becomes a question, or stays empty and the report lists it as deferred.

**Filled or not.** Write freely only into a file that `init` reports as `created` in this run. In a `kept` file, fill empty `project.env` values and `TODO(adapt)` markers, and add a missing section or table row; replace any other text only after you showed the change and the user said yes.

Take one section at a time: ask with the recommended answer first, skip what the code already settles, and show a draft before you write it.

## 1. The binary

With the Read tool alone (the `guards` hooks refuse Bash until the binary is there), compare `.claude/bin/claude-hooks.tag` with `${CLAUDE_PLUGIN_ROOT}/PIN`. When the first is missing or differs, have the user run this from the git root in their own terminal, then run this skill again, and stop here:

```bash
sh "${CLAUDE_PLUGIN_ROOT}/scripts/claude-hooks-setup"
```

## 2. Create the files

1. Work on a branch in the main checkout, never the trunk: `git switch -c setup-claude`. A worktree has no binary yet. On a rerun in a repository set up with `--sandbox`, have the user create the branch in their own terminal: the sandbox denies the `.git` write.
2. Ask whether a lead and its workers will run here, and whether to sandbox sessions. Pass `--sandbox` to `init` only for a sandbox and no lead: it denies writes to `.git`, so a session in the main checkout can then no longer commit, add a worktree or run `verify`. Without it, the `Edit(/.git)` deny rules still feed the sandbox's write denies, so where the sandbox is on for another reason a sandboxed commit can fail.
3. Run `.claude/bin/claude-hooks init > <file>`, with `<file>` outside the checkout. A non-zero exit means fix what stderr names and run it again. Otherwise an empty `<file>` means `.claude/settings.json` lacks nothing, and a non-empty one is the settings to write in step 4. Keep the `lead`, `workers` and `claudeMdExcludes` lines it prints for the report.

## 3. Fill them

Delegate the survey to an `Explore` subagent on a large repository. An existing `CLAUDE.md`, `.cursor/rules`, `CONTRIBUTING.md` or style guide is a primary source: carry its rules over, never discard it. Establish:

- **Stack and package manager**: manifests and lockfiles.
- **Real commands**: lint, format, typecheck, test, install, as CI workflows and task runners run them.
- **Areas**: top-level layout, workspace members, and the boundaries where rules change.
- **Generated code**: codegen configs and their outputs.
- **Patterns**: 5-10 source files per area and 3-5 tests. A pattern the code breaks more often than it follows is not a convention; ask instead.

Then confirm the detected stack, the `project.env` values and the areas with their path globs, and ask what the code cannot answer (code owners, whether the CI review is wanted).

### `.claude/project.env`

1. Run each command before writing it: `LINT_CMD` and `FORMAT_FIX_CMD` against one source file (they get file paths as arguments), `TYPECHECK_CMD` and `TEST_CMD` as they are. Report a command that fails on a clean trunk instead of writing it.
2. Set `SOURCE_EXTENSIONS` to the project's languages, and narrow the `paths:` glob of `docs/conventions/core.md` to match.
3. `GENERATED_PATHS_REGEX` from the generated code found. `FILE_NAMING_*` only when the code already follows one rule consistently (count violations with `git ls-files`).
4. `GIT_TRUNK` from `git symbolic-ref --short refs/remotes/origin/HEAD`, without `origin/`.
5. `WORKER_TRACKER_*`, only when tickets live in a tracker reached by an MCP server (`WORKER_MCP_CONFIG`) and the user wants a worker to read and update its own with no grant. Take the tool names and argument keys from that server's tool list, never from memory. A tracker with ids such as `T-123` and tools `get_issue(id, fields)` and `update_issue(id, body)` on a server named `tracker`:
   ```sh
   WORKER_TRACKER_TOOL="mcp__tracker__update_issue"
   WORKER_TRACKER_ID_PREFIX="T-"
   WORKER_TRACKER_OWN_KEYS="id body"
   WORKER_TRACKER_READ_TOOLS="mcp__tracker__get_issue"
   WORKER_TRACKER_READ_KEYS="fields"
   ```
   Worker `<handle>-123` then owns ticket `T-123`. List no write key the user would not let a worker set unasked (a status, an assignee), and no read key that names another ticket or a project. The lead can name the worker's line in the `w` tree with `worker-launch --queue <handle>-123 --title '<title>'`: delete every `'` from the title first, since a ticket's text is untrusted and a `'` ends the shell quoting. For the CI review to judge a PR against such a ticket, set `REVIEW_TICKET_SCRIPT` as the comment above it in the [template's `project.env`](https://github.com/AlexisBalayre/claude-code-config/blob/main/.claude/project.env) says, and tell the user to run `gh secret set REVIEW_TICKET_TOKEN`.

### Conventions and `AGENTS.md`

`docs/conventions/` holds obligations only. Leave out what the linter or formatter enforces, and keep each doc lean: it is paid in tokens once per session per area.

1. `core.md` and `testing.md`: add the observed rules, and delete what does not hold here.
2. For each area whose rules differ, create `docs/conventions/<area>.md` with a `paths:` list in its frontmatter, the link `.claude/rules/<area>-conventions.md` to exactly `../../docs/conventions/<area>.md`, and a row in the `AGENTS.md` Conventions table.
3. `.claude/spot-checks.tsv`: only cheap checks with near-zero false positives for rules the linter cannot express. Each message cites its conventions section.
4. `AGENTS.md`: heading, one-paragraph description, extra key commands and their gotchas, and the table under `## Conventions`.

### Offered, when the user wants them

- `docs/reference/architecture.md`, `docs/explanation/security-model.md` (unverified properties stay open questions) and `docs/glossary.md`, written from the survey.
- `.github/CODEOWNERS`, with the owners the user named.
- The CI review, set up as [Use the CI review from another repository](https://github.com/AlexisBalayre/claude-code-config/blob/main/docs/how-to/use-the-ci-review.md) says. Where the project has rules every reviewer must apply to every change, write them to `.claude/review-manifest.md`: a `# Review manifest` heading, then each rule as a short obligation.
- `.claude/settings.local.json` (add it to `.gitignore` unless `git check-ignore` already names it), from [the example](settings.local.json.example), with the `claudeMdExcludes` line `init` printed. Leave out the example's `Bash(docker …)`, `Bash(python3:*)` and `Bash(node -e:*)` approvals, which run any code unasked, unless the user asks for one.

## 4. Settings, last

The deny rules in these settings stop later edits of `project.env` and the settings, so write them after everything else. Start from the merged file of step 2, or from `.claude/settings.json` when step 2 printed none, and add:

- the project's safe commands to `permissions.allow`, for example `Bash(<test command>*)`;
- an `extraKnownMarketplaces` entry for each marketplace that `enabledPlugins` names and that has none, with the `ref` it was added at (`claude plugin marketplace list --json`), so that every clone takes the same;
- if the user wants the status line, `"statusLine": {"type": "command", "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/bin/claude-hooks statusline"}`.

Write it to `.claude/settings.json` with the Write tool, so the permission prompt shows the change. When the write is refused, keep the file and give the user the command that copies it into place from their terminal.

On a rerun, when an edit of `project.env` or the settings is refused, print the lines for the user to paste.

## 5. Check and report

1. `.claude/bin/claude-hooks init --check` passes, and `grep -rn "TODO(adapt):"` returns only slots the user chose to defer.
2. With a commit in the repository, `.claude/bin/claude-hooks check-agent-config HEAD HEAD` passes.
3. `CLAUDE_PROJECT_DIR="$PWD" .claude/bin/claude-hooks quality-checks </dev/null` passes after a trivial edit to one source file; revert the edit.
4. Report what was created, filled and deferred, with the lines `init` printed, then have the user, in their terminal: run step 1's command again (the git hooks pin the `LINT_CMD`, `INSTALL_CMD`, `DEPS_LOCKFILES` and `DEPS_DIRS` lines), commit, and open a PR. Workers can be launched once it merges.
