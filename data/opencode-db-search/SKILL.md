---
disable-model-invocation: true
name: opencode-db-search
description: Search the large local OpenCode SQLite history read-only, narrowing by session before extracting bounded evidence from tool results.
---

# Search OpenCode history

Use when notes omit an older result, a user recalls a prior run, or an assistant claim needs its underlying tool output. This is local history, not a live target. Default database: `~/.local/share/opencode/opencode.db`.

## Start narrow

Open the live database **read-only**. Its WAL may be active; do not copy it, run migrations, or write to it. The current schema has `session(id, directory, title, time_created, ...)`, `message(id, session_id, data, ...)`, and `part(id, message_id, session_id, time_created, data, ...)`. JSON in `part.data` uses `$.type`, `$.text` for text, and `$.tool` plus `$.state.output` for tool results. Confirm the schema when it changes.

```sh
DB="$HOME/.local/share/opencode/opencode.db"
sqlite3 -readonly "$DB" "SELECT name FROM sqlite_master WHERE type='table' AND name IN ('session','message','part'); PRAGMA table_info(part);"
sqlite3 -readonly "$DB" "SELECT id,title,directory FROM session WHERE title LIKE '%Notte%' ORDER BY time_created DESC LIMIT 20;"
```

Use a known session ID to exploit the `part_session_idx` index. Search titles or a project directory first; do not scan all parts for every keyword or print whole messages.

```sh
sqlite3 -readonly "$DB" "SELECT datetime(time_created/1000,'unixepoch') AS utc,id,length(json_extract(data,'$.text')) AS text_bytes FROM part WHERE session_id='ses_REPLACE_ME' AND json_extract(data,'$.type')='text' AND instr(json_extract(data,'$.text'),'53361')>0 ORDER BY time_created LIMIT 30;"
sqlite3 -readonly "$DB" "SELECT datetime(time_created/1000,'unixepoch') AS utc,id,json_extract(data,'$.tool') AS tool,length(json_extract(data,'$.state.output')) AS output_bytes FROM part WHERE session_id='ses_REPLACE_ME' AND json_extract(data,'$.type')='tool' ORDER BY time_created LIMIT 60;"
```

Inspect one tool-result part at a time. Choose an exact, relevant marker; print a short window, not its full output or unrelated credential-bearing lines. Adjust the marker to the run being checked.

```sh
sqlite3 -readonly "$DB" "WITH proof AS (SELECT json_extract(data,'$.state.output') AS output FROM part WHERE id='prt_REPLACE_ME') SELECT substr(output,max(1,instr(output,'event=host_action stage=done')-60),240) FROM proof WHERE instr(output,'event=host_action stage=done')>0;"
```

## Decide what the record proves

- Match the tool's command, result, exit gate and timestamp to the **same run**. A launch or assistant summary is not a successful outcome.
- Corroborate physical-host claims with a separate identity or host-only read. Distinguish sandbox hostname from host identity, and exact kernel build from release string.
- If a result is missing or truncated, call it unknown. Compare later retries rather than treating an earlier failure as the final outcome.
- Cite session ID, tool-result part ID, UTC time and bounded result markers in findings. Keep raw transcripts, keys and credentials out of documentation and terminal output.
