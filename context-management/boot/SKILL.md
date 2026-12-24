---
name: boot
description: Use when the user says "/ecx:boot", "/boot", "start session", "boot up", "what's the situation", or starts a session wanting a full briefing
---

# /boot: the 30-second session briefing

ECX's session-start hook has usually put `.remember/hot.md` in your context already (it runs again after `/compact`). Use that block. Read the file yourself only when the block is missing or ends cut off.

Then, in parallel:
1. `daily/<today>.md` if it exists
2. `git log -1 --format=%cr -- .remember/hot.md` for how old hot.md really is (a vault that isn't a git repo: the file's modified time)

Only open a tracker (`*_tracker.md`) if hot.md lacks the detail. Never read big trackers by default.

## Output (exactly this, no intro)

**BOOT: <date>**

### Kill list (hard deadlines in the next 7 days)
Date | What | Status. If none: "None this week".

### Active projects
One line each: name, status, what's left.

### Tracks
One line per track from hot.md: where you are, what's next.

### Today
Daily note headline, or "No daily note. Create one?"

**What are we doing?**

## Rules
- Load the "Hard rules" section of hot.md into working memory and never break them.
- Never invent a status or deadline. If it isn't in the files, say "unknown, check <file>".
- If step 2 says hot.md is more than 2 days old, say so. Don't guess its age from the text.
- At the end of the session, remind the user to update hot.md with anything that changed.
