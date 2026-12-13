---
name: pressure-test-this
description: "Use before building a plan, design, architecture, API or state machine, to find where it breaks: 'pressure test this', 'poke holes in this', 'what are the edge cases', 'will this hold up'. Reports only problems with a step-by-step sequence of events that breaks the design, each with the shape change that prevents it, and approves the design outright when none survive."
short_description: "Find where a plan or design breaks before it is built."
allow_implicit_invocation: true
metadata:
  when: "a plan needs testing before building"
  situation: Planning and design
---

# Pressure test this

Test a plan, design, architecture, API or state machine against the ways real
systems break, before any code is written. A problem counts only when you can
write the sequence of events that breaks it. When none survive, approve the
design; an invented problem is a failure of this skill.

## Steps

1. **Pin the target.** Name the exact plan being tested, and write the rules
   that must never be false if it is correct (a booking is paid at most once;
   a deleted account owns no sessions).
2. **Run the six checks** below. For each, trace what the design does and note
   every point where one of those rules could become false.
3. **Try to disprove each problem.** Drop it when you cannot write the
   step-by-step events that break the rule under real conditions, when
   something already in the design makes those events impossible, when it
   depends on a disaster outside the design (a bit flip, a datacenter fire),
   when it is a style preference with no broken rule, or when its example uses
   a value or call the design already rules out.
4. **Fix each survivor in the design's shape.** Replace separate flags or
   optional fields with one type whose cases are the real states; record
   success only after the work it describes is done; make a repeat of the
   same request harmless by keying it on the request's own identity; give
   each fact one owner. "Add a retry", "log a warning" or "remember to check"
   is not a fix.
5. **Report** the surviving problems or clean approval.

## The six checks

1. **Every combination of states.** List every combination of the design's
   states, options, flags and optional fields. Can a partly built value, a
   missing payload or an unexpected order produce a combination that type
   checks but cannot happen in the domain? Look for separate booleans or
   optional fields that together describe one lifecycle.
2. **Interrupted halfway.** Stop the work at each step: process killed,
   network timeout, dropped connection, the same call made twice at once.
   Is success recorded before the work finishes? Is a half-written record left
   behind? Look for multi-step writes with no single commit and retries that
   repeat a side effect.
3. **A caller who goes around the rule.** How would a client, an agent or an
   operator get the forbidden result while satisfying the types and the
   schema? Look for checks at the edge that leave raw values forgeable further
   in, and second paths (an admin route, a script, a manual step) that skip
   the rule.
4. **A dependency fails.** When something the design calls fails, slows down
   or returns malformed data, where does that failure go? Does it break
   unrelated parts? Does the error that reaches the caller still say what
   failed, or has it become a timeout, a generic error, or a business refusal
   such as "not allowed"? Look for broad catches and one error code for
   several causes.
5. **One thing grows.** Make one collection or payload 100 or 10,000 times
   larger while the rest stay small. Name what grows and how often its path
   runs (once at startup, per request, per frame). Does cost grow faster than
   the data? Look for scans inside loops, allocation on every call and queues
   with no limit.
6. **Two places hold one fact.** As the system changes, where will two parts
   disagree about the same fact? Look for hand-kept copies of generated
   output, a status read back from a display string, two schemas that must
   change together, and the same validation written on client and server.

## Report facts

Lead with what to do. Use no scores, grades, status badges, or tables of checks
that found nothing.

- **When problems survive:** state the shape change to make before building,
  the rule that breaks and what goes wrong if shipped as-is, and one short
  block per surviving problem giving what sets it off, the step-by-step
  sequence that breaks the rule and what the user sees, the current shape that
  allows it, and the required shape that makes it impossible.
- **When the design holds:** lead with "Build it as planned" and name what in
  the design held up under the six checks.
