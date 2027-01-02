---
name: add-accord
description: Adds accord to this repository at one exact version, then walks the onboarding. Run it once per repository.
disable-model-invocation: true
allowed-tools: Bash(node --version), Bash(git rev-parse --show-toplevel), Bash(node "${CLAUDE_PLUGIN_ROOT}/bin/accord.mjs" ACCORD_VERSION init)
---

# Add accord to this repository

This skill sets accord ACCORD_VERSION up in the repository Claude Code is open in. It changes no other repository and never upgrades accord.

1. Run `node --version`. When it fails or prints a version below 22.12.0, say accord needs Node 22.12 or later on PATH, and stop.
2. Run `git rev-parse --show-toplevel`. When it fails, say this folder is not a git repository (run `git init` first, or open Claude Code in the repository), and stop. When it prints a folder other than the current one, say to open Claude Code at the repository's top folder, and stop.
3. Run `node "${CLAUDE_PLUGIN_ROOT}/bin/accord.mjs" ACCORD_VERSION init` in the current folder. The first run downloads accord ACCORD_VERSION once into a per-user cache.
   - On exit 0, go to step 4.
   - On exit 2 with a message that says the repository pins another accord version, the repository is already set up: say so, say that `/accord-upgrade` in that repository moves its pin, and stop. Do not run the command that message names.
   - On exit 2 with a message that says accord `could not be installed`, say that npm could not fetch accord ACCORD_VERSION (no network, the registry is down, or the registry does not hold that version yet) and that running `/accord-setup:add-accord` again with network access retries, later when the version was only just released. Do not run the command that message names.
   - On any other non-zero exit, show the message and stop.
4. Read `.claude/skills/accord-onboard/SKILL.md`, which `accord init` just wrote, and follow it from its step 1.
5. When that walk ends, say that the files `accord init` wrote are committed and pushed like any change, so teammates get them through git, and that this plugin is not needed again in this repository: it never upgrades accord, and `/accord-upgrade` does, from inside the repository.
