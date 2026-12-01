---
name: kb-exchange-ad
description: "Exchange/AD: ProxyLogon, ProxyShell, Zerologon, noPac, ADCS, PrintNightmare"
metadata:
  tags: "exchange, proxylogon, proxyshell, viewstate, zerologon, nopac, adcs, printnightmare, eternalblue, follina"
  category: "exploit"
---

# Exchange / Windows / AD (14 entries)
> Entries are compiled from public sources (see "References" at the end); `exploitation steps` are unverified hypotheses. Before writing a report, verify against the target version yourself and set `verified` to true.

Two main tracks:
1. **Credential-free external entry points** (Exchange proxy vulnerabilities, MS17-010, Zerologon) — prioritize minimal-impact verification.
2. **Post-credential domain privilege escalation** (noPac, AD CS, Kerberoast, DCSync) — from ordinary domain user to Domain Admin.

## Entries

| File | Vulnerability | Severity | Entry point |
|---|---|---|---|
| [adcs-esc1-esc8.md](references/adcs-esc1-esc8.md) | AD CS certificate abuse (ESC1 / ESC8 etc.) | critical | - |
| [cve-2017-0144-eternalblue.md](references/cve-2017-0144-eternalblue.md) | EternalBlue (MS17-010 SMBv1 remote overflow) | critical | - |
| [cve-2020-0688-exchange-viewstate.md](references/cve-2020-0688-exchange-viewstate.md) | Exchange ViewState deserialization (static machineKey) | critical | web.config static machineKey + ysoserial.net payload |
| [cve-2020-1472-zerologon.md](references/cve-2020-1472-zerologon.md) | Zerologon (Netlogon key zeroing → DC takeover) | critical | - |
| [cve-2021-26855-proxylogon.md](references/cve-2021-26855-proxylogon.md) | Exchange ProxyLogon (SSRF + arbitrary file write → RCE) | critical | - |
| [cve-2021-34473-proxyshell.md](references/cve-2021-34473-proxyshell.md) | Exchange ProxyShell (three bugs chained → RCE) | critical | - |
| [cve-2021-34527-printnightmare.md](references/cve-2021-34527-printnightmare.md) | PrintNightmare (arbitrary DLL load in print spooler service) | critical | - |
| [cve-2021-42287-nopac.md](references/cve-2021-42287-nopac.md) | noPac (sAMAccountName spoofing + PAC-less ticket → Domain Admin) | critical | - |
| [cve-2021-42321-exchange-deser.md](references/cve-2021-42321-exchange-deser.md) | Exchange authenticated deserialization RCE (CVE-2021-42321) | critical | .NET serialized blob in EWS request body |
| [cve-2022-30190-follina.md](references/cve-2022-30190-follina.md) | MSDT protocol remote code execution (Follina) | critical | Document references ms-msdt:/id PCWDiagnostic |
| [cve-2022-41040-proxynotshell.md](references/cve-2022-41040-proxynotshell.md) | Exchange ProxyNotShell (SSRF + PowerShell remoting) | critical | @ bypass in autodiscover + /powershell endpoint |
| [cve-2024-21410-exchange-ntlm-relay.md](references/cve-2024-21410-exchange-ntlm-relay.md) | Exchange EWS NTLM relay privilege escalation (CVE-2024-21410) | critical | /ews/exchange.asmx allows NTLM relay |
| [cve-2024-21413-outlook-monikerlink.md](references/cve-2024-21413-outlook-monikerlink.md) | Outlook MonikerLink bypass and NTLM leak (CVE-2024-21413) | critical | Appending ! after file:// bypasses Protected View |
| [cve-2024-45519-zimbra-postjournal.md](references/cve-2024-45519-zimbra-postjournal.md) | Zimbra postjournal unauthenticated command execution (CVE-2024-45519) | critical | SMTP recipient containing base64 command sent to postjournal |

## How to use this page

- First distinguish "owning a machine" from "owning the domain": machine access only gives you a foothold; domain access gives you the whole forest.
- After exploiting Exchange vulnerabilities, you must **clean up webshells and escalation backdoors** (`/owa/auth/*.aspx`, `/aspnet_client/`), otherwise the next scan will hit them again.
- For all domain operations, check log and alerting conditions first (4768/4769/4624/7045), then decide which ticket form to use.
