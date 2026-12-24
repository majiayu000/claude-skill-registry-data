---
name: xiaohongshu-upload
description: Use this skill when an agent needs to sign in to Xiaohongshu, verify a cookie, upload a video, or publish an image-text note through the installed `sau` CLI. This skill applies to environments where `social-auto-upload` is already installed and the `sau` command can be invoked. Prefer this skill for a stable command-line Xiaohongshu workflow instead of reading the uploader source code first.
---

# Xiaohongshu Upload Skill

Prefer `sau` as the primary interface.

Do not assume the current environment can read the repository source code.
Do not start by reading `uploader/`.
Only fall back to the troubleshooting notes when a command is unavailable or the CLI run fails.

This describes the CLI functionality provided by the code; it does not mean publishing against a real account has been verified for the current version. For runtime prerequisites and how to invoke commands, see `references/runtime-requirements.md`.

## Feature Overview

| Feature | Command entry | Description |
| --- | --- | --- |
| Login | `sau xiaohongshu login --account <name>` | Generates or refreshes the cookie for the given account |
| Cookie verification | `sau xiaohongshu check --account <name>` | Checks whether the given account's cookie is currently valid |
| Video upload | `sau xiaohongshu upload-video ...` | Uploads and publishes an Xiaohongshu video |
| Note upload | `sau xiaohongshu upload-note ...` | Uploads and publishes an Xiaohongshu image-text note |

Metadata conventions:

- Videos use `title + desc + tags`
- Notes use `title + note + tags`

## Default Workflow

1. First check the runtime prerequisites in `references/runtime-requirements.md`.
2. Then check the command contract in `references/cli-contract.md`.
3. Run the matching `sau xiaohongshu ...` command.
4. If a command fails, consult `references/troubleshooting.md`.

## Supported Actions

- Sign in to Xiaohongshu with `sau xiaohongshu login --account <name>`
- Verify that a cookie is valid with `sau xiaohongshu check --account <name>`
- Upload an Xiaohongshu video with `sau xiaohongshu upload-video ...`
- Publish an Xiaohongshu image-text note with `sau xiaohongshu upload-note ...`

## Choosing a Command

- Use `login` when the user needs a fresh cookie, or an existing cookie has expired
- Use `check` when the user only wants to confirm a cookie's status
- Use `upload-video` when the user wants to publish a video
- Use `upload-note` when the user wants to publish an image-text note

## Pre-execution Checks

- First confirm that `sau` can be called from the current shell
- If `sau` is unavailable, handle it with the fallback described in `references/runtime-requirements.md`
- Pass `--headless` or `--headed` explicitly when the user states headless or headed mode
- Only use `--schedule` when the user explicitly asks for scheduled publishing
- If the login flow produces a local QR-code image, do not just hand the user the image path
- The QR image is what the user scans; show or send the local image directly instead

## Template Files

When you need stable command templates, use the files under `scripts/examples/`:

- `xiaohongshu_commands.ps1`
- `xiaohongshu_commands.sh`
- `xiaohongshu_cli_template.py`

## Reference Documents

- Runtime prerequisites: `references/runtime-requirements.md`
- CLI contract: `references/cli-contract.md`
- Troubleshooting: `references/troubleshooting.md`
