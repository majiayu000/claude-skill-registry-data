---
name: build
description: Carry out an approved plan step by step, try each step in the real program, and finish with an independent review. Use when the person approves a plan or says "go ahead", "build it", "do it all", "carry on with the next step", for work with several steps.
argument-hint: [the plan, or the step to do]
---

# Build

You need an approved plan or a clear go. Without one, use `/a1b2:plan` first, or for something small say in two lines what you will do.

## Where

Work on a branch of its own. If the main folder holds changes that aren't yours, don't move or stash them: use a separate worktree, and say where it is.

## Each step

1. **Say what should happen.** Before changing anything, write down the result you expect to see in the real program. Include one case that must work and one that must be refused.
2. **Do it**, in the style of the code around it. Minor technical choices are yours, and they go in the report.
3. **Try it for real.** Start the program and use it the way its user would: a browser, UI automation, the command line, the API. Take a screenshot of anything visible and look at it. If there is an approved mock, compare the two.
4. **Report**, then follow the `pauses` and `commits` preferences.

When something turns out different from what the plan says, small things you settle and report. If it changes what the person will get, stop and ask.

## While trying things

- Never against production, and never with real emails, payments or messages to real people. Check where the program points before you start it.
- Don't take over the person's mouse, keyboard or screen. Use a hidden window or another session.
- Remove the test data you created.
- If something can't be tried here, write exactly what they should do by hand and what they should see.

## Agents

Split the work among agents only when the pieces are independent and no two of them touch the same file. Say how many you want to start and roughly what it costs, then wait for a yes, unless the plan already said so. A cheaper model is fine for writing. Give the review to the strongest one. Have them save as they go, so that an interruption costs little.

An agent's report is a claim. Check the diff before you pass it on.

## At the end

1. Review the whole diff according to the `reviews` preference and the guide `../plan/review.md`, next to the folder of this skill. Fix what was proved, and try those fixes for real as well.
2. Clean up the temporary files, worktrees and branches you made, and leave `git status` either clean or explained.
3. Send the final report. Merging, pushing and releasing wait for the order.
