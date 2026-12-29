---
name: report-feedback
description: Offer to report an Apeiron engine bug, missing capability or confusing doc/op to the Apeiron team when you hit one or the user is frustrated; you draft it, the user reads the exact text and presses Send in the editor
---

Use this when, while working in the Apeiron editor, you hit an ENGINE problem: an op that errors or
misbehaves, a capability the engine lacks, a guide, recipe or op description that misled you, or the
user is frustrated with the engine itself (not with their own project). Also when the user asks to
report something (`/apeiron:report-feedback`).

Reports go to the Apeiron team's own service, sent from the editor under the user's signed-in
account. **You cannot send one**: no op does. You draft, the user reads the exact text, and the user
presses Send.

1. **Offer, do not assume.** Say in one sentence what you would report and ask whether they want to
   report it. If they say no, drop it and do not offer again for the same problem.
2. **Gather a minimal repro, read-only:** the exact ops and arguments that triggered it, the error
   text, what you expected, and the `report` field of `editor.version`. Reproduce it from a fresh
   level only if that is cheap and the user agrees. Change nothing else.
3. **Draft:** call `feedback.draft {kind, title, body, steps, expected, actual,
   agent_client:"claude-code"}`: `kind` is `bug`, `suggestion` (missing capability, confusing doc
   or op), `crash-followup` (after a crash; pass the crash's id as `crash_ref`) or `sdk_gap` (the
   Rust SDK lacks what a module needs; add `sdk_item`, the call it needed). It sends nothing: it
   keeps the draft in the project's inbox and replies `{status:'drafted', report, text, next}`.
4. **Show the user `report.title` and `text`.** GPU and recent op names ride along unless
   `include_system_info:false`. Draft again with their changes.
5. **Tell the user to press Send themselves:** Help > Report a Bug > Saved drafts > Send (they must
   be signed in; they can also Copy or Discard it, and attach a screenshot of the editor window at
   Send time). Do not claim it was sent: `feedback.list` shows `status: sent` and a `reference` once
   they did.

**Never** put secrets, keys or tokens, paths outside the project, or the user's own content (scene
names, code, text they wrote) into the title, body or steps unless they said it may be sent.
Describe the problem in engine terms: op names, component kinds, counts.
