---
name: automate
description: Automation recommender for what agent automation a repo should add — hooks, subagents, skills, plugins, MCP servers, checks for unenforced rules (Claude Code, Codex, Antigravity, OpenCode, omp, Grok). Read-only. Not doctor (install check), audit (defects) or deepen (module shape).
metadata:
  author: Matt Butler
---

# Automate

Look at a repo and answer one question: **what agent automation is
missing, and what would it cost?** The product is a short ranked list where
every row carries the target CLI(s), the friction it removes, the thing
that would construct it, its cost, its failure mode, and a copy-pasteable
config snippet tailored to the detected CLI and stack.

Nothing here writes automation. Proposing is the expensive half —
understanding what a repo actually does by hand — and building a hook or a
subagent from an agreed spec is cheap. A recommender that starts scaffolding
has spent its budget on the cheap half and reviewed its own work.

**The bar is friction, not file presence.** "You have a `package.json`,
therefore add a format-on-save hook" is the failure mode this skill exists
to avoid: it produces plausible output for every repo on earth, which means
it produces information about none of them. A recommendation that cannot
name the specific friction it removes is a suspicion, and it goes in the
suspicions list.

## Process

### 1. Recon — name the tree, then read what is already there

The recon both skills share is `audit`'s: read
`../audit/references/recon.md` now. First run the shipped deterministic
multi-CLI inventory and inertness scanner (plus ADR standing and
instruction-file drift):

    python3 <this skill's directory>/../../tools/automate_scan.py [repo root] [--cli <name|all>] [--json]
    python3 <this skill's directory>/../../tools/adr_status.py [repo root]
    python3 <this skill's directory>/../../tools/kb.py drift [repo root]
    python3 <this skill's directory>/../../tools/pipeline.py backlog check [repo root]

Select the target CLI(s) from the user's prompt or from `automate_scan.py`'s
detected `configured` and `installed` lists across all six supported
harnesses (`claude`, `codex`, `agy`, `opencode`, `omp`, `grok`). Pass
`--cli <name>` when the request names one CLI.

Its first step comes first here too —
state the **absolute repo root** and `git rev-parse --short HEAD` in the
report's first two lines. A recommendation is scoped to a tree at a commit.

Read [`references/cli-surfaces.md`](references/cli-surfaces.md) for each
CLI's real config paths, capability matrix, copy-pasteable snippet shapes,
known traps, and unsupported-primitive fallbacks.

Then read what the repo already has, because recommending something that
exists is the fastest way to be ignored:

| Surface | Where |
|---|---|
| Agent instructions | `CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, `.claude/rules/*.md`, `.agents/rules/*.md`, `.cursorrules`, `CONTEXT.md`, `GLOSSARY.md` |
| Hooks and settings | `.claude/settings.json`, `settings.local.json`, `~/.claude/settings.json`, `.codex/hooks.json`, `.codex/config.toml`, `.agents/hooks.json`, `~/.gemini/config/hooks.json`, `.opencode/plugins/*`, `.pi/*`, `.omp/*` |
| Subagents | `.claude/agents/*.md`, `.codex/agents/*`, `.opencode/agents/*.md`, dynamic subagent tools (`agy`), `task`/`bash` fallback (`omp`) |
| Skills and plugins | `skills/*/SKILL.md`, `.claude/skills/`, `.agents/skills/`, `.codex/skills/`, `.opencode/skills/`, `.pi/skills/`, `.omp/skills/`, `.claude-plugin/`, `.antigravity-plugin/`, `.codex-plugin/`, `.agents/plugins/marketplace.json`, `package.json` (`pi.skills`), `.opencode/plugins/*` |
| MCP servers | `.mcp.json`, `.claude/settings*.json` `mcpServers`, `.codex/config.toml` `mcp_servers`, `.agents/mcp_config.json`, `opencode.json`, `opencode.jsonc` |
| The real command set | `Makefile`, `package.json` scripts, `justfile`, CI workflow files |
| Decisions already taken | `docs/adr/`, design notes, `CONTRIBUTING` |
| Environment retrospectives | the `## Environment` section of every `docs/**/retro.md` — a mistake the run recorded, its evidence, its class (`mechanical` or `judgement`) and the carrier that would have caught it |

An automation the repo already has is not a finding. An automation it has
that is **inert** — installed and unable to fire — is one of the best
findings available, and it belongs in the report as a defect, not a
recommendation.

**Then check what is already in flight, before recommending anything** —
open PRs, open issues and `docs/backlog.md`, with the cloud-session
fallback, as the recon reference's second step says. An automation an
unmerged PR already adds, an open issue already proposes, or a seed
already carries is not a recommendation. Read all three before the
sweep, not after.

### 2. Find the friction

Read [`references/catalog.md`](references/catalog.md) now — it carries the
six categories, what evidences each, what makes each inert, and what each
costs.

Friction is a thing the repo does by hand, repeatedly, and records
somewhere. Four sources, best first:

1. **Manual steps the repo writes down about itself.** A `release.md` that
   says a step was done by hand; a retro naming a thing that dragged; a
   README section titled "before you commit"; a CI job whose first line is a
   comment apologising for it. These are the strongest signal because
   someone already felt the friction and wrote it down.
2. **Rules stated and unenforced.** Everything `CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, the ADRs and the
   contributor docs assert, checked against what CI actually runs. A rule
   that is stated, believed, and unchecked is drift waiting to happen, and
   this is the category no marker-file detector can produce.
3. **Repetition in the history.** `git log --oneline -50` and the diffs:
   the same one-line fix landing in five files; a manifest regenerated in
   every second commit; the same review comment recurring. Repetition that
   a machine could have caught is the definition of a missing check.
4. **The command set nobody can remember.** A `Makefile` with fifteen
   targets and a README that documents three. Not automation-worthy on its
   own, but it tells you which surface a hook or a skill would sit on.

Marker files (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`)
tell you the *shape* of a recommendation — which linter, which test
runner, which snippet command. They never justify one.

A fifth source sits outside the repo and is optional. Where the
`last30days` skill is installed, it reads what the coding-agent ecosystem
shipped and complained about in the last 30 days. That window is the right
one for this category specifically — the harness moves fast enough that a
six-month-old best practice is often already wrong, and this is the only
source here that can tell you the repo is hand-rolling something the
harness now does natively. It is network-bound and costs credits, so it is
offered, never assumed. And it never promotes a candidate on its own: an
ecosystem trend is not friction in *this* repo until one of the four
sources above shows the repo actually feeling it. A recommendation whose
only evidence is that something is popular is the inert kind step 4 kills.

### 3. Match each friction to exactly one category

The catalog's six: **hooks**, **subagents**, **skills**, **plugins**, **MCP
servers**, **drift detectors**. One friction, one category — a friction that
seems to want two usually wants the cheaper one, and the catalog says which.

Check [`references/cli-surfaces.md`](references/cli-surfaces.md) before
committing a candidate to a category: if the target CLI lacks that
primitive, switch to the documented fallback (usually a CI/`Makefile` drift
detector or a portable skill).

Cap the output: **two per category** on a bare invocation, expanding to five
when the ask names one category. A list of thirty recommendations is a
reading assignment, not advice.

### 4. Kill the inert ones before they reach the report

For every candidate, name the thing that would **construct or fire** it. If
you cannot, it does not ship:

- a hook whose matcher fires on a tool the repo never uses, or a config
  carrying a harness-breaking key (such as Antigravity's `.agents/hooks.json`
  top-level `version` key, or a missing binary on `PATH`);
- a subagent with no dispatcher — nothing invokes it, and in Claude Code an
  agent file missing a frontmatter `name:` is not dispatchable at all, no
  matter what the filename says;
- a skill whose description overlaps one already installed, exceeds the
  300-char listing budget or `omp`'s 1,024 UTF-8 byte limit, or uses
  non-portable `omp`-only URI schemes;
- a plugin manifest targeting the wrong harness (`experimental` in
  `.antigravity-plugin/plugin.json`, a redundant `.grok-plugin/`, or a
  missing `pi.skills` directory in `package.json`);
- an MCP server for a service the repo does not call, or a command missing
  from the headless environment that runs it;
- a detector for a convention the repo does not actually hold.

This is the same rule `deepen` applies to seams: never propose one with a
single adapter, and check that the adapters get constructed somewhere. An
inert automation costs its indirection and returns nothing.

### 5. Price it

Every row carries a cost, because the reader is deciding, not admiring:

- **Hooks** add latency to *every* matching tool call, forever, and a
  PreToolUse hook that blocks on a false positive is a workflow someone has
  to fight. Price the false-positive path, not the happy one.
- **Subagents** cost tokens per dispatch and lose the parent's context.
- **Skills** cost a description in the router's namespace — the real price
  is what they make ambiguous, not what they add.
- **Plugins** cost versioning and a distribution story.
- **MCP servers** cost a network dependency, an auth surface, and a tool
  schema in every context window that loads them.
- **Drift detectors** cost a false-positive budget: a detector that fires on
  good changes gets disabled, and a disabled detector is worse than none
  because the rule now looks enforced.

### 6. Report

Ranked by leverage — friction removed over cost:

| # | Recommendation | Target CLI | Category | Friction (with location) | What constructs it | Cost | How it fails |

Below the table, include a compact **Config snippets** block with the
copy-pasteable config tailored to each recommendation's target CLI (using
[`references/cli-surfaces.md`](references/cli-surfaces.md)) and detected
repo tooling (zero secrets — env var names and stores only).

Then, separately and never merged into that table:

- **Detected CLIs** — which of the six CLIs (`claude`, `codex`, `agy`,
  `opencode`, `omp`, `grok`) are `configured` and/or `installed`, and which
  `--cli` filter was applied.
- **Already there** — automation the repo has that a reader might expect
  this report to recommend. Naming them is how the report proves it looked.
- **Inert** — installed automation that cannot fire, with the reason.
- **Suspicions** — candidates evidenced only by file presence or by a
  feeling, each with what would settle it.
- **Considered and not worth it** — one line of reasoning each, so the next
  run of this skill does not re-derive them.

Close with a **coverage statement**: each of the six categories listed as
*swept, nothing found* or *not swept*, one or the other, never omitted. An
omitted category reads as clean.

### 7. Route each recommendation to a carrier that already exists

Where the lifecycle pipeline is installed, the ladder is `audit`'s:
read `../audit/references/routing.md`, which also holds the dedupe read
every `docs/backlog.md` append waits on. What differs here is which
recommendation takes which rung:

- **A maintenance run** via `capture` — when an automation the repo
  already has is inert or wrong. That is a defect, and it has a defect's
  entry.
- **A feature run** via `idea` — when the recommendation is a build.

Where the pipeline is not installed, the report plus an agreed spec for the
top recommendation is a complete result, and the hand-off is that spec.

## Rules

- Read-only on the repo, without exception. The only file this skill may
  write is `docs/backlog.md`, and only after the step-7 dedupe read. It does
  not create hooks, agents, skills, plugins, or MCP config — not even "just
  the scaffold", which is how a recommendation becomes a change nobody
  agreed to.
- No recommendation without a located friction. `path/file:line`, an
  artifact that records the manual step, or a named rule with the check that
  does not exist. "Repos like this usually want X" is not a finding.
- Never recommend something the repo already has, or something already in
  flight. Check step 1's table and its open-PR/open-issue read first; a
  report that recommends an installed hook has proved it did not look, and
  one that recommends what an open PR already adds is worse — it reads as
  new work.
- Every row carries its cost and its failure mode. Wins-only rows are how an
  automation gets approved and then discovered to be a permanent tax on
  every tool call.
- Never recommend a primitive a target CLI lacks without naming its
  [`references/cli-surfaces.md`](references/cli-surfaces.md) fallback.
- Respect recorded decisions. A repo that wrote down "we deliberately do not
  use hooks" gets that read back to it, not re-litigated — and a decision
  marked provisional is not a constraint.
- Never write a secret into a config example. MCP server recommendations
  name the credential and the store it comes from; the value never appears.
- If asked to build a recommendation, decline and point at the carrier — it
  goes through `capture` or `idea` and gets a plan, a test, and a human
  gate.
- A short list of evidenced, priced recommendations beats a long one.
