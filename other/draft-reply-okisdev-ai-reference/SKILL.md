---
name: draft-reply
description: Read an issue, pull request, or chat thread, work out what the other side is asking against the code, and draft a reply in the user's voice to approve before it is sent, then send it and close, request changes, or file the follow-up, when asked to draft, write, or answer a reply, or to write the review summary for a PR's author after its fixes landed.
argument-hint: "<issue-pr-url|thread> [stance...]"
---

## Context

Repository: !`gh repo view --json nameWithOwner -q .nameWithOwner 2>/dev/null || echo "unknown"`
My login: !`gh api user --jq .login 2>/dev/null || echo "unknown"`

## Instructions

**The one rule: nothing is sent, closed, or submitted as a review until the user approved this exact draft in this conversation, and the draft says what the user decided, not a softer version of it.** The bar is a reply that answers the whole thread, holds up against the code, and reads as if the user had typed it in that channel. Open [examples/github.md](examples/github.md) or [examples/chat.md](examples/chat.md) before drafting, and check the draft against [examples/rejected.md](examples/rejected.md).

### Process

1. **Parse `$ARGUMENTS`**: the target (a GitHub URL, a chat thread named by person or channel, or pasted text), the stance the user gave ("close it, we won't support this"), and the action after sending (close, request changes, approve, or open a follow-up issue). Without a stance, recommend one from the findings of step 3 for the user to confirm with the draft.

2. **Read the whole thread**, back to where the topic starts. On GitHub, also read the linked issues and pull requests and the author's other ones in this repository (`gh search issues --repo <o>/<r> --author <login>`, and `gh search prs` with the same flags), because a reply that ignores an earlier exchange reads as not listening.

3. **Check each ask**, explicit or implied, against the tree, the git history, and open or merged pull requests. Mark it done (with the commit or PR link), in progress (with the PR), or not started. Report this to the user in the user's language before the draft, and when it contradicts the stance, say so and let the user decide.

4. **Draft the reply.**
   - Put the verdict in the first sentence, then the technical reason in one or two sentences. Thanks come after the verdict, never before it.
   - Make no promise and no invitation the user did not make, because others act on what a maintainer offers.
   - Use the register the user's instruction files set for that platform, and otherwise the thread's own language and tone. A chat reply is short and has no headings, and Slack takes mrkdwn (`*bold*`), not markdown.
   - Leave out any trace of tooling and anything from another private conversation.

5. **Show the draft unsent.** Say plainly that nothing has been sent and that it waits for the user's approval. Show the target, the action that follows sending, and the exact commands with the drafted body inside, so that what the user approves is what runs:
   - Comment: `gh issue comment <n> --body-file - <<'EOF'` … `EOF`, or `gh pr comment` in the same form.
   - Review: `gh pr review <n> --request-changes --body-file -` with the same heredoc, or `--approve` or `--comment`.
   - Close: `gh issue close <n>` with `--reason completed`, `--reason "not planned"`, or `--reason duplicate --duplicate-of <original>`; `gh pr close <n>` takes no reason.
   - Chat: the messaging tool's send call.

6. **On approval, run them as shown.** Create a follow-up issue first and put its link in the reply, then send the reply, then close. Read the posted comment or message back and report its link.

### Takeover review

`approve-pr` or `ship-pr` asks for this review body when you changed the code of a PR's author, and so does a user who wants the review summarized after fixes. Follow step 4 with one more rule: **say only what the diff cannot.**

- Diff the author's baseline, found with [references/takeover-review.md](references/takeover-review.md), against the head.
- Write a message to the author in prose, with no headings and no fixed sections such as "what we modified". Number items only when the author has several to act on separately.
- Open with the verdict and the one reason it holds. Then give the judgment the patch does not show: why this approach beat the one it displaced, the trap the next reader falls into, and what you left undone and why.
- Critique the code at a baseline `file:line`, never by what a bot said. Separate what you ran and what it printed from what you only read, which is a suspicion.
- Open whichever of [examples/review-clean.md](examples/review-clean.md) and [examples/review-blocking.md](examples/review-blocking.md) is closer before writing.
- When `approve-pr` or `ship-pr` asked for the body, return it to that caller to post instead of holding it for approval, because the caller already has the user's go.
