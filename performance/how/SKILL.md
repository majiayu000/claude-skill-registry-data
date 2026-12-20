---
name: how
description: 'Use when the user asks "how does X work" and wants an architecture walkthrough of the code path or subsystem, including its gotchas, or asks why code, a design choice, a data-backed threshold, or a regression works a certain way and wants cited decisions and tradeoffs from commits, pull requests, issues, and design records. Don''t use for tasks that require source or remote-system changes.'
---

# How a code path really works

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Choose one branch from the phrasing before reading. A question about present behavior takes the current path trace. A question about why something was chosen takes the historical decision trail. A question that mixes both gets both reports separately, and present code never supplies past intent. This skill changes nothing: no file, VCS, credential, paid, published, deployed, or remote state. The only side effect is the chat report.

## Start from what they named

You need the specific target: path, function, module, class, symbol, configuration key, threshold, or subsystem, plus the user's full phrasing, because the phrasing sets the scope and the branch.

Pin the target down before reading further. If the name fits more than one place, ask which one they mean and wait. Never walk several candidates at once. If it fits nothing in the tree or its history, stop and say so plainly as `no-evidence`, naming exactly what you searched instead of guessing a nearby location.

## Present behavior: trace the current path

Find the entry point with structural reads that identify the primary file and its direct dependencies. Resist opening every file that looks related.

Then trace from the entry point in execution order: which functions, classes, or modules run, in what order, under what conditions, and what data moves between them. Call out every architectural seam: delegation to an external library, a system call, a process or network crossing, any I/O, plus what that seam costs the caller (latency, failure modes, hidden coupling).

Ground each key claim in a concrete file and line range. Describe the code as it exists.

For each major step, record the behaviors signatures do not advertise: implicit assumptions, edge cases handled silently, global state the step leans on, error paths that diverge from the happy path, and performance characteristics that are not obvious from the signature. A walkthrough without these is just a symbol list.

## Historical question: trace the decision record

Answer from the historical record, not from current code alone. Gather the full chronological trail before synthesizing:

1. Find the commit that introduced the target and every later commit that changed its behavior, value, or contract (`git log -S`, `git log -G`, `git log -L`, `git log --follow`, `git blame`, and merge commits).
2. Read full commit messages, linked pull request or merge request descriptions and review discussions, referenced issues, ADRs, RFCs, postmortems, benchmarks, and changelogs. Use read-only hosting CLI commands (`gh` or `glab`) only when the local commit message references a PR or issue, network access is available, and no remote fetch, unshallow, or other visible or irreversible act is needed without explicit approval first. Approval gates any remote fetch or unshallow separately from a read-only lookup.
3. Follow the timeline in order so you capture both the original rationale and any later reversal, narrowing, or workaround.

Keep three categories distinct in the answer. Cited record: what the authors actually wrote, anchored to concrete identifiers (commit SHA, PR or issue number, document path, or date), naming the decision, tradeoffs, and any data or incident behind it. Inferences: conclusions drawn from a diff, surrounding code, or timing when the authors did not state the reason directly; label every such claim explicitly as an inference. Unanswered by record: questions the trail does not settle, stated plainly as gaps with zero invented stories.

Never infer past intent from present code. Present behavior may be reported alongside the trail, labeled as present behavior, but it does not fill a historical gap.

## When the evidence runs out

Sometimes the target sits behind something you cannot see through: a binary blob, generated code with no source, an external service, a shallow clone, a squash commit with an empty body, or an unreachable ticket. Say the evidence is unavailable and end with `inconclusive` rather than reconstructing behavior or intent from names. For a historical question where the trail runs out, report whatever citations you verified, name the exact boundary where the trail stopped, and close with `inconclusive`.

## What you hand back

For present behavior, a chat report with the entry point and control flow, the data moving through it, the seams and their consequences, and the gotchas.

For a historical question, a chat report in chronological order covering the introducing decision, each subsequent turning point, cited tradeoffs and evidence, labeled inferences, and explicit gaps in the record.

Close with `done`, or with the honest terminal state: `no-evidence` when the target is not there, `inconclusive` when the evidence sits behind an opaque boundary or the trail runs out.
