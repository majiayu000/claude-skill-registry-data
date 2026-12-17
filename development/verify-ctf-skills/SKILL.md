---
name: verify-ctf-skills
description: Drive the ctf-skills plugin in this repo the way a user does and capture proof, in Claude Code and Antigravity. Checks that every skill, slash command and subagent registers, validates the Antigravity load (gate G6), sends real user prompts, runs the exploit-script CLIs, and builds the web catalog. Use it after changing anything under skills/, agents/, .claude-plugin/, .antigravity-plugin/, scripts/ or skills/*/scripts/.
---

# Verify ctf-skills

The full skill is at `.agents/skills/verify-ctf-skills/SKILL.md`. Read that file and follow it.

The skill has a single copy in `.agents/skills/`, which Antigravity reads. Claude Code reads `.claude/skills/`, so this stub points it to that copy ([ADR 0005](../../../docs/adr/0005-dual-target-harness.md)).
