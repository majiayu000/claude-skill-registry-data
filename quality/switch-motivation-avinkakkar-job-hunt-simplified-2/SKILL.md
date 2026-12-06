---
name: switch-motivation
description: Interviews the user about why they want to switch jobs, what they want next, and every practical constraint (roles, industries, cities, pay, notice period, deal-breakers, timeline), then writes the Search Brief that scraping, scoring, and applications use. Use after the Professional Bible exists, or when the user's goals change.
license: MIT
---

# Switch Motivation: write the Search Brief

Paths in this skill are relative to the repo root: the nearest folder containing `AGENTS.md` and `RULES.md`. Read `RULES.md` first if you have not already.

The Bible says what the user has done. The Search Brief (`workspace/search-brief.md`)
says what they want next and what they will not accept. Scoring uses it to decide
whether a role is worth applying to; applications use it for salary, notice, and
"why are you leaving" answers.

Template: `templates/search-brief.template.md`.

## How to run it

Same style as `career-intake`: 3 to 6 questions per message, save after each round,
read back at the end. Be candid: the point is to find out what the user really wants,
not what sounds good in an interview. The interview-safe version is written separately.

## Rounds

### Round 1: Why switch (the honest version)
- What is pushing you out? (Pay, growth, manager, work itself, stability, location,
  hours, company direction, layoffs.)
- What is pulling you somewhere new? (A function, an industry, a title, learning,
  money, impact, people.)
- What do you want to keep from your current job?
- If your current employer offered you X, would you stay? What is X?
- How urgent is this: actively leaving, open to the right thing, or exploring?
- Is your search confidential from your employer?

### Round 2: Target roles
- Which job titles would you click on first? Second? Would not click?
- Rank 3 to 8 role families in priority order (for example: strategy analyst,
  competitive intelligence, founder's office).
- What level: same as now, one step up, or a step back for a function change?
- Individual contributor or manager track?
- Roles you get approached for but do not want.

### Round 3: Industries and companies
- Industries ranked; industries excluded, and why.
- Company types: consulting, in-house corporate, startup, scale-up, MNC, global
  capability center, government, non-profit. Ranked.
- Company size and stage preferences.
- Dream companies (5 to 30). Companies to never apply to (current employer, past
  employers who rejected recently, any with conflicts).
- Have you applied anywhere recently? List them, so we do not duplicate.

### Round 4: Location and work mode
- Cities in priority order. Cities you would relocate to only for a strong role.
- Remote, hybrid, office: acceptable or required? International roles?
- Commute limits.

### Round 5: Money and timing
- Current fixed pay, variable, and benefits (exactly as you would state it on a form).
- Expected pay, and the floor below which you would not move.
- Currency and format (for example "18 LPA", "$120k base").
- Notice period; can it be bought out or shortened? Earliest start date.
- Any bonus or vesting you would lose by leaving now, and when it pays out.

### Round 6: Deal-breakers and must-haves
- Hard no: things that make you reject an offer (night shifts, travel above X%,
  sales targets, a certain tech stack, bond clauses).
- Must-haves: things an offer must have.
- Culture signals you look for and red flags you have learned to spot.

### Round 7: Capacity and channels
- How many hours a week can you give the search?
- How many applications per week is realistic for you to review and submit?
  (Quality beats volume: 5 to 15 well-chosen applications a week is a good range.)
- Which channels: job portals, company career sites, recruiter emails, referrals,
  LinkedIn messages, headhunters? Which are you logged in to?
- People you can ask for referrals, and companies they are at.

### Round 8: The story
Draft, with the user:
- **One-line pitch:** who they are and what they are aiming for.
- **Interview-safe reason for switching:** forward-looking, true, never negative about
  the current employer. Two or three sentences.
- **"Why this function / industry" answer** if they are changing either.
- **Three proof points** from the Bible that make the move credible.

## Writing the brief

Fill `templates/search-brief.template.md`. Keep the honest motivation and the
interview-safe version in separate sections, clearly labelled. Record dates
(last updated), and any statement that will go stale (notice period, current pay).

## Hand-off

Read the brief back. When confirmed, move to `positioning`.
