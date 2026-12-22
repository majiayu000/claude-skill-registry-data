---
name: completion-notify
description: >-
  Play one local sound just before the final reply after a substantive task
  such as coding, debugging, refactoring, building, testing, or multi-step
  analysis. Use automatically at task completion or when the user requests
  a completion sound. Skip brief Q&A, clarification requests, and progress updates.
---

# Completion sound

Use this skill in any agent with local shell access. After finishing the work
and verification, run the command for the shell host as the last tool call
before replying. Play at most one alert per task, regardless of the number of
steps or agents involved. Only the agent delivering the final reply should play it.

Skip playback if the user requests silence, the host already sends a completion
sound, or the shell is remote or headless without local audio. If playback is
unavailable or fails, continue with the reply. Never install packages, request
elevated permissions, or change audio settings for a notification.

## Windows (PowerShell)

```powershell
try { [Console]::Beep(880, 150); Start-Sleep -Milliseconds 60; [Console]::Beep(1175, 220) } catch {}
```

## macOS (POSIX shell)

```sh
afplay /System/Library/Sounds/Glass.aiff 2>/dev/null || :
```

## Linux (POSIX shell)

Use the desktop sound theme when available. Otherwise, use the terminal bell
if the shell has an interactive output terminal. Some terminals mute the bell.

```sh
if command -v canberra-gtk-play >/dev/null 2>&1; then
  canberra-gtk-play -i complete 2>/dev/null || :
elif [ -t 1 ]; then
  printf '\a'
fi
```
