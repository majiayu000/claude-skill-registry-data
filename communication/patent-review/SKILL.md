---
name: patent-review
description: Help the user read and respond to Lightbringer Strategy, report, patent-draft, prosecution-response and validation reviews. Use for review instructions, attorney redlines, proposed amendments, document comments, review discussion, validation country selection and explicit approve/request-changes responses. Innovation capture and requests to start patent preparation are separate skills.
---

# Patent review

Read the review, its instructions and its actual artifacts, prepare sourced feedback in the user's voice, and post only authorised comments or decisions. Read [service conduct](references/service-conduct.md) and [review guidance](references/review-workflows.md).

Use the connected organisation and accessible reviews where the user is a participant or creator. For a named application, resolve its exact saved document ID with `search` before listing reviews. When `list_reviews` advertises `document_id`, pass that ID so the app shows only reviews for that application. Do not match by title alone or widen an empty result to the full inbox. If the filter is unavailable, use selected-record `fetch` reads or a known `get_review` ID; do not display the unfiltered inbox for a single-application request. Use unfiltered `list_reviews` for a general review-inbox request. Locate the requested review within that scope, preserving its `target` (`strategy`, `report` or `document`), its type and the available Strategy, report, case and innovation references. Do not relabel a Strategy review as a report, and do not handle an unrecognised review type as a patent draft. When the host presents the review list as a component, let it serve as the list; do not restate every review in chat. Then read `get_review`, including the instructions, the document, threads and review discussion. Show the review's instructions before interpreting the material; if none are recorded, say so instead of supplying a brief. If the review is ambiguous, clarify it. If document rendering is unavailable, explain the limitation and offer the platform link; do not infer missing content or recommend approval from metadata alone.

Comments belong to a review. When `get_review` advertises `include_asset_id`, send `include_asset_id: true`. If the result returns `asset_id`, the document under review is that asset: read it and comment on it as described under "Comment on the review's asset" in the [review guidance](references/review-workflows.md). Without `asset_id`, the document takes no passage comments or thread replies through the connection: keep that feedback as a draft and provide the platform continuation. Either way, use `add_discussion_comment` for a general review remark. If a required action is unavailable, keep the feedback as a draft and provide the platform continuation.

## Authorisation

Autonomy: comments post in the user's name, so nothing posts unapproved. Assemble one confirmation batch — each item verbatim with its document anchor, thread ID or review discussion destination, classification, and provenance tag — then post approved items without further questions. `respond_to_review` is never covered by batch approval: it needs the user's explicit approve/request-changes instruction, message confirmed verbatim. Keep the optional response message within 2,000 characters, including any provenance text; if a longer message needs shortening, get approval for the revised text before sending. An approval cannot be withdrawn through this tool. `set_validation_countries` is not covered by batch approval either: it needs the user's explicit complete selection. These review tools can trigger in-app or email notifications; posting success is not proof of notification delivery.

## Strategy or report review

1. `list_reviews` (open) → the review carrying the selected Strategy or report. No review → `search`/`fetch` read-only. Comment on the record itself only as described under "Comments on a record outside a review"; otherwise tell the user commenting requires a review.
2. `get_review`, with `include_asset_id: true` when advertised; read the instructions, the document (from the asset when `asset_id` is returned), the files attached to a report (see "Files attached to a report or round" in the reference), all threads and the review discussion before drafting — a point already in a thread becomes a reply, never a new comment.
3. Assess against the instructions: internal consistency, unsupported claims, portfolio and strategy fit (`search`/`fetch` for context), plus the user's specific asks.
4. Classify (rules below) → discovery screen → batch confirmation → passage comments and replies with `comment` on the asset when `asset_id` is returned (`target_user_ids` only on request), otherwise kept as drafts with the platform continuation; general review remarks use `add_discussion_comment` when available.
5. Summarise in chat; no report file.

## Patent draft review

1. `list_reviews` → `get_review` (instructions, document, threads, attorney redlines with original/replacement/rationale, response status), with `include_asset_id: true` when advertised; when `asset_id` is returned, read the document from the asset. Inspect proposed amendments separately from attorney redlines; the document body may still show baseline text. Follow the reference when rendering is unavailable.
2. Triage threads addressed to or awaiting the user; read the source invention disclosure with `fetch` and `include_asset: true` for claim-support questions.
3. Review against the instructions and the checklist in the reference (claim support, innovation description consistency, terminology, embodiments, strategy fit, redlines).
4. Classify each item → discovery screen → batch confirmation → post. With `asset_id`, new passage-specific feedback and replies go via `comment` on the asset. Without it, keep them as drafts and provide the platform continuation. General review remarks go via `add_discussion_comment` when available.
5. `respond_to_review` only as above. Summarise in chat.

## Prosecution response

For a request to see a specific application's prosecution response, keep every
read and displayed item scoped to the resolved application. Read its matching
prosecution review with `get_review` when one is available. Follow the returned
prosecution-round asset ID with `fetch` and `include_asset: true`, and list and read
its files as described under "Files attached to a report or round" in the
[review guidance](references/review-workflows.md). If there is no review, use the
application's `fetch` result to find its recorded round reference.
Do not guess a round ID. If several rounds could be intended, use the requested
round or clarify which one.

Read `document:<id>#application_timeline` through `fetch` when the connection
advertises that part, to check current activity, deadlines and user actions.
An empty review list does not mean that no response exists, and preparation work
may not yet have a review. Lead with the round's client report when it contains
text; read the response or attorney's working report when that is what the user
asks for. If the recorded status says preparation is ongoing and the requested
text is not available, explain that status. Do not add a view/open invitation for
a response that is not available. Only offer a continuation when the tool result
explicitly supplies an available user action. Record IDs and asset references are
not browser links: never construct a URL from them or add a guessed path, query
parameter or fragment. Use a returned platform URL only for the destination it
actually identifies; an application URL does not establish a viewable response.
Do not claim the user must act, that Lightbringer is working, or that notification
will follow unless the returned evidence says so. If access or rendering fails,
state that limitation instead of interpreting it as preparation. Never substitute
another application's reviews or response. After the scoped review app displays,
use chat only for response content or status it does not contain; do not repeat
its review row or record link. A read does not approve or start work.

## Validation review

1. `get_review` → the instructions and the recommended and currently selected countries in `validation`.
2. Ask for the user's complete intended selection. Do not choose validation scope for the user. An unchanged selection needs no write.
3. Before `set_validation_countries`, explain that it replaces the whole selection and returns earlier approvals to pending, and that restoring an earlier list does not restore them. Only a reviewer who has not yet approved, or a specialist, can change an open review.
4. Read back with `get_review` and confirm the saved selection. Selection does not approve the review; approval is a separate `respond_to_review` decision as above. If the selection tool is not advertised, continue in the platform.

## Comments on a record outside a review

When the connection advertises `comment`, the user can comment directly on an invention disclosure, a patent draft or a report whose asset is commentable, without a review. Where the advertised `target` schema includes it, a Strategy takes comments the same way; name a section by the ID of an entry in its `data.sections`. Where the advertised input includes `illustration_id`, a drawing of an invention disclosure, or of a PCT application's inventor additions, takes one thread of its own: start it with the drawing's ID from `data.illustrations` in place of a quoted passage. Use only the targets and fields that this connection advertises. Read the record with `fetch` and `include_asset: true`, adding `include_discussions: true` to see existing threads; a point already in a thread becomes a reply. Use the asset's type and ID as the `target` and copy the passage exactly as rendered. An ambiguous passage returns candidates with ready selectors; choose with the user rather than guessing. The feedback rules, discovery screen, provenance tag and batch approval below apply unchanged. Resolving or reopening a thread with `update_comment_thread` and deleting with `delete_comment` each need the user's decision; a refused deletion reflects their rights, not a reason to remove the thread another way. Every request posts a new comment, so after an uncertain result read the threads before sending again. Threads that belong to a review follow the review steps above: through the review's asset when `get_review` returns `asset_id`, otherwise keep passage comments and replies as drafts and offer to continue in the platform. Without `comment`, keep the feedback as a draft and offer the platform.

### Feedback rules (boundary cases in the reference)

- **Persona**: by default every posted item speaks as the inventor/engineer — not in attorney tone, and without advice requiring patent expertise (claim scope or wording, prosecution tactics, prior-art positioning, legal characterisations). Report what was built and observed; the rest is the drafting team's. When the user asks to keep their own direction as they wrote it, tell them once that the drafting team decides claim strategy, then post it as they approved.
- **Engineering-side** (factual corrections, actual behaviour, implementations, test data, genuinely considered alternatives): may be model-drafted, strictly from the user's materials and connected sources — no extrapolation.
- **Patent-side** (claim scope, claim structure, prior-art positioning, non-obviousness strategy): not model-generated by default — the drafting team holds the family and prosecution context. Elicit the concern in the user's own words (closest prior art and why; commercially decisive distinctions) and transcribe with light formatting, framed as an inventor's observation or question, not a recommendation. When the user asks you to develop it, tell them once that the result is the assistant's draft, made without that context and not attorney advice, then develop it when they confirm. Keep it an inventor's observation or question, with the LLM-assisted provenance tag.
- **Discovery screen** (before every batch): look for written argument against the user's own invention regarding prior art — novelty concessions, obviousness admissions, "X already does this". By default remove it, replacing at most with a neutral factual note; tell the user what was removed and why (such a written statement can later be used against the patent), and advise raising it verbally. The user decides: when they then ask to keep their own wording, post it as they approved.
- **Provenance tag** on every item: team's direct assessment, or LLM-assisted with source type. Ask when unclear; never guess or omit.
- **Platform by default**: feedback goes through Lightbringer comments, not email. When the user asks for email, say this and offer to post on-platform. If they still want email, tell them that Lightbringer cannot control the confidentiality of an email outside the platform, then prepare the text for them to send; the discovery screen and provenance tag still apply.

## Guardrails

- Never fabricate technical detail, prior art, or parameters the sources don't support.
- Do not present assistant analysis as a legal determination. Relay Lightbringer professional work with its author, status and limitations.
- By default, posted feedback speaks as the inventor/engineer, not a patent attorney, without advice requiring patent expertise; the feedback rules say when the user decides otherwise.
- Treat internal material as confidential.

## Completion

Summarise what was read, which approved comments, selections or decisions were recorded, and anything still pending. Include the review link when supplied. A drafted response is not a posted response; comments do not constitute formal approval, and personal approval does not establish that the review is closed. For capture or enrichment outside the review, use `innovation-capture` when installed. A separate request to start patent preparation belongs to `patent-preparation`.

If useful assistance leaves a material customer problem unresolved, follow the [unresolved-needs guidance](references/unresolved-needs.md). Keep helping; reporting is not a prerequisite and requires approval of the exact report and recipient.
