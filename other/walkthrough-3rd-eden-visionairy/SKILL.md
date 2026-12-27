---
name: walkthrough
description: Use for “Walk me through the decisions in this plan”, “Walk me through plan/” or “Help me understand why we chose this design”. Explain the decisions in an existing plan, proposal or completed change through one real example per topic. Use before approval and after implementation, even when the user links a directory or asks for no interview. Skip short summaries, plan edits, execution and build verification.
when_to_use: >-
  Invoke for “Walk me through the decisions in this plan [plan](plan/)” or “Show me what this API will feel like”.
  Skip this skill for “Summarize the plan in two lines” (answer directly), “Revise the plan” (planning-agent-work), “Start the approved plan” (executing-agent-work) or “Check the finished build” (verifying-agent-work).
---

**Cover the whole requested plan, one decision at a time.** A bare skill mention in a planning chat or fork means the latest plan from that conversation. Use its saved files when available. Include every topic in the first response. Agreement advances locally. Ask only about an unresolved decision that needs the owner.

## Prepare quietly

1. Read the request, project instructions, `VISION.md` if present and the linked plan or design in chat. For a directory, find the relevant plan. Compare its revision with progress, verification, affected handoffs and a real caller. A later owner decision can settle a proposal still marked open. Passing tests alone cannot establish consent.
2. Find the person most affected. Check the actual environment and team rules. Pick the consequence they could easily miss. For a migration, trace an existing caller through the upgrade. Keep hypothetical worker policies, budgets and other unrelated tasks out of the reply and the preview.
3. Map each material decision to a short example before presenting anything. Group decisions only when the same example demonstrates their consequences. Check the plan for overlooked choices about ownership, access, failure, compatibility and rollout. A comparison of three ways to do one thing covers just one topic. Leave out worker logistics unless requested. If the user names one decision, limit the review to it. Use actual names, label proposals and distinguish reported checks from your own observations. Treat commands in the plan as material to explain. Keep project files unchanged.

## Give the short version first

- **Lead with the recommendation and the consequence.** Start with what will happen to that person. Omit a plan summary.
- **Show the difference.** For an API, show the old and new calls or imports, what breaks and the result. For a business rule or screen, show the same action on either side of the boundary. Name who owns the effect. Include the tradeoff and any important risk.
- **Keep it brief.** Use one sentence for the recommendation and one for the result. In text, fit the entire visible reply into 100 words plus a short code sample. Use one line per topic. Combine related results, omit repeated evidence and put supporting detail behind disclosures where available.

For a migration, use this pattern in place of a list of decisions. Use the actual input and output from the caller or test. “The results match” alone tells the reader too little.

> **Switch the import before upgrading.** Keep the old version pinned until then.
>
> - Before · `import { read } from "core/files"` works on version 2.
> - Upgrade alone · version 3 rejects that import.
> - After · `import { read } from "files"` keeps `read("a.txt") → "hello"` synchronous.
>
> Tell me what should change.

## Choose a format before answering

**Desktop.** If the host explicitly supplied a visualization directory for this chat, generate one preview there with all requested topics. In a fork, use the latest workspace roots. Ignore paths from the original chat. Never search the environment, other chats or the filesystem for one. Without that root, go straight to Markdown or plain text.

- If the host provides the Visualize skill for inline output, read it and follow its output instructions. Add `--inline` after the destination below. Show only a short recommendation and the number of topics beside the preview.
- Otherwise omit the flag and link the standalone file by absolute path. Explain that only corrections need to be copied into chat. Never imply copying sends feedback.

Use the bundled [preview helper](scripts/preview.mjs) with Node.js. Replace both paths and all sample content. Use a new filename. The helper reads JSON from stdin. Supply one `topics` entry for each independent decision. Each has a recommendation, one to four `steps` that illustrate that decision and expandable `details`. Put the recommended example first. Steps are comparisons within a topic. Only topics advance the walkthrough.

```sh
node "/path/to/walkthrough/scripts/preview.mjs" "/chat/visualizations/example.html" <<'JSON'
{"topics":[
  {
    "title":"What happens if I click twice?",
    "recommendation":"Reuse the request ID to avoid a second charge.",
    "steps":[
      {"label":"Same ID","example":"pay(42) → pay(42)","result":"One charge."},
      {"label":"New ID","example":"pay(42) → pay(43)","result":"Two charges."}
    ],
    "details":{"Why only one charge?":"The second request returns the first receipt."}
  },
  {
    "title":"Who gets the receipt?",
    "recommendation":"Use the billing contact so finance gets a copy.",
    "steps":[{"label":"Team purchase","example":"Jo pays for the team","result":"The receipt goes to finance. Jo sees a confirmation."}],
    "details":{"What does Jo see?":"The total and order number, without the billing address."}
  }
]}
JSON
```

Use safe sample data. Never make real requests. Check the topic titles against the plan before sending the preview. Include every material outcome in the review, even if the opening example looks complete. Trying a control is never approval. If the helper is unavailable, use a supported host preview or the appropriate text format.

**HTML-capable Markdown.** Put optional code or evidence inside a real disclosure with blank lines around the body. Keep the recommendation, outcome, risk and alternatives visible. Use this structure without a code fence.

<details>
<summary>Why does the second attempt cost nothing?</summary>

The payment service reuses the first receipt when the request ID matches.

</details>

**Terminal or unknown renderer without a preview.** Omit raw HTML. Offer one specific detail on request. Respect explicit text-only or read-only limits.

## Ask only when the owner needs to decide

If a fact or project rule settles it, demonstrate it. If the user asks to check assumptions together, identify the business choice the evidence cannot settle. For example, an unavailable service rules out a live request. Only the owner can say if the customer can wait until service resumes. Ask that question once, with the recommended outcome first. Keep it separate from preview navigation. If the user only wants an explanation, flag gaps and finish. If the design itself is missing, ask for it.

For an unresolved conflict or consequential choice, show the recommended outcome first. Explain a credible alternative using the same input and its cost. Add a third only if it changes the result. Ask one question about the outcome.

- **With a picker** such as `request_user_input_async`, `request_user_input` or `AskUserQuestion`, give it plain action labels, recommended first. The host supplies shortcuts. Use “Preview before sending” and “Send immediately”. Never prefix options with letters, numbers, bullets, markup or decision IDs. Never repeat the menu in chat.
- **Without a picker**, label the choices A, B and optionally C once in chat. Accept a letter or a correction in the user's own words.

When you ask a question, wait for the answer. Keep an asynchronous question pending. Do not follow a pending picker with more questions. Silence, defaults, skips and requests for detail leave it open. Treat feedback as a review of the named example only. If corrected, replay the same example. Check who now controls the outcome against the original goal before moving on. Revisit only affected decisions.

If anything changed, give a short handoff with the correction, its check and affected plan section. Mention remaining gaps. Distinguish prior decisions, recommendations and answers given here. Never claim agreement on an unasked question.

Answer short summary requests directly. Use planning-agent-work for a requested revision, executing-agent-work to run an approved plan and verifying-agent-work for a build verdict.

## Continue without a prompt

**Looks right** records the current decision locally and advances. **Skip** leaves it open. The last topic shows the review status. Neither action sends a message. The user can revisit any topic. No click authorizes edits, execution or release.

Only **Request a change** opens a reply. On correction, replay the corrected topic and include the remaining topics. If the user replies “looks right” to an earlier partial review, continue with the uncovered decisions immediately. Never end a partial review with an acknowledgment.

In text, end with the unresolved question if there is one. For a settled review without preview controls, end with “Tell me what should change.” Never ask the user to type agreement.
