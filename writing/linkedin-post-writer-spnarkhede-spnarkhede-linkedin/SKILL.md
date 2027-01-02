---
name: linkedin-post-writer
description: "Draft new LinkedIn posts from supplied ideas, audience and evidence. Not for existing-content adaptation (use linkedin-repurposer)."
license: MIT
metadata:
  author: Shubham Narkhede
  version: "1.1.0"
  homepage: https://linkedin-skills.shubhamnarkhede.com/
---

# LinkedIn Post Writer

## Inputs

1. The idea or topic, the audience and the goal of the post.
2. Evidence the user can stand behind: a story, number, lesson or example.
3. Voice preference. If a link was given and cannot be opened, ask for the pasted content and never claim to have fetched it.

## Steps

1. State the one point of the post in a sentence.
2. Write the hook: a result, number, scene or a claim you can support. Keep it under 210 characters so it shows before "see more".
3. Write the body in short lines with white space, one idea only, 900 to 1,300 characters. Use a story, a short list or a before and after, whichever fits the evidence.
4. End with a question people can answer from experience, or one clear next step.
5. Return three versions: story led, lesson list and contrarian. Offer 0 to 3 hashtags and a first comment.

## Output

Three drafts with character counts, the recommended one and why, and a list of facts to confirm marked `[X]`.

## Rules

Use only supplied facts. Do not invent numbers, clients or quotes. Do not fetch LinkedIn data, publish or schedule. Drafts are for manual posting. For adapting an existing article use `linkedin-repurposer`.

---

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License, see LICENSE.
