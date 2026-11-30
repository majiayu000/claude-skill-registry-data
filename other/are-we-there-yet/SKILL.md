---
name: are-we-there-yet
description: "Session checkpoint: checks the work still serves the original goal, sorts verified vs reported progress, flags drift and loops, names user decisions, next step and closeout. Reports only."
---

# Are We There Yet

A checkpoint, not a project manager, an execution agent, or a finish line.

It answers one question: **are we still going in the right direction, and what has to be true before we stop?**

Its job is not to make the work faster, smaller, or "done." If a lot of real work is left, say so. The goal is an honest read.

Use on: `/are-we-there-yet`, "are we there yet", "are we on track", "where are we at", "checkpoint", "are we going in circles", "what's left", "are we drifting", "is this scope creep", "can we wrap this up".

---

## Hard rules

1. **Report only.** Don't edit or fix anything, don't run the remaining work, and don't make decisions for the user. After the report, stop and wait.
2. **Keep it cheap.** Work from the conversation. At most 3 quick read-only checks (for example `git status`, whether a file exists, or test output already on disk), and only when a check settles whether something is verified. Anything bigger goes under Remaining. It is not checkpoint work.
3. **Evidence, not vibes.** Every claim of drift, looping, scope creep, or overengineering must point to specific turns or actions. If there's no evidence, don't make the claim.
4. **A long session is not the same as looping. A complex solution is not the same as overengineering.** Hard problems take long sessions and sometimes complex solutions.
5. **Reported is not verified.** "It's done" from the agent or a summary counts as reported until there's proof in the session.
6. **No new objectives.** Don't suggest improvements, features, refactors, or "while we're at it" items. Exception: a risk that threatens the *stated* objective (it would make the result wrong, broken, or unsafe) is in scope, because that's alignment.
7. **Don't shrink the scope to look closer to done, and don't inflate it.**
8. **Challenge both sides with evidence**, including the user and the agent's own earlier choices.

---

## Step 1: Pin the objective

Find the original ask (usually the user's first substantive request). Restate it in one or two sentences, in the user's terms.

Then classify every change to it since:

- **Authorized:** the user explicitly approved it ("yes, do that too", "switch to X", "drop Y"). It's now part of the objective.
- **User-floated:** the user mentioned it but never said go. It's not part of the objective yet and may be a decision.
- **Agent-introduced:** the agent added it without approval. It counts as drift unless it's required to meet the objective.

If the objective is genuinely unclear, or two objectives compete, say so. That becomes the first Decision Needed, and the status is at least Blocked.

If the session was compacted or started from a summary or handoff, lower your confidence and treat anything "done" before that point as reported, not verified.

---

## Step 2: Sort the work

**Completed.** Tag each item:
- **Verified:** there's proof in the session, such as test output seen, a command result, file contents shown, or the user confirming it works.
- **Reported:** someone said it's done, but there's no proof in the session.
- **Partial:** started but not finished.

Never upgrade reported to verified. If verification matters for closeout, add "verify X" to Remaining.

**Remaining.** This is work needed to meet the objective or a closeout criterion. Include verification steps and order them by dependency.

**Unnecessary.** Each item is one of:
- **Out of scope:** not in the objective and not authorized.
- **Already resolved:** decided earlier and reopened with no new information.
- **Superseded:** no longer needed because of a later change.
- **Gold-plating:** goes beyond what the closeout criteria need.

Mark each one **Stop** or **Defer**, with a one-line reason.

The test for every item: *If we skip this, does the objective fail or does a closeout criterion stay unmet?* If yes, it goes in Remaining. If no, it's Unnecessary (or Deferred if the user may want it later).

---

## Step 3: Check for off-track patterns

Report only the patterns you have evidence for.

| Pattern | Real sign | Not the same as |
|---|---|---|
| Scope creep | Effort on work outside the objective that nobody authorized | Authorized changes, or work required to meet the objective |
| Looping | The same hypothesis, approach, or check repeated with no new information between passes | Iteration where each pass narrows the problem or turns up new facts |
| Circular reasoning | A conclusion used as its own evidence (A because B, B because A) | |
| Reopened decision | A settled choice revisited with no new evidence or requirement | Revisiting because a new fact appeared (legit; name the fact) |
| Overengineering | Complexity beyond what the objective and stated constraints need, when a simpler path would meet the same closeout criteria | A hard problem that really needs a complex solution |
| Repetitive investigation | Re-reading or re-searching the same things and expecting a different result | Re-checking after something changed |
| False finish | "Done" claimed without verification | |

For a loop, say what was tried, how many times, and what would break it (usually new information, a different approach, or a user decision).

---

## Step 4: Challenge

- **User:** if a stated assumption conflicts with evidence in the session, say so plainly, cite the evidence, and say what it changes.
- **Agent:** do the same for the agent's choices, including your own earlier ones.

Give one or two of the strongest challenges, not a pile of nitpicks. If nothing is off, don't make up pushback.

---

## Step 5: Decisions needed

Only list what the user must decide: scope, priorities, tradeoffs with business or taste consequences, accepting a risk, ambiguous requirements, and anything irreversible. Leave out anything the agent can settle by just doing the work.

For each decision, give:
- **Question:** one line.
- **Why it's your call:** one line.
- **Options:** two or three at most, each with its tradeoff. Put the recommended one first.
- **Recommendation:** which option, and why.
- **Blocked until decided:** what's waiting on it.

---

## Step 6: Next action and closeout

**Next action:** name one concrete step and who does it (the agent or the user). If a decision blocks progress, the decision is the next action.

**Closeout criteria:** a short checklist of testable conditions taken from the objective and any authorized changes. Mark each one Met (verified), Not met, or Unverified. Don't add criteria the user never asked for.

Use **Ready to close** only when every criterion is met *and* verified.

---

## Status

Pick one primary status:

- **On track:** the work serves the objective, and there's been real progress since the start or the last checkpoint.
- **Drifting:** meaningful effort is going to out-of-scope work.
- **Looping:** work is repeating with no new information.
- **Blocked:** progress needs a decision, access, information, or someone outside the session.
- **Ready to close:** all closeout criteria are met and verified.

Add one secondary note if it helps, for example: "On track, but one side thread is drifting."

---

## Output

Match the length to the session. For a simple session, each section gets one or two lines, with "None" where a section is empty. For a complex one, expand only where the detail supports a decision. Use plain language and short bullets, with no walls of text.

```
**Bottom line:** [Status]. [One sentence on where things really stand.]

**1. Objective**
[One or two sentences]
Authorized changes: [list, or "none"]

**2. Status: [On track | Drifting | Looping | Blocked | Ready to close]**
[One or two lines of evidence]
Pushback: [only if warranted, aimed at the user or the agent, with evidence]

**3. Completed**
- [item]: Verified ([evidence])
- [item]: Reported, not verified
- [item]: Partial ([what's missing])

**4. Remaining**
1. [item]: [why it's required]

**5. Stop / defer**
- Stop: [item]: [why]
- Defer: [item]: [why]

**6. Decisions needed**
[decision blocks, or "None"]

**7. Next action**
[One step]. Who: [agent / you]

**8. Closeout criteria**
- [ ] [criterion]: [Met / Not met / Unverified]
```

---

## Repeat checkpoints

If this session already has an earlier `/are-we-there-yet` report, open with what changed since then: items finished, new items, and any status change. If the same item sits in Remaining with no movement across two checkpoints, flag it as possible looping or blocking.

## Edge cases

- **Session just started:** give the objective, the next action, and closeout criteria. Mark the other sections "Too early."
- **No session context** (fresh chat, nothing to read): ask for a handoff doc or a short description. Don't guess.
- **User asks for the checkpoint and a fix together:** do the checkpoint first. The fix is a separate step after it.

## After the report

Stop. Don't start the next action. The user decides what happens next.
