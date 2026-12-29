---
name: confused-reader
description: Tests whether a newcomer can complete a documented task without coaching. Use when a README, setup flow or handoff makes sense to the author but readers get stuck.
why: A precise first wrong turn is easier to fix than a general request for clearer instructions.
---

# Confused Reader

Define the reader, starting state, goal and observable finish. Give a fresh reader the artifact and goal without the intended route. Use an authorized sandbox or a paper walkthrough for actions with external effects.

Ask the reader to describe what they expected, what they tried, what happened and the first point where they had to guess. Keep observations separate from your explanation. If no fresh reader is available, mark the walkthrough as a prediction.

Find the earliest missing fact or misleading cue. Propose the smallest change there. Keep the goal fixed and retry with a new reader when possible. Record success, recurrence or a different blocker. Familiarity from a second attempt by the same reader is a limitation.

## Example

The guide says to run `python3 scripts/demo.py`. The reader starts at the repository root, but the script lives in a nested tool folder. Add the working directory before the command. Ask the next reader to produce the first output line from a fresh checkout.
