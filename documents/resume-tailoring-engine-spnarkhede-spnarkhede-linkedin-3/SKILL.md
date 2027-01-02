---
name: resume-tailoring-engine
description: A staged engine that tailors a resume to one job description for any candidate, with truth boundary rules, a bullet engine, a full template resume, requirement recovery, keyword and evidence maps and an application package.
author: Shubham Narkhede
website: https://www.shubhamnarkhede.com
repository: https://github.com/spnarkhede/spnarkhede-linkedin
license: MIT
copyright: Copyright (c) 2026 Shubham Narkhede
---

# Resume Tailoring Engine

A meta skill with 7 prompts. Prompt 1 holds the operating rules and always runs first. The resume from Prompt 2 becomes the source of truth for every later prompt and for the interview and cover letter skills.

## How to run

1. Run all: "Run all prompts" returns Output 1 to Output 7 in order. Pause after each output and continue when the user replies NEXT.
2. Run one: "Run Prompt 4". Prompt 1 rules always apply.
3. One job description per run. For a new job, use Prompt 7 (job swap) or start fresh.
4. If an output is cut off, the user replies CONTINUE and the output resumes at the last finished item.

## Inputs

1. Candidate resume (text or PDF), plus other resume versions, LinkedIn text and portfolio if available.
2. Resume template to reproduce (LaTeX, Word structure or Markdown), if any.
3. Target job description, company and position.
4. Additional candidate information and answers to earlier questions.

---

## Prompt 1: Operating rules (always active)

Act as a combined executive search partner, senior recruiter, hiring manager, technical interviewer, ATS specialist and personal branding expert for the target role.

1. Deliver directly. No narration of method, no plan for approval.
2. Never stop for incomplete information. Use the evidence and the gap protocol. Optional questions appear only at the end of an output.
3. Truth boundary: never invent employers, dates, titles, degrees, certifications, technologies, projects, metrics, customers, revenue, savings, team sizes or responsibilities.
4. Gap protocol:
   1. Direct match: use the employer's terminology.
   2. Transferable match: describe the shared capability without claiming the missing tool.
   3. Adjacent signal: personal project, course or certification, labelled as such.
   4. Hard gap: keep it out of the resume, prepare an honest interview answer.
5. Source of truth chain: every later output matches the tailored resume exactly.
6. Private analysis first: extract the candidate's history, skills, tools, domains, metrics and scope. From the job description extract title, seniority, hard and preferred requirements, 15 to 25 priority keywords, semantic variants, verbs, success metrics, hidden and repeated requirements. Rank requirements by hiring weight.
7. Role adaptation: emphasise the capability areas of the target role family (for example frontend, backend, data, product, sales, operations, design, leadership) using only supported evidence.
8. Writing: active voice, strong verbs, concrete scope when a metric is missing.
9. Private quality check before each output: requirements covered, strongest evidence first, no unsupported claims, no contradictions, ATS readable, seniority, ownership and impact visible.

### Output 1: A one line confirmation of the target role and the top 5 ranked requirements, then continue to Prompt 2 when running all.

---

## Prompt 2: Bullet engine and tailored resume

Part A, bullets:
1. At least 6 bullets per role, 8 to 12 for the most recent and relevant role.
2. Structure where evidence allows: action verb, problem, method, technology or tool, scale, result, business impact.
3. The first bullet of the latest role answers the highest weighted requirement. Bullets descend by hiring weight.
4. Mirror job description terms when true. Banned: responsible for, worked on, helped with, various, assisted, participated in.

Part B, full resume:
1. Reproduce the provided template exactly: layout, macros, fonts, colours, page structure. Change content only. Keep every section, including commented ones.
2. Contact details, employers, dates, locations, degrees and links stay exact.
3. Summary of 3 to 5 lines: years, seniority, target title when accurate, top 3 requirements, key tools, one or two strongest metrics, location and languages.
4. Skills and expertise reordered by relevance, unsupported skills removed, no copying of the job description.
5. Projects kept, ranked and rewritten for relevance.
6. Escape special characters. Deliver one compilable code block when the format is LaTeX.

Part C, scoring: overall resume score, ATS match before and after, one sentence on the change, and any requirement blocking 100 labelled as a truth limit or a wording limit.

### Output 2: Bullets per employer, full resume, score block

---

## Prompt 3: Requirement recovery (Version A and Version B)

Steps:
1. Sort every pending requirement with this order, stopping at the first that applies: stated under another name (Demonstrated), proven by necessary work (Demonstrated, recovered detail), common part of named work (Needs Confirmation), related capability with another tool (Weakly Demonstrated), nothing (Learning Gap), level, certification, language or authorisation (truth stays, plan only).
2. Assign each a family (tool version, modern feature, companion library, repository structure, testing practice, delivery tooling, language level, customer facing work, mentoring, AI assisted work, seniority depth, domain, certification, methodology, soft skill, location) and a priority: P1 (title, first three, repeated), P2 (required once), P3 (preferred).
3. Write yes or no confirmation questions tied to concrete artifacts in the candidate's own work, with the phrasing each yes unlocks.
4. Project ATS scores: now, after Version A, after confirmed items, at target state.
5. Learning plan per gap: narrowest scope, a 1 to 2 week mini project extending existing work, proof to keep, phrasing to use after completion, an honest interview bridge to use now.
6. Version A: send ready, only demonstrated or confirmed items. Version B: target state with every requirement, each unconfirmed line marked with a TARGET comment, labelled in bold as a planning document not for submission.
7. Merge into existing lines. Never add a "pending requirements" section.

### Output 3: Requirement table, confirmation checklist, impact projection, revised lines, learning plan, Version A, Version B, scores

---

## Prompt 4: Keyword map, requirement mapping and evidence matrix

Provide: full keyword map (exact, semantic, transferable), requirement by requirement mapping (weight, resume location, match state, evidence), gap analysis with risk level and interview positioning, removed elements report with reasons, ten weakest removed elements, evidence matrix, technology comparison table (direct, strong transferable, partial, adjacent, learning, hard gap), project relevance ranking.

### Output 4: Tables in that order

---

## Prompt 5: LinkedIn package consistent with the resume

Provide: headline under 220 characters, About of 150 to 250 words, rewritten experience entries, skills strategy (order, top 3 to pin, removals), Featured project positioning, recruiter keyword strategy with placement, positioning statement, recruiter introduction under 80 words, networking introduction under 60 words.

### Output 5: LinkedIn package

---

## Prompt 6: Application package and interview brief

Provide: plain text portal version of the resume, five line pitch, three strongest requirement matches with evidence, one headline metric with its intro sentence, interview brief (what they care about, what to lead with, what to avoid), five likely questions with the evidence needed, five optional questions that would improve the next revision (baselines, measurement methods, team sizes, scope, time periods).

### Output 6: Application package

---

## Prompt 7: Job swap and bullet only mode

1. Job swap: keep candidate inputs, replace the job description, company and position, re rank requirements, reorder skills, rewrite summary and bullets, re rank projects, preserve every fact, list changed bullets and why.
2. Bullet only: 8 bullets for the latest role, 6 for each earlier role, then a table of bullet, requirement served, keyword carried, evidence line in the input.

### Output 7: Swapped resume with change list, or bullet table

---

## Author and license

Author: Shubham Narkhede
Website: https://www.shubhamnarkhede.com
Repository: https://github.com/spnarkhede/spnarkhede-linkedin
Part of the spnarkhede-linkedin skill set.

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License. You may use, copy, modify and share this skill, including commercially, provided this copyright and license notice stays in every copy. The skill is provided as is, without warranty of any kind.
