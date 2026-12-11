---
name: call-mining
description: "Mine the recorded calls for what buyers said and land it in the learning folder: once a week on the calls not read yet, or once on a back catalogue for the your-calls ticket of complete-your-brain. Lists the calls through the connected Notetaker or from transcript files exported into 09-sources/raw/, skips every call already mined, shows which calls it keeps before pulling any, asks the questions each call type answers, and writes one dated month file per learning kind, every line naming the organisation, the role, the quote and the pointer back. The only writer of the kinds a call feeds: objections, voice of customer, buying triggers, competition encountered, feature requests. On a back catalogue it also writes the evidence file brain-fill writes the strategist pages from, and two candidate sequences. Not for: one call into its summary (process-call), counting what recurred and raising it to the wiki (distil, variant learning), writing the pages (brain-fill), the read of a closed deal (win-loss), the public web (scout), an account we prospect (research)."
when_to_use: "'analizza le call della settimana', 'mina le call', 'analizza le nostre call', 'estrai le obiezioni dalle call', 'leggi gli ultimi sei mesi di call', 'mine my calls', '/call-mining'. Fires once a week as stop 1 of the learning-chain SOP, at K2 of the your-calls ticket on the back catalogue, and on one call when asked. Not a trigger: 'processa questa call' (process-call), 'distilla i learning' (distil)."
goal: "The calls not mined yet in, one dated file per learning kind out, every line traceable to a company and a role."
outcome: "06-learning/{group}/{kind}/{YYYY-MM}-{file}.md, the file name the tree of 06-learning/CLAUDE.md gives the kind, one per kind the calls produced, plus a row in 09-sources/research/register.md; on a back catalogue also 05-projects/complete-your-brain/01-research/{YYYY-MM-DD}-{company-slug}-calls.md for brain-fill; or a STOP record in .claude/skills/call-mining/memory.md"
inputs:
  required: [calls]
  recommended: [window, call-summaries, step-1-report, account-list]
tier: shared
validation: verifiable
status: draft
mcps_used: [notetaker]
feeds_into: [distil/learning, brain-fill]
version: 3
last_updated: 2026-12-02
model: sonnet
---

# call-mining, what the buyers said across the calls

The calls in, the field lessons out, in the learning folder where a second organisation saying the same thing makes a lesson a candidate. `process-call` writes the summary of one call and no learning; this skill is the one writer of the kinds a call feeds, so each month file has one author. It writes the episodes and never a wiki page, never a call summary and never the CRM.

## How it works

### Stop 0, the memory, the run and what is already mined

Read [[.claude/skills/call-mining/memory.md]] first: its tool ledger says which Notetaker tool answered and what a transcript costs, its named garbles which names come back mangled.

**The run, read from the request.** Three runs, one procedure:

| Run | The calls it reads | Default |
|---|---|---|
| weekly | the calls since the last row of this skill in [[09-sources/research/register.md]], up to today | yes, on the operator's weekly command |
| back catalogue | the window the operator chose at K1 of [[05-projects/complete-your-brain/02-tickets/04-your-calls.md]], with the step 1 report, `05-projects/complete-your-brain/03-artifacts/{YYYY-MM-DD}-step-1-report.md` | at K2 of that ticket |
| one call | the call the operator names | on request |

**A call already mined is skipped.** Its pointer, `notetaker:{id}` or `file:{name}`, already on a line of a month file of `06-learning/` or in a row of the register: it is not pulled again. Every call of the run already mined: show the files that hold them and `STOP: already mined`, unless the operator asks for a new run.

**Where the calls come from.** The tool answering for the Notetaker role of [[.claude/tools/connections.md]], or transcript files the operator exported into the root of `09-sources/raw/`, a `.txt`, `.vtt`, `.srt`, `.md` or `.docx` per call. Neither: `STOP: no notetaker`. On the back catalogue the pages of the ticket then become questions in [[05-projects/complete-your-brain/02-tickets/06-your-answers.md]], asked to the sellers who were in the calls, and nothing is written from memory in place of the calls.

### Stop 1, the calls, and selection is cheap

List the calls of the run from the Notetaker's own index or from the file names, never by opening transcripts: title, date, participants and duration decide, by the rules of `Reading a call corpus with the notetaker` in [[.claude/tools/connections.md]]. **The type of each call**: the `type` of its summary in `09-sources/call-summaries/` when `process-call` wrote one, otherwise read from the title and the participants; a call that cannot be typed is asked, never guessed. Which questions each type answers is the table `Which calls each question reads` of [[.claude/skills/call-mining/schemas/questions.md]]: an internal call is dropped. Record one line per call kept and per call dropped, with its reason. The run holds no external call: `STOP: empty corpus`, with the window searched and the total the source reported.

**Group the kept calls by ORGANISATION, not by call.** Several conversations with one company are read together, because what changed between two calls with the same buyer is what no single call carries.

Show the operator the counts before spending anything: calls found, calls kept, companies covered, the ones dropped with their reason, and wait for the go.

### Stop 2, pull, strip, then ask

Pull each transcript and persist it to a file: at 50 to 85 KB each, a transcript never enters the conversation whole. Strip our own speakers and merge consecutive turns before reading. Recordings that resolve and return no text at all: `STOP: transcripts unreadable`, with the ids that failed.

Ask the questions of [[.claude/skills/call-mining/schemas/questions.md]], in order, each with the previous answers in hand, each only of the call types its row names. Question 10, the two sequences, and the questions built from what the step 1 report still lists as coming from the calls run on the back catalogue only. What each page needs from the answers, and the five things every finding carries: [[.claude/skills/call-mining/prompts/what-to-hand-over.md]].

**Read every quote in its context before writing it.** Speech to text mangles company and product names and drops negations, so a line trusted literally ships a quote the buyer never said. Named garbles go in the memory.

### Stop 3, write the kinds

One month file per kind the calls produced, in the folder `06-learning/{group}/{kind}/` and under the file name the tree of [[06-learning/CLAUDE.md]] gives that folder: `triggers/buying/` holds `{YYYY-MM}-buying-triggers.md`, so the name is read from the tree and never built from the folder. The shape is the one the group's README declares, the month is the month of the CALL, and a month file that already exists is appended to. Every line carries the organisation, the role, the verbatim quote and the pointer back, `notetaker:{id}` or `file:{name}`, and the date. A voice of customer line also names the theme of [[02-wiki/01-product-marketing/01-context/01-messaging/voice-of-customer.md]] it answers, so the page can count it under that theme. Claims read from one source at one moment share one ground marker, section 4 of [[.claude/rules/knowledge-format.md]]: a pipe inside a table cell ends the cell, so a marker per row breaks the table.

**On the back catalogue, the evidence file for `brain-fill`**: `05-projects/complete-your-brain/01-research/{YYYY-MM-DD}-{company-slug}-calls.md`, one `## {page path}` section per page of the prompt that `brain-fill` writes, each finding with its five things, a `Not found` line where the calls held nothing, and question 10's two sequences under the email and DM frameworks. The wiki pages of the kinds are never in it: `distil` writes them.

The recurrence is not computed here. `distil`, variant `learning`, counts the episodes by distinct organisation and writes what the operator confirms onto each kind's wiki page.

### Stop 4, register and hand off

Add one row to [[09-sources/research/register.md]]: the date, the run and its window, the source, kind `research`, the paths written, and `distil/learning` as what it feeds, `brain-fill` too on the back catalogue. Report to the operator: companies covered, calls read, lines per kind, the questions that came back empty, the calls dropped, and on the back catalogue the two candidate sequences. A question that comes back empty is a finding; on the back catalogue it becomes a question in ticket 6, never a STOP.

## Output

`06-learning/{group}/{kind}/{YYYY-MM}-{file}.md`, dated because episodes accumulate, plus the row in [[09-sources/research/register.md]]; on the back catalogue also the evidence file in `05-projects/complete-your-brain/01-research/`.

**STOP record**, in chat and as a dated row `YYYY-MM-DD | window | reason` under `## STOP records` of [[.claude/skills/call-mining/memory.md]]:

- `STOP: no notetaker`: none is connected and no transcript file sits in `09-sources/raw/`.
- `STOP: empty corpus`: the run holds no external call, with the window and the total the source reported.
- `STOP: transcripts unreadable`: the recordings resolve and return no text, with the ids.
- `STOP: already mined`: every call of the run is already on a month file or in the register, and no new run was asked.

## References

- Memory, the tool ledger, the named garbles and the STOP records: [[.claude/skills/call-mining/memory.md]]
- The questions, which calls each one reads and what each one feeds: [[.claude/skills/call-mining/schemas/questions.md]]
- What to look for per page and what goes in the evidence file: [[.claude/skills/call-mining/prompts/what-to-hand-over.md]]
- The ticket that runs the back catalogue, and the one that takes its gaps: [[05-projects/complete-your-brain/02-tickets/04-your-calls.md]], [[05-projects/complete-your-brain/02-tickets/06-your-answers.md]]
- The learning contract, the kinds, their file names and their wiki pages: [[06-learning/CLAUDE.md]]
- The summary of one call, which writes no learning: [[.claude/skills/process-call/SKILL.md]]
- The voice of customer themes: [[02-wiki/01-product-marketing/01-context/01-messaging/voice-of-customer.md]]
- The register: [[09-sources/research/register.md]]
- Provenance and the grouped marker: [[.claude/rules/knowledge-format.md]]
- The Notetaker role and how a corpus is read: [[.claude/tools/connections.md]]
