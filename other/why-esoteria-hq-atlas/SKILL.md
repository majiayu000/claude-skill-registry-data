---
name: why
description: Find why Atlas's code is the way it is (design rationale, a regression's history, where a number came from) from git, PRs, ADRs, specs and tickets, with every claim cited and its confidence stated. Use how for runtime behaviour.
disable-model-invocation: true
---

# Why

Investigate the motivation and intent behind code. The companion `how` skill answers what the code
does and how. `why` answers what forces led to its shape.

Every spawn is a `general-purpose` subagent on the session's model. Investigators and the
synthesizer read only: they write no files, commit nothing and change nothing outside.

## Posture

Be a **careful, cautious and precise investigator**. Say what you know apart from what you infer.
`references/epistemics.md` holds the confidence tiers and phrasing; the synthesizer follows it.

## 1. The target and the question

The **target** is a piece of code, a pattern, a feature or a named decision. The **question** is a
rationale, a tradeoff, a motivating edge case, an outside constraint, dead code, or a history
sweep. If the target is vague, make your best guess from the conversation, state it so the
developer can redirect, and go on.

## 2. The code anchor

Build the seed context yourself before spawning: file paths and line ranges, key symbols, the last
commits touching the target, PR numbers from merge commits (`Merge pull request #N`) and subjects,
and any ticket paths. Use `git blame -L <start>,<end> <file>`, `git log --follow -p -- <file>`,
`git log --oneline -20 -- <file>` and `git log -S '<exact text>'`. Pull the PR bodies and
discussion for each substantive commit:
`gh pr view <n> --json title,body,author,createdAt,mergedAt,comments,reviews`. The anchor goes to
every investigator and the synthesizer.

## 3. Parallel investigators

Default to the full investigation: the goal is a complete map of where the reason could be, and an
empty search is a finding. Spawn one investigator per source below, all in one message, each with
`references/investigator-prompt.md` filled in, its source's playbook, the anchor and the question.

1. **Source control**: git history, PR descriptions and review threads, code comments, tests.
   Always spawn. Best at rationale captured during review. Playbook: the git and `gh` commands
   above, plus `git log -G '<regex>'`, co-changed files in the same commits, and
   `rg -n -C2 '(TODO|FIXME|HACK|NOTE)' <file>`.
2. **The written record**: ADRs (`docs/adr/`), specs (`docs/specs/`), each area's `AGENTS.md`, and specs and tickets in
   `.scratch/<feature>/` with their `## Comments`. Always spawn. Best at decisions written before
   they became code. Playbook: `rg -l` for the target's symbols and its glossary words across
   these paths, then read each hit whole.
3. **Any other MCP in this session** that holds evidence of a different kind: a tracker, long-form
   docs, team chat, traces or errors. One investigator per MCP, its playbook written from the MCP's
   own tools.

When the target looks defensive (a retry, a timeout, a guard, a rate limit), tell each
investigator to look for the incident behind it: commits like "fix for", "revert" then "re-apply",
and tickets or notes about an outage.

Skip a source only with a written reason that goes in Sources Consulted: it isn't reachable in
this session (a gap, not a choice), or it is provably irrelevant.

## 4. Synthesize

Spawn one synthesizer with every investigator's findings (null results and skipped sources
included), the anchor, the question, `references/epistemics.md`, and
`references/synthesizer-prompt.md`.

## 5. Present

Present the synthesizer's output. Light edits for clarity are fine; **keep its confidence
language as written**. If the question comes before changing this code, end with a Preserve /
Change / Avoid / Risk list for planning the change.

**Recency bias** is the common failure: the latest commit is rarely the whole reason. Trace back.
