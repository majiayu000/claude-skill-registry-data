---
name: model-tips
description: "Models and cost · 16 tips: model pairings, effort, cache timing, leftover quota."
disable-model-invocation: true
user-invocable: false
---

# Models and cost · 16 tips

Copybook's 16 tips on models and cost, most saved first. Each tip's text, where it goes and what the user should get are in its file in references/.

- If the user names a tip, use that tip. If they describe a task, choose the tip that best meets their goal and constraints from those that work with the agent doing the work. If several fit equally well, choose one. Tell the user in one sentence which tip you picked and why, then read its file and follow it. If another tip also fits and would materially change the approach or result, name it and say how it differs.
- If the user said nothing, show them the list below (each tip's name and what it does) and ask which to use.
- If none fits, say so and suggest copybook, which looks through all 136 tips.

| Tip | What it does |
| --- | --- |
| [Old-rules review for Astra, by OpenAI's guide](references/old-rules-review-for-astra.md) `old-rules-review-for-astra` | Rules from older models make Astra over-read or stop early: the triggers, required reading, checks and stop rules to cut. |
| [Setup review by Anthropic's model guide](references/setup-review-by-the-model-guide.md) `setup-review-by-the-model-guide` | Explore burning big-model quota on every file read: wrong-model subagents and ill-fitting effort found, a config fix each. |
| [5 /goal prompts for leftover Codex quota](references/leftover-quota-5-goal-prompts.md) `leftover-quota-5-goal-prompts` | Quota unused before it resets: a UI/UX audit, a clickable code map, measurable speedups, a workspace and a Codex cleanup. |
| [Cache countdown in the status line](references/status-line-cache-countdown.md) `status-line-cache-countdown` | The cache expires without warning: the status line shows minutes left, then what the next message re-caches. |
| [Think-carefully cleanup for Opus 5.5](references/think-carefully-cleanup.md) `think-carefully-cleanup` | Opus 5.5 already thinks before it answers: rules that push extra thinking, dole out steps or stop to confirm, quoted with a fix. |
| [Codex setup review by OpenAI's GPT-6.2 guide](references/codex-setup-vs-the-gpt-6-2-guide.md) `codex-setup-vs-the-gpt-6-2-guide` | Maxing out Astra when Sol would do: model, effort, subagent and AGENTS.md problems found, each with a config fix to paste. |
| [hillclimb: a cheaper Claude API feature](references/hillclimb-a-cheaper-feature.md) `hillclimb-a-cheaper-feature` | Your costliest Claude API feature: a test set first, then cheaper models and lower effort step by step while accuracy holds. |
| [Fable 5.2 agent tree with Opus 5.5 and Haiku](references/fable-5-2-agent-tree.md) `fable-5-2-agent-tree` | Picking a model and effort per role: Haiku 5.5 finds files and runs tests, Opus 5.5 edits code, Fable on high only if stuck. |
| [/advisor: Sonnet 5.5 works, Opus on call](references/advisor-opus-on-call.md) `advisor-opus-on-call` | \$20 plan on Opus 5.5 by default: Haiku reads code, looks up docs; Opus advises before plans, on repeat errors, before 'done'. |
| [CLAUDE.md old-rules review for Fable 5.2](references/old-rules-review-for-fable-5-2.md) `old-rules-review-for-fable-5-2` | Old-model rules work against Fable 5.2: delegation, think-less, style and 'never' lines quoted, fixes listed; 10 of 10 runs vs 0. |
| [3 habits burning your Claude Code usage](references/3-habits-burning-your-usage.md) `3-habits-burning-your-usage` | Keep hitting the usage limit: 7 days of session logs scanned, the 3 costliest habits and their share, rules to plug them. |
| [Fable main, Opus subagents: 3 settings](references/fable-main-opus-subagents.md) `fable-main-opus-subagents` | Fable quota going fast: 3 settings send reading and lookups to half-price Opus subagents; Fable keeps the judgment. |
| [Setup check: OpenAI's 5 cheap-harness rules](references/openais-5-cheap-harness-rules.md) `openais-5-cheap-harness-rules` | Is your setup as cheap as OpenAI's harness: pass or fail on each of its 5 rules, with the file and the one thing to change. |
| [STATE.md and new-session rules for CLAUDE.md](references/state-md-and-new-session-rules.md) `state-md-and-new-session-rules` | Using up your Claude Code limit: a STATE.md per task, a summary to switch chats at each approved milestone or 200 thousand tokens. |
| [Codex subagents burning quota: Astra rule](references/astra-without-default-subagents.md) `astra-without-default-subagents` | Astra burns Codex quota on subagents: rules that spawn them gone, solo by default; 3 of 3 runs vs 0 on one bug fix. |
| [Token waste audit for Claude Code on Opus 5.5](references/claude-code-token-waste-audit.md) `claude-code-token-waste-audit` | Where your setup wastes tokens each turn: measured, each instruction line marked Keep, Move or Cut, applied on your OK. |
