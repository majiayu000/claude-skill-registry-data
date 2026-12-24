---
name: bilibili-upload
description: Use this skill when an agent needs to sign in to Bilibili, verify an account, or upload a video through the installed `sau` CLI. Prefer `sau bilibili ...`; the program prepares `biliup` automatically and the user is not required to install it manually.
---

# Bilibili Upload Skill

Prefer `sau` as the primary interface.

Do not start by asking the user to locate `biliup` or download a release manually.
The program checks, downloads, and updates `biliup` automatically at runtime.

This describes the CLI functionality provided by the code; it does not mean publishing against a real account has been verified for the current version. For runtime prerequisites and how to invoke commands, see `references/runtime-requirements.md`.

## Feature Overview

| Feature | Command entry | Description |
| --- | --- | --- |
| Login | `sau bilibili login --account <name>` | Must be run by the user in a real local terminal, to generate or refresh login information |
| Verify | `sau bilibili check --account <name>` | Checks whether the given account is currently valid |
| Video upload | `sau bilibili upload-video ...` | Uploads one Bilibili video |

## Default Workflow

1. First check `references/runtime-requirements.md`
2. Then check `references/cli-contract.md`
3. Run the matching `sau bilibili ...` command
4. If the command fails, consult `references/troubleshooting.md`

## Choosing a Command

- If the user has no login information, first have the user run `login` themselves in a local terminal
- If the user only wants to confirm account status, use `check` first
- If the user wants to publish a video, use `upload-video`

## Pre-execution Checks

- First confirm that the current environment can run `sau`
- If `sau` is not on the PATH, you can use `sau_cli.py` from the repository
- Do not ask the user to download `biliup` manually
- On the first Bilibili run, the program may fetch `biliup` automatically over the network
- For agents, do not force `sau bilibili login` in a non-interactive environment
- The correct approach is to have the user run `sau bilibili login --account <name>` themselves in a local terminal
- If the QR code displays incompletely in the terminal, remind the user to open `qrcode.png` in the current directory and scan it instead

## Template Files

- `scripts/examples/bilibili_commands.ps1`
- `scripts/examples/bilibili_commands.sh`
- `scripts/examples/bilibili_cli_template.py`

## Reference Documents

- Runtime prerequisites: `references/runtime-requirements.md`
- CLI contract: `references/cli-contract.md`
- Troubleshooting: `references/troubleshooting.md`
