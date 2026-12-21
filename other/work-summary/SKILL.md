---
name: work-summary
description: Summarize what was shipped in a day, week or other period from git history, for a standup, status update or retrospective. Use for "what did I get done", "weekly review", "standup" or "summarize this week".
metadata:
  stage: learn
---

# Work summary

1. **Resolve the period** into concrete dates. "This week" starts on Monday. Say the range you
   used.
2. **Read the commits** by the current git user, or the people the user names, across all
   local branches:

   ```bash
   git log --all --no-merges --since=<date> --until=<date> --author="$(git config user.email)" --stat
   ```

   Add merged pull requests if `gh` is available. If the git email is missing, ask.
3. **Read the diffs** of the important commits. Subjects can mislead.
4. **Group** by result, not by file. Skip formatting and small renames.
5. **Write** the summary.

Describe what changed. Do not guess motives or hours. Uncommitted work goes under "in
progress", or is left out. Keep secrets, customer names and private details out, because
summaries get shared.

## Output

- One or two sentences that stand alone.
- Two to five bullets for the main changes, with pull request or commit references.
- For a week: a line on the mix of features, fixes and cleanup, and what comes next.
