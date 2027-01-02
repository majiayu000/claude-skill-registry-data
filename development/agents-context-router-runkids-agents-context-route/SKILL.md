---
name: agents-context-router
metadata:
  version: "0.8.0" # x-release-please-version
description: Split large AGENTS.md, CLAUDE.md or README files into shared rules and task-specific wiki topics. Use for reducing agent context, reconciling conflicting instructions, routing logs and runbooks, fixing topic budgets or attaching an existing router tree.
---

# Agents context router

Keep only rules needed on every task in `AGENTS.md`. Load one topic for the task at hand. A second topic is useful when the task spans both.

```sh
python3 scripts/ai-context.py list
python3 scripts/ai-context.py --find E_CAPTCHA
python3 scripts/ai-context.py debugging
python3 scripts/ai-context.py check
```

Use `--find` when all you have is a symbol or error code. It searches routed lines for exact text and returns locations. Load the matching topic separately.

**Existing router?** Read the repo's `ai-context` topic and follow [maintenance](#maintaining-it-later). For a new split, follow the steps below. Consult [gotchas](references/gotchas.md) when resolving a specific problem.

## New project setup

### 1. Measure

List every file an agent loads automatically: root and nested `AGENTS.md`/`CLAUDE.md`, and anything they `@import`. Also list the files agents are told to read "first". Record their byte sizes (`wc -c`). These numbers go in your final report as before and after.

Keep a backup of each original outside the repo (or rely on git), because step 3 moves text and you will diff against it.

Compare instructions across agents before merging them. Surface conflicting rules to the owner. Coordinate moves with active sessions so they can find the new paths. Keep temporary progress in the tracker.

### 2. Classify every section

Read the whole file and put each section into exactly one bucket:

| Bucket | Test | Goes to |
|---|---|---|
| **Kernel** | Would a wrong action happen on *any* task if the agent did not know this? Examples: hard limits, safety rules, language rules, where outputs may go, the rule that says when to load a topic. | `AGENTS.md` |
| **Topic** | Needed only when doing one kind of task: build and deploy, debugging, a subsystem, a tool catalog. | `wiki/<topic>.md` |
| **History** | Dated milestone logs, acceptance runs, "what we did in M3". | `wiki/history/<milestone>.md` |
| **Human** | Intro, screenshots, setup for people. | `README.md` |

Some text changes buckets. A lesson belongs in its task topic unless an agent would act wrongly on an unrelated task without it. Only then promote a one-line kernel rule, keeping its procedure in the topic. Do not equate an important lesson with an always-needed rule. A history section that is still the operating manual (a "Usage" section in a milestone log) stays in history, and a topic references its exact heading.

### 3. Move, then write

1. **Before moving any log, pull out the live rules hidden in it.** Old logs often contain a rule that is still in force, written as an aside ("note: never run X on shared"). Once the log moves to history, no agent will ever see that rule again. Grep each log for imperative words in every language it uses, for example `never|always|must|do not|don't|warning|note:|avoid|forbidden|required`. For each hit that is still valid, copy it as a one-line rule into the kernel (if it applies to every task) or into its topic. List every promoted rule in your report.
2. Create `wiki/history/` and move milestone logs there **verbatim**, in their original language. Do not translate or summarise while moving. Verbatim moves are diffable and lose nothing. The one exception is relative links, which break in the new folder and fail `check`: after the move, change only their paths (`docs/m1.md` becomes `../../docs/m1.md`). If the target no longer exists, keep the link text, drop the link, and list it in your report.
3. Design topics around **tasks the agent will be doing**, not around the old file order. Aim for 5–12 topics. Each one gets a kebab-case name and a single "use when…" line. Ask: "an agent is about to do X; which pages must it see?"
4. Move sections intact first, then remove duplication. Use `assets/AGENTS.kernel.md` for the kernel. Keep the project's language rules, hard limits, verification commands, topic table and the rule to update docs when behavior changes. Replace sample policies and placeholders with project facts.
5. Keep the intro, quickstart and a link to `wiki/README.md` in the human README.

### 4. Wire the router

1. Unless using a shared installation, copy `scripts/ai-context.py` to the same path in the project. Preserve its version marker. Choose a working Python 3.8+ command (`python3`, `python` or `py -3`) and use it consistently in docs and automation.
2. Start `wiki/ai-context.json` from `assets/ai-context.json`. Replace sample task topics with real ones. Keep `ai-context` and copy `assets/wiki-ai-context.md` to `wiki/ai-context.md` so the repo can maintain itself without this skill.
3. Give each topic a short description and a list of sources. Use `{"path": "wiki/build.md"}` for a whole page or `{"path": "wiki/tools.md", "heading": "Failure codes"}` for a section. A unique Markdown hash heading includes its children up to the next heading of equal or higher rank. For YAML frontmatter with heading-like comments, set `"frontmatter": true` on that source.
4. Build `wiki/README.md` from `assets/wiki-README.md`. Index each history file and mirror local topic names in both this table and the kernel. Put each topic name in backticks.
5. Run `check`. Fix missing sources, ambiguous headings, unlisted topics and broken links. Route orphan pages, index history or record deliberate exceptions under `"unrouted"` with reasons. Split oversized topics. Default limits are 8 KiB for root instructions and 16 KiB per topic.

   Link checking is always on: it covers each root’s `rootInstructions` (default `AGENTS.md`), complete routed sources, all wiki Markdown pages (including history, the router index and `"unrouted"` exceptions), and `.md` pages matched by optional `indexed` patterns. The exception is an outer root’s instructions file that resolves outside the repo: `check` accepts it but skips its links. Nested and multiline inline links/images and used reference definitions resolve from their containing page; a reference used under a selected heading must be defined in text the same topic loads; unused definitions, GitHub footnotes (`[^note]: text`), code blocks/spans, HTML comments/raw HTML, external URLs, absolute paths and fragment-only links are skipped. Markdown escapes and HTML entities are decoded first; query strings and fragments are then stripped before percent-decoding filenames; heading fragments are not validated. Errors include `path:line` (the definition line for a reference whose target is missing).

For shared installations, set `AI_CONTEXT_ROOT` and optionally `AI_CONTEXT_CONFIG`. Use the selected script, environment and config path throughout the kernel, manual, index and CI. See `assets/wiki-ai-context.md` for shared installation, optional settings and troubleshooting.

#### Only for projects with mounted routers

Read `assets/wiki-ai-context-mounts.md` when attaching or repairing an existing contained router. Copy it to `wiki/ai-context-mounts.md` if absent. Merge this entry into the local `topics` object and list it in both local tables:

```json
{
  "ai-context-mounts": {
    "description": "Add or troubleshoot a mounted router.",
    "sources": [{"path": "wiki/ai-context-mounts.md"}]
  }
}
```

Set the outer config's `"mounts": {"kb": {"root": "modules/kb-core"}}` using the actual name and path. Tell agents to discover mounted topics with `list`. Leave their definitions, budgets and tables in the owning tree. Use the project script to run `list`, load a local and mounted topic together, then run `check`. Never fetch a module or execute its script.

### 4b. Make drift fail the build

Wire `check` into whatever the repo already runs on every change. Use the one that exists; do not add new tooling:

| Repo has | Add |
|---|---|
| `package.json` | `"docs:check": "python3 scripts/ai-context.py check"`, chained into `test` |
| `Makefile` | a `docs-check` target, made a prerequisite of `test` or `check` |
| `.pre-commit-config.yaml` | a local hook: `entry: python3 scripts/ai-context.py check`, `pass_filenames: false` |
| `.github/workflows/*.yml` | a step `run: python3 scripts/ai-context.py check` in the existing test job |
| none of these | add the command to the kernel's Verification block and say so in the report |

### 5. Point every agent at the kernel

- **One file for every agent.** Keep the rules in `AGENTS.md`. If an agent you use does not read `AGENTS.md` natively, make its file a one-line pointer instead of a copy (for Claude Code, a `CLAUDE.md` holding `@AGENTS.md`). Two full copies drift apart within a week. Check each agent's current docs or version, because native support is changing fast.
- **Skills and scripts are adapters.** If the repo has skills, commands or prompts that restated the old docs, cut them down to workflow steps that say "load topic X". The rules live only in the kernel and the wiki.

### 6. Verify and report

- Run `check` and show its output.
- Run `ai-context.py <topic>` for affected topics (sample two or three for a large split) and read the output as an agent would. Can you do the task from this alone? Structural checks cannot establish factual accuracy or coverage. Follow source comments to raw files, code, tests or decisions when context is incomplete or contradictory; inspect only what resolves the gap.
- Keep evidence and status near consequential claims, following the copied manual: distinguish observed results, intended requirements, inferences and unresolved conflicts. Code describes current behavior, not permission to override a hard limit or safety rule. Surface such conflicts to the owner instead of rewriting policy to match implementation.
- Grep for links to old anchors and moved files, and fix them, including relative links inside moved logs (step 3).
- Compare the byte totals between the backup and the new tree. A large drop in total bytes, not just kernel bytes, means content was lost rather than moved. Find out where it went.

Report in the user's language:

```
## Context split
- Always-loaded: <before> B → <after> B (<file list>)
- Topics: <n>; largest <name> <bytes> B; all under budget (check output below)
- Moved verbatim to wiki/history: <n> files (link paths updated: <n>; dead links removed: <list>)
- Content kept: <total before> B → <total after> B (<explain any drop>)
- Adapters updated: <skills/CLAUDE.md/etc>
- Self-maintenance: kernel rule ✓, wiki/ai-context.md ✓, check in <CI/test/pre-commit> ✓
- Follow-ups: <e.g. translate zh pages, split topic X if it grows>
```

## Maintaining it later

Upkeep is the job of the repo's own `wiki/ai-context.md` and the kernel rule, not this skill, so it happens on ordinary tasks too. When this skill is triggered for maintenance (for example "add this runbook", "check is failing" or "we finished M7"), load the `ai-context` topic and follow it:
- **Router version, first:** run `--version` on the repo's router and on this skill's `scripts/ai-context.py`. If the repo's copy is older, or does not know `--version`, tell the user both versions and that the [release notes](https://github.com/runkids/agents-context-router/releases) list what changed. Replace it only if the user agrees. First compare it with the script at its own version's Git tag (such as `v0.6.0`) and show any local changes; if you cannot get that version, say so. Compare the copied manual pages the same way, then run `check`.
- **New knowledge:** put it in the page for its topic. If no topic fits, add a page, map it in the JSON, add it to both tables and run `check`.
- **New milestone:** add `wiki/history/<m>.md` and one row in the history index. Nothing is added to the kernel unless it is a rule for every task.
- **Kernel near its budget:** that is the signal to move something out, not to raise the cap.
- **Orphan failure:** map the page to a topic, index the history file, or list a deliberate exception under `"unrouted"` with a reason (human-only pages or scoped instructions loaded by cwd).
- **Mounted knowledge:** edit the owning root's config/pages/local tables, then run the selected project router's `list`, requested namespaced topic and `check`. Do not copy inner topics into outer discovery tables or use outer budgets/exceptions to hide inner failures. Keep the in-repo mount contract (`wiki/ai-context-mounts.md`) with the copied router.
