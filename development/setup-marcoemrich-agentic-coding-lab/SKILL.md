---
name: setup
description: Set up the exercise project for one language stack by running the repository's setup.sh with the matching template name. The user may name the stack loosely — a language, a test framework, a build tool or an abbreviation ("TypeScript", "vitest", "Java", "pytest", "cargo"). Invoke when the user explicitly asks to set up the exercise project or a stack. Do NOT invoke for any other coding task, and never on a project that is already set up.
---

# Setup

> **This is a manually invoked helper, not a phase of the workflow.** It turns
> the stack the user named into the exact template name and hands that name to
> `setup.sh`. The script does all the work and stays the single source of
> truth; this skill only resolves the name and runs the script correctly on
> the user's operating system.

## 1. Find the available stacks

List the directories directly under `templates/` in the repository root. Each
directory name is a stack name, for example `typescript-vitest`. This list is
the only valid input for `setup.sh`. Do not rely on any list written in this
skill, in a README or in your memory: a stack may have been added or removed.

If a name alone does not tell you what a stack is, read the first lines of
`templates/<stack>/SETUP.md`.

## 2. Resolve what the user asked for

Take the stack from the words the user invoked this skill with. Map them to
exactly one of the directory names from step 1. The user may name any part of
the stack, in any language and any spelling: the programming language, the
test framework, the build tool, the package manager or a common abbreviation.
"TypeScript", "TS", "vitest" and "node" all mean the TypeScript stack if only
one template uses them.

- **Exactly one match:** use that directory name, character for character.
- **Several matches** (for example "JVM" when there are two JVM stacks): show
  the candidates and ask which one. Do not pick for the user.
- **No match, or no stack named:** show all available stacks with a short
  description and ask. Do not fall back to a default.

Pass `setup.sh` only a name that exists as a directory under `templates/`.
Never invent one, and never pass the user's original wording through.

## 3. Run setup.sh in a bash

`setup.sh` and the scripts it calls are bash scripts. Run them in a bash,
from the repository root, with the resolved name as the only argument. Check
which shell your command tool actually runs before you pick a form.

**Your command tool already runs bash** (Linux, macOS, WSL, Git Bash, a dev
container, and Claude Code on Windows, which runs commands in Git Bash):

```bash
./setup.sh <stack>
```

**Your command tool runs PowerShell on Windows:** call Git Bash explicitly.
Do not call a plain `bash`: on Windows it often resolves to
`C:\Windows\System32\bash.exe`, which runs inside WSL and would install
Linux binaries into this Windows checkout. Find Git Bash through the `git`
installation:

```powershell
$gitBash = Join-Path (Split-Path (Split-Path (Get-Command git).Source)) 'bin\bash.exe'
& $gitBash ./setup.sh <stack>
```

If that path does not exist, try `& "$env:ProgramFiles\Git\bin\bash.exe"`.
If there is no Git Bash at all, stop and tell the user to install Git for
Windows (it ships Git Bash) or to run the project inside WSL or the dev
container. The language tools the stack needs (Node.js, a JDK and Maven,
Python, Rust) must be installed on Windows itself and be on the `PATH`; Git
Bash uses that `PATH`.

**cmd.exe:** the same as PowerShell, with the path in double quotes.

Run the script once. Setup installs dependencies and can take a few minutes;
wait for it to finish instead of starting it a second time.

## 4. Report the result

Show the user what the script printed, in short. Then act on the exit code:

- **0:** setup succeeded. Point the user to `templates/<stack>/SETUP.md` for
  the commands of this stack, and to the `exact-coding` skill to start the
  first exercise.
- **64:** the stack name was not accepted. Re-read `templates/` and go back
  to step 2. Do not retry with a variation of the same guess.
- **1 with "already has a project set up":** the project is already set up.
  Tell the user. Do not delete, move or rename files to get past this check;
  it protects their work. A fresh clone is the way to start over.
- **A missing tool** ("Missing npm", "Missing mvn", ...): tell the user which
  tool is missing and point them to the prerequisites in
  `templates/<stack>/SETUP.md`. Do not install system tools yourself unless
  the user asks you to.
- **`$'\r': command not found` or `invalid option name`:** the scripts were
  checked out with Windows line endings. Tell the user. In a clone that has no
  work of their own yet, a fresh clone fixes it; the repository's
  `.gitattributes` keeps shell scripts at LF line endings.
- **Any other error:** show the relevant lines of the output and stop.

Never complete a failed setup by hand, for example by copying files out of
`templates/` yourself. A half-finished setup would make the next `setup.sh`
run refuse to start.
