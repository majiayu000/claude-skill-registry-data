---
name: kuaishou-upload
description: Use this skill when an agent needs to log into Kuaishou, verify cookies, upload videos, or publish notes through the installed `sau` CLI. This skill applies to environments where `social-auto-upload` is already installed and the `sau` command is callable. Prefer this skill for a stable, command-based Kuaishou workflow rather than reading the uploader source code first.
---

# Kuaishou Upload Skill

Prefer using `sau` as the primary interface.

Do not assume the current environment can read the repository source code.
Do not start by reading `uploader/`.
Only fall back to the troubleshooting notes when the command is unavailable or the CLI run fails.

What is described here are the CLI capabilities offered by the code; this does not mean that publishing with real accounts has been verified in the current version. For runtime requirements and how commands are invoked, see `references/runtime-requirements.md`.

## Feature Overview

| Feature | Command | Description |
| --- | --- | --- |
| Kuaishou login | `sau kuaishou login --account <name>` | Generates or refreshes the cookie for the specified account |
| Cookie check | `sau kuaishou check --account <name>` | Checks whether a specified account's cookie is valid |
| Video upload | `sau kuaishou upload-video ...` | Uploads and publishes a Kuaishou video |
| Note upload | `sau kuaishou upload-note ...` | Uploads and publishes a Kuaishou note |

Metadata conventions:

- Videos use `title + desc + tags`
- Notes use `title + note + tags`

## Default Workflow

1. First confirm the runtime requirements in `references/runtime-requirements.md`.
2. Then confirm the command contract in `references/cli-contract.md`.
3. Run the matching `sau kuaishou ...` command.
4. If the command fails, consult `references/troubleshooting.md`.

## Supported Actions

- Use `sau kuaishou login --account <name>` to log in to Kuaishou
- Use `sau kuaishou check --account <name>` to verify whether a cookie is valid
- Use `sau kuaishou upload-video ...` to upload a Kuaishou video
- Use `sau kuaishou upload-note ...` to upload a Kuaishou note

## Command Selection Advice

- Use `login` when the user needs a new cookie or the existing one has expired
- Use `check` when the user only needs to confirm the cookie status
- Use `upload-video` when the user wants to publish a video
- Use `upload-note` when the user wants to publish a note

## Pre-Execution Checks

- First check whether `sau` can be invoked in the current shell
- If `sau` is unavailable, use the fallback described in `references/runtime-requirements.md`
- When the user explicitly specifies headless or headed mode, pass `--headless` or `--headed` explicitly
- Only use `--schedule` when the user explicitly asks for scheduled publishing
- If the login flow generates a local QR-code image, do not just tell the user its path
- The QR-code image is meant for the user to scan; prefer displaying/sending the local image directly to them

## Template Files

When you need stable command templates, use the files under `scripts/examples/`:

- `kuaishou_commands.ps1`
- `kuaishou_commands.sh`
- `kuaishou_cli_template.py`

## Reference Documents

- Runtime requirements: `references/runtime-requirements.md`
- CLI contract: `references/cli-contract.md`
- Troubleshooting: `references/troubleshooting.md`
