---
name: flac-to-aac
description: Convert a folder of FLAC music to AAC 256 kbps (.m4a) on macOS, with a verified backup of the originals. Keeps folders, tags and cover art.
disable-model-invocation: true
---

# FLAC to AAC

`scripts/flac-to-aac.ts` does the full job: backup, checksum, conversion, verification and optional replacement. Do not write new `ffmpeg` loops.

Paths are relative to the folder of this file. The script needs macOS, Node 24 or later, and `ffmpeg`.

## Workflow

1. Show the plan. This changes nothing:

   ```sh
   node scripts/flac-to-aac.ts "<folder>" --dry-run
   ```

2. Select the mode:

   | User request | Command | Source folder |
   |---|---|---|
   | Convert, or not clear | `node scripts/flac-to-aac.ts "<folder>"` | Unchanged. Output goes to `<folder>-aac` |
   | Replace, or convert in place | add `--replace` | Each `.flac` becomes `.m4a` |

   `--replace` permanently deletes the FLAC files from the source. Use it only when the user asked for replacement.

3. Use a long timeout or a background process for external cards. USB players can be as slow as 12 MB/s, about 25 minutes for 16 GB. Tell the user not to disconnect the device.
4. Report the backup path, the sizes before and after, and each warning from the output.

Run with `--help` for `--backup`, `--out`, `--bitrate` and `--jobs`. A source in `/Volumes` needs `--out` or `--replace`.

## Behavior

- The backup is always made first, in `~/Music/flac-backups/<name>-<time>`. It contains `files/` and `manifest.json` with SHA-256 values.
- The backup includes all music and other files, but not `._*`, `.DS_Store` or system folders such as `.Trashes`.
- With `--replace`, one conversion error stops the run before the source changes.
- The script stops if an `.m4a` with the same name exists. Ask the user which file to keep.
- Existing MP3, M4A and other files are never converted or deleted.
- "No usable MD5" means that the source audio could not be checked. It is not an error.

## Music players and cards

- Deleted files on a card stay in its hidden `.Trashes` folder and continue to use space. Tell the user its size. Empty it only with approval: it can hold the only copy of a file.
- "Empty Trash" in Finder also empties the Mac Trash.
- macOS deletes `._name.flac` together with `name.flac`. This is not data loss.
- After replacement, tell the user to eject all volumes of the player, update its music library, and add changed songs to playlists again.

## Restore

Copy from `files/` in the backup to the original folder, then remove the matching `.m4a` files.
