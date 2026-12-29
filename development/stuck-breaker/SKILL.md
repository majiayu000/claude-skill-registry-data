---
name: stuck-breaker
description: Changes the debugging approach when the same failure survives repeated fixes or progress has stopped. Use when another retry would yield the same information.
why: Changing several things at once can hide the observation that distinguishes two causes.
---

# Stuck Breaker

Pause edits. Reproduce the smallest failure you can safely isolate. Preserve unrelated changes. Record the expected result, observed result, revision, environment and the attempts that made no difference.

Give a fresh reader the failing case and constraints without the favored explanation if a reader is available. Otherwise label your own competing explanation as a hypothesis.

Find an observation where the leading explanations predict different results. Write those predictions before trying the check. Change one variable. Keep the result even if it contradicts your preferred fix.

Resume building only when the observation changes the next move. If neither prediction holds, narrow the case or identify the missing evidence. Report the failure, remaining uncertainty and next action. Name a rejected explanation only if the observation rules it out. An unsuccessful fix alone does not rule out the cause. Never weaken the original acceptance criterion to clear the failure.

## Example

A parser fails in CI. Changing the timeout twice did nothing. Compare the exact input bytes for the same fixture in both environments. Different bytes point to fixture preparation. Identical bytes make the parser version a useful next comparison.

Optional: try the [suite-order debugging exercise](examples/suite-order.md) to compare predictions before choosing a fix.
