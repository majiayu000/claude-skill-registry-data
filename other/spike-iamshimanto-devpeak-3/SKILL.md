---
name: spike
description: Run a timeboxed investigation ending in a written answer, never production code; whenever a plan cannot commit until one unknown is settled.
invoked-by: model
cost: low
---

## Purpose

A spike answers a question by trying, inside a time box, and
writes the answer down. It never produces production code: the
code it writes is throwaway, deleted or rewritten, and the
deliverable is the written answer with its evidence. When the
time box ends, the spike ends — an answer, a partial answer, or
a named unknown, never an open-ended build.

Write the answer in the spike-report template,
core/templates/spike-report.md, so every spike leaves the same
record: question, time box, what was tried, answer, and what it
means for the plan.

## Inputs

- The single question, stated so a yes/no or a number is a
  valid answer.
- Why the plan cannot commit without it.
- The time box: how long the investigation may run.

## Steps

1. Write the question in one sentence and the time box beside
   it. A question that cannot be answered yes/no or with a
   number is two questions — split it.
2. Try the smallest thing that could answer it: a test, a
   benchmark, a call against the real thing. Record each
   approach and its result as it happens.
3. Stop when the time box ends, even mid-approach. An answer
   found late is still an answer; a spike that never stops is
   a feature.
4. Write the answer in the spike-report template, with the
   evidence: numbers, logs, or a working throwaway. Name what
   is still unknown, if anything.
5. Hand the decision the answer drives to the plan: what
   option is chosen, what changes in the estimate or the
   stack. A spike with no decision attached changed nothing.

## Outputs

- The spike report, in the spike-report template, with the
  answer and its evidence.
- The decision the answer drives, and what is still unknown.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "We will just build it and find out." | Building to find out spends a feature's budget on a question a spike answers for a fraction of it. |
| "The answer is probably X." | Probably is the reason the spike exists — a guess written down is still a guess. |
| "We ran out of time, so we kept going." | A spike past its time box is an unplanned build with no owner and no verdict. |
| "The code worked, so let us ship it." | Spike code is throwaway by definition — shipping it ships the shortcuts nobody reviewed. |

## Red flags

- A spike with no time box, or a time box that keeps moving.
- The spike report has an answer but no evidence.
- Spike code merged into production as-is.
- The question was already answered before the spike started.

## Golden run

- **Input:** the loans list must show 10,000 loans: the
  question is whether the list can render without paging, and
  the time box is half a day.
- **Expected output:** a spike report naming the answer — the
  list renders in under 2 seconds with virtual scrolling, or
  it does not — with measured timings, and the decision:
  virtual scrolling, or paging.
- **Pass criteria:** one question named; time box kept; report
  written in the template; answer has measured evidence;
  decision named.
- **Cost:** low — one question, one time box.
- **Context:** ~916 tokens to load the full skill; ~35 tokens descriptions-first.

## Done means

- [ ] One question is named, answerable yes/no or with a number.
- [ ] The time box was kept.
- [ ] The spike report is written in the spike-report template.
- [ ] The answer carries its evidence.
- [ ] The decision the answer drives is named.
- [ ] Spike code is deleted or marked throwaway, never merged.
