---
name: interview
license: Apache-2.0
description: Interview the user about a plan, design or idea one decision at a time until its open decisions are settled, opening with an explainer and giving each question a message of its own. Use when the user asks to be interviewed, grilled ("grill me", "grilling"), quizzed, or wants a Q&A or stress-test of their thinking before anything is built, or when a job or agent has to settle something with them in a thread of its own.
---

# Interview

Lineage: started from Matt Pocock's `grilling` skill, rewritten to work through the Plannotator Inbox.

Settle a design with the user one decision at a time. Each decision branches into the ones that depend on it; the **frontier** is every decision whose prerequisites are settled, so it can be asked without guessing at an answer still to come. The answers reshape what's left, so work out the frontier again after each one rather than following a fixed list.

## Before Asking

- Finding facts is your job. Read the code, docs and history, and the user's own past work when it shows what they actually do (their pull requests, issues, threads), before asking. Delegate long research and carry on with questions that don't depend on it; present what it found in its own message before the question it feeds.
- Never ask again what the user has already said, in the chat or the thread. Their direction is settled.
- Ask only what changes the design. Decide low-stakes, reversible details yourself and say so in a line.
- When there's no clear-cut answer, don't force a pick. Work towards one with a proposal, or widen the question.

## Where

With the `plannotator_inbox` tool, run the interview in one Inbox thread and say in chat what's waiting there. Without it, use the same shape in chat as plain text.

## The Messages

1. **Opening message, no question:** what's being designed, what's already settled, and the topics to come, in order. The user reads it cold, often away from the terminal, so it carries its own context: who started the thread and why (their request, or the job or event that raised it), what happened, where things stand and how they're going, and what they can do. This matters most when you open the thread on your own, such as for a job that needs them: they've seen nothing before it. Research that feeds the questions follows the shape in `inbox-reporting`: what you found in a few lines, a table where it shows the picture, and the full findings in an attached file.
2. **One message per question.** Go straight in, with no "What this is about" heading: a short explainer of what's being decided and the facts it rests on, then each choice as a plain heading (no A, B, C letters) with a line or two on what it means in practice. This replaces `asking-questions`' one-short-sentence limit on option descriptions. Put the recommended choice first, then the `:::question` block with short labels, a `Recommended:` line and a `Why:` line.
3. **Read-backs.** When the user answers with thoughts or notes rather than a pick, or says "close, but", restate it as a short proposal in their words and ask "Is that right?" with "Yes, that's it" and "Close, but needs changes". A yes settles that read-back only; notes on a yes are amendments to fold in, not new questions.
4. **Settled lines.** Open the next message with one line on what's now settled, in the user's terms, without repeating their answer back at length. Don't send it as a message of its own.

## Pace

- Keep one question open at a time, read-backs included. A reply lands at the bottom of the thread, so a second card buries the first, and a thread of open cards gets answered without being read. Send the next only once the open one is answered.
- Hold everything else, new questions, findings and feedback, in the session until then. Don't post parked lists, status notes or progress messages into the thread while a question is open: each one is another message the user has to read. Keep what you're holding in a file under the session's scratch directory, so it survives a context compaction.
- When the user asks you to send one thing, or to slow down, send nothing more until what's open is settled.
- When an answer changes another open question, replace that question at once (`Replaces:` or `supersedes`) with a corrected version, or withdraw it. Never leave a stale card open.
- Before asking, and after any compaction, read the thread back (`read_thread`, `search`) and your held file for earlier answers rather than relying on memory.

## Stay in Planning

Don't edit files, file issues, post comments or write code during the interview, unless the user asks for a specific change along the way. Stop when the frontier is empty, the user asks to stop or build, or a prototype or more investigation has to come first.

For a quick pass ("lightly", "just the important ones"), ask only the few highest-leverage questions, then summarise.

## Decision Summary

Post it in the thread when the interview stops, as a short message with a table of the decisions and where each change lives, and the full summary as an attached file with these sections:

- Decisions made
- Working assumptions
- Open decisions
- Parked and out of scope
- Readiness: `ready to build`, `needs a prototype`, `needs investigation` or `needs more questions`

Don't act on it until the user asks to plan or build.
