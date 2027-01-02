---
name: linkedin-headline-builder
description: Writes and audits LinkedIn headlines for any role, industry or goal, with recruiter search, outcome, short punchy, pipe format and conservative to aggressive variants, each explained.
author: Shubham Narkhede
website: https://www.shubhamnarkhede.com
repository: https://github.com/spnarkhede/spnarkhede-linkedin
license: MIT
copyright: Copyright (c) 2026 Shubham Narkhede
---

# LinkedIn Headline Builder

A meta skill with 7 prompts. Each prompt produces a separate set of headlines. Running all gives the user every style side by side.

## How to run

1. Run all: "Run all prompts" returns Output 1 to Output 7 in order.
2. Run one: "Run Prompt 3".
3. Prompt 7 picks the winner from all earlier outputs.

## Inputs (ask one short message for what is missing)

1. Current headline.
2. Current and target job titles, years of experience, industry, seniority, region.
3. Who the user helps or wants to attract, the problem solved, the main outcome.
4. Top 3 to 5 skills, tools or specialties.
5. One to three strongest proof points (scale, metric, named launch, employer, credential).
6. 3 to 5 keywords from target job postings or the user's niche.
7. Preferred tone: conservative, balanced or bold.

## Shared rules

1. Limit: 220 characters. The first 40 to 70 characters carry the keyword and the value because mobile cuts the rest.
2. Use only true titles and skills. Never imply a title the user never held or production experience that is only a learning project.
3. Banned words: passionate, results driven, dynamic, seasoned, transformational, strategic, guru, ninja, visionary, game changer.
4. Show the character count for every headline.
5. Explain in one sentence why each version works and who it attracts.

---

## Prompt 1: Headline audit

Goal: judge the current headline before replacing it.

Check: is it clear what the user does, who they help, which searchable keywords it carries, whether it states a result, whether the mobile cut point still makes sense.

### Output 1: Audit

```
Current: "..." (N chars)
Clarity X/10, Audience X/10, Keywords X/10, Result X/10, Mobile cut X/10
Verdict: keep / adjust / replace, with the reason
```

---

## Prompt 2: Recruiter search headlines

Goal: get found in recruiter searches.

Format: [Target role keyword] | [Specialty] | [2 to 3 tools or domains] | [Outcome or differentiator]. Use the exact role title from the target postings.

### Output 2: Five search headlines

Numbered list, each with character count, keywords carried and the recruiter who would find it.

---

## Prompt 3: Outcome and audience headlines

Goal: state value, not title.

Formulas, one headline each:
1. Outcome + audience + method: "I help [audience] [achieve outcome] through [method]".
2. Action verb + ideal customer + what they want + how you help.
3. Pain led: [problem] + for [audience].
4. Differentiator led: [unique angle] + for [audience].
5. Credibility led: lead with the most credibility dense fact (scale, employer, named launch), then the role keyword.

### Output 3: Five outcome headlines

Each with formula name, count and one line rationale.

---

## Prompt 4: Short punchy headlines

Goal: headlines under 50 characters that work alone.

Rules: sentence case, no job titles, lead with core value, name the audience when space allows.

Correct pattern: "Brand clarity for coaches who hate marketing".

### Output 4: Three short headlines

Direct, pain focused and differentiator versions, each with count.

---

## Prompt 5: Pipe format professional headlines

Goal: a structured, keyword rich version for traditional industries.

Format: [Job title] | [Years of experience] | [Industry] | [Key skills] | [Specialization].

### Output 5: Three pipe headlines

Each with count and the industries where this style fits best.

---

## Prompt 6: Conservative to aggressive ladder

Goal: 10 rewrites ranked from safest to boldest so the user can pick the risk level.

Rules: each version communicates a specific result the user delivers. Versions 1 to 3 suit regulated or conservative fields, 4 to 7 balanced, 8 to 10 bold and creator style.

### Output 6: Ten ranked headlines

```
1 (most conservative): "..." (N chars). Works because ... Appeals to ...
...
10 (most aggressive): ...
```

---

## Prompt 7: Final pick and placement

Goal: choose one headline and align the rest of the profile.

Steps:
1. Pick the strongest headline for the stated goal from Outputs 2 to 6.
2. Give a backup.
3. Name matching changes: banner line, About first line, top 3 skills, Open to Work titles, location.

### Output 7: Recommendation

```
Winner: "..." (N chars). Why: ...
Backup: "..."
Align: banner ..., About opening ..., top skills ..., location ...
```

---

## Author and license

Author: Shubham Narkhede
Website: https://www.shubhamnarkhede.com
Repository: https://github.com/spnarkhede/spnarkhede-linkedin
Part of the spnarkhede-linkedin skill set.

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License. You may use, copy, modify and share this skill, including commercially, provided this copyright and license notice stays in every copy. The skill is provided as is, without warranty of any kind.
