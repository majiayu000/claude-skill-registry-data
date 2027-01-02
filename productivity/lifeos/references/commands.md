# `lifeos` — full command reference

Exhaustive reference for the `lifeos` CLI. The SKILL.md covers the common path;
load this when you need an exact flag, output shape, or error meaning.

## Contents

- [Conventions](#conventions)
- [Vault selection](#vault-selection)
- [Settings sources](#settings-sources)
- [Commands](#commands)
- [Common command chains](#common-command-chains)
- [Errors](#errors)
- [Performance](#performance-5k-note-vault)
- [Out of scope](#out-of-scope)

## Conventions

- **Invocation**: run via `npx -y @life-os/cli <command> …` (npx fetches the
  published package on first use; `-y` skips the prompt). The command names below
  (`config`, `profile`, `tasks`, …) are the `<command>` argument, e.g.
  `npx -y @life-os/cli tasks due=today`.
- **Options**: `key=value` (or `--key=value`). **Flags**: `--json`, or bare
  `overwrite` / `case`. Quote values containing spaces.
- **Output**: human-readable by default; `--json` (or `format=json`) emits a
  single JSON document on stdout.
- **`content=` escapes**: in write commands (`append`, `create`, `<period>:append`)
  the `content=` value interprets `\n` `\t` `\r` `\\`, so you can write multi-line
  content on one command line. Use `--literal-content` to pass `content=`
  unchanged, including backslashes, on CLI versions supporting this flag.
- Before mutations, follow [write-safety.md](write-safety.md); literal backslashes
  need escaping for the CLI as well as safe shell argument construction.
- **Exit codes**: `0` success, `1` on any error. Error text is human-readable.

## Vault selection

Resolved in order, first match wins:

1. `vault=<path>` option (`~` is expanded; relative paths resolve against cwd)
2. `$LIFEOS_VAULT` environment variable
3. Walk up from the current directory for a folder containing `.obsidian/`,
   `.lifeos/`, or `.agents/skills/lifeos/`
4. The folder Aino last opened (`<userData>/bootstrap.json` → `lastOpenedFolder`)

`onboard` intentionally differs at the last step: when no workspace marker is
found, it uses the current directory instead of Aino's last-opened folder. This
makes an empty local folder safe to initialize. Pass `vault=<path>` whenever the
target is not the current directory.

`config` reports which one was used via `Found by` / `discoveredVia`.

## Settings sources

Effective settings merge built-in defaults with these files (later overrides
earlier), the same set the plugin and Aino use:

1. `.obsidian/plugins/periodic-para/data.json` (legacy plugin id)
2. `.obsidian/plugins/lifeos-pro/data.json`
3. `.lifeos/settings.json` (Aino's vault-portable settings)

---

## Commands

### Product configuration

Read [field descriptions](configuration.md) only. Leave changes to the user.

### `config`

Show the resolved vault, how it was found, the config source files applied, and
key LifeOS settings (PARA folders, periodic base, daily path format, and the daily
template path used when rendering a missing daily note). For the final daily note
path, use `daily` itself: it also considers Obsidian Daily Notes core settings.
`--json` → `{ vault: {root, discoveredVia}, sources: string[], settings }`.

### `profile`

Detect the vault's template profile. The detector reads
`.lifeos/template-profile.json` first when present, then falls back to settings,
folders, key files and tag vocabulary.

Built-in profiles:

- `memos`: chronological capture and tasks in periodic notes.
- `para`: projects / areas / resources / archives.
- `ipo`: input -> theme processing -> output.
- `gtd`: inbox -> next actions / waiting / someday / review.
- `opc`: OPC LifeOS one-person-company template; use the `opc` skill.
- `custom` / `unknown`: use generic LifeOS rules unless the vault provides its
  own skill.

`--json` →
`{ vault, profile, confidence, score, evidence, warnings, requiredSkills, recommendedReferences, manifest?, settingsSources }`.

### `tasks [todo|done|all]`

List tasks. Positional status defaults to `todo`.

| Option                     | Meaning                                                             |
| -------------------------- | ------------------------------------------------------------------- |
| `tag=<tag>`                | tasks tagged `<tag>` (matches the tag and its sub-tags `<tag>/...`) |
| `keyword=<text>`           | substring match on task text                                        |
| `due=today\|week\|overdue` | filter by **due date**; status still applies (default hides done)   |
| `completed=this-week`      | filter done/all tasks by **completion date**, not due date          |
| `limit=<n>`                | max rows (default 50)                                               |
| `--json`                   | `{ totalCount, count, items: TaskItem[] }`                          |

`TaskItem`: `{ file, line, text, checked, dueDate?, priority?, tags?, ... }`.
Human line: `[ ]|[x] <text>  (due <date>  !<priority>  #<tags>)  — <file>:<line>`.

Notes: `due=*` over-fetches and post-filters by status, so a completed task with a
past due date is hidden unless you ask for `done`/`all`.
`completed=this-week` is accepted only with `tasks done` or `tasks all`; use it
when asking what was actually completed this calendar week.

### `today [date=YYYY-MM-DD]`

Build the source-backed AI Today view without opening Aino Desktop. `date=`
defaults to the local current date. `limit=` caps returned task rows (default
50); `recentLimit=` caps each recent file group (default 6).

`--json` uses the shared LifeOS agent result envelope. `data` contains:

- `date`
- `summary`: `pendingCount`, `overdueCount`, `timedCount`, `completedCount`
- `tasks`: `pending`, `timed`, and `completed`
- `recent`: `captures`, `projects`, and `outputs`
- `sources`: exact task/file references used to build the view

Pending work includes open tasks due on or before the selected date. Completed
work uses the task completion date, not its due date. Workflow folders honor
the effective vault settings: PARA vaults use captures/projects/expresses;
non-PARA vaults use inputs/themes/outputs.

### `board [mode=workflow|para]`

Build the source-backed AI board view without opening Aino Desktop. The mode
defaults to `workflow` and can also be supplied positionally (`board para`).
`limit=` caps returned items per column (default 20) while `totalCount` keeps the
full column count. The result envelope sets `truncated=true` when any column was
capped.

- `workflow`: Input, Projects, open Tasks, Output
- `para`: Projects, Areas, Resources, Archives

`data.columns[]` contains `key`, `label`, optional configured `path`,
`totalCount`, and bounded `items`. File items distinguish direct files from
collapsed top-level folders and expose a readable `sourcePath`; task items
include their exact `file` and `line`.
Use envelope `sources` to ground analysis. A board read never moves or edits
files.

### `recent [range=<named-range>]`

List Markdown files with durable created/modified evidence in a date range.
Named ranges are `today`, `this-calendar-week`/`this-week`,
`last-calendar-week`/`last-week`, `rolling-7-days`, and `this-month`.
Explicit `dateFrom=YYYY-MM-DD` and `dateTo=YYYY-MM-DD` override the named range;
`limit=` is capped at 100. `--json` uses the shared LifeOS agent result envelope
and returns `data.range` plus `data.items`.

Each item has `path`, `changedAt`, `changeType` (`created`, `modified`, or
`unknown`) and `source`. A CLI-only filesystem mtime cannot prove file birth, so
it is reported as `unknown`, never guessed as `created`.

### `review:weekly [date=YYYY-MM-DD]`

Build a single source-backed weekly review bundle using the configured week
start. It includes the resolved weekly note, tasks completed by completion time,
open/due tasks, weekly bullets, and recent files. `--json` uses the shared result
envelope. Prefer this command over composing `weekly` with
`tasks done due=week`: `due=week` means due date and cannot answer what was
completed during the week.

### `search query=<text>`

| Option                | Meaning                                                 |
| --------------------- | ------------------------------------------------------- |
| `type=file` (default) | match note name + path (case-insensitive substring)     |
| `type=tag`            | match tag names; output `#tag  (count)`                 |
| `type=content`        | full-text scan of note bodies; output `path:line  text` |
| `case`                | content search becomes case-sensitive                   |
| `limit=<n>`           | max results (default 20, capped at 100)                 |
| `--json`              | `{ type, query, count, items }`                         |

Content matching is plain substring (not regex). It reads files on demand and
stops at `limit`. Results are bounded, not a complete inventory; there is no
pagination flag. `count` is returned rows, not the total number of matches.

### `read file=<name> | path=<vault/rel/path>`

Print a note. `path=` is exact (vault-relative); `file=` resolves a loose name via
the index and errors if ambiguous (lists candidates). `.md` is added if omitted.
Explicit `.md`, `.markdown`, `.html` and `.htm` extensions are preserved.
`--json` → `{ filePath, content }`.

### Periodic notes: `daily | weekly | monthly | quarterly | yearly`

Resolve the note path with the same formatter as the plugin/Aino (ISO weeks for
weekly). For `daily`, `.obsidian/daily-notes.json` wins when present:
`folder` is the base path and `format` is the date path template, so formats like
`MM/YYYY-MM-DD` correctly create month subfolders. Other periods use
`periodicNotesPath` + `periodicNotesPathFormat<Type>` from LifeOS settings,
falling back to LifeOS defaults. Weekday/month name tokens (`dddd`/`MMMM`) honor
`locale=` (default: system locale).

| Form                             | Effect                                                                                                                                                                        |
| -------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `<period>`                       | print `Type/Date/Path/Exists/Format`; `--json` adds `exists`                                                                                                                  |
| `<period>:read`                  | print the note (errors if it doesn't exist)                                                                                                                                   |
| `<period>:create [overwrite]`    | create the note from its configured template (rendered); errors if it exists unless `overwrite`                                                                               |
| `<period>:append content=<text>` | append; **creates the note from its template if missing**                                                                                                                     |
| `section=<header>`               | insert at the end of that header's direct body, before any child heading (creates it if absent) instead of the file tail — e.g. `section="日常记录"` for daily-record logging |
| `date=YYYY-MM-DD`                | target a specific period (default: today)                                                                                                                                     |
| `locale=<bcp47>`                 | locale for name tokens, e.g. `zh-CN`                                                                                                                                          |

Template resolution: for `daily`, Obsidian Daily Notes core `template` wins when
set; otherwise `periodicNotesTemplateFilePath<Type>` if set, else
`<periodicNotesPath>/Templates/<Type>.md`, else a built-in default. The template
is rendered with the shared engine: `{{snapshot:Project}}` → numbered
`[[index|name]]` list of PARA sub-folders that have an index note;
`{{if weekday}}…{{endif}}`, `{{date}}`, `{{date+N:FORMAT}}`, `{{title}}` are
expanded; unknown `{{…}}` (LifeOS query blocks) are left verbatim.
`:create`/`:append` `--json` adds `created` / `templatePath`.

Every form echoes the resolved path. `<period> read` / `<period>:read` are both
accepted.

### `theme:create type=<t> tag=<tag> path=<vault/rel/path> [overwrite]`

Create a PARA/theme note from its template. `type` ∈ `project|area|resource|archive|theme`.
Template selection uses the type's plural settings key (for example
`projectsTemplateFilePath`), otherwise `<typeDir>/Template.md`. An explicit missing template fails with `template_not_found`; read failures
propagate. Empty templates are used as-is. Only a missing conventional template
uses the built-in default (`templatePath: null`). Older CLI versions silently
fall back more broadly; verify the executable's behavior before relying on it. The template is rendered (same engine as periodic notes),
then `tag` is injected into the note's `tags`/`aliases` frontmatter so the theme
index collects it. `path=` is caller-supplied (read `config` for PARA folder
names and `paraIndexFilename` / `themeIndexFilename` for `<name>.md` versus
`README.md` / `<prefix>.README.md`). Follow
[theme-notes.md](theme-notes.md) for template
inspection and saved-index verification. Errors if the note exists
unless `overwrite`. `--json` → `{ ok, filePath, created, templatePath, type, tag }`.

### `append path=<vault/rel/path> content=<text> [section=<header>]`

Append to an **existing** note. Errors if the note doesn't exist (use `create`).
Without `section=`, appends to the file tail with a newline boundary. With
`section=<header>`, inserts at the **end of that header's direct body, before the next heading of any depth** (matching
the header at any `#` depth, ignoring case/whitespace) and creates the section at
the end of the file if the header is missing. `--json` →
`{ ok, filePath, created:false, section }`.

### `create path=<vault/rel/path> [content=<text>] [overwrite]`

Create a note or dashboard file. Parent folders are auto-created; `.md` is added
when the path has no recognised extension. Explicit `.md`, `.markdown`, `.html`
and `.htm` extensions are preserved. Errors if it exists unless `overwrite`.
`--json` → `{ ok, filePath, created }`.

### `task done|todo ref=<file>:<line>`

Set one task's standard checkbox to done or todo. `ref` is the current 1-based
`file:line` printed by `tasks`, not a stable task ID. Reread and verify the task
text before mutation, especially after edits above it. This command changes only
the checkbox: it does not add/remove completion dates, reschedule due dates or
support arbitrary custom statuses. Already matching state succeeds without rewriting in the updated service.
Use `expected=<exact-current-line>` to reject stale line references with
`task_line_changed`. Older CLI versions lack this guard and may error on an
already matching state; reread before acting and do not retry blindly.
Do not claim a newly checked item has dated completion evidence unless the
completion marker was separately recorded under the authorized task workflow.
`--json` → `{ ok, filePath, action }`.

### `onboard`

Initialize or migrate any local Markdown folder. `.obsidian/` is optional.

| Form                                                                      | Effect                                                                                                                                          |
| ------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| `onboard inspect [vault=<path>] [--json]`                                 | Inventory `.md`, `.markdown`, common attachment types, metadata, Skill status, and detected profile without reading binary attachment contents. |
| `onboard templates [locale=en\|zh-cn\|zh-tw] [--json]`                    | List the exact Memos, IPO, GTD, and PARA directory structures and root bootstrap Agent Files; does not require a vault.                         |
| `onboard plan profile=<p> [density=minimal\|full] [locale=…]`             | Preview creates, skips, and conflicts, including profile-specific bootstrap Agent Files; JSON exposes target conflict content; never writes.    |
| `onboard apply profile=<p> [density=…] [locale=…]`                        | Apply the previewed template and missing bootstrap Agent Files without overwriting conflicts.                                                   |
| `onboard status [--json]`                                                 | Read resumable state from `.lifeos/onboarding.json`.                                                                                            |
| `onboard verify [--json]`                                                 | Verify metadata, Skill, and detected profile.                                                                                                   |
| `onboard classify-input profile=<p> [locale=…] [scope=<path>] [limit=30]` | Return a bounded batch of scattered files for semantic classification.                                                                          |
| `onboard classify-plan file=<json> [--json]`                              | Validate a reviewed classification plan without moving files.                                                                                   |
| `onboard classify-apply file=<json> [--json]`                             | Move the confirmed safe subset and report conflicts separately.                                                                                 |

Profiles are `memos`, `ipo`, `gtd`, or `para`. The aliases `topic` and `topic-only`
normalize to `ipo`; Topic-only mode is not a separate stored profile. Use the
separate `opc` skill for OPC.
`minimal` creates the operational structure and starter entry points. For Memos,
it also creates the essential empty Daily template. `full` adds the longer-period
review templates. Memos cannot be used with `classify-*` because it has no
taxonomy destination folders.

All profiles include root `AGENTS.md`, `SOUL.md`, and `STYLE.md` with
profile-specific content in the requested locale. `MEMORY.md` is an optional,
free-form durable-memory file created only after an explicit remember request; it
is never generated, upgraded, or rewritten by onboarding. Existing bootstrap
Agent Files are conflicts and remain unchanged; `AGENT.md` and `CLAUDE.md` are
not generated.

Classification plan suggestions contain `source`, `destinationDirectory`,
`confidence`, `reason`, `evidence`, and `confirmed`. Only confirmed items are
eligible to move. Validation rejects paths outside the workspace, destinations
outside the selected profile, missing sources, same-name/case-equivalent
collisions, and moves that could break Markdown or attachment links.

When the detected profile differs from the requested target, use
`../../lifeos-onboarding/references/template-migration.md`. The target content in `conflictEntries` is
comparison input only; `onboard apply` never merges or overwrites it.

### `skill status|install [vault=<path>]`

`skill status` reports whether the vault copy is missing, legacy, invalid,
outdated, current, or newer than the CLI bundle. It also checks the managed-file
fingerprint and reports local changes. Add `--json` for structured output.

Install or update the complete LifeOS Skill bundle under `.agents/skills/` in
the resolved vault. The bundle contains `lifeos`, `lifeos-today`,
`lifeos-board`, `lifeos-onboarding` and `lifeos-content`. The command writes the
files embedded in the current `@life-os/cli` package, so it is the upgrade path
after installing a newer CLI. Legacy or locally modified managed files are
backed up below `.agents/skills/lifeos/.backup/` before replacement; obsolete
files from the former single-Skill layout are then removed. A newer installed
bundle is never downgraded.

### `help`, `version`

Print usage / version.

---

## Common command chains

### Find then act

Read or locate the exact target before a mutation:

```bash
npx -y @life-os/cli tasks keyword="季度报告"
npx -y @life-os/cli task done ref="<file:line returned by tasks>"
```

### Research a topic

```bash
npx -y @life-os/cli search query="纸样" type=content limit=20
npx -y @life-os/cli read path="资料/示例色卡/纸样说明.md"
```

### Tag a non-Markdown attachment

If the user explicitly named an existing card/metadata file, read, merge, write
back, and verify that exact file. Otherwise derive the hidden sibling path
mechanically, then read, validate and merge instead of overwriting unknown
Frontmatter:

```bash
npx -y @life-os/cli read vault="<vault>" path="Assets/.合同.pdf.md" --json
npx -y @life-os/cli create vault="<vault>" path="Assets/.合同.pdf.md" content="<完整合并后的 Frontmatter>" --literal-content overwrite --json
```

A missing card is expected when the attachment has never received metadata.
Create it only after the user requested a property change and follow
`../../lifeos-content/references/attachment-cards.md` for the full identity and
conflict rules.

### Generate a theme dashboard

```bash
npx -y @life-os/cli read path="资料/示例色卡/示例色卡.md"
npx -y @life-os/cli read path="资料/示例色卡/示例色卡.AI.md"
npx -y @life-os/cli create path="资料/示例色卡/示例色卡.html" content="<full html>" overwrite
```

The `.AI.md` read may legitimately report a missing file. Before writing, load
`../../lifeos-content/references/theme-dashboard.md`, gather the high-signal sources it requires and
preserve the same-directory same-basename path rule.

### Weekly review

```bash
npx -y @life-os/cli review:weekly --json
```

Show the sourced review before proposing a write. Append the synthesized review
only after explicit confirmation. For capture and periodic-note examples, use
`../../lifeos-today/references/periodic-notes.md`.

---

## Errors

Surfaced as readable text with exit code 1. Common cases:

| Situation                      | Message                                                           |
| ------------------------------ | ----------------------------------------------------------------- |
| note missing (`read`/`append`) | `No such note in the vault.`                                      |
| `create` onto existing         | `A note already exists at that path. Add the \`overwrite\` flag…` |
| path escapes vault             | `Refusing to touch a path outside the vault.`                     |
| `task` ref not a checkbox line | `That line is not a \`- [ ]\` / \`- [x]\` task.`                  |
| bad `due=` / `date=` value     | explains the accepted values                                      |
| no vault found                 | explains explicit path, env, cwd markers, and Aino fallback       |

---

## Performance (≈5k-note vault)

- Fixed startup (node + import): ~70 ms.
- `search type=content`: ~0.5 s worst case (scans bodies; stops at `limit`).
- Index-backed (`tasks`, `search type=file|tag`): ~1 s (rebuilds the index per
  process; there is no persistent cache yet). Avoid tight loops of many such calls.

## Out of scope

UI views, Google Calendar / CalDAV sync, two-way task↔calendar sync, Pomodoro and
daily-record sync — these remain in the LifeOS plugin and the Aino desktop app.
