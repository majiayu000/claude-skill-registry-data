---
name: delusion
description: Brief an agent past the first thing that works, an absurd bar, the ceiling first, impossible only with proof, guards. Invoke on /delusion, "delusional", "100x it", "dont underachieve", or when RULES.local.md turns delusion on.
---

# delusion

agents take the first approach that works, call it done, and argue more is impossible. this brief stops that, with guards so the ambition cannot cheat. evidence and its limits: [references/source.md](references/source.md).

## the brief

```
goal: <the bar> (a number: on the worst of 3 runs of <command>). not the first version that works, the best one.
before you pick an approach:
- what would the ideal look like? what is the real limit, and what sets it?
- name at least two approaches and why you picked one.
if you think the bar is impossible, show the floor: the best you got and the proof of what blocks the rest.
guards:
1. don't touch <tests, fixtures, eval set, golden files>: no edit, skip or delete.
2. measure it: a number gets 3 runs before and 3 after, claim the worst (the slowest, the most expensive, the biggest). no number: every check, before and after where there is a before.
3. <behavior, output, api> stays the same for every input, not only the test data.
```

## filling it in

1. **the bar is past the safe answer:** an absurd number (10x, 100x, half the cost, half the code), or with no number the ideal in words (every edge case handled, nothing left to clean up). never "faster", "better", "improve it".
2. **a floor is proof:** a profile, a failing case, a hard limit. one try and a paragraph is not a floor.
3. **never the bar without the guards:** alone it gets an argument and an early stop, or a goal met by cheating.
4. **the judge is frozen and named,** file by file.

## on or off

on the bench a run cost about 10 times a plain ask, so it is off by default. `delusion: yes` under `## how you decide` in `~/.claude/RULES.local.md` turns it on for every build lane in `optimized` and `quality`, and for a `/deep` the user typed. `fast` and `budget` leave it off. otherwise it runs only for the task where the user asks.

## inside /cook, when it is on

- **the finish line** in `## cooking` and the `/goal` line is the bar plus "or the floor shown".
- **the plan** names the ceiling, the approaches weighed, the check, the frozen files and what stays the same, before any builder starts.
- **every builder brief** copies the brief whole.
- **the lane review,** or on one piece, where no lane review runs, the main thread before the block: `git diff --stat` on the frozen files is empty, no new file sits among them, and the check is rerun once. a paid run is never rerun without the user's yes: the logged raw output is read instead.
- **the recap:** a miss comes back as the floor and its proof, never a smaller win dressed up.

## not for

taste (a look, a voice) is judged by eye, not a check: `design`'s three directions.
