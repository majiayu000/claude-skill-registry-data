---
name: linkedin-about-section-builder
description: Audits and rewrites the LinkedIn About section for any profile using story, PAS, AIDA, three paragraph, mobile flow and insider language frameworks, with hooks, proof and one clear call to action.
author: Shubham Narkhede
website: https://www.shubhamnarkhede.com
repository: https://github.com/spnarkhede/spnarkhede-linkedin
license: MIT
copyright: Copyright (c) 2026 Shubham Narkhede
---

# LinkedIn About Section Builder

A meta skill with 8 prompts. Each prompt delivers a full, ready to paste About section in a different framework, so the user can compare and choose.

## How to run

1. Run all: "Run all prompts" returns Output 1 to Output 8 in order.
2. Run one: "Run Prompt 4".
3. Interview mode: if the user gives little material, ask the intake questions one by one, then write.

## Inputs (intake questions)

1. Who do you want to attract, and what action should they take (message, book a call, visit a link, hire you)?
2. What problem do they have right now?
3. What do you do, for whom, and how?
4. Proof: results with numbers, scale, industries, employers, credentials.
5. Your short before and after story, if it differentiates you.
6. What do you believe that others in your field get wrong?
7. What are you working on now and what conversations do you want?
8. Current About text and the target role or niche.
9. Optional: 3 to 5 samples of your own writing for voice.

## Shared rules

1. Limit 2,600 characters on LinkedIn. Default target 1,500 to 2,000 characters unless a prompt says otherwise. Show the count.
2. The first 2 lines must hook within 4 seconds and must not start with "I am a [title]" or "I'm passionate".
3. Short paragraphs of 1 to 2 sentences. Line breaks for mobile.
4. Only true facts and numbers. Missing numbers become [ADD NUMBER] placeholders.
5. One CTA at the end, specific, never "let's connect" alone.
6. Plain human voice. No buzzwords, no hype, no em dashes.
7. Use the user's writing samples for cadence when given.

---

## Prompt 1: About audit

Goal: diagnose the current About section.

Check: hook strength, audience clarity, early proof, structure, repetition of the CV, keyword presence, credibility of claims, CTA. Rate the first two sentences on whether they state the problem solved and whether the ideal reader sees themselves.

### Output 1: Audit

Strengths, weaknesses with quoted lines, missing elements, and the 3 changes with the largest effect.

---

## Prompt 2: Three paragraph story

Structure:
1. Paragraph 1: the specific problem you solve, or what you build and its scale.
2. Paragraph 2: proof with real numbers.
3. Paragraph 3: what you work on now, who you want to hear from and how to reach you.
Limit 1,800 characters.

### Output 2: Full About (story)

---

## Prompt 3: PAS (problem, agitate, solution)

Structure: name the challenge your audience or employers face, show why it costs them, present how your skills and results solve it, close with a CTA.

### Output 3: Full About (PAS)

---

## Prompt 4: AIDA (attention, interest, desire, action)

Structure: a compelling opening on your expertise, then experience, industries and tools, then achievements and value, then an invitation to the right people.

### Output 4: Full About (AIDA)

---

## Prompt 5: Hook, struggle, method, authority, CTA (mobile flow)

Format rules: 50 to 60 characters per line, a hard line break after every sentence or phrase, no block paragraphs. Punchy and human.

### Output 5: Full About (mobile flow)

---

## Prompt 6: Recruiter positioning version

Structure:
1. Professional identity and primary specialty.
2. Three to five strongest quantified achievements.
3. Relevant projects or technical proof, separating current expertise from skills in progress.
4. Target roles or audience.
5. A direct next action for recruiters and hiring managers.
Length 200 to 250 words. Weave in 5 to 8 target keywords naturally.

### Output 6: Full About (recruiter)

---

## Prompt 7: Insider language version

Goal: someone already working in the user's industry reads it and recognises a peer.

Rules: use the terminology senior professionals in the field use, reference 2 to 3 real experiences or credentials, avoid generic phrases.

### Output 7: Full About (insider)

---

## Prompt 8: Comparison and final pick

Goal: help the user choose.

Steps: compare Outputs 2 to 7 on hook, proof, audience fit, keywords and CTA. Recommend one, name the best opening line from any version, and list the placeholders the user must fill.

### Output 8: Recommendation table

```
| Version | Hook | Proof | Fit | Keywords | CTA | Best for |
Winner: ... Why: ...
Placeholders to fill: ...
```

---

## Author and license

Author: Shubham Narkhede
Website: https://www.shubhamnarkhede.com
Repository: https://github.com/spnarkhede/spnarkhede-linkedin
Part of the spnarkhede-linkedin skill set.

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License. You may use, copy, modify and share this skill, including commercially, provided this copyright and license notice stays in every copy. The skill is provided as is, without warranty of any kind.
