---
name: brain-fill
description: "Write the brain pages of the complete-your-brain project from the evidence file a research run handed over, as a go-to-market strategist: open each page the evidence names, take its shape, write the reading with one ground marker per block, mark every inference [HYPOTHESIS], take a verdict where sources disagree, delete an optional section no source states, strip every line of guidance, leave a finished page and everything below a CTA as they are, ask the operator to confirm each page through AskUserQuestion and write the corrections back. Also proposes the editorial calendar rows for the operator's own copy of the sheet, and computes the step report. Not for: researching (scout, call-mining, audit), a source outside the onboarding (ingest), an entity page (sync), a page already confirmed that nobody asked to change."
when_to_use: "'scrivi le pagine dalla ricerca', 'riempi le pagine dalle evidenze', 'applica queste correzioni', 'proponi il calendario editoriale', 'calcola il report dello step 1', 'fill the pages from the research', '/brain-fill'. Fires after each research stop of the complete-your-brain project, again on the operator's corrections, at P6 of ticket 1 for the calendar and at P7 for the step report. Not a trigger: 'ricerca la nostra azienda' (scout), 'processa questo documento' (ingest)."
goal: "One evidence file in, the pages it answers written, grounded and readable, plus what the operator must confirm."
outcome: "the pages the evidence file names, in 01-foundations/ and 02-wiki/ at the paths of .claude/skills/brain-fill/schemas/page-sources.md; at P6 the 36 calendar rows for the operator's own copy of the sheet named in 02-wiki/02-demand-generation/02-docs/links.md, never a page; at P7 and at the close of every later ticket 05-projects/complete-your-brain/03-artifacts/{YYYY-MM-DD}-step-{N}-report.md with latest.md and one history.md line; or a STOP record in .claude/skills/brain-fill/memory.md"
inputs:
  required: [evidence-file]
  recommended: [operator-corrections, calendar-sheet-link]
tier: shared
validation: verifiable
status: draft
mcps_used: [document-store]
feeds_into: []
version: 3
last_updated: 2026-11-25
model: sonnet
---

# brain-fill, the pages from the evidence

One evidence file in, the pages it names written in their own shape by a go-to-market strategist, grounded block by block and confirmed by the operator one question at a time. The skill proposes and the operator corrects, because a written sentence is corrected in a second and an open choice waits for a decision.

## How it works

### Stop 0, the memory, the contracts and the job

Read [[.claude/skills/brain-fill/memory.md]] first: its learnings patch the stops below. Open section 4 of [[.claude/rules/knowledge-format.md]] for the ground and the weight table, and [[.claude/rules/banned-formulas.md]] for the words that are out. Neither is restated here.

Resolve the job from the request: pages from an evidence file (stops 1 to 5), corrections to pages already written (stop 5), the editorial calendar at P6 of [[05-projects/complete-your-brain/02-tickets/01-public-sources.md]] (stop 6), the step report at P7 (stop 7). A page write with no evidence file, or a path that does not exist: `STOP: no evidence file`. Two evidence files of the same phase and nothing saying which: `STOP: ambiguous evidence`, naming both.

Open [[.claude/skills/brain-fill/prompts/page-boundaries.md]] and [[.claude/skills/brain-fill/prompts/strategist.md]] and keep both open for the whole run: the pairs of pages that get written into each other with the one question that separates them, and the strategist who writes every page and asks every confirmation. Before writing a page, open the prompt that covers it:

| Pages | Prompt |
|---|---|
| ICP, exclusion rules, segments, buying committee, the three role pages, persona profiles | [[.claude/skills/brain-fill/prompts/audience.md]] |
| differentiators, positioning, messaging, UVP | [[.claude/skills/brain-fill/prompts/narrative.md]] |
| the demand generation pages `public-sources` owns | [[.claude/skills/brain-fill/prompts/demand-generation.md]] |
| email and DM frameworks from the calls, our best emails and DMs | [[.claude/skills/brain-fill/prompts/outreach-specialist.md]] |
| the editorial calendar, a sheet and never a page | [[.claude/skills/brain-fill/prompts/editorial-calendar.md]] |

### Stop 1, the evidence and its pages

Open the evidence file. Each `## {page path}` section names a page to write, with its `Not found` line, and the file's `Conflicts` and its own tables travel with it. A file whose sections are not page paths and that is not the CRM analysis source below: `STOP: evidence names no page`.

Open each named page and take its shape: the `##` headings, the tables it draws, the closing `## Related documents`, the `<!-- CTA -->` block, and the guidance, which is the top block opening on `What this page is for`, the blockquote under each heading, every italic note and the italic text in table cells. A section whose blockquote opens on `**Optional.**` is optional. Then sort each page by its row in [[.claude/skills/brain-fill/schemas/page-sources.md]]:

- **A `craft` page ships finished**: no top block, no guidance, its CTA kept, the same at every company. It is left exactly as it is, even where the evidence names it.
- **Any other page with no `What this page is for` block was already filled**: `STOP: page already confirmed` for that page, unless the input is a correction to it. Nothing is overwritten.
- **A page a later ticket owns** is written now only where this evidence already answers it, each reading marked `[HYPOTHESIS]`, and named in the summary as arrived early. **A page carrying a `<!-- CTA -->` block is never written before its own ticket**: those pages are built from the company's own documents, CRM or calls, and a version guessed from the web would read as filled. A page the evidence does not reach is left alone.

**The CRM analysis source is the second shape of evidence.** `09-sources/research/{date}-{crm}-crm-analysis.md`, which [[.claude/skills/audit/SKILL.md]] writes at C3 of [[05-projects/complete-your-brain/02-tickets/03-your-crm.md]], carries the sections of the audit report and no page path. The pages it writes are the CRM table of [[.claude/skills/brain-fill/schemas/page-sources.md]], every section `[HYPOTHESIS]` and every number copied from the source as it stands.

**A page born per item follows the door of its folder.** Three segments, one page each from [[01-foundations/02-audience/02-segments/_TEMPLATE/segment.md]], as [[01-foundations/02-audience/README.md]] says; one competitor page per competitor the operator confirmed; the three role pages, [[01-foundations/02-audience/03-archetypes/champion.md]], [[01-foundations/02-audience/03-archetypes/decision-maker.md]] and [[01-foundations/02-audience/03-archetypes/end-user.md]], always.

**A persona is our reading, and says so in one line.** Three per brain, chosen as [[02-wiki/01-product-marketing/01-context/02-personas/README.md]] says, from the product, the segments and the roles the evidence names: its profile and approach each open with one line saying the page is our reading until the role comes up in three of the company's own calls, and the sections below it carry no `[HYPOTHESIS]` of their own. The profile holds the sections of its template and no Voice of customer section: the buyer's words go to [[02-wiki/01-product-marketing/01-context/01-messaging/voice-of-customer.md]], from the calls.

### Stop 2, write each page

1. **All the guidance leaves, the routing stays, and the CTA is untouched.** The top block, every section blockquote, every italic note and the italic text of every table cell are instructions for filling the page, and a filled page carries none of them: an italic cell becomes its value or `/`, and an italic line that asks for a bold sentence becomes that sentence. The closing `## Related documents` stays, because it routes a reader. Everything below `<!-- CTA -->` is shipped content with a named contact, and the fill never edits or removes it.
2. **An optional section is kept only when a source states it.** Where the evidence states nothing for a section whose guidance opens on `**Optional.**`, and that guidance gives no rule of its own, delete the section, heading included, once the research is done. An optional section is never written as a hypothesis.
3. **The page keeps its shape and takes a position.** A table where the page draws one, paragraphs of two to four sentences elsewhere. Say what the company's stance IS in the section that asks for it, then quote what it rests on: the position first, the evidence under it, hardest on the sections that ask for a point of view, a moat, a why-now or a verdict.
4. **Write the reading, not the transcript.** The evidence file holds the quotations already. The page holds what they mean: the pattern across the sources, the consequence, the thing a reader could act on. A quotation earns its place only where the wording is the fact, a tagline, a promise, a published refusal, a sentence a buyer said, and it sits short under the reading. The test: strip the quotations out, and something must be left.
5. **The reader's language, never the onboarding's.** Phase, pass, step, evidence file, research run and subagent have no reader on a page read for years. A fact found by an empty search is written as the fact, "no named customer exists on any public surface". Where one page depends on another, name the page with a wiki-link. `[HYPOTHESIS]` is the one system word that stays.
6. **A surface the company did not author is not its position.** Terms, privacy policies, cookie notices and disclaimers are usually generated and never reread: a fact of record in one, the legal entity, the address, the governing law, is taken with its weight, and a line that contradicts every other surface is a defect of the boilerplate, never a conflict to report.
7. **The page declares its ground once.** A page is written from one evidence file on one date, so it opens with a `ground-default` holding the five mandatory fields at its most common source and weight, above the first heading; a block from another source carries only what differs, usually `source` and `weight`. `said` takes the weight of declared by the subject, `observed` of observed by us, `reported` of reported second-hand, and every claim is born `status: active`, `trust: candidate`.
8. **Inference is marked.** A reading, and every row of a proposal page (exclusion rules, account scoring, buying committee, entry wedges), is marked `[HYPOTHESIS]` and names the page or source it was read from.
9. **A gap takes a position, never a blank.** A mandatory section the evidence did not answer is written as the best hypothesis the rest of the evidence supports, marked and sourced. `/` is left only where nothing in the evidence reaches the section, and it goes to the report as a gap. Audience pages are deduced, never reported as unpublished: no company publishes its ICP criteria or who it will not sell to.
10. **A conflict takes a verdict, and the surfaces are ranked.** The version written is the one higher on this ladder, and the ground marker says which rung settled it: the company's website, the LinkedIn company About, a founder's LinkedIn About, the blog on the company's own site, a LinkedIn post; below them a generated surface, then a third party. On the same rung the more recent wins, then the more specific. A count that grows with time, customers, users, merchants, employees, takes the most recent dated statement the company made on any surface it authored, whatever its rung: an undated page is read as older than any dated one, except where its figure is higher than every dated one: a count that only grows cannot fall, so the higher undated figure is the newer, taken only from a page the company authored, read on a known date that its ground marker carries. The version not taken never reaches the page: an onboarding writes one live version and no superseded paragraph, and the other version stays in the `## Conflicts` of the evidence file, where the step report reads it. Where nothing separates them, both are written `status: contested`. Count the divergences and name them for the step report: five surfaces answering one question five ways is a messaging finding.
11. **A kept competitor** gets its page in `02-wiki/01-product-marketing/01-context/04-competitive/` and no entity record: a competitor is not an entity.

`last-reviewed` takes today's date and `status` stays `emergent`. The rest of the template's frontmatter, `tags` included, is never touched: [[taxonomy.yaml]] is the closed set.

### Stop 3, prove the pages

**The boundary pass first, because no lint sees it.** For each page written, take its `## Related documents` bullets, which name each neighbour and what that page holds, and the rows of [[.claude/skills/brain-fill/prompts/page-boundaries.md]] that name it, and check each line written against them. Content on the wrong page is MOVED to the right one, never deleted, and the move is named at stop 4.

**The shape pass, by listing, never by reading.** Print the `##` headings of the template as stop 1 read them, minus the optional sections stop 2 deleted, and the headings of the page as written. The two lists match exactly, in order, or the page is repaired: a heading that appears is a section nobody asked for, a mandatory heading that is missing was dropped. A deleted optional heading is never put back. New material with no heading of its own becomes a `###` under the `##` that owns it.

**The frontmatter pass, a diff against what stop 1 read.** Every key comes through unchanged except `last-reviewed` and `status`.

Then run `python3 .claude/skills/brain-lint/scripts/lint.py --path <page>` on each page written and fix every finding. A page born in this run gets its catalog line through [[.claude/skills/brain-lint/scripts/reindex.py]]. The phase writes one [[log.md]] line.

### Stop 4, the summary and the questions

The summary is one table, a row per page written: the page as a link to its file, so the operator opens it while reading, what it says in one line, and its weak point, the `[HYPOTHESIS]` and `/` sections or the conflict it settled. Then at most five questions through AskUserQuestion, the written section in the `preview`, as `How they ask` of [[.claude/skills/brain-fill/prompts/strategist.md]] says. Each question carries the answer already written and its reason: "I wrote X, because {what settled it}. Confirm, or correct it." The five are chosen in this order: resolved conflicts, `[HYPOTHESIS]` rows of the proposal pages, `[HYPOTHESIS]` sections a stop of [[.claude/sops/prospecting-chain.md]] reads, `/` sections the same stops read.

### Stop 5, the corrections

The operator's answer is written as constrained edits: add, replace or remove one entry, never a rewrite of the page. A claim the operator confirmed or corrected takes `trust: trusted`, and its `source:` points at the `[decision]` line this stop appends to [[05-projects/complete-your-brain/history.md]].

### Stop 6, the editorial calendar, at P6

Open [[.claude/skills/brain-fill/prompts/editorial-calendar.md]] and run it on the pillars and subtopics just confirmed. The rows go to the operator's own copy of the sheet, the Editorial calendar row of [[02-wiki/02-demand-generation/02-docs/links.md]]: after the operator's ok on the rows, written into their copy through the Document store role of [[.claude/tools/connections.md]] when it is connected and the operator gave the link of the copy, else handed over in chat as a table to paste. Never a page in the brain.

### Stop 7, the report, at P7 and at the close of every later ticket

Run `python3 .claude/skills/brain-fill/scripts/step-report.py --step N --write`, N the number of the ticket that closed. It lists the pages in the brain by area, each with its link, the pages born from a `_TEMPLATE` row one by one; reads for each stop of [[.claude/sops/prospecting-chain.md]] the pages its skill opens inside its own stops, counts a `craft` page as ready, groups the missing pages by the ticket that fills them, counts the learning episodes of each kind beside its wiki page, closes on the CTA of the ticket, and writes the artifact, `latest.md` and the `[milestone]` line. A report already written today: the script prints `STOP: report exists` and writes nothing; `--replace` rewrites it after a correction and keeps one `[milestone]` line. At step 1, add above the CTA block the table no script computes, where the company's own surfaces disagree, one row per question with the version the brain took.

## Output

The pages the evidence names, in `01-foundations/` and `02-wiki/`; at P6 the calendar rows in the operator's own copy of the sheet, never a page; at P7 and at the close of every later ticket `05-projects/complete-your-brain/03-artifacts/{YYYY-MM-DD}-step-{N}-report.md` with `latest.md` and one `history.md` line. Nothing is written into `09-sources/`.

**STOP record**, in chat and as a dated row `YYYY-MM-DD | page or file | reason` under `## STOP records` of [[.claude/skills/brain-fill/memory.md]]:

- `STOP: no evidence file`: a page write with no evidence file, or a path that does not exist.
- `STOP: ambiguous evidence`: two evidence files of the same phase, both named.
- `STOP: evidence names no page`: the file's sections are not page paths and the file is not the CRM analysis source.
- `STOP: page already confirmed`: a named page carries no guidance block, is not `craft`, and no correction was given. Nothing is overwritten.
- `STOP: report exists`: the step report of today is already written and `--replace` was not given.

## References

- Memory, learnings and STOP records: [[.claude/skills/brain-fill/memory.md]]
- Which ticket, skill and source fill each page: [[.claude/skills/brain-fill/schemas/page-sources.md]]
- The pairs of pages that blur, and the test: [[.claude/skills/brain-fill/prompts/page-boundaries.md]]
- The strategist who writes and asks: [[.claude/skills/brain-fill/prompts/strategist.md]]
- The audience pages: [[.claude/skills/brain-fill/prompts/audience.md]]
- The narrative pages: [[.claude/skills/brain-fill/prompts/narrative.md]]
- The demand generation pages: [[.claude/skills/brain-fill/prompts/demand-generation.md]]
- The email and DM pages: [[.claude/skills/brain-fill/prompts/outreach-specialist.md]]
- The editorial calendar: [[.claude/skills/brain-fill/prompts/editorial-calendar.md]]
- The report script: [[.claude/skills/brain-fill/scripts/step-report.py]]
- Ground and weights: [[.claude/rules/knowledge-format.md]]
- The banned formulas: [[.claude/rules/banned-formulas.md]]
- The audience door and the persona door, for the pages born per item: [[01-foundations/02-audience/README.md]], [[02-wiki/01-product-marketing/01-context/02-personas/README.md]]
- The writer of the CRM analysis source: [[.claude/skills/audit/SKILL.md]]
- The ticket of the calendar and the report, and the ticket of the CRM: [[05-projects/complete-your-brain/02-tickets/01-public-sources.md]], [[05-projects/complete-your-brain/02-tickets/03-your-crm.md]]
- The calendar row and its sheet: [[02-wiki/02-demand-generation/02-docs/links.md]]
- The Document store role: [[.claude/tools/connections.md]]
- The tickets that call it: [[05-projects/complete-your-brain/map.md]]
- The prospecting stops the report reads: [[.claude/sops/prospecting-chain.md]]
