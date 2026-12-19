---
name: workflow-tune
description: Audit how Claude sessions in this project are going and tidy the setup - reads the typed messages from saved sessions, counts the nudges the owner keeps repeating, checks which memories and skills are actually used, finds stale names and contradictions, then fixes memory, skills and global rules with a backup first. Use when the owner says "analyse the sessions", "what do I keep repeating", "fix the memories", "clean up skills", "the workflow feels slow or forgetful", "tune the workflow", or once a month.
---

# Workflow tune

A rule that the owner has to repeat is a rule that is not loading at the moment
it matters. This skill finds those rules from the evidence (what the owner typed), not
from what the memory files claim, and moves each one to a place that loads.

The scripts are in this skill's own `scripts/` folder (`$SKILL` below). Run them
with the project root as the working directory. The first four read the saved
sessions for that folder; set `TRANSCRIPTS=<dir>` to point elsewhere.
`skill_use.py` reads every project's sessions on purpose, so a skill used in
another project is not counted as unused. `OUT` is a scratch folder.

## 1. Measure (no edits)

1. `python3 $SKILL/scripts/extract_messages.py $OUT` writes `user_msgs.txt` (every typed
   message, dated) and `stats.tsv` (per session: messages, agents, skills).
2. Read `user_msgs.txt` in full. Keyword counts miss tone; the reading is the audit.
3. `python3 $SKILL/scripts/count_nudges.py $OUT` gives nudge counts per week. The
   categories at the top are starter phrases: edit them to match what you read. Say the counts are rough.
4. `python3 $SKILL/scripts/memory_use.py` shows which memory files were opened, and old names.
5. `python3 $SKILL/scripts/skill_use.py` shows which installed skills have any sign of use.

## 2. Report in plain words

Three short lists: what got better (nudges that stopped), what the owner still repeats
(with dates), where memory and skills cause it. For each repeat, name where the
rule lives now and why it did not load: not on an index, in a file nobody opens,
in a skill that cannot start, or contradicted by another rule.

If the request says to fix, clean up, change or create memory, skills or rules, go on
to step 3 and put these lists in the final message. Otherwise, the monthly run
included, stop and wait for a yes before changing anything.

## 3. Fix, backup first

- Back up memory, skills, global rules and settings to `~/.claude/backups/<date>-pre-cleanup.tgz`
  (`tar -h` so linked skills are copied) and confirm it lists before deleting anything.
- A rule the owner repeated twice goes to the always-loaded global rules or the last
  step of the skill that runs at that moment. A rule that must never break goes
  in a hook. Memory keeps the why and the history.
- Two rules that disagree: add a scope line to each ("applies when ...") instead
  of deleting one. Delete only what was explicitly superseded.
- Memory: every file is on an index or archived. Move finished records to an
  archive folder beside memory; keep any file a live memory links to. Fix renamed
  skill names. Keep the main index short, with a "read first" list of about 8.
- Skills: remove those with no sign of use only when the owner asks; check each is in
  the backup first. Then remove their rows from routing tables and from other
  skills that name them. A skill other skills hand off to must be startable.
- Web-search current guidance on memory and skill hygiene and say what it
  changes. Save what you found with the audit note.

## 4. Verify and close

- `python3 $SKILL/scripts/check_memory_index.py` exits 0: no dead links and no
  unlisted files in memory.
- Every skill named in global rules and routing tables exists.
- Write one dated audit memory: what recurred, what moved where, where the backup is.
- Tell the owner in plain words what changed, what was deleted and how to get it back,
  and what you chose not to do.
