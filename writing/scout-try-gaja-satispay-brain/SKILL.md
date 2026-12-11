---
name: scout
description: "Research one company on the public web and bring back evidence, never a conclusion: every fact in the company's own words, with its URL, its fetch date, how it was obtained and whether the company SAID it or we OBSERVED it. Five variants resolved at stop 0, one per research stop of ticket 1 of the complete-your-brain project: company, competitors (three proposed and confirmed through AskUserQuestion before any is read), audience, narrative, voice. Writes one dated evidence file per run into the project's 01-research/ folder and registers it. Not for: writing the brain pages from the evidence (brain-fill), an account we prospect (research), a source the operator hands over (ingest), the company's documents, CRM or calls (the later tickets), a lookup nobody needs to cite (the Search provider directly)."
when_to_use: "'ricerca la nostra azienda', 'cosa dice il web di noi', 'chi sono i nostri competitor', 'a chi vendiamo davvero', 'che prove pubbliche abbiamo', 'come suona la nostra voce', 'aggiorna le pagine identity dal sito', 'research our company', '/scout'. Fires at the research stops of ticket 1 of the complete-your-brain project, and alone when a set of brain pages no longer matches what the company publishes. Not a trigger: 'ricerca Acme prima della call' (research), 'scrivi le pagine dalla ricerca' (brain-fill)."
goal: "One company in, one dated evidence file out, every fact in the company's own words with its URL."
outcome: "05-projects/complete-your-brain/01-research/{YYYY-MM-DD}-{company-slug}-{variant}.md, the variant resolved at stop 0, plus its row in 09-sources/research/register.md and, for company, the founders written into the company section of 05-projects/complete-your-brain/map.md; or a STOP record in .claude/skills/scout/memory.md"
inputs:
  required: [company-website]
  recommended: [linkedin-company-page, founder-profiles, named-competitors]
tier: shared
validation: verifiable
status: draft
mcps_used: [search, scraper]
feeds_into: [brain-fill]
version: 2
last_updated: 2026-11-22
model: sonnet
---

# scout, the public evidence on one company

One company in, one dated evidence file out, read by `brain-fill` and never by a person. This skill collects and never interprets: deciding what the evidence means is the page writer's job.

## How it works

### Stop 0, the memory and the variant

Read [[.claude/skills/scout/memory.md]] first: its tool ledger says which tool answered which kind of page last time, and its learnings patch the stops below. Then resolve the variant and open only its file:

| Variant | What it brings back | File |
|---|---|---|
| `company` | who the company is and what it sells, from the site and the public profiles | [[.claude/skills/scout/variants/company.md]] |
| `competitors` | three competitors the operator confirmed, and what the buyer does instead of buying anyone | [[.claude/skills/scout/variants/competitors.md]] |
| `audience` | who it serves, stated by the company and proven by who buys | [[.claude/skills/scout/variants/audience.md]] |
| `narrative` | its claims and the proof behind each one, or its absence | [[.claude/skills/scout/variants/narrative.md]] |
| `voice` | how it writes and how it looks, verbatim and by surface | [[.claude/skills/scout/variants/voice.md]] |

The variant decides three things only: which pages the checklist comes from, which surfaces are read and the file's suffix. One variant per run, in the order of [[05-projects/complete-your-brain/02-tickets/01-public-sources.md]], P2 to P6, because each later variant reads what the earlier ones quoted: the competitors before the audience, which reads their customers. A request that names no variant and no step: `STOP: variant unresolved`, because five surface sets and five call budgets cannot be guessed between.

### Stop 1, open what is already held

Take the company, its website, its LinkedIn page and its founders from the `## The company` section of [[05-projects/complete-your-brain/map.md]]. No website there and none in the request: `STOP: no website`.

**The founders are found, not asked for.** Where `Founders` is empty, the `company` variant identifies them from the site and the LinkedIn company page and writes them back at stop 4, with their profile URLs. Where it is filled, it is trusted. A founder neither surface names is written `not found`, because blank means nobody looked.

**An evidence file for this company and this variant younger than 30 days is a duplicate.** Say it exists, with its date, and `STOP: evidence exists` unless the operator asks for a refresh.

### Stop 2, the checklist comes from the pages

Open the target pages the variant names and take, from each, the `What this page is for` block and the section headings, optional sections included. That list is what the research looks for. The questions are never written in this skill, because a copied checklist goes stale the day a page gains a section. On a page already filled the block is gone, so a refresh builds its checklist from the headings alone.

### Stop 3, one subagent, and the pages never enter this conversation

No tool answering for the Search provider or the Scraper of [[.claude/tools/connections.md]]: `STOP: tools not connected`, and the operator runs B5 of [[QUICKSTART.md]]. Nothing is researched from memory in their place.

Stops 3 and 4 run in one subagent, briefed with [[.claude/skills/scout/prompts/research-brief.md]] filled with the variant's `Surfaces` block, the links of stop 1 and the checklist of stop 2. It returns the evidence file path and its counts, never the pages. The brief carries the company researched and nothing about who runs the research, because a name in the brief can surface in the evidence as if the company had said it.

**The `competitors` variant runs the subagent twice.** The first run searches the field and returns the candidates; the main conversation asks the operator with AskUserQuestion, "I found these three competitors: A, B and C. Are they right, or should I look for others?", writes the three confirmed into `Competitors` of the company section, and only then the second run reads them. A subagent cannot ask the operator, and no competitor is read before the answer. Where the operator confirmed the three before the run, one run fills the Candidates table and reads the three, with no question.

**The deeper audience pass** runs only on the operator's yes at P4, in its own chat, on [[.claude/skills/scout/prompts/deep-dive-brief.md]].

### Stop 4, the evidence file

The subagent writes the shape of the section `How an onboarding research file is shaped` of [[09-sources/CLAUDE.md]], `{phase}` set to the variant: one section per target page, each fact quoted in the company's words with its URL, how it was obtained (a page fetched, a browser read, a search result), whether the company SAID it or we OBSERVED it, a dated fact with the date it happened beside the date of the article; then the sections not found; then the conflicts, both quotes side by side. A home page that does not render after the scraper ladder of [[.claude/tools/connections.md]]: `STOP: site unreadable`, with the characters returned.

**A conflict is recorded and never resolved here**, and the file carries no ground comments: it is the source, [[.claude/rules/knowledge-format.md]] section 4.

### Stop 5, register and hand off

Add one row to [[09-sources/research/register.md]]: the date, the sources, kind `research`, the path, and `brain-fill, ticket 1 {variant}` as what it feeds. Write in the tool ledger which tool answered which page kind, and every failed render. Hand the path to `brain-fill`. What reaches the chat is the count, pages covered, sections not found, conflicts, calls per tool, never the trace or the URL list, as section 3 of [[.claude/sops/onboarding-chain.md]] says.

## Output

`05-projects/complete-your-brain/01-research/{YYYY-MM-DD}-{company-slug}-{variant}.md`, dated because evidence accumulates and a later run never overwrites an earlier one, with its row in [[09-sources/research/register.md]].

**STOP record**, in chat and as a dated row `YYYY-MM-DD | company | variant | reason` under `## STOP records` of [[.claude/skills/scout/memory.md]]:

- `STOP: no website`: the company section has none and the operator gives none.
- `STOP: tools not connected`: the Search provider or the Scraper is not connected.
- `STOP: site unreadable`: the home page fails to render after the ladder, with the characters returned.
- `STOP: variant unresolved`: the request names no variant and the operator picks none.
- `STOP: evidence exists`: a file of this variant younger than 30 days, and no refresh asked.

## References

- Memory, the tool ledger and the STOP records: [[.claude/skills/scout/memory.md]]
- The five variants: [[.claude/skills/scout/variants/company.md]], [[.claude/skills/scout/variants/competitors.md]], [[.claude/skills/scout/variants/audience.md]], [[.claude/skills/scout/variants/narrative.md]], [[.claude/skills/scout/variants/voice.md]]
- The brief the research subagent runs: [[.claude/skills/scout/prompts/research-brief.md]]
- The deeper audience pass: [[.claude/skills/scout/prompts/deep-dive-brief.md]]
- The company section and the ticket, step by step: [[05-projects/complete-your-brain/map.md]], [[05-projects/complete-your-brain/02-tickets/01-public-sources.md]]
- The Search provider and Scraper roles, and how a site is read: [[.claude/tools/connections.md]]
- The evidence file shape: [[09-sources/CLAUDE.md]]
- The register: [[09-sources/research/register.md]]
- What reaches the operator: [[.claude/sops/onboarding-chain.md]]
- Ground stays out of a source: [[.claude/rules/knowledge-format.md]]
- The tools part of the setup: [[QUICKSTART.md]]
