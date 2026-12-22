---
name: ncm-to-mp3
description: "Use when the user supplies NetEase Cloud Music .ncm files or asks to convert NCM to MP3 or FLAC on Windows x64; runs the bundled ncmdump CLI to export the original audio, checks every output, and preserves the source."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# NCM Audio Export

This skill turns NetEase Cloud Music `.ncm` files into playable audio with the bundled Windows x64 CLI, `scripts/ncmdump.exe` (ncmdump 2.0.0). The CLI unwraps the `.ncm` container and writes the audio already inside it: an MP3 stream gets a `.mp3` file and a FLAC stream gets a `.flac` file. It does not transcode FLAC to MP3. It copies metadata and embedded cover art when present and warns when either is missing; it does not fetch replacements from the network.

The workflow and binary were checked against the pinned upstream sources and a real export on 2026-12-19. See [SOURCE.md](SOURCE.md) for the exact release, hashes, retained licenses, and update instructions.

## Workflow

1. **Resolve the bundled tool.** `$skillRoot` is the directory containing this `SKILL.md`, resolved when the skill is loaded. Do not use the original author's Downloads path or a repository-relative guess. On Windows x64, confirm the executable starts:

   ```powershell
   $skillRoot = 'C:\path\to\ncm-to-mp3' # replace with the loaded skill directory
   $tool = Join-Path $skillRoot 'scripts\ncmdump.exe'
   & $tool --version
   ```

   The bundled version prints `ncmdump version 2.0.0` and exits 0. The executable is self-contained for command-line use; the Windows DLL from the release archive is not needed.

2. **Check the inputs.** Use the exact `.ncm` files supplied or selected by the user. This release processes only the lowercase extension `.ncm`. Other extensions or casing are skipped, including `.NCM`. If a valid NCM has another name, make a working copy with a lowercase `.ncm` suffix in a scratch folder without altering the user's original.

3. **Choose a fresh output directory.** Always pass `-o` with an explicit directory dedicated to this conversion. The CLI creates the directory if needed. It overwrites an existing same-named target (`.mp3` or `.flac`) without prompting, so use a new or verified empty directory. For explicit files, preflight both `<stem>.mp3` and `<stem>.flac` in the target directory; if either exists, choose another directory unless the user explicitly authorized replacing it. Multiple explicit inputs with the same basename collide in one output directory; convert them in separate batches or use a recursive directory input that preserves their relative folders.

4. **Keep the source.** Do not pass `-m` or `--remove` during routine conversion. In 2.0.0, `-m` deletes the source whenever the audio target was successfully written, including when metadata or cover warnings occurred. If the user asks for deletion, explain that warning case and obtain explicit confirmation before using `-m`.

5. **Run the CLI.** Quote paths and keep flags separate from values. These forms cover the supported inputs:

   ```powershell
   # One file
   & $tool 'C:\work\song.ncm' -o 'C:\work\ncm-output'

   # Several explicit files
   & $tool 'C:\work\one.ncm' 'C:\work\two.ncm' -o 'C:\work\ncm-batch'

   # Lowercase .ncm files directly inside one folder (not its subfolders)
   & $tool -d 'C:\work\inbox' -o 'C:\work\ncm-batch'

   # The folder and all its subfolders; -r requires -d
   & $tool -d 'C:\work\inbox' -o 'C:\work\ncm-batch' -r
   ```

## Command reference

| Option | What it does |
| --- | --- |
| `-h`, `--help` | Prints usage and exits 0. |
| `-v`, `--version` | Prints `ncmdump version 2.0.0` and exits 0. |
| `-d PATH`, `--directory PATH` | Processes lowercase `.ncm` files in a folder. The folder must exist. Without `-r`, only its immediate regular files are considered. |
| `-r`, `--recursive` | Recurses below the folder given by `-d`. It requires `-d`; used without it, the CLI returns exit code 1. |
| `-o DIR`, `--output DIR` | Chooses the output directory and creates it when absent. Without it, outputs go beside their respective sources. The same-named target is replaced on success. |
| `-m`, `--remove` | Deletes each source after its target is written. Avoid this option for normal conversion; keep it for an explicitly requested cleanup only. |

Without `-o DIR`, each audio file sits beside its source. With `-o DIR`, explicit files are flattened into `DIR`, a nonrecursive folder batch writes immediate children into `DIR`, and a recursive folder batch recreates source-relative subfolders below `DIR`. The output filename is the source basename with its extension replaced by `.mp3` or `.flac` according to the audio detected inside; it is not taken from the title tag. Only one file is produced per input.

## Check every result

The process exit code alone is not a success signal. In 2.0.0, per-file failures print `[Exception]` and the batch continues; the process can finish with exit code 0 even when files failed or a nonexistent input was skipped. Verify each requested file separately:

1. Read the combined output, ignoring ANSI color sequences. A successful file prints `[Done] '<source>' -> '<destination>'`. Match every intended source to its own `[Done]` line.
2. Require the reported destination to exist, be a regular file, and have nonzero size. An expected output with no `[Done]` line is a failed conversion even when `$LASTEXITCODE` is 0.
3. Treat `[Exception] ...` as a failed file. `[Error]` lines also need attention: an invalid explicit path can be printed while the batch continues with exit code 0.
4. `[Warn]` such as missing metadata or missing album image is not fatal when the same file also prints `[Done]` and its output exists. Deliver the audio, but report that tags or embedded cover art are incomplete. Do not fill them with guesses or network lookups.
5. Check that the suffix matches the audio actually produced. An `.ncm` whose detected audio is FLAC produces `.flac`, not `.mp3`; never hide a format mismatch by renaming the file.

If `ffprobe` is already available, it gives a quick independent check of container and tags:

```powershell
ffprobe -v error -show_entries 'format=format_name,duration:format_tags=title,artist,album' -of json 'C:\work\ncm-output\song.flac'
```

The upstream CLI checks container structure and reports write failures, but it does not decode every audio frame. A clean conversion is not a guarantee that a damaged source contains a fully playable recording. If playback fails, report the limitation rather than claiming full audio validation.

## Exit codes and failures

| Observation | Meaning and next step |
| --- | --- |
| Exit 1 for an invalid command line (for example an unknown option, missing input, `-r` without `-d`, or an invalid `-d` directory) | The printed usage or `[Error]` message identifies the invocation problem. Compare it with the table above and with `& $tool --help`, fix the command, and rerun into a fresh directory. |
| `[Error] '<path>' is not a valid file.` followed by more processing | The explicit path is absent or not a regular file. Check the exact path; the batch continues and may exit 0. |
| `[Exception] Not netease protected file '<path>'` | The input does not start with the NCM header; it may be corrupt or another file type. Truncated NCMs can report a different exception. Confirm which file the user supplied; do not treat a renamed file as valid and do not delete the source. |
| `[Exception]` about reading, writing, replacing, access, or space | That file failed. The upstream 2.0.0 release notes say the source and any prior target are kept when writing or replacement fails. Fix the path, permissions, free space, or lock, then retry only the failed files into a fresh output directory. |
| `[Done]` is absent, output is missing or zero bytes, or the output has an unexpected suffix | Treat the file as failed or incomplete even if the process exited 0. Inspect the full output and do not deliver that path as a converted file. |
| Output is FLAC although the user asked for MP3 | The container held FLAC audio; this is a successful export, not an MP3. Report the actual format and decide whether a real transcode is required as described below. |

## When an actual MP3 is required

The bundled CLI never turns FLAC audio into an MP3 stream. If the export is `.flac` and the user explicitly requires an actual `.mp3`, first check that `ffmpeg` is available. When it is installed with the LAME encoder, transcode a separate copy and keep the FLAC export:

```powershell
ffmpeg -n -i 'C:\work\ncm-output\song.flac' -codec:a libmp3lame -q:a 2 'C:\work\ncm-output\song.mp3'
```

This example uses LAME variable-bitrate quality 2; follow a quality or bitrate the user requested. `-n` refuses to overwrite an existing file. Then run `ffprobe` on the new `.mp3` and report both outputs. Transcoding is lossy and is not part of ncmdump or bundled by this skill. If `ffmpeg` or `libmp3lame` is unavailable, report that the NCM export succeeded as FLAC but a true MP3 was not produced; do not install software or upload the audio without permission.

## Boundaries and provenance

- This package bundles an unsigned Windows x64 executable only. Do not run it on macOS, Linux, or Windows ARM64. The upstream release page provides official builds for other targets; follow [SOURCE.md](SOURCE.md) before changing any platform guidance.
- Work locally. ncmdump reads the supplied file and writes audio and tags locally; it does not retrieve cover art or metadata from the network. Process only material the user is authorized to convert, and treat exported audio and tags as private user data.
- The bundled binary is ncmdump 2.0.0 from [taurusxin/ncmdump](https://github.com/taurusxin/ncmdump). Behavior here follows the pinned [README](https://github.com/taurusxin/ncmdump/blob/v2.0.0/README.md), [v2.0.0 release notes](https://github.com/taurusxin/ncmdump/blob/v2.0.0/docs/releases/v2.0.0.md), [CLI argument handling](https://github.com/taurusxin/ncmdump/blob/v2.0.0/src/cli/main.cpp), and [output format selection](https://github.com/taurusxin/ncmdump/blob/v2.0.0/src/core/converter.cpp).
- Upstream can change flags and behavior. Before relying on a later build, read the [latest release](https://github.com/taurusxin/ncmdump/releases/latest), run the bundled `--version` and `--help`, and follow the update checklist in [SOURCE.md](SOURCE.md). The verbatim upstream license is at [scripts/LICENSE.txt](scripts/LICENSE.txt); dependency texts are in `scripts/licenses/`.

## Related skills

- `music-production` for writing, arranging, rendering, or mastering original music; it does not own NCM export.
- `error-handling-and-diagnostics` when reporting conversion failures from another application.
- `delivery-and-review-workflow` and `testing-strategy` when changing this skill or updating its bundled CLI.
