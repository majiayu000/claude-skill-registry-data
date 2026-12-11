---
name: write
description: "Write a LinkedIn post or its hook in the operator's own voice: load the content voice file and the recent edit deltas before drafting, lock what the variant needs, draft, read it back against that voice, run the banned-formula pass as a script, and clear the gate the variant declares before anything reaches the operator. Two variants resolved at stop 0: hook produces the text above the see-more fold as five labelled options with one recommendation, post produces the publishable draft from a plan and retires the seed that produced it. Not for: a message to one named person, which is outreach and loads the gtm voice file. Not for deciding what to write, which is content-plan. Not for what a published post did, which is post-performance-track. Not for turning recurring corrections into voice rules, which is distil, variant voice. Not for a page from a source, which is ingest."
when_to_use: "'scrivi il post', 'butta giu il post su', 'riscrivi questo post', 'migliora questa bozza', 'trasformalo in un post', 'scrivi l'hook', 'mi serve un gancio per questo post', 'questo attacco non funziona', 'dammi delle varianti di apertura', 'draft this post', '/write'. Fires on a plan from content-plan, on a raw idea the operator hands over with the specification in mind, on a draft that needs rewriting to the bar, and on an opening that reads flat."
goal: "One plan in, one publishable thing out, in the operator's own voice rather than in a borrowed one."
outcome: "12-workspace/01-workstreams/content/02-artifacts/posts/{YYYY-MM}/{YYYY-MM-DD}-{slug}.md, the same file for the whole life of the post: the post variant writes it at status draft or scheduled and moves the consumed seed row to 12-workspace/05-inbox/archive/{YYYY-MM}-seeds.md, the hook variant presents the options in chat and writes the chosen one into that file. Or a STOP record in .claude/skills/write/memory.md"
audience: prospect
inputs:
  required: [variant, topic]
  recommended: [plan, pillar, subtopic, format, funnel-stage, persona, angle, hook]
tier: shared
validation: outcome-anchored
status: draft
mcps_used: []
feeds_into: [post-performance-track]
version: 2
last_updated: 2026-11-22
model: sonnet
---

# write, the content half

The voice is loaded first and applied last, and everything in between is craft. Both variants load the content voice file, `12-workspace/01-workstreams/content/01-knowledge/voice.md`; `outreach` loads the gtm one, `12-workspace/01-workstreams/gtm/01-knowledge/voice.md`, which is why it is a separate skill: two voices, two readers.

## How it works

### Stop 0, memory, the variant, then the voice

- Read [[.claude/skills/write/memory.md]] first: its learnings patch the stops below.
- Resolve the variant, once, and open only its file. A request for an opening, a hook or alternatives to the first lines is `hook`; any other request to write or rewrite a post is `post`.

| Variant | What it produces | File |
|---|---|---|
| `hook` | the text above the see-more fold, as five labelled options with one recommendation | [[.claude/skills/write/variants/hook.md]] |
| `post` | the publishable draft, from the plan, with the seed retired | [[.claude/skills/write/variants/post.md]] |

- **Already written**: the plan names a post file that already holds a draft and the operator asked for a new one: show it and `STOP: duplicate`, unless the operator asks to rewrite it, which edits that file.

Then the voice, before a single line, whether or not the operator asked for it:

1. `12-workspace/01-workstreams/content/01-knowledge/voice.md`, the operator's rules for the feed. Not readable: `STOP: no voice loaded`, naming that path as the file to create.
2. `12-workspace/01-workstreams/content/01-knowledge/about-the-operator.md`, when it exists: the operational history a claim can honestly anchor to.
3. The recent entries of `12-workspace/03-learning/content-deltas/{YYYY-MM}-deltas.md`, when any exist.

The deltas are examples, not a checklist: a construction the operator cut more than once is not produced again. A skill that reads its voice file after drafting has read it for nothing.

### Stop 1, lock what the variant needs

The variant file says what is settled before a word is written: for `post` the specification, for `hook` the tension. A topic missing, or a person, a pain or a format that is not settled: `STOP: specification unresolved`, back to `content-plan`. A piece written on an unresolved specification reads as written to fill a slot.

### Stop 2, draft, to the unit the variant declares

The text above the fold, or the whole body. One idea per piece: two ideas is two pieces.

### Stop 3, the voice pass

Read the draft back against what stop 0 loaded. This is where a competent piece becomes the operator's: an aside, a self-aware line, the thing no system would have added. The language follows the reader, whatever language the source pages are in.

### Stop 4, the banned-formula check, run

`python3 .claude/skills/brain-lint/scripts/lint.py --path <the post file>` carries the regex pass of [[.claude/rules/banned-formulas.md]], the em-dash included. It is run on the file the variant writes, and a hit sends the draft back to stop 2. It is never replaced by reading: the words a model reaches for are the ones it judges as normal.

### Stop 5, the gate the variant declares

Every point passes, or the draft goes back to the stop that owns the failure. The variant names its points and which of them a script checks. A point that cannot be met: `STOP: gate failed`, naming the point and the stop that owns it, and no draft is shown.

### Stop 6, present or write, one owner at a time

The variant says which. When the `post` variant draws its hook through the hook method, the hook is returned into the draft rather than written separately. On a refinement request, iterate on that option only: regenerating the set discards the operator's choice.

### Stop 7, the closing legs the variant turns on

Saving the reasoning and the back-and-forth beside the post, and retiring the seed that produced it. The variant declares which legs it walks.

## Output

`12-workspace/01-workstreams/content/02-artifacts/posts/{YYYY-MM}/{YYYY-MM-DD}-{slug}.md`, the same file for the whole life of the post, frontmatter per the `post` family of [[.claude/rules/knowledge-format.md]] section 3, with `status` moving `draft` to `scheduled` to `published`. There is no queue file: the queue is a grep for `status: scheduled`.

**STOP record**, in chat and as a dated row `YYYY-MM-DD | topic | reason` under `## STOP records` of [[.claude/skills/write/memory.md]]. Shared by both variants, each variant file adding its own:

- `no voice loaded`: the content voice file cannot be read. Writing in a borrowed voice is worse than not writing.
- `specification unresolved`: the topic, the person, the pain or the format is not settled.
- `gate failed`: a point of the variant's gate cannot be met.
- `duplicate`: the plan's post file already holds a draft and no rewrite was asked.

## References

- The two variants, one file each: [[.claude/skills/write/variants/hook.md]], [[.claude/skills/write/variants/post.md]]
- The hook method both variants draw the opening through: [[.claude/skills/write/schemas/hook-method.md]]
- The ten-point gate of the post variant: [[.claude/skills/write/schemas/quality-gate.md]]
- The hook patterns as templates, and selection by intent: [[02-wiki/02-demand-generation/01-context/04-content/hooks.md]]
- The formats and the structure of each: [[02-wiki/02-demand-generation/01-context/04-content/formats-non-narrative.md]], [[02-wiki/02-demand-generation/01-context/04-content/formats-storytelling.md]]
- Where each funnel stage sends the reader: [[02-wiki/02-demand-generation/01-context/04-content/funnel.md]]
- The register the writing sits in, and the checklist before publishing: [[02-wiki/01-product-marketing/01-context/03-brand/brand-guidelines.md]]
- The regex pass, run and never read for: [[.claude/rules/banned-formulas.md]]
- The post frontmatter and its three statuses: [[.claude/rules/knowledge-format.md]]
- Memory, learnings and STOP records: [[.claude/skills/write/memory.md]]
