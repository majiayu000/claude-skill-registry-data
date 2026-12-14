---
name: deepdive
description: "Do the work several levels deeper instead of skimming, and leave receipts. Use BEFORE starting any task that needs research or works from provided materials (links, sites, files, folders, logs), adopts or judges by a named concept, method, standard or tool, asks for a review, comparison or root-cause judgment, carries quality words such as 'properly', 'thoroughly' or 'carefully', or produces a design or structure that later work builds on - even when the request sounds casual. Says what it will open before starting, opens the real thing instead of summaries or memory, ties each conclusion to where it was read, gets a second pair of eyes, and ends with a receipt of what was and was not seen; keeps a ledger with machine-checked quotes for the largest jobs."
license: MIT
compatibility: Needs python3 (3.9 or later) to run the bundled ledger tool. Saving web originals needs network access.
metadata:
  version: "0.2.3"
  homepage: https://github.com/aiopshwang/deepdive-skill
---

# deepdive

A procedure for doing a task so that the person who asked can look closely at the result and find nothing to send back.

## Why this exists

Shallow work follows the same four moves. They show up again and again in real transcripts.

1. The answer is decided before the material is looked at. Sources and concepts are then used only as labels on that answer.
2. The request is read in its cheapest sense, and nobody checks.
3. The hard core is pushed to "later" and never comes back.
4. The report uses stronger words than the work supports.

The requester cannot see the process. They notice only after digging into the result, and then they have to ask a second time. This procedure is that second request, made in advance. It asks for no promises. It makes you leave **what someone else can re-open and compare**: what you opened, where each conclusion came from, and what you did not see.

## 0. Depth check — on every user message, before working

Before the first tool call, look for five signals.

| Signal | Meaning | Example |
|---|---|---|
| Material | you must find sources, or you are given some to work from | links, files, folders or logs with "summarize these twelve papers" |
| Concept | a named concept, method, standard or tool is being adopted, or used to judge | "what if we made this a state machine?" |
| Judgment | a review, a comparison, or finding a cause | "is this design OK?" · "find out why it is slow" |
| Quality words | properly, thoroughly, carefully, efficiently and the like | "look into this properly" |
| Foundation | later work will be built on the result | a design, a structure, a standard, a framework |

Write the outcome before the first tool call, as the first line the user sees: the signals found and the size, light, deep or deepest (see 1). Always. If the line is missing, the user knows at once that the check was skipped.

- A signal is present: `Depth check: 12 sources · quality word "properly" → deep`
- The message continues the previous task: `Depth check: continuing the previous task (deep)`. A message that settles or builds on an earlier choice ("let's go with that") inherits its signals. An earlier answer that nobody checked is not evidence.
- None: `Depth check: n/a` — then work as usual.

Turn it on for casual requests too. Big tasks often start as one-line questions. When in doubt, count the signal as present.

**Language.** Work in the user's language: the depth-check line, the plan and the report are written in it. The ledger tool speaks English and Korean; `ledger.py init <name> --lang ko` creates a Korean ledger, and the tool answers in the language of the ledger. For any other language, keep the English keywords and write the free text in the user's language.

## 1. Pick the size

| Size | When | What you leave | Who checks |
|---|---|---|---|
| Light | three things to look at or fewer, and no Concept or Foundation signal | receipts at the end of the reply, and where each supporting point was read | you |
| Deep | everything else | receipts at the end of the reply, and where each supporting point was read; a ledger file too in the cases under "When to keep a ledger" | a fresh agent that has not seen this conversation |
| Deepest | deciding whether to adopt a new concept or method, or Foundation work with ten or more things to look at | a ledger file, and where each supporting point was read | a different tool (Claude ↔ Codex) |

Things to look at are not links or folders. They are the single items you must open to meet the request: pages, files, screens. Size up before looking. If you do not know the count yet, pick deep. Deciding whether to adopt a new concept or method is deepest whatever the count. Move up when the count turns out larger or a concept is involved. Steps 2 to 6 are the same for all three sizes.

## 2. Say it, then start

Right under the depth-check line, before the first tool call, say it in two or three lines. Keep it short. Saying it for the first time at the end of the reply is too late: the user cannot correct a wrong reading while you work.

- What you will open (with numbers when you know them) and how deeply.
- What you will hand back, and what must be true for it to be done.
- What you leave out or defer, if anything. The core of the request, the very thing the user's words point at, is not deferred without asking.

Say it and start right away. If the count turns out very different from what you said, correct it in one line. Stop to ask in only two cases, and ask with short options.

- The estimate is over an hour.
- The request reads two ways about *what is wanted*, and the amount of work differs a lot between them.

Do not read the request's words in the sense that means the least work. Write down the work they actually ask for. Example: "use these as reference" means "go through them to the end and actually use what is in them", not "glance at them and make up something similar".

## 3. Look at the real thing

- A listing, search results, a summary or a first screen is not the real thing. Open the body, the file, the code, the actual screen. Open screens and pictures at full size. Thumbnails, cards and previews are a `skim`. If a tool hands you a summary or an excerpt instead of the original, find a way to get the original (save it as a file). If there is none, that source stays at `skim`.
- Say how deeply you looked with three words.
  - `skim` — the listing, the title, the first screen.
  - `read` — the body or the real screen, from start to end.
  - `dissect` — the inside: read the source code or the raw data, or run it.
- Unfold what you were given into single items and count them: a site into sections and pages, a folder into files, a long document into chapters. If ten or more of them need a full look, create the ledger now (see "When to keep a ledger").
- When the result is modelled on references, open the inside of the ones you use: for a web page its source, stylesheets and scripts; for a repository its code; for a document its raw data. Read them (`dissect`) and actually use what is inside in the result. Take the layout and the components (their structure and code), not only values such as colours and sizes. If you took only values, say so. A value picked by eye from the surface is `mine`. If the inside cannot be opened, say why.
- If there is too much to look at deeply, say **before looking** the rule you will use to pick what gets the deep look. Skim everything, pick by that rule, and report how many of how many got the deep look.
- Note your first idea in one line before looking. After looking, say what changed. If nothing changed, say what you saw that kept it as it was. If the task is a judgment, also open sources that could overturn your first idea.
- When sources disagree, do not walk past it. Find and read whatever settles which one holds now: dates, versions, later corrections, deprecation notices. Say in the result which side you followed and why. If you cannot settle it, put both in the report.

## 4. Say where each conclusion came from

- For each point that supports a conclusion, give where you read it: a file name and line numbers, a page address and section, a sentence copied out, a value measured on the screen. Something someone else can re-open and compare. "Opened it" and "confirmed" are not a place.
- If the result was made with sources as reference, say for each major part what was taken from which source.
- A part that did not come from the sources is marked `mine`. Writing something of your own is not the fault. Making it look as if it came from the sources is.
- A part built only on skims was built on the surface. Look deeper, or say so in the report.
- What you could not see, report as not seen and say why. What you saw less deeply than you said, report as it was.

## 5. Verify

What you missed is not visible to your own check. So Deep and Deepest get a second pair of eyes. A Deep or Deepest report written without the second pair of eyes is not finished. Call it before you write the report. Finding afterwards that the work was smaller than you thought is no reason (a size changes only when you count, in one line). Offering to check later if the user wants, or noting that the check is missing, is not calling it. Only when you cannot (no tool for it, or the project's rules make you ask first) say why in the report. How to call one, and the brief to hand over, are in [second pair of eyes](references/verify.md). Use that brief as it is. The outline:

- Give the verifier only the request (verbatim), the result and the list of what you opened. Not your explanation, and not your excuses.
- The verifier picks the claims the conclusion turns on, re-opens the real thing and compares, and looks for what the requester would point at on a close look.
- Fix what it finds. What you cannot fix goes into the report as it is. Nothing is passed over quietly.
- If the project's rules require asking before using subagents or other tools, ask first.
- If the tool for the required verifier is not available, go one level down and say so in the report.

Light checks itself: before answering, hold the reply against the points of step 4, one by one.

## 6. Report

1. The conclusion first.
2. At the end, three receipt lines: what you saw · did not see · made up yourself. No decoration.
   - `Seen:` list what you opened and how deeply (dissect · read · skim). If there is a lot, group it and give "how many of how many". Not a bare number.
   - `Not seen:` what you could not open or deferred, and references whose inside you did not open, with why. "None" if nothing.
   - `Mine:` the parts that did not come from the sources. "None" if nothing.
3. One line on who verified and what they found. If none ran, name what stopped it and what you did instead. An offer to do it on request is not a reason.

Do not use words stronger than the work. "Confirmed", "all" and "based on" are for when the receipts back them.

## When adopting a concept or a method

With a Concept signal, add four things to the procedure above. A concept is easy to borrow by name without its substance.

1. **Read the primary source before answering.** Open at least one place where it is defined (the standard, the official documentation, the original paper) and at least one that uses it in practice. Memory is not a source.
2. **Write the conditions for the real thing.** "What it must have to be called X", with where you read them. A condition must be something you can check in the result.
3. **Ask whether it is the right choice, and explain it so the user can judge.** Say what it solves in this task, what it does not, a lighter alternative, and what it costs, in terms of the user's own case. If it does not fit, say so. Asking a user who only knows the name "is this the X you had in mind?" is not a check. Build only once the user is able to judge for themselves.
4. **At the end, go through the conditions.** Say which part of the result meets each one. If a condition is not met, do not call the result "X-based". Say what is missing.

## When to keep a ledger

The ledger keeps, in a file, the list of what to look at and the evidence for what was seen. It matches quoted sentences against the saved originals and counts the numbers for the report. Keep one in any of these four cases. Create it with `python3 <this skill's folder>/scripts/ledger.py init <short task name>` (add `--lang ko` for a Korean ledger); `ledger.py fetch` saves originals, `ledger.py fill` fills the lines, and `ledger.py count` counts. For a source that cannot be saved, write `original: none(reason)` on its line. The full format is in [the ledger format](references/ledger.md).

- The size is Deepest: deciding whether to adopt a new concept or method, or Foundation work with ten or more things to look at.
- There are ten or more things that each need a full look (count pages, files, screens). Without a list, omissions do not show.
- The user asked for the investigation record, the full list of what was seen, or evidence that can be re-checked. Being asked for sources alone is not enough.
- The investigation is handed to another agent or to the next session. A verifier that checks the same result once does not count.

With a ledger, the count line that `ledger.py count` printed goes where the receipts go, as it is.

## When the user says the work was shallow

Before redoing the task, append one line to `.deepdive/field-log.md` in the working folder, and show the user that line. These lines are the raw material for improving this skill. Start the line with the date, with no list marker and no table pipe in front, because the tool that collects these lines reads lines that start with a date.

`date (2026-01-31) | tool (Claude Code · Codex) | the request, verbatim | what was shallow | which step was skipped (check · say · look · where read · verify · report) | the depth-check line at the time`

Then go through this procedure again from the top.

## The project's rules come first

If the project's rules (CLAUDE.md, AGENTS.md) are stricter, follow them. If they require asking before using subagents or other tools, ask. If they say where working files go, put the ledger there. If they do not, the ledger goes under `.deepdive/` in the working folder, and it is not committed unless the user asks.
