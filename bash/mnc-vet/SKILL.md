---
name: mnc-vet
description: 'Check a candidate skill, MCP server or extension before anything is installed: license, maintenance, permissions and a static scan for risky code. Produces a vet report for the user. Use after mnc-scout and before mnc-install.'
---

# Vet a candidate before install

> Department: **Procurement** · Phase: `plan` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

Vetting lowers risk. It does not prove a package is safe. Say that plainly in every report.

## Procedure

1. Pin the exact version: a git commit SHA, or a package version with its integrity hash. Never vet "latest".
2. Fetch the source into a throwaway folder, without running it:
   `git clone --depth 1 <url> /tmp/mnc-vet/<name> && git -C /tmp/mnc-vet/<name> rev-parse HEAD`
3. Run the scanner:
   `python3 ~/.agents/skills/mnc-vet/scripts/scan.py /tmp/mnc-vet/<name> --out .mnc/evidence/vet-<name>.md`
   It flags: install hooks (postinstall, setup.py commands), `curl | sh`, base64 or eval tricks, network calls, writes to home dotfiles, reading of SSH keys or tokens, binaries, and a missing license.
4. Read every flagged line yourself. Decide if each one is expected (an HTTP client in an HTTP tool is fine) or not.
5. Check the people side: owner, stars, open issues about security, last commit date, and whether the README matches the code.
6. Write the verdict at the top of the report: **recommend**, **recommend with limits** (say which), or **reject** (say why).
7. Show the user: what it is, the department it will live in, what it can access, the verdict, and the exact command `mnc-install` will run. Then ask for a yes.

## Rules

- Never run the candidate's code while vetting.
- A reject is final for that commit. A new commit needs a new vet.
- Record it: `mnc ledger add --action vet --dept <department> --name <name> --source <url> --commit <sha> --result <verdict>`.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event procurement plan "candidate vetted"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
