---
name: positioning
description: Turns the Professional Bible and Search Brief into a positioning plan, one CV variant per target role family, with the proof points to lead with, keyword banks, headline and summary drafts, and honest framing for gaps. Use after the Search Brief exists, or when the user adds a new target role family.
license: MIT
---

# Positioning: CV variants and keyword banks

Paths in this skill are relative to the repo root: the nearest folder containing `AGENTS.md` and `RULES.md`. Read `RULES.md` first if you have not already.

Most people send one CV everywhere. Recruiters and ATS filters reward a CV that reads
like the role. This skill decides, once, how the user's real experience is presented
for each kind of role they target, so every later CV starts from a strong base.

Inputs: Bible, Search Brief. Output: `workspace/positioning.md`
(template: `templates/positioning.template.md`).

## Steps

### 1. Map role families to proof
For each role family in the Search Brief (keep to 3 to 7):
- Read 5 to 10 real postings for that family (from the user, from a web search, or
  from the first scrape). Pull out the recurring requirements and words.
- From the Bible, pick the 4 to 8 projects and metrics that best prove fit. Name them
  by their Bible IDs (for example "4.1 P2").
- Note which Bible skills match the recurring requirements, and which requirements the
  user cannot meet.

### 2. Write the variant
Per family:
- **Send to:** company types and example companies
- **Lead with:** the 3 strongest proof points, in order
- **Headline:** one line under the name, for example
  "Competitive Intelligence Analyst | Market Sizing, Landscape Mapping, Executive Briefs"
- **Summary draft:** 3 to 4 sentences, every claim from the Bible
- **Skills rows:** 4 to 6 category rows, ordered for this family
- **Key terms:** 15 to 25 words and phrases that postings in this family use and that
  the user genuinely has
- **Bullet order per role:** which Bible bullets come first under each employer

Add one **master / portal variant** for job boards where one CV serves every search:
broadest keyword coverage, still one page, still only true claims.

### 3. Gaps and honest framing
For each family, list the common requirements the user lacks:
- **Bridgeable:** adjacent experience that is honestly relevant. Write the framing
  (for example: "no formal people management; led 8 people on a 4-month programme").
- **Not bridgeable:** say so. If a family has many of these, tell the user it may be
  the wrong target, and suggest the nearest better-fit family.

Never bridge a gap by renaming a title or implying a skill. The framing must survive
the interviewer asking "tell me more about that".

### 4. Title translation
If the user's official titles are unusual ("Data Specialist L2"), agree on how they
appear: the official title, optionally with a plain-language descriptor in the line
below. Never replace an official title with a different one.

### 5. Keyword banks for the scraper
Collect, across all families:
- **Title patterns:** phrases that identify a target job title
- **Skill terms:** the user's real skills as postings phrase them
- **Exclude titles:** job families to reject outright
- **Demote terms:** words that signal a poor fit when they appear in a description
- **Preferred sectors:** words that signal a preferred industry
`search-setup` turns these into the config.

## Hand-off
Read back the variants. When confirmed, move to `search-setup`.

---
*Credit: one positioning per role archetype follows career-ops archetype detection (`modes/oferta.md` Step 0), MIT License. See CREDITS.md.*
