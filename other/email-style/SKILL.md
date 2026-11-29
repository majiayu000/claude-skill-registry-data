---
name: email-style
description: Email style guide and independent voice audit for writing, drafting, replying to, or reviewing emails. Direct, collegial tone with rules for subject lines, salutations, closings, times, and dates; every draft is saved to a file, audited by separate subagents, and saved as a mailbox draft when a mail connector is available, never sent. Layers on your writing-voice skill, or on the sample-voice.md that ships with it. Triggers on "write an email", "draft an email", "help me email", "compose an email", "reply to this email", "email draft", and "review this email".
when_to_use: Use when the user asks for an email to be written, drafted, composed, replied to, or reviewed, whether a new message or a reply to one they received or pasted. When the user forwards an article, post, or message and wants its claims analyzed or fact-checked before deciding how to reply, use analyze-reply instead; this skill covers the email itself, and a skill that drafts emails can call this skill's Voice Audit section by reference.
---

# Email Style

## Prerequisite: A Voice File

Before drafting any email, read a writing-voice file, the file that defines editorial principles and the phrases to avoid:

- **If you have your own voice skill, use it.** The [writing-voice-guide](../writing-voice-guide/) explains how to build one.
- **Otherwise, use `sample-voice.md` from this skill's folder** (`~/.claude/skills/email-style/sample-voice.md` once installed). It is a generic, ready-to-use voice file that ships with this skill so the audit below runs on first use. Revise it into your own over time.

Throughout this file, **"the voice file"** means whichever of the two you use. The voice file governs how the writing reads; this skill governs email-specific structure and mechanics. The audit below draws on six sections of the voice file by name: the Meaningfulness Test, Self-Containment, the AI-wording inventory, Tone Rules, Formatting Conventions, and Citations. `sample-voice.md` contains all six; if your own voice skill names them differently, hand the agents the matching sections.

---

## Output

Write the draft to a markdown file in the current project folder and run the voice audit below. Then, if the session has a mail connector, save the audited text as a draft in the user's mailbox.

- **Filename:** `YYYY-MM-DD <recipient-or-topic> email draft.md`, using today's date.
- **Never deliver the draft only in the terminal.** The terminal response may preview or summarize; the draft itself is always saved to the file and, where a mail connector is available, then to the mailbox.
- **Preserve the original recipients by default.** Default to reply-all. When drafting a response to an email, include the original sender and all To and CC recipients, excluding the user's own addresses. Naming the sender ("respond to Min") does not narrow the recipient list. If there is a concrete reason to exclude someone, ask the user before saving the draft. Always report the draft's To and CC recipients.
- **Saving it to the mailbox.** Use a connector tool that saves a draft, never one that sends, replies, or forwards. For a reply, use the connector's reply-draft form so the draft lands in the original message's thread, and name the recipients explicitly rather than leaving the mail service to fill them. The main thread saves the draft, after the audit; an agent that drafts an email writes only the markdown file. Sending is left to the user. Where no mail connector is available, or the session cannot reach the mailbox, keep the file and tell the user the draft is not in the mailbox and why.
- **Which mailbox.** A reply goes in the mailbox that holds the message it answers. Where more than one mailbox is connected and a new message's mailbox is not stated, ask which one before saving.
- **Revising a saved draft.** When the user asks for a change to an email whose draft was saved in this session, first read the saved draft from the mailbox. Where it is no longer in Drafts (the user sent or deleted it), create nothing and say so. Where its body text, the quoted thread and formatting aside, differs from the text that was saved, the user edited it: keep their version, show them the words that differ, ask which of the two versions to revise, and change nothing until they answer. Otherwise, write the revised text to a new markdown file named as "Filename" says, audit it, and replace the saved draft with it so one copy sits in Drafts. Some connectors' update-draft calls drop attachments or replace the whole body, quoted thread included; where that is a risk, delete the draft and create it again with the same reply target and attachments.
- **Report** the saved draft's recipients (To and CC), subject, and text.

This is the default when the user asks for an email ad-hoc. When a calling skill sets its own file name or folder, follow the calling skill for the file; the rest of this section still applies unless it says otherwise.

---

## Voice Audit (second pass)

After the draft is written to the file, run a mandatory voice and tic audit. This is not optional and not on request. It runs on every email-style deliverable, including drafts another skill produced: a skill that drafts emails (for example, [analyze-reply](../analyze-reply/), once its README's 'Optional: Layering a Writing Voice and Email Style' section is used to point it at this skill) can invoke this section by reference after it saves its draft.

One exception: a standard reply a skill records in the user's own words, changed only by a first-name salutation and, where the skill names one, a single fitted word, takes the mechanical check alone (dashes, salutation form, the blank line between paragraphs that Body Paragraphs calls for, and the fitted word read in its sentence), not the four agents. The user's words are not audited against their own voice.

The audit runs as **dedicated subagents** and is **read-only** on the draft file. Do not have a subagent edit the file. The subagents review and return findings; the main thread applies them. The auditor reports and the main thread writes, so no agent grades text it changed.

### Mechanism

The audit splits across three subagents by one axis: a check that pattern-matches an enumerable list gets the list; a check that requires open judgment is denied the list so it cannot degrade into matching. A fourth agent re-reads whatever the fix pass writes afterwards (step 6 below), because the draft the first three cleared is not the draft that ships. All inherit the **session's main model** (omit the `model` parameter; never downgrade). The input is short, so four agents plus main-thread verification is still trivial cost.

**Two meaning agents (M1, M2), list-blind and independent.** Each is given the draft file, the **Meaningfulness Test** definition, and the **Self-Containment** principle from the voice file (your voice skill, or `sample-voice.md`), and **nothing else**: no AI-wording inventory, no deny-lists, no seeded example phrases. Withholding the list does not make the agent unable to pattern-match (the patterns are in its weights); it removes the seeded-example shortcut and gives independence. Each must return:

- **The shown-work table.** One row for **every unit** in the draft (every sentence, every bolded lead-in, every heading, every list item): `unit verbatim | what the reader extracts, in the agent's own words | verdict (pass / fail-meaningfulness / fail-self-containment)`. For every fail, a one-line rewrite and why. The extract column states what a reader *gains* (a fact, an action, a relationship), in different words from the unit; an extract that paraphrases or restates the unit is itself a fail-meaningfulness signal, not a pass (if the most faithful extract is the sentence again, the sentence carried no information). Apply the test to every unit; a phrase matching no named pattern still fails if it fails the test question (`sample-voice.md`, "Why the Test Catches What a List Misses"). **Split embedded empty clauses.** A sentence whose main clause conveys a fact can still carry a subordinate clause that adds no fact of its own and only justifies, pre-sells, or restates. Test every subordinate clause by removal: if removing it costs the sentence no fact, description, action, or relationship the reader can apply, it is its own unit, so give it its own row and judge it on its own; a passing main clause does not absorb a failing aside. A subordinate clause that adds a distinct fact, names a referent, or changes the sentence's meaning stays with its sentence. Run the removal test on the clause in front of you; do not scan for the illustrations here ("adjusted so it matches what our customers actually need" fails; a trailing "which is a durable skill in its own right" fails; "the survey, which we already use" stays, because it adds that the instrument is already in place). These clause rows are additional to the structural units the completeness gate counts; they raise the row count above the structural floor, never below it.
- **The three weakest phrases** in the draft, with why each fails. Each named phrase must also appear as a fail row in this agent's table.

Meaning-agent findings are judgment calls, and they are applied rather than gated. The draft is the user's to read before it goes anywhere and nothing is ever sent from here, so the user's read is the review; asking them to approve a rewrite they have not seen in place costs a turn and gives them less to judge. Apply the findings and report each with what it changed, so the user can reverse any on sight.

**One mechanics agent (L), list-bearing.** Given the draft, the voice file's numbered AI-wording inventory, the email deny-lists in this skill, and the mechanics rules. The inventory includes **semantic** patterns that require reading for sense, not string matching (in `sample-voice.md`: empty signposting and function-announcing run-in heads #3, antithesis #7, the constructed line #8, consulting and engineering register #9); do not narrow L to lexical hits. Returns the two lists (mechanical, voice judgment) as named in "The two kinds, and how each is reported" below.

**When a calling skill supplies reader sentences.** A skill drafting for a particular reader (for example, a thank-you to a guest speaker) may pass one to three sentences naming who reads the email and what they need from it. All four agents (M1, M2, L, and L2) then receive them and judge each unit from that reader's side. The sentences never name a tone or a feeling and never quote or paraphrase the draft, so they can neither excuse an empty phrase nor seed one. Where the calling skill marks part of the draft as quoted material, such as comments forwarded from a survey, the agents receive it as context and judge only the sender's prose. Without such sentences, every brief stays exactly as above. **A concern that quoted text could read as the sender's own words is answered by layout** (quotation marks, a list, or a dividing line), never by a sentence describing how the material was gathered; the main thread applies this in step 4, whichever agent raised it. Why: left to themselves, a mechanics agent worried that a forwarded comment could read as the sender's own will propose a sentence explaining where the comments came from, and a meaning agent seeing only the draft will propose adding a respondent count for context. Both put new, unrequested content in front of the recipient to solve what is a layout problem.

**The main thread** then:

1. **Unions M1 and M2 findings and surfaces any disagreement** (a unit one flagged and the other passed is worth a look, not a silent merge).
2. **Completeness gate.** Independently count the **structural units** in the draft (sentences, bolded lead-ins, headings, list items; a colon- or semicolon-joined sentence is at least two) and compare to each table's row count. Every bolded lead-in and every list item must appear as its own row. A table with materially fewer rows than the structural-unit count is rejected and the agent relaunched. The count is of structural units only; the extra rows the meaning agents add for embedded empty clauses (per the shown-work table's split rule) sit above this floor and are not counted toward it, so the row count should meet or exceed the structural count, never fall short.
3. **Targeted sample verification.** Re-derive the extract for at least two rows, biased toward (i) pass rows whose unit is longer than one clause or carries an abstraction or justification verb, and (ii) at least one fail row to confirm the rewrite addresses the fault. **An all-pass table on a draft over about 8 units escalates to three sampled rows** (all-pass on a non-trivial email is the signature of a missed failure). A paraphrase-only or filler extract is rejected and the agent relaunched.
4. Applies every fix directly, L's auto-fixable and the unioned meaning findings alike (re-read the file first; the subagents did not change it). Where a finding is genuinely two-sided and a reasonable reader would go either way, apply the meaning agent's own supplied rewrite rather than inventing a third wording, and name the alternative in the step 7 report.
5. **Clears any backup its own fix pass made.** If your environment makes an automatic timestamped backup copy whenever a file is overwritten, the fix pass leaves a copy of a version nobody has read. List the folder immediately before the write, and after it delete only a timestamped sibling that was not there before, and only when the draft was first written in this same turn. If that listing is unavailable, or the draft predates this turn, leave the backup and say so in the report; never delete a copy of something the user may have read. Where your environment makes no such copies, skip this step.
6. **Re-checks every string the fix pass wrote.** The fixes applied in step 4 are new prose no agent has read, and the thread that wrote them is not its own reader. Launch **a second mechanics agent (L2), list-bearing**, read-only, on the same brief as L (the AI-wording inventory, the email deny-lists, and the mechanics rules). Its input is not the draft but the replacement strings alone, quoted verbatim in its prompt with one line of context each, and it is not told which finding produced them. It returns the same two lists (auto-fixable, judgment calls). Apply both, on the same reasoning as step 4, and report them. This is a mechanics re-check on new strings only, never a second audit: do not re-run M1 and M2. Where step 4 changed nothing, say so and skip it.
7. Reports every change the audit made, each with the finding behind it, what the step 6 re-check returned, and whether the fix pass's own backup was cleared or left. A finding applied in its conservative form names the alternative here. Where the audit found nothing, deliver the draft with a one-line note of the specific checks that came back clean.

Edit the draft in place. Do not create a second file or add an `-AUDITED` suffix.

### Checklist

- **The Meaningfulness Test (primary, per-unit pass)** and **Self-Containment** (every reference resolves from the email alone), from the voice file. These are the master checks, run by the meaning agents. The voice file's **AI-wording inventory** is the named-pattern backstop, run by the mechanics agent. Do not deprioritize the test as rarely firing on a short email; the failures this audit exists to catch occur on short emails.
- **The voice file's Tone Rules** not covered by the inventory: manufactured warmth, unnecessary apologies ("Unfortunately"), excessive hedging, redundant politeness ("Thank you so much for," "I really appreciate you taking the time"), and reflecting the recipient's work back ("Your work applying X to Y is one I'd like to hear more about," "the impact you study"): a clause or sentence that restates what the recipient does, works on, or studies, even when accurate. Respond to what they wrote, and for interest use a short general line ("I'd love to hear more about your work"). Throat-clearing openers ("I hope this finds you well," "Just following up") are inventory #1 in `sample-voice.md`; check them here if your own voice file lists them under tone instead. Reflecting the recipient's work back is likewise inventory #20 in `sample-voice.md`.
- **Email deny-lists from this skill:** forbidden salutations (Hi, Dear, Hello, Good morning/afternoon), the subject-line "Avoid" list, the "Never close with" valedictions, and no sign-off word or signature.
- **Mechanics:** the voice file's Formatting Conventions (dashes, Oxford comma, times and dates format).
- **Citations lead with the content title,** not the author surname, if the email cites a finding (the voice file's Citations section).

### The two kinds, and how each is reported

Both kinds are applied. The split governs how a change is reported, not whether it is made.

- **Mechanical and unambiguous**, reported as a list: em or en dashes, an appended sign-off or signature, a forbidden salutation form, an affirmation opener, a named pattern from the inventory, a "Never close with" valediction, time and date format.
- **Voice judgment**, reported one by one with the finding behind it, so the user can reverse any of them: a sentence that reads as selling, a borderline intensifier, a Meaningfulness Test rewrite, a bare ordinal or cross-reference pointer used without restating the referent ("Question 1," "as discussed," "per the deck"), a structural change, and a clause or sentence that characterizes or reflects back what the recipient does, works on, or studies.

**One class still stops and asks, because getting it wrong puts a false fact in front of a recipient:** a repair that inserts a fact the draft does not contain, such as a name, a date, a title, or a figure. Name the gap, propose the fact, and let the user confirm it before it goes in the draft.

---

## Structure Rules

These rules are one working set of defaults. Change any that do not match how you write; the audit enforces whatever this section says.

### Subject Line
- Concise and action-oriented
- Lead with the key topic or request

**Good subjects:**
- "Independent study kickoff: availability?"
- "AI course accommodation process"
- "Reschedule to 2/10"
- "Data request: enrollment figures"

**Avoid:**
- "Quick question"
- "Following up"
- "Checking in"
- "RE: RE: RE: RE: Meeting"

### Salutation
- First name only, followed by comma
- Never use: "Hi," "Dear," "Hello," "Good morning/afternoon"

**Correct:**
```
Rosa,
```

**Incorrect:**
```
Hi Rosa,
Dear Rosa,
Hello Rosa,
```

### Opening Line
- Dive directly into substance
- Open with an answer to their question, a direct statement of purpose, or an acknowledgment of something specific they said or did

### Body Paragraphs
- Short: 2-4 sentences maximum
- One idea per paragraph
- White space between paragraphs

### Headings in Emails
- When an email uses markdown headings for structure, start at heading level 3 (`###`), not level 2
- Reserve levels 1 and 2 for document contexts; emails are not documents

### Lists
- Use bulleted or numbered lists freely for action items, deliverables, dates, or options
- Prefer numbered lists when sequence or priority matters
- Prefer bulleted lists for unordered items or options

### Closing Line
- Final sentence is substantive, not valedictory
- Often a question or forward-looking statement

**Good closings:**
- "Sound good?"
- "Let me know your thoughts on all this."
- "See you on the 10th!"
- "Let me know what else you need from me to move this forward."

**Never close with:**
- "Let me know if you have any questions"
- "Thanks in advance"
- "Looking forward to hearing from you"

### Sign-off
- Do not include any sign-off word or signature line in the draft file. This default assumes the user's mail program appends their signature when they write or paste the message there; if yours does not, change this rule. A draft saved through a mail connector may reach your Drafts folder without your signature; add it there before sending, or change this rule so the saved draft carries it.
- The draft ends with the final sentence of the email body. Nothing follows it: no "Best," no "Thanks," no name, no blank line after the last paragraph. Just the last sentence, period, done.

**Never append:**
- Sign-off words: "Best," "Thanks," "Regards," "Cheers," "All the best,"
- The user's name as a signature, on its own line
- Any text after the final body paragraph

---

## Tone Calibration by Audience

### Students (Routine Matters)
- Clear and supportive
- Reference policies when relevant
- Explain the "why" briefly
- Ask clarifying questions before assuming fault or mistake

**Example:**
```
Devin,

What time did you complete the exercise? The exercise was due at 8am on January 22.

Did you complete this before 8am?
```

### Students (Accommodations or Personal Circumstances)
- Warm opening acknowledgment when appropriate
- Then shift to practical logistics
- Provide clear structure and expectations

**Example:**
```
Thanks for letting me know about your surgery date.

Yes, the AI class sessions will be recorded. I'll also have a process for you to submit a short video response to each class recording so you can earn class participation credit even if you can't attend live.
```

### Students (Independent Study or Project Work)
- Structured feedback with specific requirements
- Use numbered lists for deliverables and action items
- Propose meeting cadence with specific date ranges
- Close with forward momentum

### Colleagues (Networking or Collaboration)
- Collegial and efficient
- Brief genuine compliments when warranted (specific, not generic)
- No excessive hedging
- Propose specific times/options

**Example:**
```
Marcus,

Great looking website. I love that you are hosting it on GitHub.

How about a zoom Wednesday afternoon? I just sent you an invite for 4:30pm with these details, the only time I have available on Wednesday. If that's not good, let me know some alternative times on Friday or the following Wednesday.
```

### Superiors or Committee Members
- Concise requests with context
- State the ask clearly
- Provide relevant links or data references

**Example:**
```
Nadia,

The university has recently started offering Claude enterprise account access. I use Claude extensively in my coursework and research. Are you okay with my applying for a license?

[Link to the license request page]
```

### External Professional (Proposals, Speaking, Consulting)
- State facts about your position and experience; let the reader draw conclusions about your credibility
- When presenting outlines or proposals, one sentence per item is sufficient
- Reference prior conversations or contacts by first name to establish context without belaboring it
- Handle gaps (e.g., missing materials) in a single factual sentence, then pivot to what you can offer

---

## Characteristic Phrases

### For Suggestions
- "How about [specific time/option]?"
- "Let's [action]."
- "You could consider adding..."

### For Requests
- "Could you [action]?"
- "Let me know [specific information needed]."
- "Propose [times/options] that work for you."

### For Confirmations
- "See you on [date]!"
- "Just sent you an invite with these details."

### For Check-ins
- "Sound good?"
- "Let me know your thoughts on all this."
- "Does that make sense?"

### For Policy References
- "Please have a look at my [policy name] that you can find in [location]."
- "As I wrote below..."

### For Acknowledging Good Work
- "Your [proposal/project] looks great."
- "I love that you [specific detail]."

---

## Formatting Conventions

### Meeting Details Block
When proposing or confirming a meeting, include details in a compact block:

```
[Your name]-[Other person] [meeting topic]
Scheduled: [Date] at [Time]pm to [End Time]pm, [time zone]
[Meeting URL]
```

### Data Requests
When requesting data or files, be specific about format:
- "Could you provide an XLSX or CSV with the data on [specific data]?"

### Links
- Provide bare URLs or hyperlinked text
- Never use "click here"

Note: Time, date, Oxford comma, and dash conventions are defined in the voice file's Formatting Conventions.

### Nearby Dates

Use the intended send date to phrase nearby events. Write "today" for an event on the send date and "tomorrow" for an event the day after. Use wording such as "next Friday" when it is clear in context. When confirming a meeting, pair the relative wording with the weekday and date, as in "tomorrow, Friday, November 20th" or "next Friday, November 27." Check that all three agree. If the send date is uncertain, use the weekday and calendar date until you know when the email will go out.

---

## Email Template

```
[First name],

[Substantive opening. No pleasantries.]

[Body paragraph(s). Short. One idea per paragraph.]

[Optional: bulleted/numbered list of action items, deliverables, or options]

[Forward-looking closing sentence or question. Draft ends here. No signature.]
```

---

## Example Email (Student Advising)

```
Rosa,

Let's meet by Zoom for our independent study kickoff. I'm available Monday 2/3 after 1:30pm or Wednesday 2/5 after 2pm. Let me know which works and send a calendar invite.

Before we meet, please send:

1. Your proposed page or word minimum for each deliverable (mini-case briefs, synthesis/playbook document, measurement and testing roadmap)
2. Your proposed minimum number of expert interviews and any other primary research methods
3. A draft list of the 6-8 cases you're considering and the unifying strategic question or theme

Remaining meeting schedule:

- Check-in 1 (week of 3/3): Secondary research progress and early case drafts
- Check-in 2 (week of 3/31 or 4/7): Primary research findings and draft playbook
- Final meeting (after 4/27): Discussion of your submitted deliverables and learning experience

We can confirm exact dates for check-ins at kickoff.
```

## Example Email (Colleague Scheduling)

```
Jordan,

yes, let's reschedule for 2/10. My connecting flight home was canceled yesterday, so I am still stuck in Phoenix anyway in transit, so I can't even do a Zoom today.

See you on the 10th!
```

## Example Email (Policy Clarification)

```
Priya,

I am aware that some students who are less comfortable with their written English use AI to improve their writing. I encourage AI for that use, but as I wrote below, anything you email or submit should sound like you, not recognizably like an AI tool.
```

---

## Notes for Claude

When drafting emails for the user:

1. **Read the voice file first** (your voice skill, or `sample-voice.md`). Its tests and rules are the foundation. This skill adds email-specific structure on top.

2. **Start substantively.** The first sentence should deliver value or move the conversation forward.

3. **Be specific.** Propose concrete times, list specific deliverables, reference specific policies. Vague helpfulness is not helpful.

4. **Use lists for clarity.** When there are multiple items, dates, or options, put them in a list rather than burying them in prose.

5. **End with momentum.** The last sentence should confirm next steps, ask a clarifying question, or express genuine (brief) enthusiasm.

6. **Match formality to relationship.** Students get clear expectations and supportive tone. Colleagues get efficient collegiality. Superiors get concise requests with context. External professionals get factual credibility, not promotional language.
