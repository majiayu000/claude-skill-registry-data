---
name: actions-review
description: "Go through the person's Actions with them: clear done or stale items once they agree, ask what unblocks Actions, offer dates, then work through drafts."
---

# Go through my Actions

First, read `rebel-system/skills/operations/actions-review/SKILL.md` on launch and on each turn that continues the review. You can read other files alongside the skill, but wait for the skill read to return before calling an Actions tool, asking a question, consulting an Operator, showing a draft or sending email.

On launch, read the scoped Actions and their evidence before consulting Desk Clearer once, if available. Wait for the consult result before asking anything. Be brief and decisive.

After an answer, don't start again, consult again or show an answered card again. Carry on from the card they answered:

- **Receipt:** finish step 3, then step 4.
- **Step 4 questions:** finish step 4, then step 4a.
- **“More” after a dates card, typed or given as the answer:** resume step 4a from Read. “More” gives no consent to save. Recover the previous page's looked-at IDs as described there and use the same Dates card format.
- **Dates card, or a question about it:** step 4a, from Consent. If any part is unclear, save nothing and ask what they meant.
- **Draft card:** step 5.

## 1. Load

Pass the launcher’s `timeZone` on every Actions read, including `rebel_inbox_query`, `rebel_inbox_list` and `rebel_inbox_get`. Omit `return_json` so saved dates are shown in that time zone.

Read `Chief-of-Staff/README.md` and `rebel-system/operators/desk-clearer/OPERATOR.md` for verdict definitions. Query active Actions with `rebel_inbox_query` using the requested scope. Use `sortBy: 'dueBy'` for urgency order, including undated Actions that match the scope. For High/Medium/Low, filter the results of every read by each row's stored `priority`. In a priority-scoped review, wait for the Action read and confirm the row still matches before writing. Use `urgent`, `important` or `quadrant` only if the person explicitly asks to filter by that flag or quadrant. Reads cap at 500. Apply unsupported scope (tags, time lists, source, search) from Action fields: Someday is `someday: yes`. Else use due (Today includes overdue), then draft or question (Today), then relevant date. With none, Today if added today, else This week. State scope and gaps in the receipt. **Remove future-snoozed items from the batch entirely**: no numbered row, consult, verdict, count or draft. You may say an item was skipped because it's snoozed; never number or judge it.

Take at most 40 Actions. Say what you are doing: “Looking through your Actions; your summary comes in a minute or two.”

## 2. Judge once per batch

Gather evidence using [morning triage, step 4](../morning-triage/AUTOMATION.md#4-check-for-completions-targeted-searches), the single home of the evidence rules. Apply those definitions, including in fallback. Evidence must close the exact requested outcome.

If an Operator id ending `::desk-clearer` is in `<operators_available>`, prefer the Chief-of-Staff space's copy and consult only it. Wait for the batch's evidence reads to return before calling it. **The batch goes in the `sourceMaterial` argument, never in `focus`**. Keep `focus` to the task: verdict and reason per number, up to four unblocking questions, voice note; preserve the Operator's reply format inside `perspective`. Map numbers 1..N back to Action ids locally. `sourceMaterial` contains only whole rows like `1 | Review proposal | Acme Corp | 2026-11-16 | automation | Approved; review recorded`. No header, database ids or evidence-file paths, including for excluded items. Send up to 40 whole rows per batch. Name the filter in `callerContext`.

Any missing, duplicated or unrecognised number stays unchanged; never infer its verdict. **If no advertised id ends `::desk-clearer`, do not call any Operator or invent an id**: use morning triage step 4 yourself and include exactly “Sorted with Rebel's standard rules.” in the receipt. Do the same if the consult fails. Honour any consult degradation warning.

## 3. One receipt, then approval

**Fallback receipt first line:** start the approval card's `context` with “Sorted with Rebel's standard rules. Press the button on desktop to add Desk Clearer and teach it your own rules.” when Desk Clearer was absent or failed. Saying it only in the closing reply is too late.

In the approval question's `context` (at most 600 characters), give coverage (“40 of your 300 Actions, most urgent first”), judged count, `Done: N; Stale: N; Needs you: N; Left as is: N` (including zeros), connector work, unavailable evidence, “Ask me to put any back” and where restored items live. In `exactContent`, give **every full Action title in the batch**, verdict and reason, one per line starting `- `, even for unchanged items. Copy the consult's verdicts without relabelling or merging titles; count rows, not questions. Missing verdicts are `leave`.

Use one `AskUserQuestion` with **only the receipt decision**: **Apply all / Let me choose / Not now**. Always show it and never merge it with the dates card. When nothing is done or stale, ask “Nothing to archive. Apply all to go on to date suggestions?” Keep step 4's questions for a separate card after this answer. Archive nothing before the answer. “Apply all” approves only the receipt's done/stale set. “Let me choose” needs their specific selection before changing anything, then continue to step 4; “Not now” applies nothing and stops the review. Archive exactly the approved set with `rebel_inbox_update`: `archived: true`, `resolution: 'completed'` for done or `'stale'`, exact `expectedTitle`, `evidenceNote`, and `expectedThreadId` when referenced. On an identity conflict, re-read and show the change rather than applying old approval. If a snoozed item returns 409, leave it alone and say “Archive it yourself or unsnooze first.”

## 4. Up to four questions

After receipt approval, including **Apply all** with zero to archive or approval of a subset, continue to questions and dates even if there are no drafts. Ask only what is needed to unblock an Action, e.g. “Which day should I book?” Use one `AskUserQuestion` card, at most four questions, two to four options each. Use Desk Clearer's choices, or pick them yourself in fallback. Keep draft review for step 5 and avoid asking whether to show a draft. In **each question's `context`**, say what it helps decide, with the full title when it is one Action. When it helps decide several Actions, list their full titles in `exactContent`, one per line starting `- `. Don't ask what to work on first, or about due dates or snoozes: step 4a covers those. Then always go on to step 4a, whatever they answered and even if there was nothing to ask, unless they stop the review.

An answer approves completion of **exactly those named Actions** only when the answer is itself what the Action asked for (choose, decide, pick). When the decision still has to be carried out (approve or pay in a system, book, reply, send), keep the Action open: carry out the decision in step 5 with normal approvals where tools can, or hand it back with the decision and missing next step. Archive those completions with `resolution: 'completed'`, exact `expectedTitle`, and **quote their entire answer verbatim** in `evidenceNote`: `You answered: "<their exact answer>"`. An unanswered/deferred choice approves nothing. Other Actions still need the receipt; when an answer only makes one look pointless, use `suggestResolution` so they confirm it. An answer never authorises sending a message.

After the updates, send a chat message with **one bullet per cleared Action, using its full, unchanged title**. Send it before the dates card, and keep cleared Actions out of the card.

## 4a. Offer dates

If they ask for dates at any other time, start here for the current scope, with no new receipt and no drafts.

- **Read.** Before drafts, use `rebel_inbox_query` with the same scope and `status: 'active', dateEligibleOnly: true, sortBy: 'addedAt', sortOrder: 'asc', limit: 500`. Start at offset 0. Use the launcher's `Scope Space path` (or `space: null` for Unfiled). Pass `search` and matching `searchMode` when they preserve scope. Apply scope the query cannot express to the returned rows, including a Space name without a path. Leave saved dates alone, even if they disagree with the title.
  - On “more”, find the last dates card's turn in `<prior_turns>` or with `inspect_prior_turns`. Inspect that turn for its final successful dates count query and use `get_tool_call` to read its inputs. For `use_tool`, read the query arguments under `inputs.args`. Reuse that query's scope and its full `excludeIds` on this page's first read, with `limit: 500`. If you can't recover the IDs, rerun the scoped dates query without exclusions. Skip rows whose exact titles appear on earlier dates cards in this conversation and add their IDs to the looked-at list for the fresh count. Actions left undated earlier may come up again.
- **Propose.** Judge the rows in server order until you have three proposals or run out. Continue the read with the tool's pagination if needed. Add every judged ID to the looked-at list, including any you leave undated. Offer a deadline with finish-by evidence. “Check back”, “when they reopen” and “follow up” call for a snooze on the stated return day. Offer a priority change, alone or with a date, only with evidence and the launcher's “Squadron is known off” signal. Look weekdays up in the launcher’s Days ahead list. For a day not listed, use a date stated in the evidence or ask; never compute a weekday by hand. For a day with no specified time, send `YYYY-MM-DD` with its `timeZone`; Rebel resolves the deadline to local end of day and the snooze to local midnight. Never compute an instant for a date-only day. For a specified time send ISO with offset. Ask if a date or zone is missing or invalid. Snoozes must be in the future and within 366 days.
- **Count.** If there are proposals, run one final scoped dates query with `limit: 1`, no offset, and `excludeIds` containing the looked-at IDs you have, including previous pages. If you applied scope to the results yourself, also exclude the IDs outside that scope, reading all pages first to identify them if needed. Use the total the query prints as M. The preview row from this count query is for counting only. Report incomplete coverage in chat if a read is incomplete or search misses draft text.
- **Dates card.** Skip an empty card. Otherwise use one `AskUserQuestion` with the single question “Apply these changes to your Actions?”, header “Dates”, and the three options below. Use the same question and options on every page. In `exactContent`, put only the numbered proposal rows in server order, with exact full titles and changes. Show “Due” or “Snooze until” with weekday and date (year if needed), plus time and zone if specified. For priority changes, show the current level, e.g. “Set high priority (now medium)”. If M is above zero, put the count in `context`, with the number in place of M: `M more Actions to look at. Say “more” to continue.` For one, use `1 more Action to look at. Say “more” to continue.` If M is zero, say `There are no more Actions to look at after these.` in `context`. Keep the card plain text, with no notes about sources, skill references, links or Markdown. Leave `sentence` and `dissent` empty.
- **Consent.** Use these exact option labels, with their descriptions in separate fields:
  - "Use these changes"
    Description: Apply the changes shown.
  - "Let me choose"
    Description: Use the numbers to pick or edit changes.
    Set `requiresInput: true`. In `inputPlaceholder`, use the number and change from one row on this card, copying the weekday and date as shown for a dated example (e.g. “1 Due Friday 25 December” when that is row 1's change).
  - "Skip for now"
    Description: Carry on with the review without these changes.
  The answer covers only rows shown; accept clear choices and edits, including swapping deadline and snooze. Add no unasked-for fields. If any part is unclear, save nothing yet. Ask one plain question (no fill-in blanks), quoting their own words, naming possible rows and saying which clear changes are waiting. Do not ask again about anything their answer settled. After the reply save all agreed changes. Skip for now saves nothing. Archive and Send approvals are separate.
- **Save.** Refresh the same scoped query once after approval with `limit: 500` and without the date filter or ID exclusions. Wait for its result before issuing any update. Match each approved row by its exact full title among all refreshed rows. Leave it and say why if that title is not on exactly one row, the row is out of scope or now has a deadline, future snooze or Someday status, or its displayed priority has changed. Use one `rebel_inbox_update` per valid approved row with the refreshed `id`, the card's exact title as `expectedTitle`, and only the approved `dueBy`, `snoozedUntil` or `priority` fields, plus the launcher's `timeZone` whenever sending `dueBy` or `snoozedUntil`. Omit date fields for priority-only changes and always omit `relevantDate` and `someday`. Name failed or uncertain writes by title and check state before retrying. Stop work on successfully snoozed rows.

During a review, continue to drafts in step 5 after saving, skipping or finding nothing to offer. Show further date proposals only after the person says “more”; otherwise go on to step 5.

## 5. Work through the rest

On each new turn, re-read the affected Actions. Wait for the results and re-check any changes before acting.

For a reply or message, write in the person's voice using the consult's voice note. Show **one draft per turn** with `rebel_canvas_view` as a `draft` section with recipient and fields, even when an address is unknown: leave that field empty for the person to fill. Never write draft text in your reply; **end the turn** after the card. Follow the draft-card rule in `rebel-system/AGENTS.md`. Never call a send tool before the card's **Send**. Feedback means revise and show the card again. After Send, use the connected tool with the **edited card content**, including its recipients and subject, then mark the Action completed only after confirmed success. Receipt approval is not draft-send approval.

Do other Actions with normal approvals, snooze when asked (always send the launcher’s `timeZone` with `snoozedUntil`), or hand them back with the missing next step. Do not work on snoozed Actions.

## 6. Close

Say what was cleared, what remains and why. Offer the next batch of Actions by querying again; never skip by position, since archives shrink the list.
