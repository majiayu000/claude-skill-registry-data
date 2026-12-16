---
name: technical-writing
description: "Layered technical-writing standard: Diátaxis structure, Google developer style sentences, STE instruction rules, Global English syntax. Use for /technical-writing or when writing or reviewing docs, RFCs, readmes, PR descriptions, or commit messages."
disable-model-invocation: true
---
# Technical writing

Write so a tired engineer understands on the first read.
- Cut words that do no work; prefer everyday words ("use", not "utilize"). When a rule worsens a sentence, fix it another way or leave it alone.
- Use real symbol, file, flag, or command names, never synonyms; avoid invented jargon and define named patterns on first use.
- Vary sentence length (split multi-thought sentences; keep long single-thought ones). Keep reference dry, explanation opinionated, and examples concrete ("a column rename fails the build").

## Pick the mode first (Diátaxis)
One document, one mode; split and link instead of mixing:
- **Tutorial (learning):** state what the learner builds, ensure every step gives a visible result, keep explanation to one clause + link.
- **How-to (steps):** solve a problem assuming competence; action only, allow forks, name by task.
- **Reference (lookup):** describe dryly, completely, and accurately, mirroring the thing's structure.
- **Explanation (why):** one bounded topic covering context, design decisions, constraints, and alternatives (only mode allowing opinion).

## Sentence, STE, and Global English rules
- **Reader style:** address the reader as "you" in present tense, active voice (passive only if actor is unknown/irrelevant), imperative steps with conditions before instructions and common case first. Cut buzzwords, metaphors, "please", "simply", "easy", "quickly", pre-announcements, and repeated sentence openers. Use descriptive link text, sentence-case headings (one h1, no skipped levels), numbered sequences, bulleted non-sequences introduced by a complete sentence, parallel items, code font for code, bold for UI, serial commas, no "etc.".
- **STE:** one instruction or thought per sentence; split instructions >~20 words and prose >~25 words; put warnings/conditions first; keep "the"/"a"; one meaning per word and one word per action; direct commands over narration; minimize "-ing" words.
- **Global English:** keep modifiers ("only", "not") next to their target; break up long noun strings; ensure unambiguous "it"/"they"/"this" (never "this"/"which" for whole clauses); keep structural words like "that" and repeated articles where needed; clarify "and"/"or" grouping; use periods instead of semicolons/em dashes, avoid slashes and "(s)", make parentheticals grammatical; use one name per concept; skip idioms, Latin abbreviations, and colloquialisms.

## Voice and repo specifics
- Apply **unslop** to every doc this skill touches.
- PR descriptions and commit messages follow every layer except Diátaxis: keep a PR body readable in under a minute, linking swarm logs, SHA lists, or metric tables instead of pasting them.
- Product UI strings follow product copy guidelines, not doc rules. Indent code snippets with tabs, use real paths, and verify counts/trees at the landing commit with the regenerating command.
