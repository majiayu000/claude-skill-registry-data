---
name: ux-instinct
description: Build, fix and test web UI interactions, including shopping carts, chat search, message filters, drafts, keyboard shortcuts and 3D selection. Use for small frontend bugs, new features and pre-release usability tests in existing apps. Preserve the design. Skip styling-only edits, static content, docs and backend-only changes.
---

# Design first

For a small fix in an existing interface, start with the failing action and its handler. Reuse the current path. Verify the reported case and one nearby case that should keep working, such as typing in a field while a shortcut exists. Keep unrelated behavior and layout intact. Use a targeted check below only when it helps resolve the issue. Stop there for a localized fix.

Follow the user's brief, design skill and project system. They own the composition, typography, spacing, imagery, motion and component choices.

For a new app, build the designed screen and primary flow before loading interaction references. Include requested controls and accessible semantics from the start. For existing UI, use its current state as the baseline. For a review, inspect the interface without editing it.

Keep a reference to that first screen at the target sizes when possible. Identify its focal point and primary action. Preserve them through the next pass.

If a change affects the resting layout or obscures content, consult the relevant [visual review checks](references/visual-review.md). Keep controls accessible. A keyboard shortcut can use the same action as its button.

## Interaction pass

For editor checkpoints, test Tab out of the document and back. Make restore one undoable edit. Offer Undo beside the restore confirmation while it can recover that draft. Update feedback after typing, Undo and Redo. See [editor recovery](references/continuity.md#editor-recovery).

For chat drafts, reload the second of two rooms and check both drafts before sending one. Reload again. Check the untouched draft, cleared composer and expected history separately. Verify the recipient and keyboard focus on room entry and the next keystroke after Send.

For chat search or filtering, use `findmessage` even when the composer stays unchanged. Filter a derived list for the active conversation. Keep sender headers and counts aligned with visible matches. Check an empty result, clearing the query and switching rooms with an unsent draft.

For interactive 3D scenes, preserve camera bindings when adding keyboard selection. Make clearing a pick discoverable near its label. Keep isolation independent of selection. When a control disables itself, transfer keyboard focus to the next useful action. If reset exists, test Home after orbit, pan and zoom. Check the narrow viewport for clipped parts. See [viewer checks](references/commands.md#viewer-recovery).

For 3D picking, trace a click through the hit, highlight and visible label. Target a real element in the rendered body, outside the canvas. Markup in the document title is text. Reuse the viewer's existing overlay when possible. After editing, verify that the selector resolves and the text updates. Pick two distinct objects after resizing. Check that the label follows the highlight and an orbit drag leaves selection intact. Without a browser, inspect the final markup and handler together and report what remains untested.

After the design exists, identify what the user can actually do. Select only relevant checks for supported actions. Use none for copy, posters, infrastructure, or features being described or measured. Prefer a specific action over its broader category. Skip read-only equivalents of editing and respect exclusions.

Conversations
chat = exchange messages
findmessage = search or filter messages in a conversation
outbox = send despite interrupted connectivity
correction = edit or retract a sent message
dispatch = send at a later time
handoff = move a support request between people or channels

Writing and recovery
editor = compose extended text
reviewedits = decide on proposed text replacements
versions = inspect a past state of the work
edits = protect work being entered or saved
reentry = continue an interrupted task
snapshots = make a named checkpoint

Spatial interaction
media = navigate a viewer or use fullscreen
picking = select something directly in the scene
selectiontree = link scene selection with a hierarchy
framing = focus the camera around a target
manipulation = reposition or turn objects independently of the camera

Other workflows
sharing = share an item or change link access
invite = invite someone to join
returnpath = come back from sign-in or external payment
voice = interpret live speech, dictate text or issue spoken commands
deviceaccess = use a camera, microphone or device location with permission
arrival = enter a detail page directly or through a shared link
search = query a collection
personalization = choose interests or tailor recommendations
bulk = select rows, extend a range or act on several records together
undo = reverse removal, including clearing a basket or deleting selected items
checkout = edit a shopping cart or complete a purchase
purchase = add products, choose variants or change quantities
validation = correct invalid field values
submit = submit a form or recover an uncertain result
facets = narrow a catalog


Use the controls and the user's goal to choose up to three IDs above. Load them once from the skill directory with `python scripts/route.py checks ID ...`. Include the media ID and append `--scene` for 3D navigation if relevant. For support outside this map, pipe the brief to `python scripts/route.py preview` instead. If a project hook already suggested IDs, check that they cover the actual actions and run only one combined checks command. Skip irrelevant IDs. When Python is unavailable, read only the matching entries in [the catalog](scripts/library.json).

For reentry into a writing task or non-sensitive form, remember the active field and selection range with its draft. On return, offer a contextual Continue action or restore the range on intentional keyboard entry into that field. Keep focus still on page load. A selection change in an old tab must never recreate completed work. Honor an explicit pointer placement. Clamp the range after changes. Clear it with the draft after successful completion. Check a caret in the middle of the second field.

Trace what a user would try by reflex and where it would be a mistake. Patch the smallest relevant part of the implementation. Skip absent features. Preserve the renderer, content and storage keys. A simple chat needs draft continuity even if it has no attachments or threaded replies.

- Start with state, focus, keyboard, gestures, history and recovery. Reuse existing handlers and controls. Honor existing shortcuts, text entry and composition.
- Keep secondary actions in context. Show Undo after removal and batch tools during selection. Preserve discoverability, keyboard access and touch alternatives. Avoid permanent hints, duplicate controls and extra panels for optional features.
- If an action needs a visible change, use the host's components and visual hierarchy. Preserve the main content area. A viewer shortcut can use the existing fullscreen action. A conversation can preserve drafts without changing its navigation.
- Respect explicit scope. Keep visual changes needed for the brief, accessibility or a demonstrated usability problem. In a behavior-only task, leave unrelated markup and styles alone.

For deeper verification, use only the relevant sections of [two-tab edits, fine rotation, scheduled sends, message search, snapshots and tree selection](references/commands.md), [undoing review decisions, conflicting saves and orientation](references/decisions.md), [message corrections, document review, recovery and 3D selection](references/reentry.md), [conversations and viewers](references/continuity.md), [queues and dashboards](references/dashboard.md), [charts, linked views and tables](references/analytics.md), [purchases and progress](references/workflows.md) or [interruption cases](references/field.md).

For a requested usability study, design critique or blind comparison, see [evaluation](references/evaluation.md). For ambiguous scope, defaults, multi-channel handoffs, migrations or a before/after review, use the relevant [task checks](references/task-checks.md). For research-backed examples and limits when a behavior is ambiguous, consult [evidence and counterexamples](references/evidence.md) only for the active interaction.

If neither command nor catalog is available, use only the relevant fallback. In shared chat, keep one send ID per unchanged draft revision across tabs and retries. New typing is a fresh revision. In text review, undo the decision and replacement together. On a movable 3D object, Escape cancels the current drag and a committed drag is one undo step. Keep camera motion separate.

## Check both outcomes

Before handoff, use [testing with agents](references/testing.md) for requested usability testing, an A/B comparison or a high-impact flow needing independent verification. When the user asks for testers and the host supports delegation, launch the requested panel and feed verified findings back into the implementation. For a small change, keep verification local and proportional.

Load the final artifact in a clean browser when available. Check startup errors and perform the primary action. Repeat after the last change. If the app stores a recovery copy, close all tabs and open that copy through normal navigation. Read it, then reopen the original. Viewing a copy must leave the original unchanged. Require an explicit restore action to replace it. Exercise one conflicting context with synthetic data in an isolated test. Keep injected errors, delays and diagnostic controls out of the shipped flow unless explicitly requested. Compare the resting screen before and after at matching sizes, then trigger the changed state. Check icon-only buttons at phone size. Scroll past floating actions and try the controls underneath. For suspect overlaps or blank symbols, see [visual checks](references/visual-review.md). Look for clipped controls, displaced content, extra visual weight and lost focus. Remove incidental visual changes. Keep necessary fixes. Check that the result is apparent where attention remains after the action. For a consequential change, report the observed failure, the smallest fix and the retest. Separate measured behavior from inferred preference.

