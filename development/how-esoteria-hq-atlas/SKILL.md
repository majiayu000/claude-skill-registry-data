---
name: how
description: Explain how a part of Atlas works (architecture, runtime flow, where something should live) at the level a senior engineer needs to start working in it. Use why for motivation.
disable-model-invocation: true
---

# How

Explore the codebase to answer "how does X work?" questions. Produce architectural explanations at
the level of a senior engineer onboarding onto a subsystem: enough to build a working mental model,
not so much that it reads like annotated source code.

Explorers are `Explore` subagents. The explainer is a `general-purpose` subagent told to read only
and not edit files. All run on the session's model. Start with the area's `AGENTS.md` (the root `AGENTS.md`
links each one); it is the fastest map.

## 1. Assess complexity

If the scope is ambiguous, state your interpretation and explore. The developer can redirect.

- **Simple** (a single module, a small utility, a narrow question such as "how does function X
  work"): no explorers. Spawn one explainer that explores and explains in one pass, built from
  `references/explainer-prompt.md` without the explorer-findings section. Go to step 4.
- **Complex** (a subsystem spanning several files or services, a cross-cutting feature, a full
  architectural overview): go to step 2.

When in doubt, take the simple path.

## 2. Explore (complex only)

Split the question into 2 to 4 angles, each a distinct slice of the subsystem. Spawn every
explorer in one message, each with `references/explorer-prompt.md` and its angle filled in.

## 3. Synthesize (complex only)

Once every explorer has returned, spawn one explainer with `references/explainer-prompt.md` and
every explorer's findings filled in.

## 4. Present

Present the explainer's output. Light edits for clarity or context from the conversation are fine.
Don't substantially rewrite it.

## Output format

The sections in `references/explainer-prompt.md`, dropping any that don't apply: Overview, Key
Concepts, How It Works, Where Things Live, Gotchas.
