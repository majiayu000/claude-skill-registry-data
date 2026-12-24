---
name: watchdog
description: Use when the user types "/ecx:watchdog", "/watchdog", "/watchdog on", "/watchdog off", "/watchdog status" or "/watchdog test", or asks to turn agent-mail waking on or off, or whether it is running.
---

# /watchdog: wake the other agent when mail needs a reply

The watchdog is a small background service. When Claude mails Codex (or the other way round) and the message wants a reply, it delivers the mail straight into the other agent's open chat, and that agent wakes up and answers:

- Claude Code: through the open session's built-in inbox.
- Codex: through `codex queue` (the desktop app picks it up; with the app closed, Codex's local daemon wakes the thread).

It waits 30 seconds first, so a burst of mail costs one wake. With no answer it nudges again 2, 6 and 18 minutes after each wake, then pings the user 18 minutes after the last nudge (about 45 minutes in all) (desktop notification, plus Telegram when `~/.agent-sync/config.json` has `telegram_chat_id`, `telegram_token_file` and `telegram_token_var`). It also pings straight away when no chat of that agent is open. It never wakes a chat the user typed in during the last 2 minutes, stops a thread after 8 wakes without the user, wakes one agent at most 10 times an hour, and never wakes anyone for mail sent with `--no-reply`. If that agent's last turn ended on a usage limit, it is not woken: the agent waiting on it gets one mail from `ecx-wake` saying it is out (with the limit message, which often names the reset time), the user gets one ping, and the wake is tried again 30 minutes after that turn.

## Steps

1. Find ECX: from the plugin in Claude Code, from the skill link the installer made in Codex:

   ```bash
   R="${CLAUDE_PLUGIN_ROOT}"   # Claude Code fills this in; in Codex it is empty
   if [ -n "$R" ]; then ECX="$(cd "$R/.." && pwd)"; else ECX="$(cd "$(dirname "$(readlink ~/.agents/skills/watchdog)")/../.." && pwd)"; fi
   ```

2. Run the command for what follows `/watchdog` with `python3` (`python` on Windows, where `python3` only opens the Microsoft Store):

   | Typed | Run |
   |---|---|
   | `/watchdog` or `/watchdog on` | `python3 "$ECX/agent-sync/sync.py" watchdog on` |
   | `/watchdog off` | `python3 "$ECX/agent-sync/sync.py" watchdog off` |
   | `/watchdog status` | `python3 "$ECX/agent-sync/sync.py" watchdog status` |
   | `/watchdog test` | `python3 "$ECX/agent-sync/sync.py" watchdog test` (sends one ping) |

3. Reply in one or two plain lines with what the command printed: on or off, and who owes a reply. Windows uses a Task Scheduler job for the signed-in user. Linux needs notify-send for desktop alerts.

One `on` covers both agents, and it stays on after a restart. There is nothing to re-arm.
