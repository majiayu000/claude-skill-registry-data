---
name: skillmaxxing
description: "Pull as much usable expertise as physically fits out of any field, craft or skill and build it into a skill - the order experts work in, the standards that bind them, decision rules with numbers, the failure catalogue, the things the requester does not know to ask about - from primary sources and incident records, compressed into digest plus parts plus scripts, then measured with evals and grown until more text stops helping. Also audits his existing skills against that rubric. Use for skillmaxxing, wymaksuj skill, wyciagnij ekspertyze, jak to robia fachowcy, ulepsz skilla, audyt skilli, expert playbook, czego nie wiem ze nie wiem."
metadata:
  priority: "2"
  tags: "#meta #skills #quality #research #thinking #decisions #measurement #domain-meta"
  requires: "skill:skill-everything skill:rules ?skill:alienspace ?skill:orchestrator ?cmd:jq cmd:bash cmd:awk"
  upstream: "his request 2026-12-06; methods cited in references (cognitive task analysis, checklists, editing ladder)"
---

# skillmaxxing

A skill is only as good as the expertise in it. Most are written from what a model already knows. A field holds more: the
order its people work in, the standards that bind them, the numbers they decide by, the ways it goes wrong, the things a
newcomer never thinks to ask. This skill is the method for getting that out of **any** field, putting it where it fits,
and proving it helps. `skill-everything` is the format and the housekeeping; this is the content and the measurement.

## Always

- **One job, named outputs.** A field is too wide; "make this C code build on every compiler and OS" is a job. A field
  becomes several jobs, and each job gets a skill, or a part of one.
- **Primary sources first**: standards, specifications, handbooks, regulators, the field's own checklists, incident and
  post-mortem records. Then practitioners. Then research. Every borrowed rule carries its source and date; a rule with no
  source is a guess and is marked so (`rules (knows-unknowns)`).
- **Run what can be run.** A flag, a command or a limit is tried on this machine before it goes into a skill; what could
  not be tried is labelled (`rules (calibration)`).
- **Sweep for his unknown unknowns** (`references/unknowns.md`): what an expert would ask or check that he has no reason
  to know exists - standards, platform differences, legal and safety limits, versions. Report them as a short list.
- **When his decision and the craft disagree**, say so once with the evidence and what the craft does instead, then do
  it his way; the skill records his choice as a labelled deviation, not as the craft's rule (`rules (user-mistakes)`).
  He asked for this ("czasem nie mam racji").
- **Words are the weakest artifact.** Prefer: a script for what is deterministic, a table with numbers, a check at the
  point where an error costs, a worked before/after, then prose.
- **Measure or it did not improve.** A change to a skill is accepted on a with-skill versus without-skill lift on real
  tasks (`skills-eval`), not on how good the text reads.
- **Stop when it stops lifting.** Two rounds under the noise, or the digest over budget, ends the round.

<!-- digest -->

## The loop

1. **Job.** The outputs it must produce, who uses them, what an expert's version looks like and what a novice's does.
2. **Map the field** (`references/elicit.md`): the ladder of steps, the artifacts, the standards, the tools, the
   vocabulary, the review process, the failure catalogue, the economics.
3. **Sweep the unknowns** (`references/unknowns.md`): standards, versions, platforms, legal limits, things the newcomer
   cannot name. Try each one that can be tried.
4. **Elicit what is not written down**: the cues experts notice, what they expect, when they stop. With no expert in the
   room, mine incident records and his own corrections (`references/elicit.md`).
5. **Compress into artifacts** (`references/artifacts.md`): script, data file, decision rule, checklist, ladder, failure
   catalogue, worked example, probes, stop rule, template.
6. **Place by cost of context**: always-needed in the digest (under 100 lines), detail in parts, deterministic work in
   `scripts/`, data in tsv files, tests in `evals/` (`skill-everything` for the format).
7. **Measure** (`references/measure.md`): cases from real tasks, with and without; the failing ones read by a person.
8. **Grow the weakest property** of the rubric (`references/rubric.md`), re-measure, repeat until the stop rule.

## Auditing skills

`scripts/skill-audit [-s] [NAME ...]` prints, per skill: body lines, parts, scripts, eval cases and eight properties
(steps, stop rules, numbers, examples, scripts, evals, parts, size). It counts presence, not quality: a Y means the thing
exists, a person reads whether it is good. Then fix the top gaps in order of lift per hour; evals first where there are
none, because without them no later change can be judged. Two skills that cover one field (the language skills before
2026-12-06) are one skill with parts: merge, do not link back and forth.

## Rules

- Never claim a method works for a skill without a run of its evals (`rules (calibration)`); a case file that was not run
  is said to be unrun.
- Do not pad: if a part does not lift an eval or remove a real mistake, it goes (`karpathy`, `code (ponytail)`).
- Do not copy another author's text; take the technique, check the licence (`which-license`). Standards sold behind a
  paywall are cited, not reproduced.
- A lesson from a mistake of his or mine goes to the skill it belongs to, with its trigger (`skill-everything`).
- Tacit knowledge belongs to people: interviewing a real expert needs their consent and, if published, their credit.

## Parts

- [elicit](references/elicit.md) - mapping a field and extracting what is not written (cognitive task analysis, records to mine).
- [unknowns](references/unknowns.md) - the sweep for what he does not know to ask; a worked example (languages).
- [artifacts](references/artifacts.md) - the artifact types and when each one fits.
- [measure](references/measure.md) - evals, the loop, the stop rule, what the research says and does not.
- [rubric](references/rubric.md) - the eight properties and how to fix each one.
