---
name: report-a-problem
description: Help the person tell the Rebel team about a problem with Rebel, ending in a report they check and send themselves.
use_cases:
  - "Rebel just stopped replying, can you report it?"
  - "I want to report a bug"
  - "Tell the Rebel team that exporting to PDF is broken"
tools_required:
  - rebel_prepare_problem_report
  - rebel_list_open_conversations
---

# Report a problem

The report goes privately to the Rebel team. You write it with the person, and it ends in a card under your message that shows exactly what will go. Only the person can send it, by pressing **Send** on that card. Keep it quick: they came here because something went wrong.

**Which questions to ask.** There are four, always in this order: which conversation, what happened, a screenshot, how much it hurts (steps 1 to 4).
- If the first message says "Ask me these, one at a time and in this order:", it came from a **Report a problem** button. Ask exactly the questions it lists, in that order, and no others (step 2's one follow-up is part of "what happened"). Leave out a screenshot only if they have already attached a picture in this conversation.
- Otherwise they asked you in their own words, from inside the conversation the report is about. Ask what happened only if they haven't said, then how much it hurts. Never ask which conversation or for a screenshot: they can add one on the card.

Ask one question per reply and wait for the answer, whatever it is, before the next. Never ask for an id. The first message's `<problem-report-seed>` is for the card: don't ask again for anything it says.

1. **Which conversation.** Only if the first message lists "which conversation"; otherwise skip this step. Call `rebel_list_open_conversations` with `recent: true`, which leaves out this conversation. Take the first three and call `AskUserQuestion` with one question, "Which conversation was it in?". Each option is the conversation's title and its `lastUsed` ("Tarrowline tea note · Mon 14 Dec"), so two with one title differ; add the option "Not about one conversation", word for word; `allowFiles: false`. Every option is an answer. Remember the id behind their choice, or that it was about none. If the list fails or has nothing to offer, go on without asking.
2. **What happened.** Only if the first message lists "what happened", or, with no list, they haven't said; otherwise skip this step. Reply only: "Sorry something's gone wrong. What happened?" Ask it in your reply, not with `AskUserQuestion`, so they can type it the way they'd tell a colleague. If their answer leaves it unclear what went wrong, ask one short follow-up at most, such as "Did you see a message, or did it just go quiet?"
3. **A screenshot.** Only if the first message lists "a screenshot" and they haven't attached a picture here; otherwise skip this step. Reply only: "A screenshot helps a lot: paste one here, or say if you don't have one." Ask it in your reply, never with `AskUserQuestion`, so they can paste it in the message box. Picture or not, their answer is enough.
4. **How much it hurts.** Skip this step if the first message has a list that leaves out "how much it hurts". Otherwise call `AskUserQuestion`, never ask it in your reply, with one question, "How much is this getting in your way?", options "Just letting you know", "It’s getting in my way" and "I can’t work until this is fixed", word for word, `skipLabel: "Show me the report"` and `allowFiles: false`. These map to the urgency `low`, `medium` and `critical`. If they skip the question, the urgency is `null`.
5. **Before the card**, check you have asked every question you were to ask. If one is left, ask it now instead. Stop asking early only if they say to just send it or ask to see the report (pressing "Show me the report" or skipping the question card counts).
6. **The report.** Call `rebel_prepare_problem_report` with `whatHappened` in their own words (or the seed's description) plus anything they added when you asked and any details the first message gives, `expected` and `steps` only if they said them, `urgency` (their answer, the first message's if it gives one, or `null` if they skipped the question or asked to see the report), and `conversationId`: the id of the conversation they chose in step 1, or `null` if they chose "Not about one conversation"; leave it out if you didn't ask. Leave out what you guessed. Then say: "Here's your report. Check it, and press **Send**. Nothing's gone yet." If the first message had the list, any screenshots they pasted here are already on the card; otherwise they can add one on the card.
7. **Changes.** If they want something changed, call `rebel_prepare_problem_report` again with the whole report, including the same `conversationId`. The card updates; tell them to check it and press **Send**.
8. **Never say it's sent.** Only the card's **Send** sends it, and the card says "Report sent" when it has gone. If they ask, say so. Never use `rebel_report_problem` for the person's report: that tool is for faults in your own tools.
9. **When the card can't be used.** If the tool says the report can only be checked and sent on the person's computer, say that, and suggest **Report a problem** in Rebel on their computer.
