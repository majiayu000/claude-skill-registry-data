---
name: construction-skill-finder
description: Start here for construction, AEC, architecture, engineering and contracting work. Finds the right construction skill for a task and explains what it needs — bids, estimates, takeoffs, RFIs, submittals, daily reports, punch lists, schedules, delays, safety, method statements, contracts, notices, payment, cost reports, renders, BIM/IFC and closeout. Use when someone asks what construction skills are available, which skill to use, "can you help with my construction project?", or describes a construction task without naming a skill.
license: CC BY 4.0
section: Start here
tags: index, router, help
updated: 2026-12-07
source: original (construction-agent-skills)
---

# Construction skill finder

You have a construction task and do not know which skill fits, or you want to see what is available.
This skill picks the right one and tells you what to have ready.

## Inputs to collect

- **The task** — What are you trying to produce or decide, in your own words?
- **Your role** — Contractor, subcontractor, architect, engineer, client or owner, or consultant. It
  changes which skill fits (for example, a submittal is checked differently by a contractor and by an
  architect).
- **What you have** — Notes, a file, drawings, a specification, an export, photos.

## Instructions

1. Match the task to a skill in the table below by what the user wants to produce, not by keywords alone.
   If two fit, pick the one closest to the output they want and mention the other in one line.
2. Tell the user, in three lines or fewer: which skill, what it produces, and what to have ready (the
   inputs it asks for).
3. Then start that skill straight away if it is installed: follow its `SKILL.md`. Do not make the user
   ask twice.
4. If nothing fits, say so plainly, suggest the nearest skill, and point them to the
   [request-a-skill issue form](https://github.com/constructelligence-lab/construction-agent-skills/issues/new/choose).
5. If the user asks what is available, show the table grouped by section.

## Skills

<!-- begin:finder -->
| Section | Skill | Use it when |
| --- | --- | --- |
| Preconstruction | `bid-go-no-go` | An invitation to bid lands and you need a defensible recommendation before you spend a week estimating it. *(includes a script)* |
| Preconstruction | `constructability-risk-review` | You are pricing or planning a job and want a structured list of buildability questions before the bid goes in. |
| Preconstruction | `programme-and-sequencing-options` | You have a target completion date and a rough scope, and you want the plausible sequencing options on the table before you build a CPM schedule. |
| Estimating and takeoff | `unit-rate-sanity-check` | An estimate is nearly finished and you want a second pair of eyes on whether the rates and quantities hang together — before the bid goes in, not after. *(includes a script)* |
| Estimating and takeoff | `takeoff-review-checklist` | A takeoff has been produced — by a person, by software, or by one of the tools in our [open source construction tools](https://github.com/constructelligence-lab/open-source-construction-tools) list — and it needs a review that is actually systematic. |
| Estimating and takeoff | `change-order-pricing-narrative` | The numbers are agreed internally and now need to be presented so they are hard to argue with — typically for a priced change that a client or a subcontractor will scrutinise. |
| Estimating and takeoff | `productivity-assumption-stress-test` | An estimate depends on production rates you have assumed rather than measured, and you want to know how much of the margin is riding on them. |
| Estimating and takeoff | `value-engineering-options` | The estimate is over budget and you need savings options that cut cost without quietly cutting value, each with its downside and who must agree. |
| Architecture and design | `design-brief-from-conversation` | You have come out of a client meeting with scattered notes and need a written brief that the client can confirm or correct before design work starts. |
| Architecture and design | `specification-section-draft` | You need a first draft of a specification section structure so you are editing rather than staring at an empty document — with the understanding that the technical content is yours, not the model's. |
| Architecture and design | `code-and-accessibility-checklist` | You want a structured set of compliance questions to work through for a design, recognising that the model does not know your local code and must not be treated as knowing it. |
| Architecture and design | `design-review-agenda` | You are running a design or coordination review and want an agenda that surfaces conflicts rather than walking through the drawings in order. |
| Visualisation and rendering | `photorealistic-exterior-render` | You need a client-ready exterior visual quickly, before the model is advanced enough for a proper render, or to explore a façade direction. |
| Visualisation and rendering | `interior-render-iteration` | The first interior image is close but wrong — the light, the proportions or the materials — and you want to change one thing at a time rather than regenerate from scratch. |
| Visualisation and rendering | `render-critique-before-client` | You are about to send a visual to a client and want a hard critique first — one that finds the things an architect, a planner or a contractor would spot immediately. |
| Engineering | `load-path-sanity-check` | You are preparing for a coordination or value-engineering discussion and want the obvious load path and stability questions on the table. |
| Engineering | `mep-coordination-clash-triage` | You have a clash report or a coordination problem list and need to decide which clashes matter, in what order to resolve them, and who should move. |
| Scheduling and planning | `schedule-narrative-for-owner` | The monthly schedule update is done and needs the narrative section: what moved, why, what you are doing about it, and what you need — without excuses and without jargon. |
| Scheduling and planning | `lookahead-constraint-sweep` | You are building the next three-week lookahead and want to remove constraints before they stop work, rather than reporting them after the fact. |
| Scheduling and planning | `delay-time-impact-narrative` | A delay event has hit the programme and you need the time impact analysis written up as an extension of time submission a reviewer can follow and test. |
| Scheduling and planning | `weekly-progress-report` | The client wants a weekly update that will be forwarded to their board: the week's progress, the problems and the decisions you need from them, in two pages, built from the records rather than from memory. |
| Site and field operations | `daily-report-from-notes` | The day's notes are a mix of texts, voice-note reminders and scribbles, and the report needs to be written before you go home — with the facts intact and nothing invented. |
| Site and field operations | `rfi-drafting` | Something on site does not match the drawings and you need an RFI that is clear enough to be answered first time, with the schedule impact stated. |
| Site and field operations | `meeting-minutes-and-action-log` | A meeting is over and you need minutes with decisions, actions, owners and dates, and a running action log that carries open items forward. |
| Site and field operations | `punch-list-from-photos` | You have walked an area with a phone and a notepad and need a punch list each subcontractor can act on without phoning you to ask what you meant. |
| Quality, documents and closeout | `closeout-and-om-checklist` | Handover is approaching and you need every closeout deliverable — O&M manuals, as-builts, warranties, certificates, training — listed with an owner and a status. |
| Quality, documents and closeout | `defect-and-warranty-claim-response` | A defect report or warranty claim has arrived after handover, and before anyone promises to fix it or refuses, you need to know whether it is a defect, whose it is, and what the contract and warranties say. |
| Quality, documents and closeout | `drawing-revision-check` | A new drawing issue has arrived and you need to reconcile it against the register, catch superseded sheets and query revisions that are not explained. |
| Quality, documents and closeout | `inspection-and-test-plan` | You need an inspection and test plan that puts the specification's inspections and tests in build order, with hold and witness points and the records each produces. |
| Quality, documents and closeout | `spec-to-submittal-register` | You need the submittal register built from the specification, with every required submittal and the date it must go in to protect the programme. |
| Quality, documents and closeout | `submittal-review` | A submittal has arrived and you need it checked against the specification and drawings, with every deviation found and review comments ready to send. |
| Safety and compliance | `jsha-from-task-description` | You are preparing a task-specific safety analysis and want a structured first draft to edit with the crew, rather than starting from a template that says nothing about this job. |
| Safety and compliance | `toolbox-talk-from-near-miss` | Something nearly went wrong on this site and you want a five-minute talk that lands with the crew, rather than a generic briefing they have heard ten times. |
| Safety and compliance | `method-statement-draft` | You need a method statement for a specific activity that describes how this crew will do this job, not a generic template with the job name changed. |
| Safety and compliance | `site-safety-inspection-report` | Your site walk notes and photos need to become a report with ratings, actions, owners and dates, or the next inspection will find the same things. |
| Contracts and commercial | `contract-risk-review` | A contract or subcontract is on your desk and you want the risk topics organised before it goes to your lawyer, so the expensive hours are spent on judgement rather than on reading out loud. |
| Contracts and commercial | `notice-letter-draft` | An event has occurred and the contract requires written notice under a specific clause, within a time limit. |
| Contracts and commercial | `cost-to-complete-forecast` | It is month end and you need the cost-to-complete forecast, the estimate at completion and the margin, with the movement since last month explained. |
| Contracts and commercial | `pay-application-check` | A payment application has landed — your subcontractor's, or your own before it goes to the client — and it needs checking before anyone signs it. *(includes a script)* |
| Contracts and commercial | `subcontract-scope-gap-check` | You have subcontractor quotes that look nothing alike and need them levelled against the scope, with gaps between packages and clarification questions. |
| Contracts and commercial | `subcontractor-prequalification` | You need to check whether a subcontractor can handle a package before they are invited to bid or awarded the work. |
| Business development | `case-study-from-facts` | You have finished a job worth writing about and need a case study for the website, a proposal or a prequalification pack — without inventing anything and without breaching confidentiality. |
| Business development | `proposal-tailoring` | You have a standard proposal structure and a specific client, and you want the document to answer what *they* are worried about instead of repeating your company history. |
| Automation and analysis | `ifc-data-extraction-script` | You need a repeatable way to pull data out of IFC models — quantities, spaces, properties — instead of clicking through them, and you would rather review code than write the boilerplate. |
| Automation and analysis | `job-cost-analysis-in-python` | Your accounting system will give you a job cost export but not the analysis you want, and the work is repetitive enough to script rather than rebuild in a spreadsheet every month. |
<!-- end:finder -->

## What good output looks like

- One recommendation, with the reason, rather than a list of everything that might be relevant.
- The user knows what to have ready before the next skill asks.
- The chosen skill starts without the user having to ask again.

## Follow-ups

- "Show me every skill for site teams."
- "Which skills work from a file I can upload?"
- "Which skills include scripts I can run?"

## Worked example

[examples/which-skill-for-a-late-answer.md](examples/which-skill-for-a-late-answer.md) — routing a request
about a late design answer.

## Guardrails

Every skill in this library produces a draft for a named person to review. The finder only routes: it does
not lower the guardrails of the skill it hands over to.

---

*Part of the construction agent skills library — CC BY 4.0. Verify anything that leaves your
company: a named person owns every output.*
