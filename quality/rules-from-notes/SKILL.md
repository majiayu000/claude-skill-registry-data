---
name: rules-from-notes
description: Weekly. Turn the corrections logged this week into checks or rules so they stop repeating. Use when asked to review corrections, run the weekly rules pass, or "/rules-from-notes".
---
# Rules from notes (weekly)

The prompt hook logs every correction to `.claude/state/corrections.jsonl`. This pass makes each repeated one impossible, following pstack's `/correct` order.

1. Read `.claude/state/corrections.jsonl` (entries since the date in `.claude/state/rules-pass.txt`, or all) and this repo's transcripts in `~/.claude/projects/<repo slug>/*.jsonl` from the last 7 days for messages that undo or redirect work.
2. Group them into mistake classes. A class counts once it happened twice, or once if it cost a full rework round.
3. For each class, fix it at the highest level that works: a check in a script, test or hook first (prove it fails on the real past mistake); a type or lint next; a one-line rule in the taste or playbook file last, tagged with the `tag` from `~/.claude/donewell/profile.json` and the date.
4. Update the rule table in CLAUDE.md ("Rule | Enforced by").
5. Work on a branch `rules/<date>`, open a draft PR, merge nothing. Write today's date to `.claude/state/rules-pass.txt`.

Reply: each class with two quotes as evidence, the level chosen and why, and the PR link. If nothing repeated, say so in one line.

Quotes stay in the chat reply. Never put transcript or correction text in the PR, a commit, a rule or a test: describe
the mistake in your own words, and give tests made-up input that fails the same way.

If a class shows up in more than one repo, or is about how the person likes things in general, list it under
"Kit ideas" in the reply, for them to pass on to whoever keeps the shared kit.
