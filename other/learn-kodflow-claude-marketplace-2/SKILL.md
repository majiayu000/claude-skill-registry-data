---
name: learn
description: Extract reusable patterns from the current session and save them to the local
  knowledge base. Use when at the end of a session that produced a reusable insight — a pattern
  worth keeping, a pitfall worth remembering, a convention the project settled on.
metadata:
  short-description: Extract reusable patterns from the current session and save them to the
    local
  generated-from: plugins/*/skills/learn
  argument-hint: '[<description>] | --list | --status'
---
> Paths below are rooted at `${CODEX_HOME:-$HOME/.codex}/plugins/cache/kodflow/kodflow-review/0.0.0-red2d1503edb9`, where Codex installs this plugin. If that directory is missing, the plugin root is the directory two levels above this SKILL.md.


# /learn — Extract Reusable Patterns

## Overview

Analyze the current session to identify and save reusable technical patterns to `~/.claude/docs/learned/`.

Nothing runs this automatically. Claude's auto memory already keeps corrections as they happen; run `/learn` when a technical lesson would help another project.

## Where it goes

Decide before drafting. The first matching row wins; one lesson, one place.

| The lesson is | It goes to |
|---|---|
| How this user works, or the state of a piece of work | auto memory |
| A rule this project must follow, with a check | `kodflow-workflow:project --constraint` |
| A choice between options | `kodflow-review:adr` |
| A defect in a kodflow skill, agent or hook | an issue on the marketplace, or `kodflow-review:improve` when a subagent reported it |
| A technical fact, quirk or fix useful in another project | `~/.claude/docs/learned/` (this skill) |

State the destination and why in the confirmation question. Only the last row is saved by this skill.

## Arguments

| Pattern | Action |
|---------|--------|
| (no args) | Analyze session and propose patterns |
| `<description>` | Save a specific pattern with given description |
| `--list` | List all learned patterns |
| `--status` | Show learning statistics |

---

## Workflow

### Phase 1: Gather Session Data

1. The conversation is the source for corrections, workarounds and decisions.
2. For repeated failures, one command and no script:

   ```bash
   cat "${CLAUDE_PROJECT_DIR}"/.claude/logs/*/session.jsonl 2>/dev/null | jq -r --arg s "${CLAUDE_SESSION_ID}" 'select(.session_id==$s and .error) | [.tool_name, (.error|gsub("[\n\t]";" ")|.[:120])] | @tsv' | sort | uniq -c | awk '$1>1'
   ```

   It reads every branch folder, since a session can change branch. No output means nothing repeated, or no log; zsh answers `no matches found` when there is no log. `git log --oneline -20` completes it.
3. After a compaction, say that the earlier part is seen only through its summary, and ask what was corrected instead of guessing.

### Phase 2: Identify Extractable Patterns

**Look for these pattern types (priority order):**

| Type | Detection Signal | Value |
|------|-----------------|-------|
| **Technical corrections** | "No, use X instead" about a tool or library, undo → redo | HIGH |
| **Error resolutions** | Error → investigation → fix sequence | HIGH |
| **Workarounds** | Library quirks, API limitations, version-specific fixes | MEDIUM |
| **Debugging techniques** | Non-obvious diagnostic steps, tool combinations | MEDIUM |

**Filter OUT (do NOT extract):**
- Trivial fixes (typos, simple syntax errors)
- One-time issues (specific API outages, transient errors)
- Patterns already in `~/.claude/docs/` (check for duplicates)
- Project conventions and how the user works (see Where it goes)
- Generic knowledge (things any developer would know)

### Phase 3: Draft Pattern

**Generate pattern file with this format:**

```markdown
---
name: <kebab-case-name>
trigger: "<when this pattern should be applied>"
confidence: <0.5-0.9 based on evidence strength>
verified: <today, only if the solution was seen to work in this session>
sources:
  - "<command output, URL or commit>, <date>"
---
# <tool or library, version>: <symptom in the words of the error>

> <one sentence: cause and fix>

## Problem
<What problem this solves, with the exact error text>

## Solution
<The technique, workaround or pattern>
- Applies to: <versions, platform>
- Stops applying when: <the condition that expires it>

## Example
<Code example if applicable, BAD/GOOD side-by-side preferred; the proof of how this was discovered>
```

The title contains the words someone would search when hit by the problem. `verified` is always written: reindex.py stamps the file date when it is missing. When the solution was not seen to work in this session, do not save the pattern as knowledge, or write `verified: 1970-01-01` so that it is rated expired. The title, category, ttl_days and tags are written by reindex.py; never repeat a `##` heading, each becomes a tag.

### Phase 4: Validate & Save

```yaml
validation:
  1_check_duplicate:
    action: "docs_search <symptom words>, which covers the project's documents, the base and every project's memory; when that tool is not listed, Grep the symptom words in ~/.claude/docs/ and in the memory/*.md files of ~/.claude/projects/"
    if_duplicate: "Propose updating the existing pattern instead; a hit in memory means move or link, not copy"

  2_check_names:
    action: "Re-read the draft for a person, client, private repository, host or address; show the generic version"

  3_ask_user:
    action: "AskUserQuestion with pattern preview and destination"
    options:
      - "Save as-is"
      - "Edit before saving"
      - "Skip (not useful enough)"

  4_save:
    path: "~/.claude/docs/learned/<name>.md"
    create_dir: "mkdir -p ~/.claude/docs/learned/"

  5_reindex:
    action: "python3 ~/.claude/docs/reindex.py, then jq -e --arg n \"<name>\" '.documents[] | select(.name==$n)' ~/.claude/docs/INDEX.json"
    if_absent_from_index: "say it is not indexed"
    if_reindex_missing: "save the file and say that it is not indexed: only docs_search or Grep will find it"
```

### Phase 5: Report

```text
═══════════════════════════════════════════════
  /learn — Pattern Extracted
═══════════════════════════════════════════════

  Pattern  : <name>
  Category : learned
  Confidence: <0.X>
  Trigger  : <when to apply>

  Saved to : ~/.claude/docs/learned/<name>.md
  Index    : <~/.claude/docs/INDEX.json (reindexed) | not indexed: reason>

═══════════════════════════════════════════════
```

---

## --list

Read `~/.claude/docs/INDEX.json` with `jq`: the documents of category `learned`, with title, verified date and status.

When `INDEX.json` is missing, or older than a lesson (`find ~/.claude/docs/learned -name '*.md' -newer ~/.claude/docs/INDEX.json` prints one), run `python3 ~/.claude/docs/reindex.py` first. Without that script, list `~/.claude/docs/learned/*.md` with the title and the `verified` date of each.

---

## --status

The same documents, read the same way, counted by status.

---

## Guardrails

| Action | Status |
|--------|--------|
| Save without user confirmation | FORBIDDEN |
| Extract trivial patterns | FORBIDDEN |
| Duplicate existing patterns | FORBIDDEN |
| Save secrets or credentials | FORBIDDEN |
| Name a person, client, private repository, host or address in a pattern | FORBIDDEN, write the generic case |
| Modify existing non-learned patterns | FORBIDDEN |
