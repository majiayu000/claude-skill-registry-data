---
name: autodecide
description: 'Use when the user delegates routine choices for the session under a goal, rules or named directives. Not for one decision the user wants to weigh or for discovering intent.'
---

# Autodecide

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Decide routine forks from the user's goal and constraints. Apply the choice within the requested scope and record it. A fork is a choice between viable actions, including a question another workflow would put to the user.

This preference lasts until the user says "stop autodecide" or "ask me again". It changes how you decide, not what you may do. Other workflows can decide routine steps without this preference.

## Take the directives

A directive is anything the user names as the basis for decisions: a skill such as `breaking-driven`, `minimalism-driven`, or `offensive-driven`, a goal ("ship by Friday"), an agenda, or rules in their own words ("smallest diff", "never add a dependency").

1. Collect every directive from the invocation and from the user's standing instructions in this session.
2. For each directive that names a skill, read that skill now and take its decision rules and limits. A skill you cannot read is not a directive: say so, drop it, and continue with the others.
3. Use the stated outcome and project conventions when the user names no method. If the outcome itself is missing, ask for it before acting.
4. Write each surviving directive as one line: what it prefers, and what it forbids.

This step is done when at least one readable directive has its one line. If the user names a new directive later in the session, read it and add its one line before the next fork.

## Decide each fork

1. Look up the facts first. A fork the code, the documentation, or a command can settle is not a fork: read it and move on.
2. Name the options, each with what it leaves behind. When a fork has more than four real options, enumerate the full field first, then shortlist to two to four options before voting.
3. Drop every option that a directive forbids or that the request does not allow.
4. Let each directive vote for the option it prefers, with one clause of reason. A directive that the fork does not touch abstains.
5. The option with the most votes wins.
6. When the votes tie or split with no majority, you intervene: weigh the reasons, prefer the option that is easier to undo, decide, and record which directives you overruled and why. Never return a split vote to the user.
7. Apply the decision at once, verify it the way the work defines, and record the row in the ledger.

This step is done when the chosen option is applied, verified, and written in the ledger. Decide with care, not with speed: a decision made without step 1 or step 4 is a guess, and the ledger shows it.

## Decisions that need the user

Stop before changing the promised outcome, crossing a trust boundary, removing behavior a consumer needs, discarding data or history, or taking an irreversible action. Name the consequence, the affected target and the recovery limit. A backup does not replace consent. Resolve the rest independently.

For a requested publication or hosted repair, load `references/routine-writes.md` before the first write. The parent can push to a verified feature branch in the canonical repository or a writable fork, create or update the requested PR or MR, reply and resolve addressed threads within scope without another prompt. Verify each effect by read-back. Never force-push, push to main, default or protected refs, or rewrite published history.

A local task stays local. External assessments require approval. Ask separately before landing, changing queue membership, releasing, deploying, spending or changing credentials. Respect host checkpoints. Record the blocked decision and keep working on independent items.

## Keep the ledger

Add one row per decision as you make it:

| Fork | Options | Pick | Votes | Reason | Undo |
|---|---|---|---|---|---|
| The question in one line | The options considered | The option applied | Each directive and its vote, with any you overruled | One clause | How to reverse it, or `irreversible` with the restore point |

When a later fact shows a decision was wrong, reverse it, and add a row that names the reversed row. Never edit an old row.

This step is done when every applied decision and every reversal has its own unedited row in order.

## When a decision cannot be made

- No option survives the directives: report the fork and the rule that removed each option, and continue with work that does not depend on it.
- The directives contradict each other on every fork of one kind: decide by the vote rule, and state the contradiction once at the top of the ledger.
- A missing fact affects only a reversible implementation detail: choose the easier option to undo and record the uncertainty. If it determines authority, correctness or safety, hold that action until the fact is known.

This step is done when every blocked fork names the blocking rules, every standing contradiction is stated once at the top of the ledger, and every missing-fact decision is marked `fact missing` with what was searched.

## What you hand back

Return the result, decision ledger, verified receipts and any critical choice still open. Separate a blocked action from one completed on the host.
