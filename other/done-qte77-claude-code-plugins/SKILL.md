---
name: done
description: Close out a finished task - docs and issues audit, open items, Status block, suggestions. Shortcut for the post-task checklist prompts. Started by hand; Claude does not start it on its own.
compatibility: Designed for Claude Code
disable-model-invocation: true
metadata:
  intended-tools: Read, Write, Edit, Bash
  context: inline
  stability: development
---

# Done

Close out the task just finished. Do the steps in order and report each in a short section.

1. **Docs.** Update what the change touched: CHANGELOG, root README, architecture or ADRs,
   roadmap, userstory, contract doc. Check that new URLs, env vars and CLI switches are documented.
   Edits follow the repo's branch and PR flow.
2. **Issues.** Close shipped issues with a comment; advance multi-item trackers, never auto-close them.
3. **Open items.** Open tasks, todos, issues, phases and blockers from the plan's remaining-work
   table, the issue tracker and `AGENT_REQUESTS.md` if the repo has one.
4. **`Status:` block.** Shipped (PR numbers), next, overall % of plan, blocked or deferred
   (and what is pre-staged).
5. **Suggestions.** High-ROI enhancements and things to delete. Suggest only; do not implement.
