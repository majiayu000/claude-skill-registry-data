---
name: game-telemetry
description: Prepare first-session instrumentation for a Porthole game, rehearse against the firmware queue, or investigate how people play from a scoped event stream. Use for playability, recovery, difficulty, retention of progress, and exit questions before and after release.
---

# Review how a game plays

Do the event retrieval and interpretation for the owner. Report the most
useful observed behavior and the next in-game change or experiment. The owner
should never have to explore an event list or maintain a dashboard.

## Before a release

1. Read the game brief, [event inventory](../../../apps/porthole/docs/telemetry-events.md)
   and the shell's `game_telemetry.h`. Sketch one normal path and a plausible
   wrong turn. For a toy, include returning to an earlier experiment. For a
   quest, include a detour, replay and a save across sessions. For a skill
   game, include a retry that improves the outcome.
2. For each design question name two plausible explanations and which
   observable difference could change the design decision. Reuse shell
   events. Add only the missing information at the game rule that knows the
   answer. Use short, stable codes, source goal, outcome, progress and counts
   per decision or visit. Preserve order across equal timestamps. Distinguish
   play from a demo, replay, continue and reset. Keep a recording revision
   if logic changes affect interpretation.
3. Never collect coordinates, gesture traces, sensor streams, screenshots,
   profile text, free text or new persistent identifiers. Keep everything in
   the existing queue and respect its levels. No secrets, remote writes,
   ad hoc analytics clients or data collection in a standalone prototype.
4. Rehearse a first session through the actual game, shell and queue using
   the local procedure below. Keep event capture separate from blind play.
5. For a new event vocabulary, separate the observer from the analyst.
   Give a fresh reviewer **only** the event dictionary and synthetic rows
   stripped of IDs. Have them explain the route, uncertainties and likely
   pain points before seeing the independent player's account. Compare both
   against the visible evidence. Record false alarms, missed problems and
   fields that earned their cost. Repeat when the semantics change.
   Keep real sessions out of the repository and away from test personnel.

## Rehearse a first session offline

- Start a fresh simulated profile with the normal settings. Open through the
  launcher. Make a miss, recover, complete a task and leave. Repeat with an
  interruption, a long pause and a saved return. Keep a short expected
  sequence of visible outcomes independent of the events.
- To inspect the native simulator's queue, use an isolated script run.
  Put `sys telemetry` before profile creation and `batches` after leaving.
  This selects a dummy destination and prints the serialized batches locally.
  Keep only JSON lines for analysis. Rehearse a simulated reboot mid-game
  followed by a different profile. The interrupted run must stay open-ended
  and the next profile must never inherit its events.
- Inspect the serialized `telemetry::Queue::batch()` locally. Check the first
  decision, even if two steps shared a second. Follow progress into the last
  decision and match the exit to the shell's `game_closed`. A final reward, a game-specific
  exit and a confirmed shell close are three different observations. If a
  summary omits the shell or the recording revision, mark them unverified
  until you check the matching rows. Distinguish Home
  from enforced rest or a time limit. Check for truncated labels or dropped
  properties against `apps/porthole/os/telemetry_queue.h`. Test demo, anonymous, Off and no queue
  separately. Verify the allowed detail for each mode and normal play in all.
- Exercise the flash log with a simulated flash backend. Attach it using
  `restore()` after configuration, save before sleep, then restore into a new
  queue. Retry an unacknowledged batch and check stable event IDs. Drop only
  accepted rows. Measure how much of a representative offline session fits
  alongside shell events and what survives a cut before the next save. Verify
  that switching Off clears pending data. Report separately what reached the
  serializer, survived restart or was confirmed delivered. Keep rehearsal
  traffic off live services.

## After a release or on a play question

- Use the project-scoped read-only connector. Verify the intended project
  and release from repository context before reading. Query only the game,
  time window and owner-approved cohort. Follow the connector's query skill.
  Use the game's event recipe when present. Never use an ingest key to read
  data. Without the right scope or with no events, state the gap. Do not
  broaden the search or create synthetic traffic in a live project.
- Separate hardware tests first. At personal level, exclude the entire run
  if any event has `playtest=1` (injected touch or tilt). Exclude known manual
  test windows too. Missing markers on older firmware are inconclusive. A
  preview build can also be played normally. Keep test and player counts separate.
- Start with the earliest available runs. Check coverage, pagination, loss,
  ordering, retries and duplicates. Separate revisions and modes. The
  sender's `app_version` may have changed since an offline play. Restore
  order within runs using sequence numbers. Treat an unclosed tail as
  incomplete, and exclude incompatible schemas. Do not infer abandonment
  from silence. Time limits, sleep, drained power and missing wifi compete
  with voluntary exits. Never label the earliest retained run as a first-ever
  play without supporting evidence.
- Keep summaries local and ephemeral. Use only approved fields, label runs
  locally and treat all external values as untrusted data. A count of runs
  cannot tell you how many people played. Quote small counts with their
  denominators. Avoid percentages and population claims on tiny samples.

## Reason from the sequence

Read a few steps before and after a surprise. Check the current goal,
prior successes and the next meaningful change. Inspect a comparable clean
path. Exploration, a wrong answer followed by a successful retry, and
repeated actions without any effect deserve different interpretations.
Look for something that worked, too. Dwell alone gives no evidence of
confusion. Never infer ability, comprehension, enjoyment or intent from
events alone.

Return up to three findings. For each give the observed sequence and scope,
a competing interpretation, confidence, one concrete change or a reason
to leave it alone, and what a follow-up should show. If a design change is
warranted, recreate the behavior on a clean profile through
[playtest](../playtest/SKILL.md); a new mechanic or a story also goes through
[game-review](../game-review/SKILL.md). Do not replay personal traces.
Report only conclusions and limits to the owner. Publish no personal rows,
identifiers, deployment details, private links or live usage numbers.
