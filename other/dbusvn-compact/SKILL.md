---
name: dbusvn-compact
description: Compress this session into a checkpoint file for a fresh start. Use for /dbusvn-compact.
---

Compact the current session so a new session can continue without the full history.

Write `SESSION_CHECKPOINT.md` with these sections. Put it in the project root; an
OpenCode install writes it to `~/.config/opencode/SESSION_CHECKPOINT.md` instead.
When the chat has no writable project folder, print the checkpoint in the reply
instead of writing a file.

1. **Goal** - what the user is trying to achieve, one or two lines.
2. **State** - done, in progress, blocked.
3. **Decisions** - what was chosen and why.
4. **Files** - paths that matter, one line each.
5. **Verify** - exact commands that confirm the current state.
6. **Next** - the next one to three steps.
7. **Open questions** - anything still waiting on the user.

Keep it under 60 lines. Facts only, no chatter, no secrets, English. Keep the
paths and commit ids exact.

Then reply with a five-line recap and the checkpoint path.
