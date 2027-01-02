# Periodic notes and reviews

Use this reference for daily capture, weekly/monthly/quarterly/yearly notes,
time-based tasks, section-aware appends and reviews.

## Resolve before writing

Always start with the period resolver, passing explicit `vault=` whenever the
target vault path is known (and `date=YYYY-MM-DD` when targeting another date):

```bash
npx -y @life-os/cli daily vault="<vault>" --json
npx -y @life-os/cli weekly date=2026-08-13 vault="<vault>" --json
```

For daily notes, the CLI honors Obsidian Daily Notes `folder`, `format` and
`template` settings before LifeOS fallbacks. Other periods use the configured
LifeOS base path, format and template. Locale-sensitive weekday and month tokens
follow `locale=` or the system locale.

### Fallback when resolver path conflicts or does not exist

Check the returned `path` and `exists` against the user's request and the actual
vault before writing:

- If the user explicitly named an existing periodic note or directory, **or**
  the resolver returned `exists: false` while a matching periodic note for that
  period already exists in the vault (verify with `search` or by inspecting the
  user-named directory):
  1. **Do not** run `<period>:append` blindly against the missing default path
     (that would create a stray duplicate file while leaving the real periodic
     note untouched).
  2. Use the verified existing vault-relative path. For a new record in a
     verified existing section, append with
     `npx -y @life-os/cli append vault="<vault>" path="<actual-relative-path>" section="<header>" content="..." --literal-content --json`
     (or an exact vault-scoped edit if the CLI rejects the path). For a
     revision or continuation inside a list, locate and edit the current block.
  3. Explicitly note in your reply that the vault's configured/default resolver
     path differed from the actual existing note path and which exact path was
     updated.
- Only use `<period>:create` or `<period>:append` on the resolver path when no
  matching periodic note exists in the vault and the user did not specify an
  alternative path.

Use `<period>:create` to render a missing note from its configured template.
`<period>:append` creates the note from that template when it is missing. The
shared renderer expands LifeOS date/conditional/snapshot variables and preserves
unknown LifeOS query blocks for the plugin or Aino to render.

Check `templatePath` in the creation/append receipt against the selected template.
The updated CLI rejects missing explicit templates and propagates read errors;
empty templates are used as-is. Only an absent conventional template uses a
built-in fallback. Older executables may silently fall back: readback must verify
the expected scaffold and content, not only `created: true`.
Preserve intentional runtime query expressions left by the renderer.

## Capture into the correct section

1. Resolve the target with `daily`, `weekly`, `monthly`, `quarterly` or
   `yearly` (pass explicit `vault=` and `date=YYYY-MM-DD` when needed). Apply
   the fallback rule above if `exists: false` or the path conflicts with a
   user-named directory/existing file.
2. Read the actual note before each append or revision. For a missing note,
   inspect its configured template. If placement is unclear, compare the vault
   settings, template and nearby dates. Preserve the headings in the actual
   note, including their wording, order and levels. “不要新增二级标题” leaves
   existing first-level headings in place.
3. For an independent record, use the verified heading’s direct body, before
   the next heading of any depth (including child headings). Use
   `section=<header>` only for a unique, existing target heading: the CLI can
   create a missing section. A heading-free diary can stay heading-free. If the
   intended body is still ambiguous, ask where to put the record.
4. For an outline or bullet journal, use nested bullets for topics, items and
   details. To continue a topic, insert children in that topic’s list before
   its next sibling. To revise an entry, locate its current text and edit only
   the requested part. Follow the [write checks](write-safety.md)
   for intervening edits and readback.
5. Preserve wording, punctuation and item boundaries when applying
   [inline person tags](#people-mentioned-in-daily-records) or requested edits.
   For 原文 / 逐字 / 原样 / 摘抄 / verbatim,
   pass `--literal-content` (or exact literal escaping) and check fidelity on
   readback.
6. Read back the saved record in the target vault and compare it with the
   pre-write note. Check its heading and neighbors, including older entries,
   tasks and child sections. Older CLIs may append after child sections: if
   that happens, relocate only the new block and read again before reporting
   completion.

### Daily timestamps

Follow the user’s convention or the vault’s existing entries for timestamp
format and placement. In an outer-timestamp outline, give each independent
top-level record one timestamp. Keep that timestamp when adding children:

```markdown
- 10:15 《纸桥实验》
  - 把纸折成拱形。
  - 在桥面中央加一枚垫片。
```

A capture-time convention can use local time for a new record, even for a
retrospective. Preserve supplied event times or expressions such as “昨晚”.
When the event time is unknown, leave it unspecified. Use the current clock
only for a capture timestamp, never to supply a missing event time.

### People mentioned in daily records

Apply inline person tags when requested or when the vault uses them in daily
records. In such a vault, “记个日记” is enough. Check each name against existing
tags and their use in earlier notes. Reuse the matching tag when the identity
is clear. For a first mention, use the name the user supplied under the vault’s
established category when the user explicitly gives that relationship. For
example, in a vault that uses `#同事/姓名`, write `我的同事林舟说` as
`我的同事 #同事/林舟 说` on the first save. Separate tags from surrounding
words and leave existing inline tags intact.

If a nickname or namesake is ambiguous, or the relationship or tag convention
is unclear, save the original name and ask about the unresolved mentions
together. Apply the clarification to the same entry. Honor requests for exact
transcription or existing tags only. On readback, check that each resolved
name is tagged once per mention and the rest of the wording is preserved.

For a vault using `日常记录` and capture timestamps:

```bash
npx -y @life-os/cli daily:append vault="<vault>" section="日常记录" content="- 14:30 记录一个新想法" --literal-content --json
```

Do not infer a project/theme tag from nearby context. Follow the association
rules in `../#lifeos-core`; an unconfirmed candidate tag is a follow-up after the
requested capture succeeds, not part of the initial write.

## Reviews and time-based task queries

**Always** use the read-only CLI view commands (`review:weekly`, `today`,
`tasks`, `recent`) as the primary data source instead of manually scanning notes
by eye or combining incompatible date semantics:

```bash
npx -y @life-os/cli review:weekly vault="<vault>" --json
```

It resolves the configured week and returns the weekly note, tasks completed by
completion time, open/due tasks, weekly bullets and recent files. Show the
source-backed review first; in interactive use, append a synthesized review only
after explicit confirmation (in explicit non-interactive / sandbox mode where
the user authorized direct execution, proceed directly and verify the on-disk
file change).

For a morning check in the same example vault, query open work before capturing the plan:

```bash
npx -y @life-os/cli tasks due=today vault="<vault>" --json
npx -y @life-os/cli tasks due=overdue vault="<vault>" --json
npx -y @life-os/cli daily:append vault="<vault>" section="日常记录" content="- 08:30 今天先处理 ..." --literal-content --json
```

`due=` filters task due dates. It does not answer what was completed during a
period. Use `tasks done completed=this-week` or `review:weekly` for completion
evidence.

## Period roles

- Yearly / quarterly: direction, goals and longer-horizon review.
- Monthly / weekly: nearer-term plans, milestones and task review.
- Daily: capture, tasks, thoughts and time records.

When the request is primarily about a durable subject rather than a time period,
route it to the theme note workflow in
`../../lifeos-board/references/theme-notes.md`.
