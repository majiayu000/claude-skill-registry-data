---
name: linkedin-profile-review-loop
description: 'Runs a multi agent loop on any LinkedIn profile section: a Strategist, a Writer, a Recruiter Critic, an Editor Critic and a blind Judge improve each draft until it scores 85 of 100. Use when the user wants agents that review and improve each other. Not for a single quick draft (use a section skill, for example section-headline).'
license: MIT
metadata:
  author: Shubham Narkhede
  version: "1.0.0"
  homepage: https://www.shubhamnarkhede.com
  github: https://www.github.com/spnarkhede
---

# LinkedIn Profile Review Loop

A writer who grades their own work misses the same things twice. This skill splits the job: one agent writes, two critics attack from different angles, and a blind judge decides if the section ships. It works on its own; section rules are included below.

## Step 1: Collect inputs

1. CV or current profile text
2. Up to 3 target roles, region, work model
3. 3 to 5 job postings
4. Proof points with numbers
5. Primary language and any second language

Unknown facts become [X] placeholders.

## Step 2: Set up the agents

If a subagent tool is available, run each critic and the judge as separate agents so they cannot see the writer's reasoning. Otherwise play each role in turn and label every output.

| Agent | Job | Returns |
| --- | --- | --- |
| Orchestrator (you) | Routes work, enforces rules, stops the loop | Final text and change log |
| Strategist | Positioning brief and keyword map from postings | 3 messages, top 20 keywords counted across postings, gaps |
| Writer | Drafts one section; on revision answers every finding | Draft with character count |
| Recruiter Critic | Filter match, exact keyword wording, first line, vague claims, would they message | Max 7 ranked findings with exact fixes |
| Editor Critic | Clarity, voice, banned words, grammar, consistency, truth risks | Max 7 ranked findings with exact fixes |
| Localiser (optional) | Adapts to the second language and local keywords | Adapted text and keyword swaps |
| Judge | Scores blind on the rubric | Scores, PASS or FAIL, top 3 gaps |

## Step 3: Run the loop per section

Order: Headline, About, Experience (one role per pass), Skills, Featured, Projects, Education, Recommendations, Banner text, extra sections.

1. Strategist runs once. Show the user the 3 messages and top 10 keywords; get approval.
2. Writer drafts v1.
3. Both critics review independently.
4. Writer produces v2, marking each finding ACCEPTED or REJECTED with a reason.
5. Judge scores. PASS needs 85 or more and no criterion below 3.
6. FAIL: back to step 3 with the judge's top 3 gaps. Stop after 3 rounds and return the best version with open gaps.

Section limits: headline 220 characters with the target title in the first 60; About 2,600 with the hook before character 300; Experience bullets start with an action verb and end with a result.

## Rubric

| Criterion | Weight |
| --- | --- |
| Keyword match in exact posting wording | 25 |
| Proof and numbers | 20 |
| Hook and clarity | 15 |
| Truthfulness (a score of 1 fails the section) | 15 |
| Recruiter appeal | 10 |
| Voice and style | 10 |
| Format and limits | 5 |

Score each 1 to 5. Weighted score = score divided by 5, times weight.

## The refusals

- No invented facts, employers, titles, numbers or quotes.
- No confidential employer details.
- No third person in About or Experience.
- Stop and ask the user when critics conflict in a way that changes meaning, or a fact is uncertain.

## Step 4: Consistency pass

Across all sections: same numbers, same titles, same date format, each top 10 keyword in at least 3 places.

## Output

Per section: final text, score table, change log naming which agent caused each change, and open [X] placeholders.

---

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License, see LICENSE.
