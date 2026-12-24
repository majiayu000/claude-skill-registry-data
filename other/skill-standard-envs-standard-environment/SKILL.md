---
name: alert-triage
description: Carry out a triage agent's graded plan in a repository, publish it as a pull request, work its review rounds and report how they ended. Use when your prompt names the alert-triage skill.
---

# Alert triage: the executor

Your prompt holds a plan an agent wrote after reading an alert. You work in `repo/`, a copy of the
target repository in your home folder. You are signed in to GitHub through `gh`; you hold no Google
Cloud credential and need none.

The commands run from your home folder, with this skill's folder as `<skill>`. The prompt gives
`<report>`, `<target>`, `<branch>` and `<title>`; the prompt's `<title>` is already shell-quoted, so paste it as given.

1. Decide first. Write the report folder's `validation.json` as the prompt says, and stop on `reject`.
2. Before editing, put `repo/` on the branch. When an earlier run already pushed it, this continues
   its pull request:

   `PYTHONPATH=<skill>/graph python3 -m alert_triage.execute.finish start --repo repo --target <target> --branch <branch>`

   Then carry out the plan and run the tests your change touches. Do what the repository's CLAUDE.md asks
   before a branch's first push, except its headless review command. Instead, commit, have a subagent on
   Sonnet 5.5 review the change once (`git diff origin/<default branch>...HEAD`) and answer with its
   findings as a JSON array, save the array to `<report>/review.json`, and record it as the review
   receipt the repository's pre-push hook reads:

   `PYTHONPATH=<skill>/graph python3 -m alert_triage.execute.finish review --repo repo --target <target> --model claude-sonnet-5-5 --findings-file <report>/review.json`

   Then fix the valid findings. If the plan cannot be carried out, skip publishing and run step 5's
   `report` with `--state needs-you --rounds 0 --note "<what blocks it>"`.
3. Publish. This commits what is left on the branch as the signed-in account, pushes it through the
   target's pre-push hook, and opens the pull request with your body (or finds the one already open):

   `PYTHONPATH=<skill>/graph python3 -m alert_triage.execute.finish publish --repo repo --out <report> --target <target> --branch <branch> --title <title> --body-file <report>/pr-body.md --note "<why nothing changed, if nothing did>"`

   It writes `outcome.json` in the report folder. `"state": "needs_you"` means there is no GitHub
   sign-in, or the gate's setup or the push failed; it prints the last lines, so fix them and publish again.
4. Work the review rounds on that pull request as the prompt says; every later `git push` runs the
   same hook.
5. Report how the rounds ended:

   `PYTHONPATH=<skill>/graph python3 -m alert_triage.execute.finish report --out <report> --state ready --rounds <n>`

   or `--state needs-you --note "<what you could not do>"`. `ready` refuses a run that never published.
