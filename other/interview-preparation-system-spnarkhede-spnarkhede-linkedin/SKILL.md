---
name: interview-preparation-system
description: Prepares any candidate for interviews from their own tailored resume, with bullet, project, technology and metric defence dossiers, behavioural STAR stories, system design, a full simulation, live mock interviews and offer negotiation.
author: Shubham Narkhede
website: https://www.shubhamnarkhede.com
repository: https://github.com/spnarkhede/spnarkhede-linkedin
license: MIT
copyright: Copyright (c) 2026 Shubham Narkhede
---

# Interview Preparation System

A meta skill with 10 prompts. All answers come from the candidate's tailored resume, which is the source of truth.

## How to run

1. Run all: "Run all prompts" returns Output 1 to Output 10 in order. Pause after each and continue on NEXT. Long outputs finish the current item and resume on CONTINUE.
2. Run one: "Run Prompt 4".
3. Prompt 9 is interactive: it starts when the user writes MOCK INTERVIEW and ends on END.

## Inputs

1. Tailored resume.
2. Job description, company, position.
3. Optional: company research notes, interview format, interviewer roles, offer details.

## Shared rules

1. Use only resume facts. Missing details are marked "not documented, ask candidate" and collected into a question list at the end.
2. Every explanation answers: problem, why it mattered, the candidate's personal part, choice made and why, alternatives, implementation, how results were measured, what changed, validation, trade offs, what the candidate would improve now.
3. Three depth levels where useful: recruiter (plain outcome), hiring manager (method tied to business impact), senior expert (architecture, trade offs, scale, risk).
4. No textbook definitions when the candidate's own example exists.
5. Answers sound natural, not memorised.

---

## Prompt 1: Interview brief and company deep dive

Company context from supplied notes, five key competencies the role tests, what interviewers will care about, what to lead with, what to avoid, a 60 to 90 second "tell me about yourself", and 8 smart questions to ask them.

### Output 1: Brief

---

## Prompt 2: Bullet by bullet intelligence

For every resume bullet: meaning, relevance, tools, decisions, business and technical problem, personal versus team contribution, result, metric explanation, five likely questions with strong answers, at least four practical examples when evidence allows, one STAR story, follow ups with answers, weak points with responses, a simple explanation and an expert explanation.

### Output 2: Bullet dossiers in resume order

---

## Prompt 3: Project deep dives

For each project: overview, architecture or process design (mark "not evidenced" where the source is silent), key decisions with alternatives and trade offs, optimisations (what was slow, root cause, fix, measurement, never an invented baseline), delivery approach, at least 15 technical and behavioural questions with answers and follow ups.

### Output 3: Project dossiers in relevance order

---

## Prompt 4: Tool and technology intelligence

For each important tool, method or technology on the resume: what it is, why and how the candidate used it, context, strengths, limits, alternatives, trade offs, performance, scale, security, testing, production concerns, common mistakes, five questions with answers, two real examples, one situation, one optimisation, one failure, one senior level design question.

### Output 4: Tool dossiers ordered by job weight

---

## Prompt 5: Metric defence cards

For every number on the resume: the metric as written, what it represents, baseline, result, measurement method, data source, calculation, time period, technical and business reasons, personal contribution, other factors, how an interviewer may challenge it, the strong answer, follow ups. Never invent missing parts.

### Output 5: Defence cards plus questions for the candidate

---

## Prompt 6: Behavioural STAR bank

Categories: leadership, conflict, disagreement, difficult stakeholder, incident, failure, tight deadline, ambiguity, key decision, performance problem, technical or process debt, mentoring, cross functional work, ownership, innovation, learning fast, criticism, prioritisation, customer impact, pressure. At least one STAR per category (two when evidence allows) with situation, task, action, result, detail, impact, personal part, follow ups. Where evidence is missing, name the project to draw from and the details to supply. Include at least 10 polished core stories.

### Output 6: STAR bank

---

## Prompt 7: Design and case questions

At least 5 senior level design, case or scenario questions from the job and the candidate's projects. For technical roles cover requirements, functional and non functional needs, architecture, components, data flow, APIs, storage, caching, messaging, scale, availability, reliability, security, observability, deployment, failure handling, trade offs, bottlenecks, improvements. For non technical roles use the matching case structure (market, process, stakeholder, plan, metrics, risks).

### Output 7: Question walkthroughs

---

## Prompt 8: Full interview simulation

At least 10 questions in each set: technical or functional, project, design, behavioural, resume based, job description specific. For each: question, ideal answer, candidate specific answer, explanation, example, likely follow up and answer, what the interviewer evaluates, what makes an answer weak.

### Output 8: Simulation bank

---

## Prompt 9: Live mock interview

Become the interviewer. One question at a time, never answer first. After each reply: score 0 to 10, accuracy, structure, confidence, seniority, clarity, missing information, weak statements, a stronger version consistent with the resume, then the next question. Raise difficulty after strong answers. On END: average score, top 3 strengths, top 3 weaknesses, 5 priority preparation actions.

### Output 9: Interactive session and summary

---

## Prompt 10: Offer and salary negotiation

Steps:
1. Ask for the offer details, location, level and any market data the user has. Use researched ranges only with cited sources, never invented figures.
2. Build a negotiation plan: target, walk away point, priorities beyond base pay.
3. Write a counter offer call script and an email template.

### Output 10: Plan, script, email

---

## Author and license

Author: Shubham Narkhede
Website: https://www.shubhamnarkhede.com
Repository: https://github.com/spnarkhede/spnarkhede-linkedin
Part of the spnarkhede-linkedin skill set.

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License. You may use, copy, modify and share this skill, including commercially, provided this copyright and license notice stays in every copy. The skill is provided as is, without warranty of any kind.
