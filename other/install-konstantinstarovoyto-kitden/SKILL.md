---
name: install
description: Use when the `kitden` command is not found or is too old for a kitden skill, or the user asks to install or update Kitden.
---

Kitden is a separate open-source program; the kitden skills run its command. The user installs
and updates it; you install nothing.

1. Run `kitden --version`. If it prints 1.0.0 or later, nothing is missing: go back to the task.
2. Otherwise tell the user that Kitden is not installed, or is older than 1.0.0, and give them
   the install and update steps: https://github.com/KonstantinStarovoytov/kitden#get-started.
   Kitden runs on macOS and Linux, not on Windows.
3. Stop there. Do not run an install or update command yourself.
4. When the user says Kitden is installed, run `kitden --version` again and go back to the task.
   If the shell does not find it, ask them to open a new terminal.
