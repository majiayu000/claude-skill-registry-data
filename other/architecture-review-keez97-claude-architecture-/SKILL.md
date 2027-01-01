---
name: architecture-review
description: >
  Review the architecture of an existing codebase, or of a proposed design,
  against what that system actually needs. Finds structural problems
  (boundaries and coupling, data ownership, failure handling, fit to scale and
  team) backed by evidence from the code and git history, checks every finding
  before reporting it, and builds a per-project principles file from Claude
  memory, the repo itself and a few targeted questions. Use this whenever the
  user asks for an architecture review or audit, asks whether a codebase or
  design is well structured, will scale, is over-engineered or how it should be
  reorganised, or shares a design doc or plan and wants an architectural
  opinion. Works for any stack: backend, frontend, infrastructure-as-code,
  multi-service. Not for line-level bug hunting or security scanning (use code
  review or security review), and not for only documenting a system (use
  describe-design).
---

# Architecture review

An architecture review answers one question: is this system's structure fit
for what the system has to do? "What it has to do" differs per project, so a
review that applies generic best practice produces generic advice. This skill
works the other way round. It first establishes what matters for this project,
then looks for places where the structure works against that, and reports only
what survives a deliberate attempt to refute it.

Three rules shape everything below.

- **Evidence or it isn't a finding.** Every claim points at code, configuration
  or git history the reader can open. Numbers appear only when measured or
  computed (a query count derived from a loop, a co-change count from the
  script). Never estimate latency, throughput, cost or user counts from reading
  code; an invented number makes the whole report untrustworthy.
- **Every recommendation comes with a path from here.** Give the first step,
  and make sure the system works after each step. A target state with no route
  to it is not actionable.
- **Proportionate.** The cost of a recommendation has to be justified by a
  named driver or principle of this project. If it can't be, it belongs under
  "Deliberately not recommending".

## What is in scope

Structure: how the system is divided, what depends on what, who owns which
data, what happens when parts fail, how it is deployed and changed, and whether
all of that is proportionate to the project's needs.

Individual bugs, security holes and style problems are out of scope unless they
are symptoms of a structural cause. When you notice a serious one in passing,
give it one line under "Noticed in passing" and move on. Code review and
security review tools cover those better, and a report that mixes the two
buries the structural findings.

## The stages

1. Scope and depth
2. Map
3. Principles
4. Evaluate
5. Verify
6. Report

The only file this skill writes into the repo is the principles file. Keep
any other working files (the map, reviewer notes) in a scratch directory
outside the repo, or don't write them at all.

### 1. Scope and depth

Settle what is being reviewed: the whole repo, one subsystem, or a proposed
design (a document, plan or diff with little or no code yet).

Then measure it, because how to work depends on how much there is to read.
The history script reports the amount of source along with the change
history used in the next stage:

```bash
python3 <this-skill-dir>/scripts/git_evidence.py <repo>
```

Pick a depth and say which you picked:

- **Read it all**: up to roughly 15,000 lines of source, one subsystem, or a
  design document. One reviewer can hold this much, so read every source file
  in every component and work through the four lenses yourself. Don't sample
  by file name. At this size the problem that matters is often in the part
  that looked routine, and the part you skip is the part you will get wrong.
- **Parallel**: anything larger. Run the four lenses as parallel subagents and
  verify with separate subagents. If subagents are not available, run the
  lenses one after another yourself.

The parallel form costs several times more, so use it because the codebase is
too large for one careful read, not by default. If the user asks for a quick
look or a deep one, that overrides size; say what a quick look left out.

### 2. Map

You can't judge a structure you haven't laid out. If the repo has a current
architecture document (for example `docs/architecture/ARCHITECTURE.md`), check
it against the code and reuse it. Otherwise build a working map. If the
describe-design skill is available, follow it. The minimum the review needs:

- the components (deployable units, and the main modules inside each)
- which component depends on which, from actual imports and calls
- every data store, and which component writes to it
- external systems and how they are called
- entry points, and two or three critical flows traced end to end

Then read the change history from the script's output. It reports hotspots
(large files that change often), large files nobody touches, files and modules
that keep changing together, and how many modules a typical commit touches.
Add `--json <file>` to get the full tables for handing to subagents. If it
reports insufficient history, carry on without it and say so in the report.
Co-change is a lead to investigate, never a finding on its own: two files can
change together for good reasons.

For a design review there is no code to map. Restate the proposed structure in
the same terms (components, dependencies, data ownership, flows) and list what
the design leaves unspecified.

### 3. Principles

The review judges against the project's own drivers and principles, kept in a
file in the repo so that teammates see them and later reviews reuse them.
The path is always `docs/architecture/principles.md`. Teammates and later
reviews find the file by its path, so a file saved under a different name in
each review is never read again. The one exception is a principles file an
earlier review already left somewhere else under `docs/`: search for one
before creating a new file, and keep using it if it is there.

**If the file exists**, read it. Spot-check that the inferred entries still
match the code, and ask only about what has changed.

**If it does not**, build it from three sources:

| Source | Gives | Label |
|---|---|---|
| Claude memory, `CLAUDE.md` files, decision records, existing docs | what people have said they want | stated |
| Code and git history | what the project actually does | inferred, with the evidence |
| The user | what neither of the above can settle | confirmed |

From code and history, look for revealed preferences: the dominant pattern (if
17 of 20 handlers go through a repository class, that is an implicit rule),
the direction of travel (two patterns side by side usually means a migration),
decisions already made (something removed is something not to reintroduce),
and pain (code that keeps being reverted or rewritten). Treat these as
hypotheses until the user confirms them.

Memory is personal and the principles file is shared. Carry over only
architecture preferences that bear on this project, rephrased as principles.
Never paste raw memory into the file. If personal preference and the project's
file disagree, say so and let the user decide.

**Asking questions.** Ask after mapping, because good questions need evidence.
A question is worth asking only if it passes all of these:

- It cannot be answered by reading the repo or memory. Never ask what stack is
  in use, or anything else a search would settle.
- The answer would change how some finding is ranked or judged. If it
  wouldn't, drop the question.
- It is concrete and grounded in this code, not abstract. Not "do you value
  simplicity?" but "checkout calls inventory synchronously; when inventory is
  down, should checkout fail, or accept the order and reconcile later?"

The best questions come from contradictions (a stated rule that most of the
code breaks: is it still the goal?), from two patterns coexisting (which one
is the target?), and from things that live only in someone's head where a
specific part of the code depends on the answer (is this module due to be
replaced, is a second writer to this table planned).

Ask three to five at most, multiple choice where possible, using a structured
question tool if one is available. Each question asks for one decision. If a
question needs "and", or a list of sub-questions under it, it is several
questions: keep the one whose answer moves a finding furthest and assume the
rest. Don't close with a catch-all ("what's coming next year?", "anything
off-limits?"). It can be put to any project unchanged, which is the sign that
it isn't grounded in this one.

With each question, state the assumption you will use if it goes unanswered.
If nobody is there to answer, proceed on those assumptions and list them at
the top of the report.

**Write the file** in the shape below with the file-writing tool, tell the
user where it is, and don't commit it unless asked.

Write it even when nobody was available to confirm anything. Label the
entries inferred or assumed and put the unanswered questions under "Open
questions". An unconfirmed file is what lets the next person correct it,
and skipping it throws away the work of this stage. Leave it out only when
the user asked for no files, or when there is no repository to put it in. If
the write fails, say so and put the file's content in the report so the user
can save it.

```markdown
# Architecture principles: <project>

Maintained by architecture-review. Edit freely; later reviews read this first.

## Context
What the system is for, who uses it, rough scale, team size. Two or three lines.

## Drivers (most important first)
1. Payments are never lost or duplicated. (confirmed by user, 2026-01-12)

## Principles
- Handlers stay thin; data access goes through repository classes.
  Source: confirmed by user 2026-01-12; seen in 17 of 20 handlers.

## Accepted trade-offs
- One shared database for all modules. Revisit when a second team owns part
  of the code. Source: user dismissed a finding, 2026-01-12.

## Not worth reviewing
- `legacy/billing/`, being replaced.

## Open questions
- Is the move from inline queries to repositories still planned? (assumed yes)
```

### 4. Evaluate

Look at the system through four lenses. Each has a brief in
`references/lenses/` that says what to answer and what evidence to collect.

| Lens | Brief | Asks |
|---|---|---|
| Boundaries and dependencies | `boundaries.md` | Is the system divided where it changes? |
| Data and state | `data.md` | Does every piece of data have one owner, and do multi-step writes hold together? |
| Failure and operations | `failure-ops.md` | What happens when a part fails, and can the system be deployed, rolled back and observed? |
| Fit and evolution | `fit.md` | Is the structure proportionate, and what do likely changes cost? |

In a single pass, read each brief as you reach it. In parallel mode, give each
reviewer subagent the scope, the map, the principles file, the git evidence,
and the path of its own lens brief. Subagents do not see this skill, so the
prompt must carry what they need, including the finding format below and the
three rules.

Most of what a parallel review costs is reviewers reading: every step a
subagent takes re-reads everything it has gathered so far, so opening files
one at a time is the expensive way to read a large codebase. Ask each
reviewer to plan from the map which files it needs and open them several at a
time, and to return its findings without a narrative of how it got there.

Whichever way you work, cover every component in the map under every lens
that applies to it. A frontend, an infrastructure folder or a worker is as
much part of the architecture as the main service, and a component nobody
opened cannot be reported as fine. In parallel mode, say this in each
reviewer's prompt and list the components.

Each lens returns candidate findings in the finding format, ranked, five at
most. "Nothing significant under this lens" is a valid and useful result.

When a claim depends on something that changes over time (framework behaviour,
deprecations, cloud pricing, tool defaults), check the version the project
actually uses and current documentation. Don't rely on recall for these.

### 5. Verify

Reviewers find what they look for, so every candidate finding gets a second
look whose job is to refute it. The brief is `references/verify.md`.

In parallel mode, first merge candidates from different lenses that describe
the same problem and set aside those that would not make the report. Then
hand the rest to fresh subagents with that brief and the principles file, but
not the reviewers' reasoning. Two verifiers are enough for most reviews:
group the candidates by the part of the code they touch, so that each
verifier reads its area once. In a single pass, do it yourself as a separate
step: reopen every cited location and work through the brief.

Each finding comes back confirmed, narrowed to what the evidence supports, or
rejected with a reason. Drop the rejected ones. A wrong finding costs the user
more than a missing one, because they spend time disproving it and then trust
the rest less.

### 6. Report

Merge findings that share a root cause into one. Rank by how much the problem
hurts a top driver and how confident you are, weighed against the cost of the
change. A problem in a hotspot outranks the same problem in code nobody
touches. Three to seven findings is typical; fewer is fine.

Present the report in the conversation, and offer to save it if the user
wants a file.

Match the report to what was reviewed. The template below is for a codebase.
For a design document, or a quick look at one subsystem, use a shorter form:

- the verdict, including a plain answer to the decision the reader faces
  (go ahead, go ahead with a named smaller version, or don't)
- each finding as a short paragraph: what the document says, what goes wrong,
  what to do instead
- what in the proposal is right and should be kept
- what it leaves unspecified, and the assumptions you made

A review much longer than the document it reviews is not being read. A
one-page proposal gets about a page.

```markdown
# Architecture review: <scope>

## Verdict
Two to four sentences. Is the structure fit for its drivers, and what is the
one thing that matters most?

## Basis
The drivers and principles applied, with where each came from. Assumptions
made where questions went unanswered. Whether git evidence was available.

## Findings
(one block per finding, most important first)

## Suggested order
Which to do first and why, including which findings unblock others.

## Deliberately not recommending
Things that look wrong by the book but are right, or cheap enough, for this
project. One line each with the reason.

## Worth preserving
Specific structures that work well, so that later changes don't break them.

## Noticed in passing
Serious bugs or security problems seen on the way. One line each.

## Not covered
What the repo cannot show (the running system, other repositories) and what
the user excluded. Not a place for components that were skipped.
```

### Finding format

```
F2 · Order placement can leave paid-but-unrecorded orders     confidence: high
Evidence        orders/service.py:88-131 charges the card, then writes the
                order in a separate transaction; no idempotency key.
Why it matters  Driver 1 (payments are never lost). If the write fails after
                the charge, the customer is charged and no order exists.
Recommendation  Write the order as pending first, charge with the order id as
                idempotency key, confirm on the provider's webhook. First step:
                add the pending status and write before charging.
Cost / risk     About three files and one migration. Touches checkout.
Not verified    Whether webhooks are handled outside this repo.
```

- Title the finding by its consequence, not by a pattern name. "Orders can be
  lost" tells the reader why to care; "missing saga" doesn't.
- Cite files by their path from the repo root so they can be opened. A bare
  file name or a commit hash supports a claim but doesn't locate it.
- Keep the evidence to the few facts that carry the finding, usually three to
  five lines. Everything else the reviewers collected stays in your notes;
  length is a cost the reader pays.
- Recommend; don't hand the decision back. "Consider merging the services" and
  "decide whether to merge" return the judgment to the person who asked for
  yours. Say what you would do given the drivers as you understand them, and
  name the fact that would change your answer. When a stated principle and
  the code disagree, say which of the two should give way.
- "Why it matters" names a driver or principle from the file and a concrete
  scenario. If you can't name one, the finding probably isn't proportionate.
- Express cost as what has to change and what could break. Don't give time
  estimates; they depend on who does the work.
- Don't score the architecture. A number adds no information the findings
  don't already carry, and invites argument about the number.

## After the report

When the user dismisses a finding as intentional, add it to "Accepted
trade-offs" in the principles file with the reason, so it is not raised again.
When they correct a driver or principle, update the file.

If they want findings fixed, hand over to the architecture-workflow skill if
it is available. Otherwise plan the changes finding by finding, keeping the
system working after each.
