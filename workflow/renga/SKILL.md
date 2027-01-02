---
name: renga
description: File-Based Issue Management — track issues as plain Markdown files in your repo
argument-hint: "[create] <title> | done <ID>... | pending <ID>... | reopen <ID>... | list | show <ID> | help"
---

# /renga skill

A Claude Code skill for File-Based Issue Management .
All operations are performed by calling the `renga` binary.

## Usage

```
/renga [create] <title>     Create an issue
/renga done <ID>...          Close one or more issues
/renga pending <ID>...      Put one or more issues on hold
/renga in-progress <ID>...  Mark one or more issues as in-progress
/renga reopen <ID>...       Reopen one or more issues
/renga update <ID> ...      Update issue fields
/renga list                 List open, pending, and in-progress issues
/renga show <ID>         Show issue details
/renga help [command]       Show help
```

`create` is optional. `/renga <title>` creates an issue directly.

---

## Agent workflow conventions

These rules apply whenever an AI agent works with renga issues.

**Before starting work**
- Run `renga list` to confirm which issues are open, in progress, or pending.
- Run `renga show <ID>` on the relevant issue before beginning work.
- Run `renga in-progress <ID>` to mark the issue as in-progress. Do this before writing any code or making changes — not after.

**During work**
- When you make a decision or discover a constraint that is not obvious from the issue title, add it to the issue body with `renga update <ID> --append '<text>'` (or with `--body` on create). Do not rewrite the whole body to add a note.
- Do not delete issue files. Use `renga pending` or `renga done` instead.

**When blocked**
- If you cannot proceed, run `renga pending <ID>` and add the reason to the issue body with `renga update <ID> --append '<text>'`.
- Do not leave the issue as `open` when you are unable to complete it.

**After completing work**
- Run `renga validate` before closing any issue. Exit code 1 means errors exist; fix them first.
- Close the issue with `renga done <ID>`. Do not change `status` to `done` by editing the file directly — always use the command.
- Never skip `renga done` and leave the issue as `open` after work is complete.

---

## Rules (all commands)

- If `$ARGUMENTS` is empty, run `renga help` and display the output.
- Pass script error output to the user as-is.

---

## create

If `$ARGUMENTS` starts with `create`, strip it and use the rest as the title. Otherwise use `$ARGUMENTS` as-is.

```
renga create "<title>" [--id <id>] [--slug <slug>] [--priority high|medium|low] [--area <area>] [--milestone <milestone>] [--label <label>]... [--body <text|->] [--dir=true|false]
renga create --json
```

- `--slug`: Kebab-case English slug derived from the title (max 30 chars). Auto-generated from title if omitted.
- `--area`: Infer from context. Use `misc` if unclear.
- `--priority`: Default is `medium`. Use `high` for correctness issues, `low` for suggestions.
- `--label`: Labels to attach (repeatable: `--label bug --label urgent`). A label must not end with `*`. They are added to any `defaults.labels` from `.renga.yml`.
- `--no-default-labels`: Do not attach `defaults.labels` to this issue.
- `--body`: **Always include.** Write a brief description of what needs to be done and why. The title alone is not sufficient.
- `--dir`: Pass `--dir=true` to store the issue as a directory (`N-slug/README.md`) so attachments or notes can live alongside it. Defaults to the flat `N-slug.md` file.
- `--json`: Read one JSON object from stdin. Supported fields are `title`, `id`, `slug`, `priority`, `area`, `body`, `milestone`, `assignee`, `labels`, and `no_default_labels`. Do not combine with field arguments.
- Report the created file path to the user.

---

## done

Moves the file to `issues/done/`.

```
renga done <ID>...
```

Each ID is processed independently. Successes are printed to stdout; failures to stderr. Exits with code 1 if any ID fails.

---

## pending

Moves the file to `issues/pending/`.

```
renga pending <ID>...
```

Each ID is processed independently. Successes are printed to stdout; failures to stderr. Exits with code 1 if any ID fails.

---

## in-progress

Moves the file to `issues/in-progress/`.

```
renga in-progress <ID>...
```

Each ID is processed independently. Successes are printed to stdout; failures to stderr. Exits with code 1 if any ID fails.

---

## reopen

Moves the file to `issues/open/`. Works from any status directory.

```
renga reopen <ID>...
```

Report the destination file path to the user.

---

## list

Use `--json` when processing the result programmatically. Use plain output only when displaying directly to the user with no further processing.

```
renga list [--status open|pending|in-progress|done|unknown] [--area <area>] [--label <label>]... [--not-label <label>]... [--milestone <milestone>] [--assignee <assignee>] [--json | --count]
```

- `--status`: Comma-separated. Default shows open, pending, and in-progress.
- `--label`: Keep issues with this label. Repeat to require several labels (all must match). A trailing `*` matches by prefix: `--label 'found_at:*'` (quote it).
- `--not-label`: Leave out issues with this label. Repeatable; a trailing `*` matches by prefix. Issues without labels are kept.
- Prefer these flags over `--json | jq` for label conditions.
- `--milestone`: Filter by milestone.
- `--json`: Output as JSON for programmatic processing. Each issue includes `created_at`, `started_at` (first move to in-progress), and `closed_at` (last close; only while done), or `null` when unknown.
- `--count`: Print only the number of matching issues. Exits 0 even when the number is 0, so compare the number: `[ "$(renga list --label inbox --count)" -eq 0 ]`. Prefer this over `--json | jq length`.

---

## show

Use `--json` when accessing structured fields programmatically. Use plain output only when displaying directly to the user.

```
renga show <ID> --json
```

---

## edit

```
renga edit <ID>
```

Opens the issue file in `$EDITOR`. For human use only — AI agents cannot interact with interactive editors.

---

## update

```
renga update <ID> [<title>] [--priority high|medium|low] [--area <area>] [--status open|pending|in-progress] [--milestone <milestone>] [--label <label>]... [--add-label <label>]... [--remove-label <label>]... [--body <text|->] [--append <text|->]
renga update <ID> --dir=true|false
renga update <ID> --json
```

Updates issue fields without opening an editor. Designed for AI agents and scripts.

- `<title>`: Optional positional argument. Rewrites the body's first level-1 heading (`# Heading`), or adds one when there is none.
- `--body`: Replaces the body. If the new body has no level-1 heading (`# Heading`), the existing title is automatically preserved. If it has one, do not pass a `<title>` too; renga rejects the combination.
- `--body -` reads the new body from stdin, allowing the agent to pipe modified content
- `--append`: Adds text to the end of the body after a blank line, so you do not need to read or rewrite the existing body. Use it to record decisions and progress. `--append -` reads the text from stdin. Cannot be combined with `--body`
- `--label` is repeatable and **replaces** all existing labels. A label must not end with `*`; an existing one can still be removed with `--remove-label`
- `--add-label` adds a label without removing others (repeatable, deduplicates automatically)
- `--remove-label` removes a specific label (repeatable)
- `--dir` converts the issue between layouts. `--dir=true` expands a flat `N-slug.md` file into a `N-slug/README.md` directory; `--dir=false` collapses it back (fails if the directory holds files other than `README.md`)
- `--json` reads one JSON object from stdin. Supported fields are `title`, `priority`, `area`, `status`, `milestone`, `labels`, `add_labels`, `remove_labels`, `body`, and `append`. Do not combine with field arguments.
- Multiple flags can be combined in one call

---

## migrate

Migrate issues from flat layout (`issues/N-name.md`) to per-status directories (`issues/open/`, `issues/pending/`, etc.), and add `type: Issue` to any issue frontmatter that has no `type` key. Run once on existing repos; re-running is safe.

```
renga migrate
```

---

## validate

```
renga validate [ID]... [--auto-correct]
```

Run after making bulk changes to issue files. Display the output to the user.
Exit code 1 means errors were found (unparseable frontmatter, missing/invalid
status, duplicate IDs, status directory mismatch). Warnings
(missing schema_version) exit with code 0. Omit IDs to validate all issue files.
Pass one or more IDs to limit validation to those issues. `--auto-correct`
moves files to the directory declared by frontmatter status.

Frontmatter `status` is authoritative. If an issue is stored under `done/` but
frontmatter status is active (`open`, `pending`, or `in-progress`), active-issue
commands operate on it, print a warning, and recommend
`renga validate <ID> --auto-correct`. Normal `status: done` issues must be
reopened before active-issue commands can change them.

---

## help

```
renga help [command]
```

Display the output as-is.
