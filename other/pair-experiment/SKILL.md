---
name: pair-experiment
description: "Build: use when the right approach is unknown and must be found by trying: the agent and one helper agent run agreed experiments and decide together. Produces the experiment log and the approach chosen."
---

**Two minds on one problem, one experiment at a time**: you and one partner agree what to try, one runs it, both read the result, then decide together. An idea from either side or the person is a hypothesis to test, never an order; a decision that is the person's stays theirs. **Start it yourself** when you judge the problem needs it, with one line to the person: what is unknown, and why trying beats reasoning.

## The pair

- **The partner is a fork of this session** where the harness has one; otherwise a fresh subagent briefed in full (the problem, what was tried, the log).
- **You talk by direct messages**, no board.
- **The log is a document** through the `aiview` skill, kind `report`, readable as it grows and resumable; a `long-horizon` document instead when the work spans many sessions.

## The loop

1. **Agree the experiment before it runs**: one hypothesis, what changes, what is measured, how many runs, the result that keeps or drops it.
2. **One side runs it**; the other prepares the next idea, never the same work.
3. **Read apart, then compare**: each states a verdict on the raw result before seeing the other's; the evidence settles it, or a third subagent reads it cold as a skeptic.
4. **Decide** keep, drop or next, in one log line: hypothesis, numbers, verdict, why.
5. **Tell the person** at each decision in a few lines; stop for any decision that is theirs.

## What holds a result

- **The number of runs is set before running**, sized to how much the result varies.
- **Each result is measured against its own reference**, never another case's.
- **Every run starts from a known state**, rebuilt before a retry; runs never share state.
- **A regression points at the inputs first**: read what the subject actually received before changing the method.
- **A change to the setup is its own finding**, logged with the upstream step that should have produced it, never a win of the method.
- **The winner is tried on cases it was not tuned on.**
- **The person's preferred answer guides, never grades**, and is kept out of what the subject sees.
- **A partial or miscounted result is corrected in the log** before anything is decided on it.
- **Stop only what the pair started**, by its PID; leave nothing running.

**Done** when the approach is chosen or shown not to hold, the log behind either; a kept result moves into the work only on the person's yes.
