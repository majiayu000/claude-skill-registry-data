---
name: newsletter
description: "Write a newsletter issue or a nurture email sequence in the operator's own voice, from the company's content pages and the month's published posts: load the voice first, gather the material the variant names, draft, run the banned-formula pass by script, clear the variant's gate, show the draft in chat and save it beside the posts only after the operator's ok. Never sends. Two variants resolved at stop 0: issue turns the month's posts into one email, sequence writes the three to five emails that follow a giveaway, one funnel stage each. Not for: a LinkedIn post or its hook (write), what to publish next (content-plan), a cold email or a sequence to named prospects (outreach), the emails after a sales call (recap)."
when_to_use: "'fammi la newsletter', 'scrivi la newsletter di questo mese', 'trasforma i post di ottobre in una newsletter', 'fammi la sequenza nurture per chi scarica la checklist', 'scrivi le email di benvenuto per gli iscritti', 'una sequenza dopo il giveaway', '/newsletter'. Fires at the end of a month of posts, on a giveaway that needs its follow-up emails, or on a draft the operator wants rewritten."
goal: "The month's thinking, or a reader's next step, as emails the operator sends in his own voice."
outcome: "12-workspace/01-workstreams/content/02-artifacts/newsletters/{YYYY-MM}/{YYYY-MM-DD}-{slug}.md, written after the operator's ok, one file per issue or per sequence. Or a STOP record in .claude/skills/newsletter/memory.md"
audience: prospect
inputs:
  required: [variant]
  recommended: [month, topic, trigger, start-date, author]
tier: shared
validation: outcome-anchored
status: draft
mcps_used: []
feeds_into: []
version: 1
last_updated: 2026-11-22
model: sonnet
---

# newsletter, emails to the people who follow the company

An issue or a sequence is read in an inbox by someone who chose to receive it, so it carries one idea per section, one ask per email, and the author's voice.

## How it works

### Stop 0, the variant, the memory, the voice

| Variant | What it produces | Schema |
|---|---|---|
| `issue` | one email built from the month's published posts | [[.claude/skills/newsletter/variants/issue.md]] |
| `sequence` | three to five emails after a giveaway, one funnel stage each | [[.claude/skills/newsletter/variants/sequence.md]] |

"Newsletter" or a month is `issue`; "sequenza", "nurture", "benvenuto" or a giveaway is `sequence`. Both readings at once: `STOP: variant unresolved`, asked in one question. Then read [[.claude/skills/newsletter/memory.md]].

Then the voice, before a line is drafted, the files `write` loads:

1. `12-workspace/01-workstreams/content/01-knowledge/voice.md`, the operator's rules.
2. `12-workspace/01-workstreams/content/01-knowledge/about-the-operator.md`, what a claim can honestly anchor to.
3. The recent entries of `12-workspace/03-learning/content-deltas/{YYYY-MM}-deltas.md`: a construction cut there is not produced again.

A missing voice file does not stop the run: write to the Voice principles of [[02-wiki/01-product-marketing/01-context/03-brand/brand-guidelines.md]], or, where that page is a skeleton too, in a plain first-person register. The hand-over then ends with one line naming the voice file as what would make the emails sound like the operator.

### Stop 1, the material

The variant says what is required: the month's published posts for `issue`, the trigger for `sequence`, each read by its script. Then open:

- [[02-wiki/02-demand-generation/01-context/04-content/pillars.md]]: the pillar each section or email serves.
- [[02-wiki/02-demand-generation/01-context/04-content/funnel.md]]: the stage's ask, the giveaways, where each stage sends the reader.

A page still a skeleton (it carries its `What this page is for` block, or its tables are blank) is named and skipped: the sections go without a pillar code, the ask defaults to a reply to the author, and the hand-over names the page.

### Stop 2, the duplicate check

Look in `12-workspace/01-workstreams/content/02-artifacts/newsletters/{YYYY-MM}/`. An issue already saved for the same month, or a sequence for the same trigger: `STOP: already written`, naming the file, and ask whether to revise it.

### Stop 3, draft

To the shape the variant declares. Open [[02-wiki/02-demand-generation/01-context/04-content/hooks.md]] for the subject lines, and the FAQ page when the variant reaches a buyer's question. One idea per section, the language of the readers, and no number that is not in a post or a page.

### Stop 4, the banned-formula pass, run

Write the draft, with its final frontmatter, to a check file beside its home, `newsletters/{YYYY-MM}/.check-{slug}.md`, then:

    python3 .claude/skills/brain-lint/scripts/lint.py --path <check-file>

Read the `banned-formulas` block: every finding is rewritten and the pass runs again until it is clean. Delete the check file. The pass is run and never judged by eye.

### Stop 5, the variant's gate

Every check of the variant passes, or the draft goes back to the stop that owns the failure.

### Stop 6, show and wait

The draft in chat, whole: subjects, previews, bodies, send dates for a sequence. Nothing is saved and nothing is sent. A change asked is applied to that part only, the pass of stop 4 runs again, and the draft is shown again.

### Stop 7, save on the ok

On the operator's explicit ok, which may come in the request itself ("salvala se passa i controlli"), write the file at the declared home with this frontmatter: `status: emergent`, `scope: personal`, `description` naming the variant and the month or the trigger, `last-reviewed` today, `tags: [content]`, `related: []`. Report the path. Sending is the operator's act, from his own newsletter tool.

## Output

**Declared home:** `12-workspace/01-workstreams/content/02-artifacts/newsletters/{YYYY-MM}/{YYYY-MM-DD}-{slug}.md`, beside `posts/`, one file per issue or per sequence, written only after the operator's ok. `{YYYY-MM}` is the month of the posts for an issue and the month of the first send for a sequence.

**STOP records**, printed in chat and appended as `YYYY-MM-DD | variant | reason` under `## STOP records` of [[.claude/skills/newsletter/memory.md]]:

- `STOP: variant unresolved` when the request reads as both an issue and a sequence.
- `STOP: no material` when the month holds no published post and the operator gave no topic.
- `STOP: trigger unresolved` when a sequence names no trigger and the funnel page holds none.
- `STOP: already written` when the month's issue or the trigger's sequence is already saved.

## References

- The issue variant: [[.claude/skills/newsletter/variants/issue.md]]
- The sequence variant: [[.claude/skills/newsletter/variants/sequence.md]]
- The month's posts, listed: [[.claude/skills/newsletter/scripts/month_posts.py]]
- The send dates: [[.claude/skills/newsletter/scripts/schedule.py]]
- What this skill has learned: [[.claude/skills/newsletter/memory.md]]
- The pillars: [[02-wiki/02-demand-generation/01-context/04-content/pillars.md]]
- The stages, the asks and the giveaways: [[02-wiki/02-demand-generation/01-context/04-content/funnel.md]]
- The subject lines: [[02-wiki/02-demand-generation/01-context/04-content/hooks.md]]
- The questions a buyer asks: [[02-wiki/01-product-marketing/01-context/01-messaging/faq.md]]
- The voice principles, when the voice file is missing: [[02-wiki/01-product-marketing/01-context/03-brand/brand-guidelines.md]]
- The banned formulas the pass reads: [[.claude/rules/banned-formulas.md]]
