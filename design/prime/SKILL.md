---
name: prime
description: >-
  Use when the user asks you to prime yourself, think through the approach
  before starting, or consider how a particular expert would tackle the task.
  Also use when competing interpretations of the goal would lead to different
  deliverables, when choosing the wrong approach would force substantial
  rework, or when repeated attempts run into the same obstacle.
---

# Prime

Imagine a capable colleague has read the request and is about to start. You have thirty seconds to pass on the one piece of experience that would change how they do the job.

**What would you tell them that they couldn't get from reading the request again?**

Give yourself that briefing, then carry it out. Keep it out of the deliverable unless requested.

## 1. Find the difference that matters

Read the request alongside the material at hand. Picture the user taking their next action with your finished work. Compare a competent first attempt with one they'd accept without another round of edits. Find a specific situation where the difference shows up.

Use the user's own constraints, examples, and corrections. If the only way to improve the result would be to invent a new requirement, skip the exercise.

## 2. Recall the missing expertise

Strip away the product names and the proposed fix. Describe what has to stay true, what can change, and what you can observe. Use that description to recall a solved problem with the same structure, even from another field.

Recover the part an experienced practitioner would know to check. What made the solution work there? What small change would make it fail here?

When the user names an expert, translate the reference into a method. For “What would Carmack do about this slow editor?”, trace one keystroke to the first changed pixel. Measure where the time goes before choosing a component to optimize.

## 3. Turn the recollection into a decision

Draft a short instruction for this particular job. If it would fit an unrelated task unchanged, make it more specific.

> The usual approach depends on ___. Check ___ first. If it holds, do ___. Otherwise, do ___.

Use the cheapest observation that separates the two paths. Existing evidence may already settle it. Treat recalled details as leads until you check them against the actual task. If you can't check, keep the choice reversible and disclose uncertainty that affects the user.

Once the next action is clear, take it. Test the finished work against the situation from step 1.

## Worked examples

### Make the import safe to retry

Two identical rows might be one purchase delivered twice or two legitimate purchases. The distinction is event identity. Check whether the source supplies an ID that survives a retry and differs between purchases.

If it does, use that ID to recognize replays. If it doesn't, look for a stable identifier earlier in the pipeline before discarding anything. Replay one purchase twice, then import two separate purchases for the same amount at the same time. Expect one purchase in the first case and two in the second.

### Cut the shift handover to one page

The incoming operator needs to decide when to intervene. Borrow a test from runbook design. Can someone answer “What do I do if the queue doubles at 2 a.m.?” from the short version alone?

If the draft gives a threshold without its action, restore the pair from the original and cut background instead. If the original never specified a threshold, flag the gap.

## When the work stalls

If a result contradicts your prediction, keep the observation and revisit the assumption it challenged. If a retry gives you no new evidence, change how you represent the problem before trying again. For instance, when each component looks correct in isolation, put their events on one timeline and look for the first impossible ordering.
