# Non-Markdown Attachment Frontmatter

Use this reference when the user asks to tag or set properties on a PDF, image,
audio, video, Office document, HTML file, or another non-Markdown attachment.

## Contents

- [Protocol](#protocol)
- [Safe write workflow](#safe-write-workflow)
- [Hidden files](#hidden-files)
- [Moves and renames](#moves-and-renames)
- [Aino Mobile](#aino-mobile)

## Protocol

Choose the target card path in this priority order:

1. **User-named existing card file (highest priority)**: if the user explicitly
   names an existing metadata/card Markdown file in the vault (for example, a
   visible sibling like `Assets/合同.pdf.md`, a named note like `Assets/合同-卡片.md`,
   or a file the user states they previously filled in) and that file exists on
   disk, **read, merge, write back, and verify that exact user-named file**.
   Do **not** leave the user-named file untouched and create a separate hidden
   `.<filename>.md` file as a substitute deliverable. After completing and
   verifying the update on the user-named file, you may briefly note Aino's
   native hidden sibling convention (`Assets/.合同.pdf.md`) and ask if the user
   also wants to migrate or mirror it.
2. **Default Aino hidden sibling card** (when the user did not name an existing
   card file): derive the hidden metadata Markdown path from the exact
   attachment path:

```text
Assets/合同.pdf -> Assets/.合同.pdf.md
Media/访谈.mp3 -> Media/.访谈.mp3.md
```

Associate the two files only through the same directory and complete filename.
Do not write an `attachment` field, wikilink, body embed, UUID, or content hash.

Create a Frontmatter-only file (for a new hidden card):

```yaml
---
aino-type: attachment-card
aino-version: 1
tags:
  - 客户/acme
status: 已签署
owner: 法务
---
```

Reserve `aino-type` and `aino-version` for the system. Permit any other
Frontmatter property. Treat a missing `tags` property as an empty tag list.

## Safe Write Workflow

1. Resolve the target:
   - If the user named an existing card Markdown file, verify that exact path
     exists in the target vault and use it as the write target.
   - Otherwise, resolve one exact vault-relative non-Markdown attachment path
     (do not mutate a result selected only by a loose or ambiguous filename),
     confirm the attachment exists and is not Markdown, and derive
     `.<complete attachment filename>.md` in the same directory.
2. Read the exact target metadata path before writing (pass explicit `vault=`
   whenever a vault path is known):

   ```bash
   npx -y @life-os/cli read vault="<vault>" path="<exact-card-path>" --json
   ```

3. If the target card is a new default hidden metadata file and is missing,
   create it only after the user requested a property change. Include both
   reserved fields (`aino-type`, `aino-version`) and the requested user
   properties.
4. If a file already exists at the target path:
   - For a default hidden card (`.<attachment>.md`), require
     `aino-type: attachment-card`, a supported `aino-version`, valid YAML, and
     the corresponding sibling attachment; otherwise stop without overwriting.
   - For a user-named existing card file, require valid readable content/YAML
     (preserve all existing keys, values, and body text) and add reserved fields
     only if compatible with the user's file or explicitly requested.
5. Merge only the requested changes. Preserve unknown keys, value types, key
   spelling, and any unexpected body text verbatim. Never silently normalize or
   delete data.
6. For a generic “add this tag” request, add and de-duplicate tags without
   replacing unrelated tags. Remove or replace tags only when explicitly asked.
7. Write the complete merged document back to the exact resolved card path:

   ```bash
   npx -y @life-os/cli create vault="<vault>" path="<exact-card-path>" content="<完整合并后的内容>" --literal-content overwrite --json
   ```

   Use `overwrite` only after validating an existing target file. Omit it when
   creating a missing card so a concurrent file cannot be replaced.

8. Directly read back the actual file on disk inside the target vault (never
   rely on the CLI receipt alone) and verify that every requested property,
   tag, and preserved field is actually saved in the intended file.

## Hidden Files

- Keep the leading `.` on every platform.
- On Windows, set the filesystem Hidden attribute after creating, moving, or
  renaming the hidden metadata file:

  ```powershell
  attrib +H "C:\path\to\vault\Assets\.合同.pdf.md"
  ```

- If setting the Windows attribute fails, keep the hidden metadata file and report that it may
  remain visible until Aino repairs the attribute. Do not claim full success
  without surfacing the warning.

## Moves and Renames

Treat the attachment and its hidden metadata Markdown file as one pair. Rename or move the
metadata file to the newly derived sibling path without changing its
Frontmatter. Preflight both destinations and never overwrite a collision. If the
available tool cannot perform a safe paired operation, stop and ask the user to
use Aino.

## Aino Mobile

Mobile supports syncing, hiding, recognizing, querying, reading, creating, and
editing non-Markdown attachment frontmatter when `lifeos_get_vault_info` reports
`lifeos_read_attachment_card` and `lifeos_update_attachment_card`.

Use `lifeos_read_attachment_card` for the exact non-Markdown attachment path,
merge only the requested Frontmatter changes, then call
`lifeos_update_attachment_card` with the complete user-owned YAML. That native
write tool prepares a hidden-frontmatter preview and still requires the user's
explicit confirmation before commit. Do not emulate the operation with ordinary
visible-Markdown tools.
