---
name: chains-web
description: "Web chains: SQLi, upload, SSRF, SSTI, auth bypass, to-shell"
---

# chains-web · Web-vulnerability question-chain (L4 source index)

## When to use

- A parameterized endpoint is in hand and you must decide whether it is injectable and which database/injection type (web-sqli)
- Payloads are blocked (403/block page/rate limit): locate the blocking layer and pick a bypass dimension (web-waf-bypass)
- An upload/deserialization/SSTI/XXE/SSRF/command-injection entry exists: fix the verification order and exploitation path
- Auth/session targets: JWT/OAuth/SSO attacks, login bypass (web-token-attack, web-auth-bypass)
- A CMS was identified: take the "identify → known vulns → admin-panel getshell" shortcut (web-cms)
- A web vuln is confirmed: turn it into a system shell (web-to-shell)

## Iron rules

- Judge injection by "a reproducible true/false fork", not by "an error" — an error only means the syntax changed; a fork means the expression reached execution logic (refs/web-sqli.md)
- Status 200 does not mean success: WAFs fake 200s; run benign/malicious controls before trusting the response (refs/web-waf-bypass.md)
- For uploads, first upload a benign file and watch three things — path echo, rename policy, direct accessibility — before talking webshell (refs/web-upload.md)
- When one point won't move, switch injection position/parameter surface/protocol entry (query→body→header→cookie→JSON) instead of grinding the same parameter (refs/web-sqli.md)
- Before landing a shell, fill three blanks: database type, current user privileges, whether DB and web share a host (refs/web-to-shell.md)

## refs/ file list

- `refs/web-auth-bypass.md` — ideas for authentication and session bypass
- `refs/web-cmdi.md` — locating command/code injection
- `refs/web-cms.md` — generic CMS playbook: identify → known vulns → admin-panel getshell
- `refs/web-deser.md` — deciding and chain-building deserialization exploits
- `refs/web-logic.md` — business-logic and privilege-escalation flaws
- `refs/web-sqli.md` — SQL injection: verdict → exploitation → read/write → privesc
- `refs/web-ssrf.md` — SSRF probing and pivoting into the intranet
- `refs/web-ssti.md` — recognizing and exploiting template injection
- `refs/web-to-shell.md` — from a web vuln to a system shell
- `refs/web-token-attack.md` — attacking JWT/OAuth/SSO and similar auth
- `refs/web-upload.md` — file-upload bypass decisions
- `refs/web-waf-bypass.md` — bypass decisions under WAF/filtering
- `refs/web-xxe.md` — recognizing and exfiltrating XXE

## Usage

Use this index to locate the file and the scenario section (`### scenario line`), then Read that file; when answering/deciding, follow the criteria and pivot rules inside. Workers have no Glob/Grep — Read the exact relative paths above directly.
