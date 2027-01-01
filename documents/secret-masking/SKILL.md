---
name: secret-masking
description: "Hide files or values from Claude: how it works, and how to add a rule."
disable-model-invocation: true
---

# Secret masking

Asked for: $ARGUMENTS

## How it works

The person lists files and items, one rule per line. Before each request leaves for the model, empstack looks up the real values behind the rules and replaces them with `[MASKED by empstack]` in the whole conversation, whether the Read tool, a command, a script or the person's own message brought them in. Files stay as they are, and programs you run get the real values.

Two lists count together:

- `~/.claude/empstack/secret-masking.txt`: every project (`EMPSTACK_SECRETS_FILE` overrides the path). The rule count in the sidebar opens it.
- `.claude/secret-masking.txt` in the folder the session started in: that project.

`secret masking: off` in `~/.claude/empstack/switches.md` turns it off; no such line means on. You may change that line only with Edit, which asks the person.

## Adding a rule

| Line | Hides |
|---|---|
| `*.ini` | every value in files of that name, at any depth, and above the session's folder up to the repository's own |
| `customers/` | every value in the files of that folder |
| `config/prod.yaml` | that file, from the project's folder; an absolute or `~/` path works too |
| `password=` | the value of the item with exactly that name: `password=…`, `password: …`, `"password": …` |

- Add the line with Edit, or Write where there is no file yet; the shell is refused. Adding needs no yes, taking a rule away asks the person. Either holds from the next request. A list that is deleted or moved away in a session keeps hiding until that session ends.
- A rule names a file or an item, never the secret itself. A secret that is only in the chat has nothing to name: once saved in a listed file, it is hidden in the chat too.
- An item rule hides less than a file rule, which takes the harmless values with it.
- Add the rule before you open the file. `grep -rli password .` finds the file and `grep -oE '^[A-Za-z_0-9]+=' .env` the item names without showing a value.
- A line starting with `#` is a note.

## What it does not do

- A value of under 5 characters, a plain word, a common setting (a version, a region, a `localhost` address) or a part of the project's path is hidden beside its name, not alone. Of files that are no plain text, only the cells of an `.xlsx` are covered (its dates are not) and a direct read of an image: not `.xls`, `.docx`, PDFs or databases.
- It hides what you see; it does not stop a command from sending a value elsewhere.
- A call that writes `[MASKED by empstack]` into a file is refused, as it would replace the real value: edit the lines around it. Do not get around the mask by encoding or splitting a value; if the task needs to see it, tell the person.
