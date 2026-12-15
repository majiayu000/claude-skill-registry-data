---
name: tweet
description: Summarizes the current Claude Code session in at most 280 characters, in the session's dominant language, always written by Haiku through a separate `claude -p` call (no tools, no hooks, nothing saved). Prints only, posts nothing. Use when the user asks for a tweet-sized summary of the session, for example "resume a sessão num tweet", "faz um tweet da sessão", "summarize this session in a tweet", "tweet this session". Triggers - /tweet or /housekeeping:tweet.
model: haiku
---

# tweet (the session in 280 characters, written by Haiku)

The script reads this session's transcript, keeps only the user's prompts and the text of the answers (no tool calls, tool output or thinking), and asks Haiku for one tweet of at most 280 characters in the session's dominant language. It checks that Haiku wrote it: if any other model answered, it shows nothing and fails. It needs `python3` and the `claude` command on `PATH`; it writes nothing but an empty working folder of its own under the Claude config directory.

Reply to the user in the user's language. The tweet itself is the tool's output: never rewrite, translate, shorten, lengthen or comment on it.

## Flow

### 0. Locate the script

The script ships with this skill: `${CLAUDE_SKILL_DIR}/scripts/tweet.py`. If `${CLAUDE_SKILL_DIR}` shows up unexpanded, use the path shown as "Base directory for this skill" when the skill was loaded, written out in full.

### 1. Run it

Run it with the Bash tool and a **timeout of 300000 ms** (a call to Haiku may take up to 120 seconds, and a tweet over the limit gets a second call):

```bash
python3 -I "${CLAUDE_SKILL_DIR}/scripts/tweet.py"
```

It summarizes the current session (Claude Code sets `CLAUDE_CODE_SESSION_ID` in the shell). Add `--session ID` only when the user names another session.

### 2. Show the result

- **Exit code 0**: show stdout verbatim, alone, in a code block. Nothing else is needed.
- **Exit code 1**: the tweet is over 280 characters even after a second try. Show stdout verbatim in a code block and say, in one line, how many characters it has (stderr says it).
- **Exit code 2**: there is no tweet. Show the stderr message and stop. Do not write a tweet yourself: a summary that Haiku did not write is exactly what this skill exists to prevent.

### Other options

- `--dry-run` prints the filtered text that would go to Haiku, and calls nothing. Use it only when the user asks what Haiku sees.
- `--json` prints `{tweet, chars, lang, model, session, input_chars, cut}`; `model` is the Haiku that wrote it.
- `--lang pt-BR` turns the tool's own messages (errors, the `--dry-run` header) into Portuguese; the tweet's language comes from the session.
