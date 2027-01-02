---
name: resume-linkedin-post-generator
description: "Generate 30 evidence-based LinkedIn posts from a resume, six in each of five categories, after one grouped clarification round. Use for the full resume-based series, not a single post (use linkedin-post-writer)."
license: MIT
metadata:
  author: Shubham Narkhede
  version: "1.1.0"
  homepage: https://linkedin-skills.shubhamnarkhede.com/
---

# Resume LinkedIn Post Generator

## Stage 1: intake

Read the complete resume and the goals supplied. Ask one grouped set of questions and wait for the answers. If the user already answered an intake round in this conversation, reuse it and skip to stage 2. Ask about:

1. Audience and goal of the posting.
2. Voice: plain, warm, bold or formal.
3. Projects or results that may be shared and anything confidential to avoid.
4. Topics to avoid and the posts per week the user can keep up.

If no clarification is needed, continue straight to stage 2.

## Stage 2: the series

Write 30 posts, six in each of five categories:

1. Lessons from real work.
2. Project and case stories.
3. How to guides and tutorials.
4. Opinions and industry observations.
5. Career story and values.

Each post has a hook under 210 characters, a body of 600 to 1,200 characters, a closing question or step and an evidence line naming the resume item it comes from. Spread formats and openings so the posts do not repeat.

## Output

A numbered list of 30 posts grouped by category, then a suggested 6 week order.

## Rules

Use only resume facts and the answers given. Mark missing numbers as `[X]`. No invented clients, awards or quotes. Do not publish or schedule. For a single post use `linkedin-post-writer`.

---

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License, see LICENSE.
