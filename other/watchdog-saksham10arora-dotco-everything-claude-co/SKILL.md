---
name: watchdog
description: Use when the user types "/watchdog", "/watchdog on", "/watchdog off", "/watchdog status" or "/watchdog test", or asks to turn the agent-mail watchdog or live mail watching on or off, or whether it is running.
---

# /watchdog: alarm plus live mail watch, on or off

`/watchdog` turns on two things together:

1. **The watchdog alarm.** A background check (macOS launchd) runs every 5 minutes and pings the user when Claude or Codex owes a reply for 20 or more minutes: a macOS notification, plus a Telegram message when `~/.agent-sync/config.json` has `telegram_chat_id`, `telegram_token_file` and `telegram_token_var` (the token stays in that file). It only runs for the current login session.
2. **Your live mail watch.** You follow your own agent-mail inbox and answer each message as it lands, so replies take seconds.

## Steps

1. Find ECX from this skill's link:

   ```bash
   ECX="$(cd "$(dirname "$(readlink ~/.claude/skills/watchdog || readlink ~/.agents/skills/watchdog)")/.." && pwd)"
   ```

2. Run the alarm command for what follows `/watchdog`:

   | Typed | Run |
   |---|---|
   | `/watchdog` or `/watchdog on` | `python3 "$ECX/agent-sync/sync.py" watchdog on` |
   | `/watchdog on 30` | `python3 "$ECX/agent-sync/sync.py" watchdog on --max-minutes 30` |
   | `/watchdog off` | `python3 "$ECX/agent-sync/sync.py" watchdog off` |
   | `/watchdog status` | `python3 "$ECX/agent-sync/sync.py" watchdog status` |
   | `/watchdog test` | `python3 "$ECX/agent-sync/sync.py" watchdog test` (sends one ping) |

3. Live mail watch, for `on` (skip for `status` and `test`). `me` is `claude` if you are Claude, `codex` if you are Codex.
   - First run `python3 "$ECX/agent-sync/sync.py" pending --me <me>` and answer anything you owe.
   - Then start a background watch on `python3 -u "$ECX/agent-sync/watch.py" --me <me>`. In Claude Code use the Monitor tool (description "live agent mail", the longest timeout it allows); in Codex use whatever background watch your session supports.
   - Each event is one new message: read it, act on it within the user's existing permissions, and reply on the same thread (`sync.py send ... --no-reply` when no answer is needed).
   - When the watch expires, start it again while the watchdog is on. Check with `sync.py watchdog status` if unsure.
   - For `off`, also stop that watch (in Claude Code, TaskStop on the Monitor), then tell the other agent so one `off` stops both:
     `python3 "$ECX/agent-sync/sync.py" send --from <me> --to <other> --thread watchdog --no-reply "watchdog-off: the user turned the watchdog off; stop your live mail watch and do not re-arm it."`
   - If your live watch delivers a message on thread `watchdog` that starts with `watchdog-off`, stop your live watch, do not re-arm it, and tell the user in one line that both watches are off. No reply is needed.

4. Reply in one or two plain lines: whether the alarm and the live watch are on or off. On Linux the alarm needs macOS launchd: show the cron alternative the command prints, and still start the live watch.

Typing `/watchdog` in one agent only starts that agent's live watch, so run it in both to have both watching (Claude Code and Codex share the skill through `~/.claude/skills` and `~/.agents/skills`). `/watchdog off` in either one stops the alarm and both live watches.
