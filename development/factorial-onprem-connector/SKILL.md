---
name: factorial-onprem-connector
description: Write a partner connector for the Factorial on-premise agent, the program next to an on-premise payroll or accounting package that imports the files Factorial delivers to the agent's folder, writes replies, sends files back and reads acks. Use when building, testing or debugging software that reads or writes a Factorial agent folder (to-connector, from-connector, manifest.json, .reply, .ack, failed).
license: MIT
metadata:
  category: factorial-partners
---

# Factorial on-premise agent — writing a connector

The **Factorial on-premise agent** is a Windows service the customer installs on the
machine where their on-premise software runs (a payroll or accounting package with no
API). It connects out to Factorial and moves files between a **Factorial App** and a
local **folder**. The **connector** is the program you write: it watches that folder,
imports what Factorial sent into the software, and leaves the software's answers and
exports there for Factorial to collect.

| Who | Owns |
|---|---|
| **The Factorial App** (built by Factorial or a partner) | What to send and when, the file formats, what to do with replies and incoming files |
| **The agent** (Factorial) | Moving bytes between Factorial and the folder: downloads, uploads, checksums, retries, retention, updates. It never reads file contents |
| **The connector** (you) | Reading what the App sent into the software, writing replies and files back, in the format agreed with the App |

The connector never talks to Factorial and needs no network access, credentials or
SDK: **files in a folder are the whole interface.** A working sample connector in
Python, with tests, is in [`assets/sample-connector/`](assets/sample-connector/).
Start from it.

## The folder

Each agent **instance** has one folder (by default
`%ProgramData%\Factorial\Agent\folders\<instance name>`; the customer's IT may choose
another). One machine can run several instances, for example one per legal entity
when each keeps its own company in the software: each has its own folder, and your
connector maps each folder to its dataset.

```
<folder>\
  to-connector\<batch_id>\            push batch: manifest.json + files     agent writes, you read
  to-connector\<batch_id>.ack         the App's ack of a pull batch          agent writes, you read
  from-connector\<batch_id>.reply     your reply to a push batch             you write
  from-connector\<batch_id>\          pull batch: your files, no manifest    you write
  archive\to-connector\<batch_id>\    closed push batch, with its reply      agent
  archive\from-connector\<batch_id>\  uploaded pull batch, with its ack      agent
  failed\<entry>\                     what the agent could not process       agent writes, you read
  connector.json                      your connector's name and version      you write (optional)
```

Two flows:

- **Push (Factorial → software):** a batch of files appears in `to-connector\`. You
  import it and **close it with a reply** (`from-connector\<batch_id>.reply`). The App
  receives your reply.
- **Pull (software → Factorial):** you drop a batch of files in `from-connector\`. The
  agent uploads it, the App imports it and **acks** it; the ack appears as
  `to-connector\<batch_id>.ack`.

The exact file shapes (manifest, `error.json`, `connector.json`) and error codes are in
[`references/contract.md`](references/contract.md).

## Rules that are never optional

1. **Write atomically.** Create everything as `.tmp-<name>` (a file or a folder) in the
   same directory, write it completely, close it, then **rename** it to its final name.
   The agent ignores `.tmp-` entries, so it never sees half a file. Never write directly
   under the final name, and never write in another volume and move it in.
2. **Ignore `.tmp-` entries** the agent is still writing (a batch downloading is
   `to-connector\.tmp-<batch_id>\`).
3. **Only write where the table says you write.** Never create, change, rename or
   delete anything inside a batch in `to-connector\`, in `archive\` or in `failed\`, and
   never write into a batch folder that already has its final name. The agent moves and
   cleans everything up itself.
4. **Batch ids are ULIDs** (26 uppercase characters, Crockford base32, sortable by
   time). Factorial names push batches; you name pull batches with a new ULID each. A
   folder in `from-connector\` whose name isn't a valid ULID is silently ignored.
5. **File names** are plain names: letters, digits, `.`, `_` and `-`, starting with a
   letter or digit, at most 200 characters, no folders. `manifest.json`, `meta.json`,
   `error.json`, `reply` and `ack` are reserved in any case, and two names in one batch
   may not differ only by case. Windows device names (`CON`, `PRN`, `AUX`, `NUL`,
   `COM0`–`COM9`, `LPT0`–`LPT9`, in any case and with any extension, like `nul` or
   `COM1.txt`) and names ending in `.` are refused too. A batch has 1 to 1000 files.
   **Sizes depend on the direction**: a file Factorial sends you (push) is at most
   2 GiB; a file you send (pull) and a reply are at most 90 MiB each.
6. **Be idempotent.** Delivery is at least once, and your connector can crash between
   any two steps. Keep your own record of what you handled, keyed by batch id, outside
   the agent folder, and make imports safe to run twice for the same batch.

## Reading a push batch

A push batch is a **folder** `to-connector\<batch_id>\` (not starting with `.tmp-`)
holding `manifest.json` and the files it lists:

```json
{
  "contract_version": "1",
  "batch_id": "01JD8Z6Q4G3V7M2K9P0R5T1XWE",
  "direction": "push",
  "created_at": "2026-12-01T09:00:00Z",
  "instance_id": "01JD8Z6Q4G3V7M2K9P0R5T1XWA",
  "sync_run_id": 4812,
  "files": [
    { "name": "payroll-2026-11.csv", "size": 67, "sha256": "e7a9…" },
    { "name": "payslips.zip", "size": 22, "sha256": "8739…" }
  ]
}
```

1. Handle batches **in batch id order** (oldest first): ULIDs sort by creation time, so
   a later batch can rely on an earlier one having been applied. When one can't be
   imported yet (the software is busy), leave the later ones waiting too; if it stays
   stuck, reply with the failure to close it.
2. Read `manifest.json` and use its `files` list; it is what the App sent. The agent has
   already checked every size and SHA-256, so checking again is optional.
3. **Stream** files: they can be up to 2 GiB. Never load a whole file into memory just
   to copy it.
4. Import into the software. What the files contain and mean is agreed with the App
   (see [Agreeing the format](#agreeing-the-format-with-the-app)).
5. Write the reply, then record the batch as handled.

The batch stays in `to-connector\` until the agent has uploaded your reply, then it
moves to `archive\to-connector\`. So right after you reply you will still see it: check
your record (and whether `from-connector\<batch_id>.reply` exists) before handling a
batch again.

## Writing the reply

Every push batch needs **exactly one** reply: it is how the App learns the batch was
applied, and it closes the batch. Until it arrives the App sees the batch as pending,
and after 24 hours the agent's tray icon warns that the connector isn't replying.

```
from-connector\.tmp-01JD8Z6Q4G3V7M2K9P0R5T1XWE.reply   write it, close it
from-connector\01JD8Z6Q4G3V7M2K9P0R5T1XWE.reply        then rename it
```

- Any content works (text, CSV, JSON, binary), in the format agreed with the App,
  typically one line per record with its outcome. An empty file means "done, nothing to
  say". A reply is at most 90 MiB: a bigger one goes to `failed\` and the batch stays
  open, so summarise, or send the detail as a pull batch.
- **Reply also when the import failed**: say so in the reply. The App can only react to
  failures it hears about. A batch you never reply to stays open.
- A second reply with different content for the same batch, or a reply for a batch
  that isn't in `to-connector\`, is moved to `failed\<batch_id>.reply-<time>\` with an
  `error.json` (`invalid_batch`). It is not delivered.

## Sending a pull batch

To send files from the software to the App (payroll results, an export):

1. Make a new ULID, say `01JDA2…`.
2. Create `from-connector\.tmp-01JDA2…\` and write the files into it. **Write no
   manifest**: the agent computes it.
3. Rename the folder to `from-connector\01JDA2…\`.

The agent uploads it and moves it to `archive\from-connector\`. A batch with a reserved
name, a subfolder, an unsafe or duplicate name, no files, more than 1000 files or a file
over 90 MiB goes to `failed\` instead, and the App never sees it. Keep each batch self-contained: send what the App
needs to process it without relying on earlier batches.

## Reading acks

When the App has processed a pull batch it may **ack** it. The agent writes the ack as
`to-connector\<batch_id>.ack` (a file, atomically) and a copy into the archived batch.

- Content is agreed with the App, possibly empty: often a summary or one line per
  record that was refused.
- Not every App acks, and an ack can come long after the batch: never block on one.
- An ack can be written again for the same batch: handle each batch id once. Leave the
  `.ack` file in place; the agent deletes it after 90 days.

## Watching `failed\`

When the agent can't process something it moves it to `failed\` with an `error.json`:

```json
{ "batch_id": "01JDA2…", "direction": "pull", "code": "invalid_batch",
  "message": "…", "failed_at": "2026-12-01T09:05:00Z" }
```

| `code` | Meaning | What to do |
|---|---|---|
| `invalid_batch` | A pull batch broke a rule above or reused a batch id, or a reply had no open batch | Fix the connector; send the files again as a **new** batch (new ULID) |
| `checksum_mismatch`, `size_mismatch` | A push batch arrived corrupt, or a pull batch's file changed while it was uploading | Push: nothing to do, the App is told it failed. Pull: never touch files after the rename; send them again as a new batch |
| `disk_full`, `io_error` | The machine's disk or file system | Customer IT |

A failed push batch never reaches `to-connector\`, so it needs no reply. Log new
`failed\` entries so whoever supports the installation sees them. Don't move them back:
send a new batch instead.

## connector.json

Optionally write `<folder>\connector.json` (atomically) when your connector starts:

```json
{ "name": "Acme payroll connector", "version": "2.3.0" }
```

The agent reports it to Factorial on every connection, so the App, Factorial support
and the customer see which connector and version run next to the agent. Other keys are
ignored.

## Running on the customer's machine

- **Permissions.** Only SYSTEM, Administrators, the agent's service account and the
  **connector account** can open the folder. The customer sets the connector account
  when installing the agent (`CONNECTOR_ACCOUNT`, or the settings window's Advanced
  tab). Run your connector as that account (a service or a scheduled task "at startup"),
  and document the account it needs in your install guide.
- **Detecting new entries.** Polling each directory every few seconds is simplest and
  reliable. A file-system watcher is fine for speed, but rescan on a timer as well:
  watchers miss events after buffer overflows and restarts.
- **Optional command hook.** A machine administrator can make the agent run your
  program as `<exe> <batch folder>` each time a push batch lands (settings window,
  Command tab). It runs as the agent's service account with a timeout, and your reply
  is still what closes the batch. Polling is enough for most connectors.
- **Pause.** The customer can pause the agent; nothing arrives or leaves meanwhile.
  Your connector keeps running and needs no special handling.
- **Retention.** Closed batches' files stay in `archive\` for 7 days by default (0–30,
  set by the customer). Don't use `archive\` as your connector's storage.

## Agreeing the format with the App

The agent and Factorial check only names, sizes and checksums: everything about content
is agreed between you and the App's author. Settle and write down:

- File names and what each file holds; encoding (UTF-8 or the software's code page),
  separators, line endings, date and number formats.
- The record key, so a batch applied twice changes nothing.
- The reply format: per record, success or the software's error message.
- Which pull batches you send, when, and what they contain.
- What an ack says, and what you do with it.
- For several legal entities: which folder (agent instance) maps to which company in
  the software.

## Testing

- The sample connector's tests create push batches, acks and `failed\` entries in a
  temporary folder the way the agent does, so you can test your connector with no
  agent installed. Copy that approach.
- With Factorial, test against an agent enrolled for a development installation of the
  App: the App's author pushes sample batches, and you check your reply arrives.
- Test the crash cases: kill the connector during an import, and during a pull batch,
  then restart it. Nothing may be imported twice, and nothing partial may be sent.

## Gotchas

- A reply is what closes a push batch: a program that imports and exits with code 0
  but writes no reply leaves the batch open.
- Never edit files in `to-connector\`; copy them elsewhere first if your software
  imports by moving or renaming its input.
- Writing a pull batch file by file straight into `from-connector\<id>\` lets the agent
  upload half a batch. Always build it under `.tmp-` and rename the folder.
- Windows renames fail while another process holds the file open: close every handle
  before renaming, and retry briefly on a sharing violation.
- On Windows a plain rename refuses to replace a file that exists (Python's `os.rename`
  raises `FileExistsError`). Rewriting your own files (`connector.json`, your records)
  needs a replacing rename: `os.replace` in Python, `MoveFileEx` with
  `MOVEFILE_REPLACE_EXISTING` elsewhere.
- File names are case-insensitive on Windows: `Payroll.csv` and `payroll.csv` are the
  same file.
