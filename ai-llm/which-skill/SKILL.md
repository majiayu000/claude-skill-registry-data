---
name: which-skill
description: "Say which skill, playbook, or principle fits a question about the set, and hand back a prompt. Do not start the work. Type /which-skill with a question."
disable-model-invocation: true
---
# Which skill

Answer the question about the set, hand back a prompt in a code block, and link the source file. Do not start work on a help question; if the message asks for work (e.g. "use the set to fix this bug"), read [`follow-playbook`](../follow-playbook/SKILL.md) and run under it. Read the routed file before quoting it and trust it over this map.

## Find out what they need
Infer the section from the message; if unclear, ask one multiple-choice question with: Get set up, Start a task with `/follow-playbook`, Pick a skill for a situation, Fix a run that went wrong, Make the set my own.
Mention project gaps only when relevant: no `verify-*`/app harness -> `/create-verification-skill`; no formal verification skill -> `/create-formal-verification-skill` (or `/maintain-formal-verification-skill` if code changed past its recorded commit).

## Get set up & Start a task with `/follow-playbook`
Start a real task with `/follow-playbook`, a goal, and a pass/fail check (word the first prompt via [`references/prompting.md`](references/prompting.md)). Extra tokens go to subagents and review panels; reserve `/follow-playbook` for work needing rigor. A good prompt states the goal and done check without hand-listing skills (which drops/reorders playbook steps); mid-chat, "new task" matches a fresh playbook.

## Pick a skill
Default is `/follow-playbook`; name a skill directly when wanting more or less than the playbook. Read the skill before recommending it and give one example prompt. If a sibling skill directory is unlisted below, read its frontmatter and route by description.

| The person wants to | Skill |
|---|---|
| Run any non-trivial task with rigor | [`/follow-playbook`](../follow-playbook/SKILL.md) |
| Check understanding of goal/problem before starting | [`/readback`](../readback/SKILL.md) |
| Deepen a prompt before sending (doesn't run the task) | [`/sharpen`](../sharpen/SKILL.md) |
| Learn expert/neighboring-field terms with checked sources & rewrite description | [`/reframe`](../reframe/SKILL.md) |
| Learn how code works / where new code lives; why it is shaped that way; plain explanation | [`/how`](../how/SKILL.md), [`/why`](../why/SKILL.md), [`/teach`](../teach/SKILL.md) |
| Catch up on recent work, or this chat since last message (plain/video) | [`/recall`](../recall/SKILL.md), [`/catchup`](../catchup/SKILL.md), [`/ketchup-video`](../ketchup-video/SKILL.md) |
| Find what a small diff could break outside itself | [`/blast-radius`](../blast-radius/SKILL.md) |
| Settle types/module shape across a function boundary | [`/architect`](../architect/SKILL.md) |
| Merge best parts of parallel attempts; run parallel slice checks/races; multi-model diff review | [`/arena`](../arena/SKILL.md), [`/swarm`](../swarm/SKILL.md), [`/interrogate`](../interrogate/SKILL.md) |
| Fix a bug test-first locally; apply TS rules; strip comments before review | [`/tdd`](../tdd/SKILL.md), [`/typescript-best-practices`](../typescript-best-practices/SKILL.md), [`/no-comments`](../no-comments/SKILL.md) |
| Cut AI tells; write docs/RFC/README/PR/commits; restate last reply in plain words | [`/unslop`](../unslop/SKILL.md), [`/technical-writing`](../technical-writing/SKILL.md), [`/bro`](../bro/SKILL.md) |
| Create or maintain an app verification skill; create/maintain formal verification; visualize TLA+/Lean 4 | [`/create-verification-skill`](../create-verification-skill/SKILL.md), [`/maintain-verification-skill`](../maintain-verification-skill/SKILL.md), [`/create-formal-verification-skill`](../create-formal-verification-skill/SKILL.md), [`/maintain-formal-verification-skill`](../maintain-formal-verification-skill/SKILL.md), [`/statechart`](../statechart/SKILL.md) |
| Vet a perf number; run large/cross-cutting work; keep a decision log | [`/benchmark-checklist`](../benchmark-checklist/SKILL.md), [`/figure-it-out`](../figure-it-out/SKILL.md), [`/show-me-your-work`](../show-me-your-work/SKILL.md) |
| Draft personal mode skill; turn session lessons into skill edits; stop repeated repo mistakes | [`/automate-me`](../automate-me/SKILL.md), [`/reflect`](../reflect/SKILL.md), [`/correct`](../correct/SKILL.md) |
| Find their way around the set | `/which-skill` |

Close calls: `/how` (what) vs `/why` (reasons) vs `/teach` (both, plain); `/arena` (merge best parts) vs `/swarm` (slices/race, one report); `/interrogate` (review diff) vs `/blast-radius` (breakage outside diff); `/recall` (recent chats) vs `/catchup` (this chat) vs Session pickup playbook (specific chat/branch); `/figure-it-out` (design run) vs Autonomous run playbook (loop to predicate).

## Playbooks, principles, and fixes
Playbooks live inside [`follow-playbook`](../follow-playbook/SKILL.md) (no slash command). Direct phrases: `"babysit this pr"` / `"check on pr 123"` -> Babysit (stops at merge-ready unless asked to merge/land/ship); `"land the stack"` -> Shipping; `"take over this branch"` -> Session pickup; `"pause safely"` -> Pause safely; `"full autopilot on this queue"` -> Autopilot-full; `"autopilot, don't merge"` -> Autopilot-stack; `"run the eval playbook"` -> Eval; plan across phases/PRs -> [Multi-phase plan playbook](../follow-playbook/playbooks/multi-phase-plan.md) (writes plan only). Design questions settle in code via Prototype or `/architect`.
Principles (`principle-<name>`) are one-rule skills cited by `/follow-playbook`; steer by name ("apply prove it works") or `/principle-<name>`.

| Symptom | Fix |
|---|---|
| Question treated as next task step; or missing skill load | Say "new task" / "doesn't need mode"; skills load only when typed or invoked by `/follow-playbook`. |
| High cost; parallel overwrites; stalled overnight run; build-only claim | See Get set up cost; give each agent a worktree; use a pass/fail check not duration; ask for real proof (`prove-it-works`). |

See [`references/prompting.md`](references/prompting.md) for one-line steers. **Make the set my own:** [`/automate-me`](../automate-me/SKILL.md) (personal mode), [`/reflect`](../reflect/SKILL.md) (session lessons), `/follow-playbook write a skill for <workflow>` (authoring; Eval tests blind). Fix a misbehaving skill in its own PR.

## Reply
Lead with the answer, include at most one code-block prompt adapted from [`references/recipes.md`](references/recipes.md) + its link, and keep it short unless asked for the full map.
