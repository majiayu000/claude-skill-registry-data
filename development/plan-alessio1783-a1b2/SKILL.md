---
name: plan
description: Write a plan for work with several steps, have it attacked by independent reviewers, then start. Use when the person asks for a plan or a spec, when decisions from an interview or a mock are ready to be turned into work, or before any change that is wide, delicate or hard to undo.
argument-hint: [the work to plan]
---

# Plan

A plan is where mistakes are cheapest. It must let someone who wasn't in this conversation do the work, and let the person see what they will get and when.

If important decisions are still open, settle them first with `/a1b2:ask`. If it has a look, agree on it with `/a1b2:mock`.

## Read before writing

Read the code the plan touches until you can say how it works today. For every function you would change, find all its callers. A plan built on a guess about the code is the usual reason plans fail.

## What goes in

Save it where the project keeps its documents, with the date in the file name. Keep it as short as the work allows.

- **Why**: who asked, what happens today, and the numbers if there are any.
- **Goals.**
- **Not goals**: what someone might expect and will not get.
- **Failures**: what would make this a failure even if everything works. "The clerk needs two more clicks for every order." This is the list reviewers use most.
- **Decisions**: numbered, so that people can point at them. Mark which ones the person took and which ones are yours.
- **Steps**: each one makes sense on its own in a diff. For each: what changes for the user, which files, how it will be checked in the real program, and whether it can ship alone.
- **Look here**: the places most likely to break, for the reviewers.

Put the riskiest step early, while changing direction is still cheap.

## Review

Follow the `reviews` preference and read `review.md`, in the folder of this skill. One round, then fix what it proved. After that the plan is ready: every extra round finds something, and at some point you have to start.

## Hand it over

Report in the usual shape: what they will get, in what order, what the review changed, and the open decisions with letters and numbers. Say how many agents the work would use, if any. Then wait for the go. `/a1b2:build` carries it out.
