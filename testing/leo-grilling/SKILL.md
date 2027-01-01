---
name: leo-grilling
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test a proposal before committing.
---

# Grilling

**Adapted from:** Superpowers `grilling` (MIT, https://github.com/obra/superpowers) and MattPocock `grilling` (MIT, https://github.com/mattpocock/skills).

**Adapter:** read `.agents/leo.md` first; if it is missing, run `leo-setup`.

## Overview

Relentless questioning to stress-test a plan, decision, or idea, so weak assumptions do not survive. If it cannot survive grilling, it should not ship.

**Subagent model:** see `leo-setup` (Subagent model).

## How to Ask

The rounds below are a checklist of what to cover, not a form to paste. Grilling is an interview.

- **One question at a time.** Wait for the answer before the next; a pasted round gets four shallow answers instead of one real one. Resolve one branch of the decision tree at a time, following each answer where it leads.
- **Look facts up; ask only for decisions.** If the answer is in the repo, the schema, a workflow file, or the `tracker` issue, read it. The user's time is for calls only they can make. Done means every fact was looked up, not guessed.
- **Recommend an answer with each question**, worded so "yes" accepts it: "A or B? I'd take A, because X. Go with A?"
- **Do not act until they confirm.** Grilling ends at shared understanding, not at the last question: no code, plan, or issue until they say so.

## When to Use

Before committing to a significant design, when a plan feels "obvious", or before writing code for a feature with user-facing impact. Also when the stakes are high (payments, auth, data isolation, migrations) or the change touches an entry under `Risk areas` in `.agents/leo.md`.

## The Process

1. **Steelman.** State the strongest version of what the user wants: "So you're proposing X because Y, with outcome Z. Correct?"

2. **Round 1, problem and scope.**
   - What problem does this solve (not what it does)? Who has it, how many, how badly?
   - What is the smallest version that tests the hypothesis?
   - What gets deprioritized to make room?

3. **Round 2, technical risks.** Cover each family the proposal touches (tenant/data isolation, authz on every entry point, money and test-vs-live credentials, outbound sends, time zones and date math, migrations and backfills, feature flags), plus every entry under `Risk areas`. Read `risk-families.md` for the questions per family. When the change reaches a family only through a wide shared path, ask whether the boundary can move so the risky part is smaller.

4. **Round 3, operational risks.** How do we verify it works before production, and in production? What is the rollback plan? What monitoring or alerting catches failures?

5. **Round 4, maintenance and debt.** Does this create a pattern others will copy, or add to existing quality debt? Is any code hard to test or debug? What is the cost to remove it later?

6. **Synthesize.** Present the surviving plan with all assumptions explicit, and flag what remains uncertain. Format it as in `output-format.md`.

Treat "we'll figure it out later", "it's just a small addition", "no one will misuse this", and "we can add tests later" as reasons to stop and resolve the point now (tests come first: `leo-tdd`).

## Integration

- When the plan names, renames, or redefines a domain concept, use `leo-domain-modeling` in the same session so the glossary and ADRs move with the decision.
- Use before `leo-brainstorming` presents design and before `leo-writing-plans` creates the plan; can be invoked standalone: "Grill this idea: ..."
