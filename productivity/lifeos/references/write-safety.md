# Note and task write checks

## Pass content literally

The CLI decodes `\n`, `\t`, `\r` and `\\` in `content=` after the shell
has parsed arguments. Prefer `--literal-content` on a CLI version that supports
it, so content is passed unchanged. On older versions, preserve literal
backslashes by doubling them before passing content; actual newline characters can remain actual newlines. Use an
argument array with `shell=false`, or proper shell quoting. JSON stringification
is not shell escaping. Backticks and `$()` inside double quotes can execute.
For large HTML/Markdown, a vault-scoped exact file edit is acceptable when the
host supports it; do not invent a CLI `content-file` or stdin option.

## Revalidate before mutating

- Read the exact target and merge only requested changes. Before a whole-file
  replacement, reread it; if changed since the initial read, merge against the
  latest content. A CLI `overwrite` is not a compare-and-swap operation and does
  not protect against another app/session editing concurrently.
- For a diary continuation or correction, identify the exact list item in its
  current heading and surrounding entries. Prefer a scoped edit that matches
  the current block. If it changed, reread and apply only the requested change
  to the latest text. If the target or the merge is ambiguous, leave it intact
  and report the conflict. Never rebuild earlier entries from chat history.
- Task `file:line` references are positions, not IDs. Reread the current task
  text/state, refresh its line after preceding edits, and verify the intended
  checkbox afterward. On supported CLI versions, pass `expected=<exact-current-line>`
  so the service rejects a stale reference before writing. Preserve custom statuses, dates, block IDs and other
  metadata unless their change was requested. Skip an already satisfied state.
- If a write times out or its receipt is lost, inspect the destination before
  retrying. Appends are not idempotent. Resume missing work; do not duplicate a
  capture, task, wiki link or changelog entry.

## Verify the saved result

Never treat a CLI `ok: true`, echoed path, or JSON write receipt alone as proof
that the target vault changed. After every write, directly read back the actual
file inside the user's target vault on disk (comparing before/after content)
and check:

- the exact file path belongs to the intended target vault or delivery
  directory, not a stray fallback location;
- the requested content actually appears on disk with verbatim user wording,
  punctuation, and item boundaries intact (do not silently polish, re-punctuate,
  or merge items unless the user explicitly asked for editing);
- YAML frontmatter is valid and includes every required schema field and
  user-requested field;
- intended section ownership is correct and unrelated content is preserved.

For a diary edit, compare the saved headings (text, levels and order), adjacent
old entries, and the added or revised block with the latest pre-write content.
Check nesting, timestamp placement and the inline person tags called for by
the vault’s diary convention or the user’s request. If a
check fails or readback is unavailable, state exactly what could be verified
and what is missing. Claim completion only for verified changes.

Repeated headings require identifying the exact section, not blindly using a
name that can match more than once. For template-created notes also compare the
selected template and `templatePath` receipt; preserve intentional query syntax
and custom properties.

If direct inspection shows the target file on disk did not change (for example,
the write landed in another directory or a sandbox isolated the target vault),
do not claim completion in past tense. Report the exact observed on-disk state
and failure/discrepancy. A write receipt never proves rendered UI, query
completeness, external execution, dated task completion, or unverified disk
changes. For multi-file workflows, verify each affected file and directory on
disk and keep partial progress explicit.
