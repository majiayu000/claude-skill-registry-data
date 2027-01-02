---
name: catchup
description: Use when the user says "/ecx:catchup", "/catchup", "catch up", "what did I do in the other session", "read my last session", "continue from the app", "continue from terminal", or wants to pick up a Claude Code conversation from another window (terminal or desktop Code tab).
---

# /catchup: pick up another window's session

Claude Code already resumes sessions natively. This skill finds the right one and uses that, instead of pasting a raw transcript into this chat.

## Step 1: Find the session

Run the finder with `python3` (`python` on Windows, where `python3` only opens the Microsoft Store). It leaves this chat out by its id:

```bash
python3 "${CLAUDE_SKILL_DIR}/catchup.py" --session "${CLAUDE_SESSION_ID}" list
```

In Codex, or anywhere `${CLAUDE_SKILL_DIR}` was not filled in, use `~/.agents/skills/catchup/catchup.py` and drop `--session`. A keyword after `list` is not supported; to find sessions by topic run it with the keyword instead of `list` (step 3's fallback).

Pick the session the user means: the latest by default, a number they gave, or the one whose first line matches their words. If two fit, ask which.

## Step 2: Do what they asked

- **"Continue there" / "move it here":** tell them the command, don't run it. Terminal: `claude --resume <id>`. To move a terminal session into the desktop app, type `/desktop` inside it. The desktop app continues the same session, not a copy.
- **"What happened there?":** if the session is still open in another window, don't run anything against it: message it instead (in the desktop app, `ListAgents` then `SendMessage`), since two writers on one session can lose messages. Otherwise ask it directly, in a fork so its transcript is untouched:

  ```bash
  claude -p --resume <id> --fork-session --output-format json "Summarize this session for a teammate: decisions made, files changed, anything sent or pushed, and what is unfinished. Be specific, under 300 words."
  ```

  Report the `result` field. That session's own model answers from its full context, tool calls included.

## Step 3: Fallback

If `claude -p` fails (not signed in, offline) or you are in Codex, print the text instead: `catchup.py --session "${CLAUDE_SESSION_ID}" <n | all | keyword>`. Say plainly that it shows text messages only, without tool calls or results.

## Step 4: Brief the user

---
**Caught up from <date> session <id>**

- What happened: <1-3 bullets>
- Left unfinished: <anything open>
- Sent / shipped: <emails, commits, pushes; flag any not logged in `.remember/hot.md`>

**Continue it with `claude --resume <id>`, or pick up here?**
---

## Rules
- Never invent what happened. Report only what the session's answer or the transcript shows.
- If no other session exists yet, say so plainly.
