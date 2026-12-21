---
name: repo-ready
description: Check whether a new teammate or agent can install, run, test and understand a repository using only its own docs, and list the fixes that help most. Use when onboarding people or agents, when setup is painful, or before inviting a team.
metadata:
  stage: start
---

# Is the repo ready?

Act like a newcomer who knows nothing but what is written down.

1. **Start cold.** Clone into a fresh temporary folder. Follow the README as literally as
   possible. Write down every step you had to guess.
2. **Startup.** Does the documented path reach a usable app? Note missing tools, variables,
   seed data and accounts. `.env.example` lists every variable, without real values.
3. **Validation loop.** Can one small change be checked quickly with a focused test, type check
   and lint? Are failures readable?
4. **Docs.** Do they match reality? Check each command and path.
5. **Agent guidance.** Is there a short `AGENTS.md`, a filled `.agents/project.md`, and a
   `verify-*` skill? If not, offer `kit-init` and `create-verification-skill`.
6. **Safety net.** CI on pull requests, a protected main branch, secret scanning, a lockfile.

Do not change the repository during the check. Never use production credentials. A problem on
your machine is not a defect in the repository.

## Output

One line each for startup, validation, docs, guidance and safety: works, works with friction,
or blocked, with the evidence. Then the top fixes, most useful first, with their size. Offer to
do the first one.
