---
description: Take a product from idea to finished code with long unattended Claude Code runs. Run it in your project folder. It does only the next missing step (spec interview, project setup, milestone plan, run commands, questions waiting for you) and ends with the one next command.
disable-model-invocation: true
allowed-tools: Bash(python3 ${CLAUDE_SKILL_DIR}/scripts/afk.py *)
---

# afk-build: the next step for this project

Status of the current folder, with the guide for its next step (from `scripts/afk.py status --guide`):

!`python3 ${CLAUDE_SKILL_DIR}/scripts/afk.py status --guide`

Do only the step named on the STEP line, following the GUIDE printed under it, then stop. The steps are
`interview` (writes SPEC.md), `scaffold` (project files), `plan` (one milestone, in plan mode) and the run steps
(`ready`, `running`, `needs-you`, `failed`, `gate`: show the user what to run or answer).

If the block above is missing or shows an error, run `python3 ${CLAUDE_SKILL_DIR}/scripts/afk.py status --guide`
yourself; it needs Python 3.8 or newer. Get any template with `python3 ${CLAUDE_SKILL_DIR}/scripts/afk.py show <name>`
(for example `CLAUDE.md` or `agents/tester.md`) instead of reading the skill folder. Write these commands exactly
like this, so they match the skill's permission rule.

Rules for every step:
- Talk to the user in plain language and define a term the first time you use it (a "slice" is one small unit of work done by one fresh Claude session; a "gate" is a list of commands that must all succeed).
- Never start the runner yourself (`./afk` without `--check`): the user starts runs. Never push, never use `--dangerously-skip-permissions`, never edit files inside `autorun/` except the answer files the user approves.
- Read big files in parts: find a SPEC section with `grep -nE '^### F-17|^## 5' SPEC.md`, then read only that line range.
- When the step is done, run `python3 ${CLAUDE_SKILL_DIR}/scripts/afk.py status` again.
- End every reply with one line starting `Next: `. While the interview is still going, that is "answer the questions above". Otherwise, it is the NEXT line of the latest status, and its THEN line if there is one.
