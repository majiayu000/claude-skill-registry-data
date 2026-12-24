---
name: douyin-upload
description: Use this skill when an agent needs to log in to Douyin, validate a cookie, upload a video, or publish an image-text note through the installed `sau` CLI. This skill applies to environments where `social-auto-upload` is installed and the `sau` command can be invoked. Prefer this skill for a stable, command-driven Douyin workflow instead of reading the uploader source code up front.
---

# Douyin Upload Skill

Prefer `sau` as the primary interface.

Do not assume that the repository source code is necessarily readable in the current environment.
Do not start out by reading `uploader/`.
Only fall back to the troubleshooting notes when a command is unavailable or the CLI fails to run.

The CLI features described here are provided by the code; this does not mean that publishing against real accounts has been verified for the current version. For runtime prerequisites and command usage, see `references/runtime-requirements.md`.

## Feature Overview

| Feature | Command entry point | Description |
| --- | --- | --- |
| Douyin login | `sau douyin login --account <name>` | Generates or refreshes the cookie for the named account |
| Cookie validation | `sau douyin check --account <name>` | Checks whether the cookie of the named account is valid |
| Video upload | `sau douyin upload-video ...` | Uploads and publishes a Douyin video |
| Image-text note upload | `sau douyin upload-note ...` | Uploads and publishes a Douyin image-text note |

Metadata conventions:

- Videos use `title + desc + tags`
- Image-text notes use `title + note + tags`

## Default Workflow

1. First confirm the runtime prerequisites in `references/runtime-requirements.md`.
2. Then confirm the command contract in `references/cli-contract.md`.
3. Run the matching `sau douyin ...` command.
4. If a command fails, consult `references/troubleshooting.md`.

## Supported Actions

- Log in to Douyin with `sau douyin login --account <name>`
- Validate a cookie with `sau douyin check --account <name>`
- Upload a Douyin video with `sau douyin upload-video ...`
- Upload a Douyin image-text note with `sau douyin upload-note ...`

## Choosing Commands

- Use `login` when the user needs a new cookie or an existing cookie has expired
- Use `check` when the user only needs to confirm the cookie status
- Use `upload-video` when the user wants to publish a video
- Use `upload-note` when the user wants to publish an image-text note

## Pre-flight Checks

- First check whether `sau` can be invoked in the current shell
- If `sau` is unavailable, handle it with the fallbacks described in `references/runtime-requirements.md`
- When the user explicitly requests headless or headed mode, pass `--headless` or `--headed` explicitly
- Use `--schedule` only when the user explicitly asks for scheduled publishing
- If the login flow generates a local QR-code image, do not just tell the user the image path
- The QR-code image is there for the user to scan; prefer showing or sending the local image directly to the user

## Template Files

When you need stable command templates, use the files under `scripts/examples/`:

- `douyin_commands.ps1`
- `douyin_commands.sh`
- `douyin_cli_template.py`

## Reference Documents

- Runtime prerequisites: `references/runtime-requirements.md`
- CLI contract: `references/cli-contract.md`
- Troubleshooting: `references/troubleshooting.md`
