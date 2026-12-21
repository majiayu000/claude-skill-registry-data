---
name: arena
description: Compare two candidate solutions sequentially against one rubric when the user asks for an arena comparison.
disable-model-invocation: true
metadata:
  stage: design
---

# Arena

Compare two options sequentially in this session. Asking for `arena` alone
does not authorize spawning. Follow the [delegation limits](../start/references/delegation.md).

## 1. Frame

Define one artifact and three to six measurable criteria before drafting.
Use the same input and constraints for both options.

## 2. Compare alternatives

Draft the first option and record its trade-offs. Explore a different approach
for the second. Keep prototypes separate. Label the comparison as one session's
work. Do not claim independent agreement.

## 3. Pick a base

Read every candidate end to end. Score each criterion by criterion, not on overall
feel. Pick the base that a future maintainer can extend most easily without breaking
invariants. When two feel tied, prefer the cleaner boundary or the smaller API.

## 4. Graft

Walk each losing candidate once more for what is worth porting, usually one or two
things. Fold each in by hand so the result stays coherent under one mental model.

If the options diverge, check whether the task is underspecified before combining them.

## 5. Verify

Verify the result like any other output. If it fails, the framing was wrong or a
graft was missed.

## Output

One artifact, plus a short note: the base and why, each graft and its source, what
was rejected, and the verification result.
