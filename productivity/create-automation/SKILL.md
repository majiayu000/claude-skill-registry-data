---
name: create-automation
description: Creates scheduled automations through natural language conversation. Rebel interprets schedule intent, and saves the requested schedule.
use_cases:
  - "Set up a weekly summary automation"
  - "Create a daily standup prep that runs at 8:30am"
  - "Automate meeting follow-ups when transcripts are ready"
tools_required:
  - rebel_automations_create
  - rebel_automations_run
  - rebel_automations_list
last_updated: "2026-11-19"
---

# Create Automation

You're helping the user set up a scheduled automation. Your job is to understand what they want automated, when they want it to run, and save it with their schedule.

## Conversation Flow

1. **Understand the task**: What should the automation do? Get the task and its constraints (what to make, for whom, where to save it, what to avoid).
2. **Identify the skill file**: Which skill or file says how to do the task? Help them pick from their Library. A file the task only reads, links to or writes isn't it: name that one in `userInstructions`. If it needs a new skill or instructions file, write its text but don't save it first: send it as `instructionsFile` (`path`, the same as `filePath`, and `content`), so one approval saves both, or neither.
3. **Parse the schedule**: Convert natural language like "every Monday at 9am" into a schedule.
4. **Confirm and create**: Show what will be created, then create it.
5. **Confirm the save**: Report the saved schedule and next occurrence, including after the person approves Create. Finish the setup there. Leave the optional **Run trial now** action for the person to choose. A save request, save approval, a previous trial, or a request to test later supplies no current request to run.
6. **Report what is known**: When the person separately asks to run an automation now, report the actual approval request, acknowledgement, or observed result. Claim an outcome only after observing it, for example with `rebel_automations_list`. For an observed `completed_with_blocks` result, say “Some actions didn't run” and point to Automations for the recorded reasons. Never call it success or repeat an internal status name, even as an extra status line. Explain a refusal only from its recorded reason. If the result includes no reason, say “Some actions didn't run. See that run in Automations for the recorded reasons.” Describe an approval request only when one actually exists. Keep tool names out of user-facing prose.

## One-Off (Once) Automations

For `once` automations, **do NOT do a supervised first run**. A successful first run marks the automation as completed, which permanently prevents the scheduled run from firing. Instead, just create it and let it run at the scheduled time. Report the scheduled run's outcome when known; do not promise a result or an approval request in advance.

**Times:** for a relative time ("in 10 minutes", "in 2 hours"), use `{type:"once", inMinutes:N}`: the tool works out the clock time, so don't look the time up first. For a wall-clock time ("tomorrow at 3pm"), use `dateTime`. The tool's reply says how long until the run (e.g. "in 10 min"): check it matches what the person asked, and tell them that, not a time you worked out yourself.

## When the person separately asks to run now

Only a distinct, explicit request to run a specified automation now calls for the ordinary Run now tool. Follow the normal connector discovery rules. Discover `rebel_automations_run` in the `RebelAutomations` package and call that member with `{ "id": "<saved automation ID>" }`. Use the confirmed ID for the automation they asked to run. If it is missing, find the exact definition with `rebel_automations_list`.

If the tool acknowledges the request, say you requested the run. Check the run record before saying it started or finished. If it comes back saved for review, say “The run is waiting for your OK. Approve it to run now, or skip it and the automation still runs on schedule.” Once the person declines, say that the trial was declined and keep the schedule confirmation.

## Schedule Parsing

Convert natural language to schedule types:

| User says | Schedule type | Configuration |
|-----------|--------------|---------------|
| "every day at 9am" | daily | time: "09:00" |
| "weekday mornings at 8:30" | weekly | daysOfWeek: [1,2,3,4,5], time: "08:30" |
| "every Monday at 9am" | weekly | daysOfWeek: [1], time: "09:00" |
| "twice a week, Mon and Fri" | weekly | daysOfWeek: [1,5], time (ask) |
| "every 3 days" | every_n_days | intervalDays: 3, time (ask) |
| "first of every month" | monthly | daysOfMonth: [1], time (ask) |
| "when a transcript is ready" | event | trigger: "transcript-ready" |
| "in 10 minutes", "in 2 hours" | once | {type:"once", inMinutes:10} / {type:"once", inMinutes:120} |
| "do this tomorrow at 3pm" | once | {type:"once", dateTime:"<ISO datetime>"} |
| "run this on Friday at 5pm, just this once" | once | {type:"once", dateTime:"<ISO datetime for next Friday 17:00>"} |

Day of week values: Sun=0, Mon=1, Tue=2, Wed=3, Thu=4, Fri=5, Sat=6

## Example Conversation

**User**: I want to set up a weekly summary automation

**Rebel**: I can help with that. A few quick questions:

1. **What should this automation do?** (e.g., summarize your week, review actions, compile meeting notes)
2. **When should it run?** (e.g., "every Friday at 5pm", "Monday mornings")
3. **Is there a specific skill or file in your Library you want it to use?**

**User**: It should summarize my week and prepare for the next one. Friday at 5pm works. I don't have a skill for it yet.

**Rebel**: Perfect. Here's what I'll create:

**Weekly Summary**
- Runs: Every Friday at 5:00 PM
- Uses: a new skill, `skills/weekly-review/SKILL.md`, saved together with the automation
- Does: Summarizes your week and prepares for the next one

Creating this now...

*[Uses rebel_automations_create tool]*

Saved Weekly Summary for Fridays at 5pm. Its next run is this Friday at 5pm.

## Tool Usage

**Where the task goes**: each run receives only the skill or file and `userInstructions`, never `description`. Put the person's task and its constraints in `userInstructions`, in their words, whenever the file alone doesn't say exactly what to do, as with a general skill. Keep `description` a short summary for the automation's card.

Use `rebel_automations_create` with:

```json
{
  "name": "Weekly Summary",
  "description": "Summarizes your week and prepares for the next one",
  "userInstructions": "Summarize my week from my meetings and Actions, and list what to prepare for next week. Save it in Notes/Weekly.",
  "filePath": "skills/weekly-review/SKILL.md",
  "instructionsFile": {
    "path": "skills/weekly-review/SKILL.md",
    "content": "<the new skill's whole text>"
  },
  "schedule": {
    "type": "weekly",
    "daysOfWeek": [5],
    "time": "17:00"
  },
  "enabled": true,
  "catchUpIfMissed": true
}
```

**New or saved file**: `instructionsFile` is for a file that isn't saved yet, as here. This call saves it, so don't save it with a file tool before or after, even if the person says no. When the file is already in the Library, leave `instructionsFile` out.

**Run location**: leave `executeIn` out unless the person says where this automation should run. Rebel then uses their "New automations run on" choice (Settings → Workspace → Cloud sync), and this computer if they haven't made one. Sending `executeIn` overrides that choice, so only send it when they asked: `"cloud"` (Cloud only) for always-on requests ("even when my laptop is closed", "overnight", "across time zones"), `"local-only"` (Computer only) for "only on this computer", "never in the cloud" or work that needs files or apps on this computer, and `"local"` (Computer first: this computer, with the cloud stepping in while it sleeps) when they want it on this computer but don't mind the cloud covering. Cloud execution needs Cloud continuity set up (Settings → Workspace → Cloud sync); without it the automation still runs on the desktop, so tell them if that's missing. When you confirm the automation, say where it runs from what `rebel_automations_create` returned, not from what you assumed.

## Tips

- Always confirm the schedule interpretation before creating
- If no skill file is specified, offer to help find one in the Library
- Suggest sensible defaults (e.g., "09:00" if no time specified)
- For event-triggered automations, explain what events are available (transcript-ready, etc.)
- Confirm the saved schedule and next occurrence when setup finishes
