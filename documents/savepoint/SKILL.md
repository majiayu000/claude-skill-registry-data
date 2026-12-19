---
name: savepoint
description: >-
  Sync all project docs and create a resumable session savepoint. Use when the
  user invokes /savepoint, asks to "wrap up" / "wrap-up" / "wrapup" a session or
  a stretch of work, says "checkpoint the session" or "checkpoint our work",
  wants a session summary before running /compact, or asks to update the
  journal/docs at the end of a work stretch. Updates JOURNAL, REQUIREMENTS,
  DESIGN, BACKLOG, TESTS, SECURITY, AGENTS, RUNBOOK (as applicable), writes a
  reseed summary to cache/sessions/, updates persistent memory, commits the doc
  updates and pushes them to private non-production remotes (unless told not
  to), and
  emits a copy-paste /compact prompt. Do NOT use for a plain "commit this"
  request, and do not run /compact yourself.
---

# Savepoint

Like a SQL savepoint: a named point set mid-transaction. Work does not stop —
the current state is flushed to durable storage so a fresh or post-compact
session can resume cleanly.

## Inputs

**Guidance** (optional, everything after `/savepoint`): topics to cover in
extra detail, e.g. `/savepoint we're mid-migration, make sure the retry logic
and the two open vendor-ticket considerations are fully detailed`. Honor it in both
the doc updates and the session summary.

If the guidance says not to commit or not to push, skip step 7 accordingly.

## Modes

Detect the mode from the invocation wording:

- **Without compacting** — "without compacting", "no compact", "we keep going",
  or similar: run steps 1–7 and 9, **skip step 8** (the compact prompt is not
  printed; it is still stored in the summary file, step 5). The
  summary still lists itself in `chain:`, so the next savepoint's compact
  prompt covers it. This is the after-every-big-step mode. **Only while
  context is under the 400k soft ceiling** — a savepoint without a compact is not
  a cost reset; every call keeps re-reading the whole context. Above that,
  say so and recommend the default or "and compact" mode instead.
- **Default** — `/savepoint` alone or with only topical guidance: all steps;
  the compact prompt is emitted for the user to paste.
- **And compact** — "and compact", "then compact", or similar: same as
  default, but make the compact prompt the **very last thing printed**, with
  an explicit "paste this into /compact now" line above it. You CANNOT run
  /compact yourself — it is strictly user-invoked; never claim you compacted.

## Steps

### 1. Timestamp and facts

Run the helper beside this file (read-only; Python standard library):

```
python3 <this skill's directory>/scripts/savepoint_prep.py --project <project directory> --slug <short-kebab-slug>
```

It prints one JSON object: the UTC time and file stamp, which canonical files exist,
the newest summary in `cache/sessions/` with its frontmatter, the next summary's file
name, and the git facts (is it a repository, is `cache/` ignored, the remotes). Use
these values in steps 2, 3, 5 and 7 instead of working them out again. When a git
fact is `null` and `git.error` is set, git itself failed: the state is unknown, not
clean, so look at the repository by hand before committing or pushing. If the helper
cannot run, run `date -u` (never infer the time) and do those checks by hand. All
timestamps below are UTC.

### 2. Project check

The cwd must look like a project under the standard convention: `JOURNAL.md`
present at minimum, ideally the canonical 8 (`AGENTS.md`, `CLAUDE.md`,
`REQUIREMENTS.md`, `DESIGN.md`, `BACKLOG.md`, `TESTS.md`, `SECURITY.md`,
`JOURNAL.md`).

If it does not, **stop and flag it** — do not improvise a project structure.
Ask whether to (a) abort, (b) write a summary-only file to the session
scratchpad, or (c) proceed anyway in this directory.

### 3. Establish the window ("since the last savepoint")

The savepoint's own artifacts are the anchors — there is no hidden state:

1. List `cache/sessions/` and read the frontmatter of the most recent summary,
   if any.
2. Look at the current context for the newest of: (a) that summary being
   written earlier in this session, (b) a compact summary containing a
   `post-savepoint <filename>` marker.
3. The window is everything in context **after** that anchor. No anchor (first
   savepoint in this project, or a fresh session) → the whole visible context
   is the window.

### 4. Update project docs

Update **only** files where something in the window actually changed their
content — no touch-everything churn. Candidates: the canonical 8, plus
`RUNBOOK.md` and any other project-specific docs (e.g. `PIPELINES.md`) **if
they already exist**.

- `JOURNAL.md`: dated entries, newest first, in the standard format
  (`[YYYY-MM-DD] **Decision/Problem/Lesson/Change** — ...`). Cover decisions,
  trade-offs, non-trivial problems solved, and lessons from the window.
- `BACKLOG.md`: move finished items, update in-progress status. New bugs
  discovered but never discussed with the user go in the chat report, not
  silently into the backlog.
- `REQUIREMENTS.md` / `DESIGN.md`: only if requirements or architecture
  actually changed in the window.
- `TESTS.md` / `SECURITY.md` / `AGENTS.md` / `CLAUDE.md` / `RUNBOOK.md`:
  update if the window changed what they describe.

**Missing canonical files: flag in the chat report — do not create them.**

### 5. Write the session summary

Path: `cache/sessions/YYYY-MM-DD-HHMM-<slug>.md` (UTC timestamp, short kebab
slug for the work stretch). Create `cache/sessions/` if needed.

Write the file with your file-writing tool, under its full literal path, in a
call of its own: never from a script that builds the name in a variable. The
compaction guard finds this session's savepoint by the file's name in that
call; a summary it cannot find counts as no savepoint, and the next compaction
is held.

Frontmatter:

```yaml
---
date: <UTC ISO timestamp>
project: <project name>
anchor: <previous summary filename, "compact:<filename>", or "session-start">
previous: <previous summary filename or none>
chain: [<summary filenames since the last compact, oldest first, incl. this>]
open-threads: [<short labels of in-flight work>]
---
```

Body — concise but reseedable (a fresh session reading only this file plus the
project docs must be able to resume): state of work, key decisions with
rationale, files touched, next steps, gotchas/landmines, and any
guidance-emphasized detail. Not a transcript; not a tweet.

**Compact prompt section — `## Compact prompt`**, in every mode, placed just
before `## Confirm before acting`. It holds step 8's prompt, filled in, inside
a fenced code block. Stored in the file, a later compaction can use it without
anyone pasting it (for example through a pre-compaction hook).

**Required last section — `## Confirm before acting`.** The summary is a
secondary source: a resuming session cannot ask what it meant, and anything
wrong or missing is invisible. So list 2–4 concrete checks whose output proves
the recorded state — e.g. `git status --short && git log -1 --oneline`, the
served/deployed check, the test-verdict command — plus every in-flight agent
or background task by id and what to look for. The resuming session runs
these first and reconciles any drift with the user before touching anything.

**Gitignore:** ensure the summary can never be committed. If the project is a
git repo and `cache/` isn't ignored, add `cache/*` (that exact pattern, not
`cache/`, so future negations like `!cache/x.json` work) to `.gitignore` and
say so in the report. If the directory isn't its own git repo, note that and
skip step 7.

### 6. Memory pass

Update persistent memory (`~/.claude/projects/.../memory/`): bring the
relevant `project_*` memory up to the current status, and capture any feedback
or corrections the user gave during the window as `feedback_*` memories.
Update the MEMORY.md index. Skip silently if nothing durable emerged.

### 7. Commit and push

Unless told not to: stage **only the doc files updated in step 4** (plus the
`.gitignore` edit if made — never `cache/`, never unrelated pre-existing
changes), commit as `docs: savepoint YYYY-MM-DD <slug>`, and push to all
private non-production remotes. Before the first push in a repository, check
what a push triggers and who can see the remote (branch, remote, CI, deploy,
visibility; take visibility from the host, for example
`gh repo view --json visibility`, not from the repository's name). If it
deploys production, the remote is publicly visible, or either is unknown,
commit only and say the push was held: that push needs the user's word. Never
a prod branch, never a force-push, per standing rules.

### 8. Emit the compact prompt (skip in "without compacting" mode)

Print a fenced code block the user can paste into `/compact`. Do NOT prefix it with
`/compact` — the desktop app treats a pasted block as content, so the command never fires.
Template (fill in; if `chain` has more than one file, list them all,
newest first):

```
Preserve in full detail: <current task state, active constraints, in-flight
items, guidance-emphasized topics>. A savepoint was just taken: include the
exact line "post-savepoint <filename(s)>" in the summary. On resume, re-read
cache/sessions/<filename> (and <older chained filenames>), then run its
"Confirm before acting" checks and reconcile any drift with the user before
continuing.
```

Print it exactly as stored in the summary's `## Compact prompt` section
(step 5).

The `post-savepoint` marker is what lets the next savepoint detect that a
compact happened; the chain ensures earlier uncompacted savepoints are not
lost.

### 9. Chat report

End with a report in exactly this structure:

```
**Docs updated**
- <file>: <what changed>            (one line per file; "none" if none)

**Summary file:** <path>
**Commit and push:** <commit id and message, and where it was pushed; or why not>
**Memory:** <what was saved or updated; or "nothing">
**Flags:** <missing canonical files, gitignore added, not a repository; or "none">

## Review before compacting

**Open threads:** <the summary's open-threads, verbatim>

**Next steps**
<the summary's next-steps list, verbatim>

Correct anything wrong now, then paste the prompt below.

<the compact prompt block: last, and omitted in "without compacting" mode>
```

The open threads and next steps are printed verbatim because the compact summary and
the next session are built from them, and the file is only useful if it is read
before it is used.
