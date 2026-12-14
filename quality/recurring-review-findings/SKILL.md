---
name: recurring-review-findings
description: "Check: use when the same remarks keep coming back in pull request reviews. Groups them and picks, for each, what stops it: a design, a lint rule, a test, a convention. Produces a report in aiview."
---

**The tool**: `T="npx -y swarmstorm@2"`, then `$T <tool> …`; Node 22.5 or later.

**A review comment made twice is a finding about the process**: something upstream (a design, a tool, a test, a rule, a brief) let it reach a human. Find the rung where it stops.

1. **Read the history**: `$T comments <owner/repo>` lists every thread-opening review comment by a person (`--since <ISO>` after a run, `--json` to parse). The person's words are the signal, a bot's a second source; a "done, commit x" reply shows the fix they accepted. Read too the review reports in aiview (`list --kind report`) and the conventions file: a finding a rule already covers is a finding about that rule.
2. **Group**: a finding is one thing the person wanted done differently, in their words, across files and pull requests. Two occurrences is a candidate, three overdue; one stays a comment unless their reply made it the rule. Count what it cost: occurrences, pull requests, rework commits. A comment answered "no, and here is why" is dropped, and said so.
3. **Choose the rung** as `references/ladder.md` says, read first: the highest rung the finding admits wins, chosen by its criterion, never by the count; a rule is read after the code is written, so the rungs above it come first. A finding may take two (the design change and the test that keeps it).
4. **The report**, through the `aiview` skill: `YYYY-MM-DD-review-findings.report.md`, kind `report`, tag `review-findings`, opened when the reading starts. Per finding: the person's words, the occurrences linked, the cost, the rung and its criterion, the artefact drafted in full, what stays with a human after it; a recommendation first where two rungs compete. It closes on a table of finding, rung and cost, and the dropped ones with why.
5. **Apply on the person's yes, one finding at a time**: a rule through the `write-conventions` skill; a lint rule or a test on a branch, the test red first on the existing violations; a design change as a plan (the `write-plan` skill); a sentence for a skill proposed with the skill named.
