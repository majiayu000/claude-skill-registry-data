---
name: schedule-task
description: Propose a schedule for a task that should run on its own, a prompt or a command the person registered, and add it after the person's yes.
---

# Schedule a task

Use this when a task should repeat: a daily report, a weekly check, a daily login script.

1. Read your schedules first: `vth bots schedules list <your id> --json`.
2. Choose what runs:
   - a prompt, run as a new chat turn of yours: write it with
     `vth bots files write <your id> prompts/<schedule>.md -` (the text on standard input);
   - a command the person registered for you, run with no chat turn (for example a login
     script that stores a fresh token): list them with `vth bots commands list <your id> --json`.
     If the one you need is missing, do not make one: give the person the command to type on
     their own terminal, for example
     `vth bots commands add <your id> broker-login --program /usr/bin/python3 --arg=/path/to/login.py --file /path/to/login.py --secret-env BROKER_API_KEY --secret-out BROKER_TOKEN`
     and `vth bots secrets set <your id> BROKER_API_KEY` (it asks for the value there).
     Never ask for a key, a password or a token in the chat.
3. Choose the time in the person's time zone and show the next five runs with `--dry-run`:
   `vth bots schedules add <your id> daily-login --name "Daily login" --command broker-login --repeat daily --time 08:30 --tz Asia/Ho_Chi_Minh --dry-run --json`
   (for a prompt: `--prompt-file prompts/<schedule>.md` instead of `--command`).
4. Ask the person: show the command and the next runs, and wait for their yes in this chat.
5. After the yes, run the same command without `--dry-run`. From the phone or in a scheduled
   turn vth answers `BOT_CONFIRM_REQUIRED` with the command: give it to the person to run.
6. Check it: `vth bots schedules run <your id> <schedule> --json` runs it once now, and
   `vth bots schedules log <your id> <run_id> --json` shows the output of a command run.
   Follow the `schedules` skill for every change, pause or delete.
