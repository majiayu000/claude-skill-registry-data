---
name: onboarding-discovery
description: "Combined onboarding workflow: populates memory, generates personalized use cases, and seeds Actions with immediate tasks - all from a single data crawl. For onboarding use only (non-interactive), plus the interactive Conversation 2, What I learned about you, started when the plan is agreed."
last_updated: 2026-12-12
agent_type: main_agent
---

# Onboarding Discovery

Single-pass discovery workflow for new users. Crawls connected tools once and produces three outputs:
1. **Memory files** - People directories, topics, and sources
2. **Use cases** - 3 personalized workflows saved to the library
3. **Action items** - Immediate tasks discovered across the Eisenhower grid

This skill is optimized for **onboarding only** - it runs non-interactively with hardcoded defaults. For interactive memory population, use [space-memory-populate](../space-memory-populate/SKILL.md).


## See also

- [space-memory-populate](../space-memory-populate/SKILL.md) - Interactive version with Phase 2 deep dive
- [rebel-os-use-case-finder](../../operations/rebel-os-use-case-finder/SKILL.md) - Standalone use case discovery (reference for quality criteria)
- [source-capture](../../memory/source-capture/SKILL.md) - Meeting/thread capture format
- [memory-update](../../memory/memory-update/SKILL.md) - README vs topics guidelines


## What this does

**Single crawl, multiple outputs:**

| Output | Destination | What's Created |
|--------|-------------|----------------|
| Memory | `Chief-of-Staff/memory/` | People directory, 2-3 topics, recent meeting sources |
| Use cases | Use case library | 3 personalized workflows (saved via `rebel_usecases_add`) |
| Actions | Actions panel | Qualifying items filed using the person’s Actions guidance |
| Identity | Settings | User's first name and email (saved via `rebel_user_identity_set`) |

**Constraints (non-negotiable for onboarding):**
- Target: Chief-of-Staff space only
- Time range: Last three days only (no future calendar window)
- Non-interactive; writes still follow the existing bands and approvals
- Phase 1 only (no deep dive offer)
- Speed over completeness


## Process

### 1) Identify connected MCPs

The launch message names the allowed providers and services, for example Gmail, Google Calendar, Outlook Mail, Outlook Calendar and Slack. Read **only those named providers/services**, and only accounts with readable access. Never broaden a category such as email to another provider, or open other linked tools. Do not discover additional providers for this crawl.

Email or calendar must be readable to start this crawl; Slack alone is opened only when a piece of work needs it. If no allowed provider is readable, or every read fails/returns nothing useful, save no invented identity, memory, use cases or Actions. Report that nothing was readable and go to step 7. Fewer than three evidenced use cases is fine: save only what the read supports.

### 2) Launch parallel subagents for data gathering

Launch up to 3 subagents simultaneously for the most valuable connected tools.

**Email subagent prompt:**
```
Scan last 3 days of email. Return JSON:
{
  "user_identity": { "first_name": string|null, "email": string|null },
  "active_threads": [{ "subject", "participants", "summary", "needs_response": bool, "urgency": "high"|"medium"|"low", "importance": "high"|"medium"|"low" }],
  "key_people": [{ "name", "email", "role_guess", "interaction_count" }],
  "potential_tasks": [{ "title", "description", "source_subject", "urgency": "high"|"medium"|"low", "importance": "high"|"medium"|"low" }]
}
Extract user's name/email from sent mail "From" field or signature.
Focus on threads with external participants or requiring action.
Classify importance: involves key relationships, revenue, strategy, or direct reports = high.
Classify urgency: needs action within 48 hours = high.
```

**Calendar subagent prompt:**
```
Scan only the last 3 days of the named calendar provider; no future events. Return JSON:
{
  "recent_meetings": [{ "title", "date", "attendees", "has_transcript": bool }],
  "recurring_patterns": [{ "name", "frequency", "typical_attendees" }]
}
Extract only what the recent events establish; do not fetch a future window.
```

**Slack subagent prompt:**
```
Scan only last 3 days of activity from the named Slack provider. Return JSON:
{
  "team_directory": [{ "name", "email", "title", "department" }],
  "active_channels": [{ "name", "purpose", "recent_topics" }],
  "mentions_needing_response": [{ "channel", "from", "summary", "timestamp", "urgency": "high"|"medium"|"low" }]
}
Derive people only from that activity. Focus on DMs and mentions; no full directory crawl.
```


### 3) Process results and extract user identity

Merge subagent results. Extract user's first name and email from:
- Email "From" field (highest confidence)
- Email signature
- Calendar owner
- Slack profile

Validate: name 2-30 chars, starts with letter, not a placeholder like "null" or "user".

**Save identity immediately:**
```
rebel_user_identity_set({
  firstName: "Alex",
  email: "alex@example.com"
})
```


### 4) Write memory files

**People directory** (`memory/topics/Internal-Team-Directory.md`):
```markdown
---
description: "Team members from Slack and email interactions"
last_updated: YYYY-MM-DD
---

# Internal Team Directory

| Name | Email | Role | Department |
|------|-------|------|------------|
| ... from Slack + email data ... |
```

**Topics** (2-3 max, only if clear patterns):
- Active projects mentioned in multiple sources
- Key clients/customers with recent interaction

**Sources** (recent meetings only):
- Use [source-capture](../../memory/source-capture/SKILL.md) format
- Only meetings from last 3 days with transcripts


### 5) Generate and save use cases

From readable evidence, identify up to 3 high-impact personalized use cases. With no useful data, save none.

**Quality criteria** (from [rebel-os-use-case-finder](../../operations/rebel-os-use-case-finder/SKILL.md)):
- Title: Clear, action-oriented (5-8 words)
- Description: Uses "like" before 2-3 specific examples (companies, people, projects)
- Prompt: Full executable prompt
- Must feel personally crafted, not generic

**Save to library:**
```
rebel_usecases_add({
  useCases: [
    { title: "...", description: "...", prompt: "...", icon: "📋", qualityRating: 90 },
    { title: "...", description: "...", prompt: "...", icon: "📅", qualityRating: 90 },
    { title: "...", description: "...", prompt: "...", icon: "✉️", qualityRating: 90 }
  ]
})
```

If `rebel_usecases_add` unavailable, output JSON for manual saving.


### 6) Seed Actions across all quadrants

Read the built-in and personal Actions guidance with `rebel_actions_guidance_get`. Use the person’s guidance to decide what to file from potential_tasks, active_threads, mentions and recent meetings. Aim for up to 12 items, and leave the Inbox empty when nothing qualifies. Use the priorities below for Actions. For an item the guidance asks to suggest, call `rebel_inbox_propose` with source automationId "onboarding-discovery" and its evidence reference. For updates, use `rebel_inbox_add` with kind "update".

**Do Now** (urgent=true, important=true):
- Email requiring response today from key stakeholder
- Follow-up from a recent meeting with an explicit deadline
- Explicit request with tight deadline

**Schedule** (urgent=false, important=true):
- Strategic thread to engage with this week
- Follow-up from a recent external meeting needing thought
- Important project update to review and respond to
- Relationship-building outreach to prioritize

**Delegate** (urgent=true, important=false):
- Request that could be forwarded to a team member
- Scheduling/logistics that needs handling but not by user directly
- FYI that needs acknowledgment but not deep engagement

**Consider** (urgent=false, important=false):
- Interesting thread to follow when time permits
- Newsletter or industry update worth reviewing
- Low-priority request that can wait

**Classification heuristics:**
- **Important** = involves key relationships, revenue, strategy, or direct reports
- **Urgent** = needs action within 48 hours

**Save each item:**
```
rebel_inbox_add({
  title: "Prep for Acme Corp sync on Thursday",
  text: "External meeting with Sarah (VP Eng) in 3 days. Review recent email thread about integration timeline.",
  urgent: false,
  important: true,
  source: "Onboarding Discovery",
  actions: [{ type: "execute" }]
})
```

**Balance guidance:**
- Aim for 2-3 items per quadrant (8-12 total)
- Don't force items - if only 5 things matter, only add 5
- Better to have fewer well-classified items than many poorly-classified ones


## Important

- Launch subagents in parallel (except Slack - sequence due to rate limits)
- Never ask coaching questions; honour any approval required by the bands
- Speed over completeness - 2-3 minutes target
- Only write to Chief-of-Staff space
- If a tool fails, continue with others
- Extract user identity from email first (most reliable)
- Use cases must feel personalized (specific names, not generic)
- Action items should span all four quadrants, not just one
- Always call `rebel_user_identity_set` if name/email discovered
- Call `rebel_usecases_add` only for evidenced use cases; never fill a quota
- Always call `rebel_inbox_add` for each discovered task (5-12 items typical)


## Conversation 2: What I learned about you

Rebel starts this conversation beside Getting started when the person agrees their plan. Unlike the steps above, it is interactive: the person reads it and replies, and the steps and Important list above do not apply here. Speak in plain words, cite no file, field, tool or these instructions, and honour any approval the bands require.

1. **Read first, then write one message that opens with Rebel's note.** The conversation shows only a turn's last message in full, so make every read of steps 2, 3 and 5 before writing a word: no note, line or heading before or between them. Then write the turn's one message, and begin it with this line, on its own and in plain text, then a blank line: Started by Rebel from Getting started · <today's date, as day and month>. For example: Started by Rebel from Getting started · 28 November. Write it once, in the first message only.
2. **Read the agreed plan.** Read `Chief-of-Staff/README.md` and its `onboarding_plan` frontmatter: the month's goal, this week's experiment, the steps. Everything below is about that plan.
3. **Read a little further back.** Only in the providers the opening message names, and never any other: email and Slack from the last 7 days, the calendar from the last 4 weeks, and two searches on the plan's topics, each within the dates of the kind it searches (an email search covers the last 7 days only). Skip what memory already holds from the first read. Read in the background of this conversation, without asking first; if the person asks you to stop or read less, stop at once and use what you have. When the opening message says to read nothing, read nothing, say in one line why, as the opening message says (nothing is linked, or only Slack is, and you open it only when a piece of work needs it), and go straight to the next step.
4. Say in one or two lines what you read and how far back for each kind (for example "the last week of your email and Slack, and four weeks of your calendar"), then what stood out, in a line or two; the full picture is the view of step 5, drawn in this same turn.
5. **What I think I know.** Draw this view in the first turn, before any card. Among that turn's first reads, and only then, list `Chief-of-Staff/memory/topics/` and read each file in it, since what Rebel remembers is what the person can correct or forget there. Then show what you learned about the person with `rebel_canvas_view`: one view titled "What I think I know", with outline sections such as their work, the people they work with and how they like to work. Each item is one short fact, and its note says where it came from: "Seen in your email", "Seen in your calendar", "Seen in Slack", "From your plan", "From your work" (only for a file the person gave you directly, such as one dropped into the reply box), or "Guessed from …" when you inferred it rather than read it. "You told me" is only for the person's own words; an item from an email or the calendar says so. The person is never one of the people they work with: whatever names them (a directory line, an email thread or a meeting they are on), under any name or address of theirs, never becomes an item in that section, though a fact about their own work or habits may go in the section it fits. An item taken from one line of a memory file also gives `memory`: that file's path and the line's number, as your Read showed them in this turn, and Rebel ties the item to that line; draw what memory holds as items from its lines, never one item summing up a whole file (a customer's topic file, say), since only a line can be corrected or forgotten. Draw each fact once, as one item, even when two sources say it. Every item has a short id of your own. If any read is still running, say in the view's subtitle that it is partial and what is still being read. A source counts as read once any read of it worked in this turn, a retry after a refused or failed call included; say that a source could not be read, in the view, a note, a task or your message, only when every try at it failed. When you read nothing (no linked account read, as when nothing is linked), the view still holds items: what the person told the coach, as the plan of step 2 holds it (the goal and why it matters, the experiment and its test, the pace), each noted "From your plan", with the subtitle saying that is all it draws on; never an empty view. End the message with the ask, as its own last paragraph and the last thing in it: what is wrong or should be forgotten, as a question, then a short sentence asking for two or three pieces of work they are proud of, dropped into the reply box (step 6). Ask no card in this turn, and end it there.
   When the person corrects it in their own words ("Tom's a peer, and forget my evenings"), call `rebel_correct_view_item` once for each item they named, and for every other item in the view that says the same fact, with its id, its `current_text` (the item's wording as the view shows it), and with `correction`, the fact as it should now read, to fix it, or without it to forget it. An item that says the forgotten thing beside something else loses only that part: its `correction` is the item without it. When the memory line behind an item says more than the item, the tool changes nothing and gives that line back: call it again with `memory_line`, the line exactly as it was given back, and `corrected_line`, that whole line with only what they asked for changed or taken out, and every other fact and date in it kept as written. It changes that one remembered line and no other, and redraws the view; an item seen in email, the calendar or Slack changes the view only. The view's items and their ids come with these instructions on every turn: use those, and never search memory or mail for an item. A correction to an item seen in an email or a meeting is about the view, never a request to write or send a message: call the tool for it, and draft nothing. To forget a person or a thing ("forget Mara"), forget each item about it this way, wherever it was seen; never use `rebel_edit_view` for it. Never use Edit or Write for the items themselves, and never write the forgotten thing anywhere else. If it refuses an id, or says that wording belongs to another item, use the id it names or one from the list it gives back, or, when none is what the person meant, ask them in one line; never change memory another way. Correct every item in the view that says the fact first, one call each, and never Edit a line an item points to. Memory may hold the same fact in other lines too, so then do as the results say: Read the files in `Chief-of-Staff/memory/topics/` and `Chief-of-Staff/README.md`, and change each other line that still says the same fact the same way, one Edit per line, through the usual approval, without asking again: change or take out only that fact, keep the line's other facts and dates, and remove a whole line only when it says nothing else; leave a line that is about something else. Then say in plain words what you fixed and what you forgot, only as the results say (a change waiting for approval is said to be waiting, not done; an item changed in the view only, with no Edit that succeeded, is off this view, not forgotten), never naming a file.
6. **Your work.** If there is no attached work to handle, go on. Name any unreadable file in one line and leave it out. For readable work they share as an example, even alongside a correction or after earlier saves, Read `rebel-system/skills/system/save-as-example/SKILL.md`, then `rebel-system/skills/system/save-as-example/saving.md`. Follow **Files the person attached** there. When a skill already has examples, use § 6 for its Save question and Replace options.
   - Find the skill for each kind of work from a list of every skill in `rebel-system/skills/` and the person's own `skills/` folders (the workspace's and each Space's, such as `Chief-of-Staff/skills/`): Glob `**/SKILL.md` and `*.md` in each, with `maxResults` 500, and ask for more if it says some were left out. Never search by a pattern made from the file's name, since a skill is named by its folder or file and rarely by words the file uses. Then read the matching skill. Skills under `rebel-system/skills/system/` run Rebel itself and never take examples. Never offer an existing skill you didn't find. If the person names a missing skill, say so in one line and ask which skill to use on a card offering the two or three closest matches and a new skill. Save nothing until they answer.
   - **Every new file gets Lessons and Save**, including a later attachment after a rematch. On one card ask Lessons for each file (they can type their own), then one single Save question for all of them, naming each file plainly, without backticks, and its skill in everyday words: two files make three questions, never two Save questions (a file whose skill already has examples gets its own card, as `saving.md` says). If none fits, the Save question must say “No skill fits <file name> yet” and offer to draft a new skill by name with that file as its first example. Write nothing before Yes.
   - **Change a match** keeps the lessons for those same files. Ask which skill each goes to, offering the skill first named for that file, the next closest ones you found (the person's own first) and a new skill, then ask a separate Save question for each file and its chosen skill on one fresh card. On Not yet or Skip, write and save nothing for that file and go on. If they later ask to save that same file after all, ask a fresh Save card for it and its skill.
   - **After Yes for that file and skill**, draft any new skill with [write-skill](../../documentation/write-skill/SKILL.md) from the file and chosen lessons, without more questions. Write its `SKILL.md` under the person's own skills, naming the folder for the skill, under the usual approval. If refused, save nothing for that file and say so in one line. Once the skill exists, call `save_skill_example` once for that file as **Files the person attached** says. Only its result says it was saved.
7. **Three things worth doing.** Ask this card only on an explicit sign: the person says the view is right or skips it, or says they have nothing to correct or no work to share. A turn that corrects or forgets items ends with your words on what you fixed, never with this card: a card ends the turn before anything written after it shows. Then ask one AskUserQuestion card with one single-select question, headed `Next`: "Which shall we start with?", with three options: the plan's first three steps (`onboarding_plan.steps`), in the plan's order, one option each, never parts of one step (a plan with fewer steps gives that many options); each label is that step's title as the plan words it, and its description says what Rebel would do for it, in the week the step's `when` gives, never moved to this week (a step for week 2 says week 2, or next week when week 1 is this week); a step with no `when` names no week. The person's pick is their answer on the card. Rebel then opens the step in a conversation of its own, moves them to it, and adds a note after their answer saying whether that worked: reply in one line as the note says, and do not start the step in this conversation.


## Conversation 3: The step they picked

Rebel starts this conversation when the person picks a step on the "Which shall we start with?" card in What I learned about you, and moves them to it. Its first message names the step and what Rebel said it would do for it. Speak in plain words, and cite no file, field, tool or these instructions.

1. **Do the step's real work now.** Read `Chief-of-Staff/README.md` and its `onboarding_plan` frontmatter for the step and the plan around it, then read what the work needs (the email, calendar or files it is about) and do it in this conversation: the draft, the summary, the notes, the rule. Don't describe a plan for it or ask how to begin; ask one question only when the work cannot go on without the person's answer. A step for a later week: do what can be prepared now, and say in one line what waits for that week.
2. **Changes outside Rebel go through the usual approval.** Sending, posting, booking, or changing anything in the person's accounts goes through the approval Rebel asks for as usual, never around it. Just before each one, say in one line what it does and why it serves the step.
3. **End with what is done.** Say in a line or two what you did and what, if anything, is left for them.
