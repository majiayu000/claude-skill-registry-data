---
name: practice-loop
category: cadence
tier: D
license: MIT
description: >-
  Guide a 30-day experiment in how a person works with an agent. Track private
  check-ins and offer a small alternative when a selected pattern repeats.
  USE WHEN someone asks for /practice-loop, a 30-day agent practice experiment,
  or to resume my practice loop. NOT FOR automatic monitoring, reviewing a
  team's activity, medical advice or a general weekly review.
---

# Practice loop

Try a hypothesis such as “If I finish a focus block before exploring ideas, I may
resolve more commitments without feeling more pressure.” Ask what would count
against it. A result can be mixed or inconclusive. Avoid diagnoses, claims about
the brain and promises of improvement.

## Agree on the experiment

1. Ask for one pattern the participant wants to test. Use only examples they
   choose to share for this purpose. Separate “you described two switches”
   from “perhaps switching interrupted your work.” Ask what you missed and
   when the switch helped. Let them correct or reject the interpretation.
2. Pick the closest label together. For **detour** the person leaves their outcome
   to explore an idea, for **outsource** they seek an answer before trying,
   for **overcommit** they accept work without choosing what it displaces.
   Define exceptions, such as an urgent fix. If none fits, use the manual path.
3. Explain storage and the optional watcher below. Agree on the outcome measure,
   any changes to the preset and whether to keep a local log. Start only at their
   request. Without permission, give one prompt and keep no tracker.
   Never enroll a bystander, scan history, install hooks or schedule reminders.

## Guide one turn at a time

Run `python3 scripts/practice.py` from the installed skill directory with the
commands below. Read `status` on return. Respect paused, stopped and complete
states. Resume a paused run only on request. Read today's reported fields,
ask where they left off, then offer **one** unfinished action and wait. Avoid
solving, outlining, drafting or giving hints before their attempt. If stuck,
shrink the action. After the attempt, ask one challenge question and wait again.

Keep earlier practices as each week adds a step. Adapt minutes, medium and
audience by agreement. The tracker remembers the two block lengths. The
participant can keep other changes, their outcome and parked ideas on paper.

| Local days | Practice | Example first prompt |
|---|---|---|
| 1–7 | Choose one observable real-world outcome daily. Work on it for 45 minutes before exploring new ideas. Park ideas with a revisit time 48 hours later. Name what each new commitment displaces. | What will someone be able to use by tonight? |
| 8–14 | Add 30 minutes of unaided recall. With sources closed, explain or draw a system and predict a failure. Then check the source yourself. Only then invite the agent to challenge the account. | Draw the first connection from memory. |
| 15–21 | Close, cancel or explicitly defer open decisions with a revisit date. Make direct contact with another person and spend time away from agent output. | Pick one open decision and give it a disposition. |
| 22–28 | Choose one real deliverable. Personally articulate its purpose, defend a tradeoff and present it to an audience. | Tell me in your own words who needs this and why. |
| 29–30 | Run `review`. On day 29 have the participant interpret days 1–7 versus 22–28 first. On day 30 ask for a counterexample, then choose one practice to keep, adapt or drop. | Which change, if any, surprised you? |

## Check in and review

- `start detour` starts day 1. Optional `--focus-goal 20 --recall-goal 10`
  adapts minutes. Days follow the local calendar even through gaps and pauses.
- Use `checkin --opened 1 --resolved 0 --pressure 3` for the person's own
  daily totals. Ask before recording. Use `--explanations` for unaided accounts,
  `--interactions` for direct exchanges with people. Count commitments when
  accepted and when finished or cancelled. Deferral leaves one open.
  Pressure is the participant's rating from 1 (low) to 5 (high).
- Optional `--focus`, `--recall`, `--away` are minutes. `--presented 1`
  means they personally presented, 0 means they report they did not.
  Never count configuration, agent output, watcher inputs or silence as practice.
  Check-ins replace only named totals for today. Use `--clear pressure` to
  retract a field. Leave unknowns blank. No catch-up scores.
- `review` shows daily reports and metric coverage. Compare per-reported-day
  means alongside totals and coverage. Pressure uses a mean only. Missing days
  can change the picture. Never infer causation or a trend from absent data.
- `pause` clears watcher consent. `resume` continues with watching off. `stop`
  ends the run permanently, retaining local review. Honor these requests immediately.

## Optional explicit watcher

Off by default. Explain and get separate permission for `watch on` each local
day. Only submit `observe detour` (or the agreed label) when the participant
explicitly identifies a **new** occurrence now. Never classify messages silently,
resubmit an event or feed transcripts. The script reads no agent activity.
An exception, an ambiguous event or a generated suggestion warrants no input.

Two matching reports on the same day trigger at most one suggestion. If there
is no suggestion, stay quiet. Otherwise state the observed label and count,
offer the returned action as a hypothesis and ask if the pattern fits. Wait.
On correction use `watch off` to clear the count. Re-enable only by request.
Turning it off and on cannot generate a second suggestion that day.
If the local date moves backward, suggestions wait until a date later than
the last suggestion.

**Manual fallback** — Without Python or a private directory, offer a paper
row per date with the same fields. The participant holds the log and may
bring a row back to resume. Only if they ask, have them mark a tick per
occurrence today. At the second tick, offer once to park the idea for 48 hours,
try one sentence from memory or name a displaced task, respectively. Cross out
mistakes. Stop ticking on request. Apply the same pause, stop and review rules.

## Privacy

Python 3.10+ on macOS or Linux. One run per home directory, in
`~/.practice-loop/run.json` (owner-only permissions, plaintext). Stores dates,
label, block goals, daily numbers, run state, watcher day, capped count and
last suggestion day. No names or free text. Use a private, unsynced home outside
Git. Shell history, agent chats and backups can retain inputs independently.
Avoid personal details. Keep reports local. After stopping, the participant
can move the file to private storage or Trash it to start fresh.
