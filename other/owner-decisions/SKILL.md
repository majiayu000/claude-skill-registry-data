---
name: owner-decisions
description: Use when interpreting a founder's reply, checking precedent before asking, or deciding who may merge, mark ready, close a ticket, force push, deploy or change a rule.
license: MIT
---

# Owner decisions

Authority is what the owner's recorded decisions say. `safety-overrides` still win, and no record can lift a one-way door past a human plus `interrogate`.

## 1. Find the record

Take the first that exists. Never invent one silently.

1. A project-specific decision skill that records the owner's actual choices. This generic skill is not a decision record.
2. A ledger file: `DECISIONS.md` at the repo root, or the path the project's agent instructions name.
3. Decisions on the tracker: the ticket itself and any issue the project names as its decision log.

Done when you can name the record you are using, or state that none exists.

## 2. Read before asking

Search for the decision, its exceptions and any later correction or hold. Check the original answer against the current request. In the authorized record, cite the owner's words, date and source. Keep private answers out of public artifacts.

| What you found | What to do |
| --- | --- |
| A current decision for this exact case | Carry its scope and exclusions forward. Skip the question. |
| A similar case with a different target, limit or risk | Use it to explain a recommendation. State what changed and what would change your recommendation. |
| A reversible implementation detail within the assignment | Choose it from evidence and say how to check it. |
| An unresolved owner choice | Use `grilling`. Reuse the pending question ID if one exists. Continue independent work. |

Check who answered. A worker's interpretation, a plan, a checklist and a passing test cannot grant authority.

## 3. Record before acting

Record a new decision in the permitted record before acting. If the record is private or read-only, keep a reference in the permitted working context. Never copy sensitive text into a wider audience or write to a tracker from a ticket. An entry holds:

- the question as put, with its options
- the owner's exact words, quoted
- the option those words select
- the date (ISO)
- what the decision does not cover
- source and question ID, target, conditions, expiry and remaining uses when limited

Reading short answers:

- Match each answer to the question and version the owner saw. A partial reply settles only the named choices. Leave skipped questions open and preserve explicit holds. Keep earlier entries when an answer supersedes them.
- A bare "yes" accepts one unambiguous proposal. Apply a reply to a batch only if the owner clearly refers to the whole batch or a recorded reply convention covers it. Even then, "follow your recommendations" selects only questions with one clear recommendation. Never bundle separate execution approvals.
- A yes to a question with several options and no recommendation selects nothing. Ask again.
- An approval given on a statement that turns out to be false is void. Say so, do not act, and ask again with the corrected facts.

## 4. Authority comes from the record

Authorities: merge, ready, close, force-push, deploy (and stack rebases, rule changes). Each is what the latest recorded decision says, within its scope and exceptions.

- With no recorded decision the default applies: drafts only, a human merges, no force push, no deploy.
- A decision never widens by analogy. "May merge its own PR after a passing review" does not cover a locked path, a one-way door, or a deploy.
- A ledger can be queried: `python <this-skill>/scripts/authority.py DECISIONS.md merge` prints the standing rule or `DEFAULT: human`.

Treat that output as a lookup. Before execution compare actor, action, target, conditions and remaining uses with the live state. Record use against the same decision. If the result of a one-time attempt is unknown, reconcile it before considering a retry. Hold on expiry, revocation or a mismatch.

For example, "Q1 yes, one local build. Q2 keep on hold" permits one local build for Q1. A successful build consumes the attempt. It leaves Q2 held and grants no permission to publish. Carry those three facts into the plan and any worker brief.

## 5. No record yet

Create `DECISIONS.md` from `templates/DECISIONS.md` only when the owner asks for a record or answers the first decision question. Say that you created it and where. Validate it with `python <this-skill>/scripts/check_decisions.py DECISIONS.md` until it prints nothing.

## 6. Learn

Before offering a solution, use `learn` when available to compare earlier decisions with their results and the strongest counterexample. Explain which parts of the current case differ. A prediction belongs in the recommendation, never in the owner's decision record.

After a new answer or correction, link the original entry in the project's permitted private notes. Add verified outcomes separately when they become available. Do not count a duplicate report as another choice.

When the ledger holds five or more decisions of the same kind, propose a standing rule that would have answered them. Do not apply it. Show a short table:

| Proposed rule | Scope | Exceptions | Decisions it rests on |
| --- | --- | --- | --- |

The owner's yes becomes a recorded standing rule with its source entry. One decision never becomes a rule.
