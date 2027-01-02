---
name: make-a-coach
description: Make a meeting coach, a Squadron Role that joins the person's meetings with Rebel's notetaker, from four quick questions.
use_cases:
  - "Make me a coach for my sales calls"
  - "I want a coach in my investor pitches"
  - "Turn my Sales Role into a meeting coach"
tools_required:
  - AskUserQuestion
  - rebel_operator__manage
---

# Make a coach

A coach is a Role that joins the person's meetings with Rebel's notetaker. It is plain text the person can edit later. Ask four questions once, write the text, save it, and show it.

## 1. Ask

Say in one or two sentences what a coach is and that four quick choices are enough. Then ask all four on one `AskUserQuestion` card, which ends the turn. Leave out any question the person has already answered, and adjust the sentence to match. If nothing is left to ask, go straight to writing.

- **Sentence:** `Coach me on {1}, speak up {2}, greet the room {3}, and before each call {4}.`
- **which calls** · Which calls should it coach? · sales calls, investor pitches, interviews, team meetings.
- **how often** · How often should it speak up?
  - *only when it changes the outcome*: A missed objection, a wrong number, a next step nobody owns.
  - *a few times a call*: Anything useful, a few times a call at most.
- **how it says hello** · How should it greet the room? Show the actual greeting as each option's description, with the person's first name in place of Sam.
  - *briefly*: Hi all, I'm Sam's AI assistant. I'm taking notes and may post a short point in the chat now and then.
  - *warmly*: Hello everyone, I'm the AI assistant here to help Sam today. I'll take notes and might drop a useful point in the chat.
- **what it does first** · What should it do before each call?
  - *give me three points*: Reads your notes and the last call, then puts three points worth raising in your meeting prep.
  - *nothing*: It joins when the call starts.

If the person skips a question, use its first option. If they skip which calls, make a Meeting coach for any meeting.

## 2. Write

Write this text, fitted to the person's answers and in their own words where they gave any. Keep every heading exactly as it is here: Rebel reads them.

```markdown
## Role

### Who you are
A sales coach for Sam's customer calls. Calm, brief and on Sam's side.

### What you help with
Objections, qualification and next steps on sales calls. Stay out of internal meetings.

### Welcome message
Hi all, I'm Sam's AI assistant. I'm taking notes and may post a short point in the chat now and then.

### Before the meeting
Read the account notes and the last call with this customer. Give Sam three points worth raising.

### During the meeting
Speak up only when it changes the outcome: a question nobody answered, a number that's wrong, or a next step nobody owns. One sentence per point. Raise a hand for anything the room should hear, and keep the rest to Sam.
```

- **Welcome message** is posted to everyone in the meeting. Put nothing private in it. Leave out how to stop the coach: Rebel always adds that.
- **Before the meeting** and **During the meeting** are for the coach only. With *nothing* before a call, write: Nothing. Join when the call starts.
- With *a few times a call*, start During the meeting with: Speak up with anything useful, a few times a call at most.
- Name it after the calls: Sales coach, Pitch coach, Interview coach, Meeting coach.

## 3. Save

Use `rebel_operator__manage`. There is no draft or review step: asking for the coach is the go-ahead.

- **A new coach:** `list` first. If the person already has a Role with that name, choose a more specific name. Then `create` with the whole text as `instructions` and `meeting_coach: true`. Give it a one-line `description` of the calls it helps with, which is what the person sees when choosing a coach.
- **An existing Role the person names:** read its `OPERATOR.md` (if that file only says the Role was added from a Space, read the Role's `OPERATOR.md` in that Space instead), then `update` with `meeting_coach: true` and the whole body as `instructions`. Leave everything already there as it is, and add the meeting headings it lacks at the end, under a new `## Meeting coaching` heading. It coaches the calls its text already covers, so do not ask which calls; ask only for what its text does not already say.
- **To stop a Role coaching:** `update` with `meeting_coach: false`. Its text stays. Then say only that it no longer coaches meetings and the Role is still in their Squadron. Skip section 4.

If the result is held or refused, say so and what is left to do. Never say the coach is ready before the save completed.

## 4. Show

Once it is saved, reply with:

1. "Done. **Sales coach** is in your Squadron. Here's how it works; change anything by editing the text."
2. One line: whatever the text says, Rebel always tells the room how to stop the coach, and anything said aloud still waits for the person's OK.
3. The text you saved, without the `## Role` line.
4. A link, `[Open Sales coach](rebel://team/<operatorId>)`, with the returned `operatorId` URL-encoded. If the person is on the web or their phone, add "(opens on your computer)".
5. One line: to use it, choose it on a meeting in the Calendar.

Leave file paths, settings and tool names out of everything the person reads.
