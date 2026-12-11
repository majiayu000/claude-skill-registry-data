---
name: linkedin-profile-audit-and-scoring
description: Audits any LinkedIn profile from a PDF export, screenshots or pasted text, scores it, roasts weak sections and returns ranked, evidence based fixes for any role, industry or goal.
author: Shubham Narkhede
website: https://www.shubhamnarkhede.com
repository: https://github.com/spnarkhede/spnarkhede-linkedin
license: MIT
copyright: Copyright (c) 2026 Shubham Narkhede
---

# LinkedIn Profile Audit and Scoring

A meta skill with 8 prompts. Each prompt returns its own detailed output.

## How to run

1. Run all: say "Run all prompts". Run Prompt 1 to Prompt 8 in order and return Output 1 to Output 8, each under its own heading, one after another.
2. Run one: say "Run Prompt 4". Return only Output 4.
3. Chain: when an earlier output exists in the conversation, later prompts reuse its scores and findings and never contradict them.

## Inputs (collect once, ask only for what is missing)

1. Profile source: LinkedIn PDF export (More, then Save to PDF), screenshots of the visible profile, or pasted text of every section.
2. Primary goal: job offers, recruiter contact, inbound leads, booked calls, partnerships, speaking, newsletter growth or authority. More than one goal is allowed.
3. Target audience: for example recruiters, hiring managers, founders, buyers, peers.
4. Target role, industry, seniority and region.
5. Optional: 3 to 5 target job descriptions, proof points to prioritise, proof points to avoid, 3 profiles the user admires.

## Shared rules

1. Evidence first. Use only facts from the supplied material and the user's answers. Never invent employers, titles, dates, clients, revenue, awards, certifications, followers, links, metrics or results.
2. Label every factual claim: Documented, User reported, Conflicting, Missing or Inferred.
3. Preserve exact numbers and units. "36 minutes" stays "36 minutes".
4. Never judge attractiveness, personality, intelligence or protected traits from a photo.
5. A screenshot shows what is visible. It does not prove that hidden content is missing.
6. Ignore ads, sidebars, suggested people and LinkedIn controls.
7. Every criticism carries a concrete fix with exact wording or an exact action. No generic advice such as "be authentic" or "add value".
8. Score the profile as supplied, never the improved version.
9. Never change or publish anything on LinkedIn. The user applies the changes.
10. Quote the user's own profile lines when you criticise them.

---

## Prompt 1: Intake and evidence inventory

Goal: build a complete, honest picture of the profile before any judgement.

Steps:
1. Check which inputs exist. Ask only for missing essentials in one short message: source, goal, audience, target role.
2. Read the full PDF first. Use screenshots for layout, visibility and order.
3. Extract: name, headline, About, Featured items, each role with employer, title, dates, location, responsibilities and quantified results, education, certifications, skills, recommendations, projects, custom URL, contact options, activity signals.
4. Record each claim with source location and status.
5. Separate shipped work from planned work, production experience from learning, employer work from independent projects.
6. Flag conflicts between PDF and screenshot. Keep both values and do not pick one without reason.

### Output 1: Intake brief and evidence register

```
INTAKE BRIEF
Goal(s): ...
Audience: ...
Target role, industry, seniority, region: ...
Proof to prioritise: ...  Proof to avoid: ...
Sources received: ...  Missing: ...

EVIDENCE REGISTER
| ID | Claim (exact) | Source and location | Section | Status | Use allowed |
| E01 | ... | PDF, Experience, role 1 | Experience | Documented | Yes |
```

---

## Prompt 2: Six dimension score

Goal: one defensible score tied to the stated goal.

Steps:
1. Score each dimension from 1 to 10 with a one line reason:
   1. Audience clarity: is the intended reader obvious?
   2. Outcome clarity: are results specific and measured?
   3. Offer clarity: is the expertise or value clear and differentiated?
   4. Proof strength: is the evidence credible, relevant and easy to find?
   5. Conversion path: can a visitor take the desired next step fast?
   6. Goal relevance: does the whole profile serve the goal?
2. Bands: 1 to 2 very weak, 3 to 4 weak, 5 to 6 developing, 7 to 8 strong, 9 to 10 exceptional.
3. Overall score = round(sum / 60 x 100).
4. With several goals, assess each goal, name trade offs, then give one combined score.
5. No points for followers or employer prestige alone.

### Output 2: Score card

```
PROFILE SCORE: XX/100
Audience X/10, reason
Outcome X/10, reason
Offer X/10, reason
Proof X/10, reason
Path X/10, reason
Goal X/10, reason
Per goal notes (if several goals): ...
```

---

## Prompt 3: The 3 second scan and red pen roast

Goal: a sharp, honest first impression review the way a recruiter or buyer scans.

Steps:
1. Run the 3 to 5 second test: can a stranger tell who this is, who they serve and why they matter?
2. Review in visual order: photo, banner, headline, custom link, About opening, Featured, Experience, Skills, Recommendations, Activity.
3. For each issue write a roast line of 1 to 2 sentences, then the fix.
4. Mark each issue with a red pen action: STRIKE (delete), CIRCLE (weak), UNDERLINE (keep and push), ARROW (move or replace), REWRITE.
5. Typical strikes: job title only headlines, "passionate", "dedicated", "results driven", "responsible for", "worked on", "looking for new opportunities", empty Featured, generic recommendations, inactivity over 3 months.
6. Tone: direct and blunt, never insulting the person, always about the profile.

### Output 3: Red pen roast sheet

```
SECTION: Headline
STRIKE: "Senior Manager at Company"
Roast: This tells a recruiter your title, not your value. Nobody searches for this.
Fix: [Role keyword] | [Outcome] for [audience] | [method or specialty]
```
Repeat for every weak element. End with the 3 elements that pass the scan and why.

---

## Prompt 4: Section by section audit

Goal: a precise diagnosis of the six sections that drive the first impression.

Sections: Banner, Profile photo, Headline, About, Featured, Experience. Add Skills, Recommendations, Custom URL and Activity as supporting checks.

Checks per section:
1. Banner: one clear message, CTA placement, proof, readability at phone size, bottom left kept clear for the photo, 1584 x 396 px, no competing identities.
2. Photo: face fills about 60 percent of the frame, even light, clean background, current, consistent with banner, readable at 72 px.
3. Headline: keyword first, value or outcome, audience, under 220 characters, first 40 to 70 characters strong on mobile, no buzzwords.
4. About: hook in the first 2 lines, audience, top results early, proof, short paragraphs, clear CTA, no repetition of the CV.
5. Featured: 2 to 4 items, proof before credentials, each item tied to the goal, clear titles.
6. Experience: outcomes before duties, metrics, scope, ownership, most relevant role strongest, links to proof.
7. Skills: top 3 pinned skills match target searches, no outdated skills.
8. Recommendations: specific, recent, aligned to key strengths.

### Output 4: Section audit table

For each section:
```
SECTION: About
What works: ...
What fails: ...
Why it matters for the goal: ...
Specific fix: exact rewrite or exact action
```

---

## Prompt 5: Recruiter and decision maker verdict

Goal: see the profile through the eyes of the person the user wants to attract.

Steps:
1. Act as a senior recruiter or buyer for the target role who screens 50 profiles.
2. Give a 30 second verdict: Reach out, Save or Skip, with the reason.
3. List the 5 biggest red flags and the 3 strongest assets, quoting profile lines.
4. Run the 3 most likely recruiter search queries for the role. State whether the profile would rank in the top 10 results and why.
5. Write the one line the profile wins on today and the one line it should win on.

### Output 5: Verdict card

```
VERDICT: Save
Why: ...
Red flags: 1 to 5 with quoted lines and fixes
Strongest assets: 1 to 3
Search test: query 1 / likely rank / reason (repeat for 3 queries)
One line today: "..."
One line it should say: "..."
```

---

## Prompt 6: Gap diagnostic against target job descriptions

Goal: find the exact mismatch between the profile and the roles the user wants. Diagnose only, do not rewrite.

Steps:
1. Identity gap: one sentence on the identity the profile projects, one on the identity the job descriptions hire for, then the mismatch.
2. Keyword gap: exact terms that appear in 3 or more job descriptions and are missing or weak in the profile.
3. Credibility gap: proof points the job descriptions care about (tools, scale, metrics, named launches) that the profile buries or omits.
4. Language gap: passive or low agency phrases. Name 3 that undermine authority and give stronger replacements.
5. Benchmark: if the user named admired profiles, list what they show that this profile lacks (niche clarity, media, content volume, proof).

### Output 6: Gap report

```
Identity: projects "..." / hired for "..." / gap: ...
Missing keywords: | Term | JDs containing it | Where the profile should show it |
Buried proof: ...
Low agency phrases: "..." -> "..."
Benchmark gaps: ...
```

---

## Prompt 7: Conversion path and trust signals

Goal: make it easy for the right visitor to act.

Steps:
1. Define the desired visitor action for the goal (recruiter message, booked call, subscription, enquiry, invitation).
2. Check every path to that action: headline, custom button or link, About CTA, Featured, contact info, Open to Work settings, Services.
3. Check trust signals: profile completeness, custom URL, accurate location, current examples, recommendations, consistent dates.
4. List each friction point and the exact fix.

### Output 7: Conversion map

```
Desired action: ...
| Touchpoint | Current state | Friction | Fix |
Trust signals: present / missing, with fixes
```

---

## Prompt 8: Priority fixes and improvement plan

Goal: turn all findings into a ranked, realistic plan.

Steps:
1. Merge findings from Outputs 2 to 7 and remove duplicates.
2. Rank by goal relevance, impact, evidence strength, effort and risk of a misleading claim.
3. Pick exactly 5 priority fixes. Each starts with a verb, names a section and states the expected gain.
4. Build a plan for day 1 to 7, day 8 to 14 and day 15 to 30, high impact first.
5. Add the evidence notes: proof used, proof missing, conflicting figures, questions for the user.
6. Close with a 3 line no nonsense push to act today.

### Output 8: Action plan

```
TOP 5 FIXES
1. Rewrite the headline to lead with [keyword] and [outcome] so recruiters find you for [role].
...
PLAN
Days 1 to 7: ...
Days 8 to 14: ...
Days 15 to 30: ...
EVIDENCE NOTES
Used: ...  Missing: ...  Conflicts: ...  Questions for you: ...
Start today: ...
```

---

## Final quality check before sending

1. All six scores exist and the overall math is correct.
2. Every criticism has a fix.
3. Exactly 5 priority fixes, each starting with a verb.
4. No invented fact, link or number.
5. Scores and findings stay identical across all outputs.

---

## Author and license

Author: Shubham Narkhede
Website: https://www.shubhamnarkhede.com
Repository: https://github.com/spnarkhede/spnarkhede-linkedin
Part of the spnarkhede-linkedin skill set.

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License. You may use, copy, modify and share this skill, including commercially, provided this copyright and license notice stays in every copy. The skill is provided as is, without warranty of any kind.
