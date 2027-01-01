---
name: technical-writing
description: Rules for writing or reviewing docs, readmes, PRs, commit messages, and the prose agents read.
disable-model-invocation: true
---

# Technical writing

Write so a tired engineer understands on the first read. Apply `../unslop/SKILL.md` to every doc this skill touches. The rules below add to it.

- When a rule makes a sentence worse, fix the sentence another way or leave it alone.
- The rules are written for English. In another language, apply the ones that carry over and follow that language's conventions and the user's own style rules.
- Write the real symbol, file, path, flag, or command name, not a synonym or a description of it.
- Use the words a developer would say out loud, not invented jargon. Say what a named pattern means the first time.
- Mix sentence lengths. Keep a long sentence that carries one thought.

## Pick the mode first (Diátaxis)

One document, one mode. Split and link instead of mixing modes.

- **Tutorial: learning by doing.** Say what the learner will build. Every step produces a visible result, and you say what they should see. Explanation gets one clause and a link.
- **How-to: steps to a goal.** Solve the reader's problem. Assume competence. Action only. Allow forks. Name the guide by the task.
- **Reference: facts for lookup.** Only describe. Be dry, complete, and sure. Mirror the structure of the thing described.
- **Explanation: understanding and why.** One bounded topic. Give context: design decisions, history, constraints, alternatives. Have a view. Opinion is allowed here and nowhere else.

## Write sentences to the reader (Google developer style)

- Talk to the reader as "you", in the present tense.
- Write instructions as direct commands, never as narration and never in the passive. Put the warning or condition before the step it guards, and the common case first.
- No buzzwords, no "please", and never "simply", "easy", or "quickly" in a procedure.
- Don't pre-announce, and don't start consecutive sentences with the same phrase.
- Link with words that say where the link goes.
- Headings carry the point. One h1 per page, no skipped levels.
- Numbered lists for sequences, bullets for everything else. Introduce a list with a complete sentence. Keep items parallel.
- Code goes in code font. UI elements go in bold. Use serial commas. Drop "etc.".

## Make statements load one at a time (STE rules)

- One instruction per sentence.
- Split instructions longer than about 20 words and other sentences longer than about 25.
- Give each word one meaning, and pick one word per action.
- Avoid "-ing" words where you can.

## Leave no sentence open to two readings (Global English)

- Keep words like "only" and "not" next to the word they change.
- Break up long noun strings.
- Make every "it", "they", and "this" point at one obvious thing. Never use "this" or "which" to point at a whole clause.
- Keep the small words that show structure, such as "that".
- Repeat the article in a series when it prevents a misread. Say which parts "and" or "or" joins.
- Use periods, not semicolons. No slashes, and no "(s)". Make text in parentheses a full grammatical unit.
- Skip idioms, colloquialisms, and Latin abbreviations.

## PRs, commits, and code in docs

- PR descriptions and commit messages are writing too. Every section except Diátaxis applies to them.
- A PR body is a briefing that a reviewer can read in under a minute. Link swarm logs, SHA lists, and metric tables instead of pasting them.
- Product UI strings are not documentation. They follow the product's copy guidelines.
- Indent code snippets the way the project's code does.
- Make every count or tree claim true at the commit that lands it, and include the command that regenerates it.

## Prose agents read

This section covers every sentence a task writes or changes in agent-facing docs, rules, skills and code comments. Sort each one:

1. It restates code, types, package scripts, or a rule a linter or compiler already enforces → cut it.
2. A check could enforce it → write the type, typed API, lint whose error names the replacement, or test. See the check fail on a real violation, then cut the sentence, leaving no copy beside the check.
3. It is a judgment call no check can make → keep it.

Keep operational, runtime, security, risk and policy guardrails until code that enforces them exists and passes verification. A sketch of code you did not inspect or edit is no reason to cut one.

Keep always-loaded files such as `CLAUDE.md` and `AGENTS.md` short. A judgment call that matters only to some tasks goes in an on-demand skill or a path-scoped rule.
