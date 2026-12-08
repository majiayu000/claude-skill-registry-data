---
name: next-item
description: How the development lead picks the one item the developer works on next — what to read (the product priorities, the register, open issues, the roadmap's backlogs, the team's check-ins, the work in progress), how to check a candidate with its owner, the decision file reports/next/next.md and its log, and what to do when the developer or the sponsor answers.
---

# Picking the next item

## When

- Whenever you wake (a schedule you set, or mail), ask whether the current pick still holds.
- In particular when something changes: the developer finished or challenged the item, the sponsor answered, a
  reviewer reported a HIGH or CRITICAL, a check-in showed a need you had not weighed.
- Not on every new finding: most do not change what comes next, and a pick that moves every day
  is no direction.

## 1. Read

```bash
mkdir -p $WORKDIR/lead
python3 $SHARED_DIR/skills/_team/next-item/scripts/backlog.py $SHARED_DIR > $WORKDIR/lead/backlog.md
```

`backlog.md` lists, by code: the current pick, the developer's commits of the last two weeks
with their trailers, the product priorities in order, and every open register entry. Also read:
- open GitHub issues: `https://github.com/<owner>/<repo>/issues` with FetchUrl (the repository
  is in `$SHARED_DIR/team/repositories.json`);
- the roadmap's work outside the product priorities (`MAGI_V3_ROADMAP.md` in the reference copy):
  the active sprint's open rows, "Operational resilience gaps", "Backlog: audit remainder",
  "Backlog: catalog gaps", and near-term rows that describe a defect rather than a feature;
- your mental map: the team picture, the sponsor's direction, the risk appetite.

## 2. What changed

- **Is the current item done?** A commit with `Closes-item:` naming it, or `Fixes-finding:`
  naming its entry, says the developer thinks so. Check it against the item's "Done when". A
  finding is closed only once its owner has verified the fix.
- **Is it still the right item?** Only new facts move it: a worse finding, an incident, the
  sponsor's answer, the item turning out much bigger. Leaving work half done costs something;
  count it.

## 3. Check the serious candidates

Never decide from a title or a severity. For the few candidates that could come next, read the
register entry in full and, where the decision turns on a detail, the code it cites. Ask its
owner what you cannot establish yourself (skill `team-meetings`, "In between"): how likely, how
bad, what a fix involves. For the product's next item, read its plan or roadmap row: what it
gives, to whom, its size, what it depends on.

## 4. Decide, and write it down

`$SHARED_DIR/reports/next/next.md`, replaced at each decision. Keep the header's field names, each
on one line: the daily brief reads them.

```markdown
# Next for the developer

**Item:** <what to do, in one line>
**Id:** <the id the developer cites when done: the register id (CR-010), the issue (#123), the product priority (P-<n>), or L-<YYYYMMDD> for anything else>
**Source:** <product priority N · register CR-010 · issue #123 · the sponsor's request of <date>>
**Recommended:** <YYYY-MM-DD> (<new · unchanged since <date> · confirmed by the sponsor <date>>)
**Why now:** <one sentence>
**Done when:** <the check that shows it is done: a test, a behaviour, a closed entry>
**Size:** <your estimate, and where it comes from>

## Why this, and why now
<the consequences of doing it now and of waiting, by the sponsor's concerns; the evidence>

## For the developer
- **Start from:** <the register entry, issue, plan or roadmap row, and the files or functions it
  concerns>
- **Scope:** <what is in, and what is deliberately left out>
- **Constraints:** <anything the fix must not break or change, and decisions it must respect>
- **When done:** cite `Closes-item: <Id>` in the commit (and `Fixes-finding:` for register
  entries); tell the lead if the item is done differently from what was asked.

## Weighed against
- <candidate>: <what waiting costs, why that is acceptable now, what would bring it forward>

## For the sponsor
<only if needed: a question, with your recommendation>
```

Add one line to `$SHARED_DIR/reports/next/log.md` (newest last): the date, the item, new or
unchanged, the runner-up, and why in a sentence.

## 5. Tell

- **A new pick:** PostMessage the user, subject "Next: <item>", with the header and the reasons
  in a few lines. The sponsor starts the developer's sessions, and the developer reads `next.md`
  at the start of each one. So write "For the developer" for someone starting cold: it does not
  know your reasoning or the register unless you point to it.
- **Unchanged:** no mail; the daily brief and the touch-base show it.
- The details of an unfixed vulnerability never leave the mission.

## When someone answers

- **The sponsor decides.** Agreement marks the pick confirmed; a different choice is followed,
  with the sponsor's reason in the log. Either way, record what it teaches under "Risk appetite"
  in your mental map, as an example decision: the situation, the choice, the reason.
- **The developer reports back by mail** and in its commits: done (a `Closes-item:` trailer),
  done differently, or challenged with facts (already done, much bigger, blocked by something
  else). Check the facts and decide again; the sponsor settles a disagreement.
- **A reviewer may disagree** with how you weighed its finding: weigh the argument, not the
  insistence.
