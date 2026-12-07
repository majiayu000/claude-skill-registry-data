---
name: pair-experiment
description: "Use when the right approach to a problem is not known and has to be found by trying (a prompt, a flow, a fix, a pipeline, any work): on the agent's own judgment that the problem is that hard, or on the person's ask. The agent and one subagent work it as a pair, with no board: each experiment agreed before it runs, each result read apart, each decision taken together. Produces the experiments' log and the approach chosen, or shown not to hold. Not for a change whose answer is already known, not for several seats on a topic (brainswarm), and not for judging a delivery (a project's verify skill)."
---

# Pair experiment

**Two minds on one problem, one experiment at a time.** You and one partner agree what to try,
one runs it, both read the result, then you decide together. An idea from either side, or from
the person, is a hypothesis to test, never an order. A decision that is the person's stays theirs.

**Start it yourself, in one line to the person, when you judge the problem needs it**: what is
unknown, and why trying beats reasoning about it.

## The pair

- **The partner is a fork of this session** where the harness has one, so it knows the problem
  as you do. Otherwise a fresh subagent, briefed in full: the problem, what was tried, the log.
- **You talk by the harness's direct messages**, never a board: the pair is too small for one.
  More than one partner, or viewpoints to argue: the `brainswarm` skill.
- **The log is a document** made through the `aiview` skill, kind `report`, so the person reads it as
  it grows and a later session resumes from it. Work that will run over many sessions keeps it
  as the `long-horizon` skill says instead.

## The loop

1. **Agree the experiment before it runs**: one hypothesis, what changes, what is measured, how
   many runs, and the result that keeps it or drops it.
2. **One side runs it.** The other prepares the next idea, never the same work.
3. **Read apart, then compare.** Each reads the raw result and states a verdict before seeing the
   other's. The evidence settles a disagreement. When it cannot, a third subagent reads the
   result cold, as a skeptic.
4. **Decide**: keep, drop, or try next. One log line: the hypothesis, the numbers, the verdict, why.
5. **Tell the person** at each decision in a few lines, and stop for any decision that is theirs.

## What holds a result

- **The number of runs is set before running**, sized to how much the result varies. Three runs
  of an output that varies were taken for proof, and ten showed otherwise.
- **Every result is measured against its own reference.** Results judged against another case's
  reference were reported as wins and were not.
- **Every run starts from a known state**, rebuilt before a retry, and runs never share state.
  Parallel runs overwrote each other, and a restore brought back the wrong inputs.
- **A regression points at the inputs first.** Read what the subject actually received before
  changing the method: a mix-up between two items came from the data, not the instructions.
- **A change to the setup is its own finding**, logged with the upstream step that should have
  produced it, never counted as a win of the method.
- **The winner is tried on cases it was not tuned on**, across the kinds of input the work meets.
- **The person's preferred answer guides, never grades.** It is a reference, kept out of what the
  subject sees.
- **A partial or miscounted result is corrected in the log** before anything is decided on it.
- **The pair stops only what it started**, by its PID, and leaves nothing running.

## Done

The approach is chosen, or the problem is shown not to yield to it, the log behind either. A kept
result moves into the work only on the person's yes.
