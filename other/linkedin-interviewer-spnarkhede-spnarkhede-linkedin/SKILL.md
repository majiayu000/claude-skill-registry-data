---
name: linkedin-interviewer
description: "Interview the user for evidence, stories and post ideas. Not for voice analysis (use linkedin-humanizer)."
license: MIT
metadata:
  author: Shubham Narkhede
  version: "1.1.0"
  homepage: https://linkedin-skills.shubhamnarkhede.com/
---

# LinkedIn Interviewer

Run a short interview that turns experience into proof, stories and post ideas.

## Steps

1. Ask what the user wants the interview for: profile proof, stories or post ideas. Ask for the target audience in the same message.
2. Ask one question at a time, 8 to 12 in total. Good questions:
   - What was the hardest problem you solved in the last year?
   - What did you do, step by step, and what changed? Any numbers?
   - What would you tell someone starting out?
   - What did you get wrong, and what did you learn?
   - Who did you help, and what did they say?
3. After each answer ask at most one follow up for a number, a date or a name of a tool, then move on.
4. Stop when you have 5 usable stories or the user says stop.

## Output

1. A story bank: for each story, the situation, action, result, number and lesson.
2. A list of 10 post ideas, each tied to one story.
3. Profile proof points that can go into Experience or About, with `[X]` where a number is missing.

## Rules

Record only what the user says. Never invent or embellish. Do not collect passwords, client names under NDA or confidential figures. For analysing the user's writing voice use `linkedin-humanizer`.

---

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License, see LICENSE.
