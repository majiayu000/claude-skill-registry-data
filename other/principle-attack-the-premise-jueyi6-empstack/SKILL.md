---
name: principle-attack-the-premise
description: When two fixes on one premise fail the same gate, test the premise.
disable-model-invocation: true
---

# Attack the Premise

When two or more fixes that share one premise have failed the same gate, suspect the premise, not the fixes.

- Write down the one sentence every failed fix assumed.
- Before the next fix, make an observation that would come out differently if the premise were false. Look at how the failures are distributed, not only at how large they are.
- If the premise falls, look for what the failures share that it did not predict. If one part always lands on the losing side, change what puts it there instead of adding a mechanism that cleans up after it.
