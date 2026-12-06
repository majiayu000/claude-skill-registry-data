---
name: interview-prep
description: Prepares the user for a specific interview, with company and role research, likely questions mapped to true stories from the Professional Bible (STAR format), answers to "why are you leaving" and salary questions from the Search Brief, questions to ask, and a mock interview. Use when an interview, assessment, or recruiter call is scheduled.
license: MIT
---

# Interview Prep

Paths in this skill are relative to the repo root: the nearest folder containing `AGENTS.md` and `RULES.md`. Read `RULES.md` first if you have not already.

Inputs: the evaluation report, the Bible, the brief, the posting, anything the recruiter
said (interview format, panel names and titles, stages).
Output: `workspace/interview/{NNN}-{slug}.md`.

## 1. Story bank (once, then reuse)
From the Bible, build `workspace/interview/story-bank.md`: 8 to 12 stories, each in
STAR form (Situation, Task, Action, Result) with the real numbers, 60 to 90 seconds
spoken. Tag each with the themes it proves: leadership, conflict, failure, ambiguity,
influence without authority, analysis, a deadline, a stakeholder, a mistake, impact.
Every detail from the Bible. If a story needs a detail the Bible does not have, ask the
user and add it to the Bible first.

Include at least one honest failure or mistake story, with what changed afterwards.

## 2. Company and role research (one page)
What the company does and how it makes money, recent news (last 6 months), the team's
likely mandate, competitors, and what the role will be judged on in its first 6
months. Cite sources. Note anything that should change how the user pitches.

## 3. Likely questions
- 5 role-specific questions from the posting's must-haves, each mapped to a story.
- The standard set: tell me about yourself (a 60 to 90 second version built from the
  brief's pitch), why this company, why this role, why are you leaving (the brief's
  interview-safe version), strengths, a weakness (real, with what the user does about
  it), where in 3 to 5 years.
- The gap question: the report's biggest gap, and the honest bridge from positioning.
- For case or technical rounds: the formats this kind of role uses (market sizing,
  case study, take-home, presentation), with one practice prompt each.

## 4. Pay and logistics
From the brief: current pay, expected, floor, notice, start date. Write the exact words
for "What are your salary expectations?" (anchor on the expected figure, flexible on
structure) and for "Can you join sooner?". Never state a figure lower than the floor
without the user deciding to.

## 5. Questions to ask (5 to 8)
Specific to this team: what success looks like at 6 months, how the work is used by
decision-makers, the team's biggest current problem, how they measure impact, the next
step in the process.

## 6. Mock interview (optional)
Offer to run one. Ask a question, wait for the user's answer, then give short feedback:
what landed, what was vague, the missing number, and a tighter version. 5 to 8
questions. Mix in one curveball.

## 7. After the interview
Ask how it went and what was asked. Add new questions to the prep file for next time.
Draft a thank-you note (under 120 words, one specific callback to the conversation)
for the user to send within 24 hours. Update the tracker.

---
*Credit: the STAR story bank and question mapping are adapted from career-ops (`modes/interview-prep.md`), MIT License. See CREDITS.md.*
