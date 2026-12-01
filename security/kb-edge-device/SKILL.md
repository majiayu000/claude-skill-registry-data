---
name: kb-edge-device
description: "Perimeter appliances: PAN-OS, Ivanti, Pulse, Citrix ADC, FortiOS, F5, iControl"
metadata:
  tags: "pan-os, globalprotect, ivanti, pulse secure, citrix, fortios, f5, forticlient"
  category: "exploit"
---

# Edge Devices / VPN / Load Balancers (16 entries)
> Entries are compiled from public sources (see "References" at the end); `Exploitation steps` are unverified hypotheses. Verify against the target version before reporting and set `verified` to true.

The value of these targets lies not in single-host access but in **sessions and credentials**: the SSL VPN's memory holds everyone's live tokens, the ADC's config contains backend addresses and certificates, and the firewall's management plane often leads straight to the intranet core.

## Entries

| File | Vulnerability | Severity | Entry point |
|---|---|---|---|
| [cve-2018-13379-fortinet-fortios.md](references/cve-2018-13379-fortinet-fortios.md) | FortiOS SSL VPN path traversal (credential read) | critical | - |
| [cve-2019-11510-pulse-secure-file-read.md](references/cve-2019-11510-pulse-secure-file-read.md) | Pulse Secure arbitrary file read (credentials and sessions) | critical | /dana-na/../dana/html5acc/guacamole/ traversal |
| [cve-2019-19781-citrix-path-traversal.md](references/cve-2019-19781-citrix-path-traversal.md) | Citrix ADC path traversal → template injection RCE | critical | - |
| [cve-2020-12812-fortios-2fa-case-bypass.md](references/cve-2020-12812-fortios-2fa-case-bypass.md) | FortiOS SSL VPN two-factor bypass (username case) | high | Change username case to skip 2FA |
| [cve-2020-5902-f5-tmui.md](references/cve-2020-5902-f5-tmui.md) | F5 BIG-IP TMUI unauthenticated RCE (..;/ path traversal) | critical | /tmui/login.jsp/..;/tmui/locallb/workspace/tmshCmd.jsp |
| [cve-2021-22986-f5-icontrol.md](references/cve-2021-22986-f5-icontrol.md) | F5 iControl REST unauthenticated RCE (2021 variant) | critical | POST /mgmt/tm/util/bash with forged token |
| [cve-2022-1388-f5-icontrol.md](references/cve-2022-1388-f5-icontrol.md) | F5 BIG-IP iControl REST auth bypass → command execution | critical | - |
| [cve-2022-40684-fortios-auth-bypass.md](references/cve-2022-40684-fortios-auth-bypass.md) | FortiOS / FortiProxy management plane auth bypass (forged Forwarded header) | critical | Forwarded: for="127.0.0.1" impersonating local |
| [cve-2023-35078-ivanti-epmm-auth-bypass.md](references/cve-2023-35078-ivanti-epmm-auth-bypass.md) | Ivanti EPMM auth bypass (CVE-2023-35078) | critical | /mifs/aad/api/v2/admins/users unauthenticated |
| [cve-2023-46805-2024-21887-ivanti.md](references/cve-2023-46805-2024-21887-ivanti.md) | Ivanti Connect Secure auth bypass + command injection (chained) | critical | - |
| [cve-2023-48788-forticlient-ems-sqli.md](references/cve-2023-48788-forticlient-ems-sqli.md) | FortiClient EMS SQL injection → unauthenticated RCE (CVE-2023-48788) | critical | Multipart field injection in /api/v1/fortitray/installer |
| [cve-2024-0012-panos-auth-bypass.md](references/cve-2024-0012-panos-auth-bypass.md) | PAN-OS management plane auth bypass → root RCE (CVE-2024-0012 + CVE-2024-9474) | critical | /php/ztp_gate.php?PanGPSRunning=true to bypass auth → escalate via /php/utils.php |
| [cve-2024-0204-goanywhere-auth-bypass.md](references/cve-2024-0204-goanywhere-auth-bypass.md) | GoAnywhere MFT auth bypass → create new admin (CVE-2024-0204) | critical | /goanywhere/images/..;/wizard/InitialAccountSetup.xhtml |
| [cve-2024-24919-checkpoint-quantum.md](references/cve-2024-24919-checkpoint-quantum.md) | Check Point Quantum security gateway arbitrary file read (CVE-2024-24919) | critical | POST /clients/MyCRL with a parameter to read arbitrary files |
| [cve-2024-3400-panos-globalprotect.md](references/cve-2024-3400-panos-globalprotect.md) | PAN-OS GlobalProtect command injection | critical | - |
| [cve-2024-47575-fortimanager-fortijump.md](references/cve-2024-47575-fortimanager-fortijump.md) | FortiManager unauthenticated RCE (FortiJump, CVE-2024-47575) | critical | FGFM (541) protocol unauthenticated registration → push scripts |

## How to use this page

1. **Identify the device first, then attack**: use login page fingerprints + version endpoints; don't fire PAN-OS PoCs at a FortiGate.
2. For device-type targets, prioritize **read-only reconnaissance** (config export, session tables); leave destructive exploitation (changing policies, deleting certificates) for last.
3. Before attacking, confirm whether the target is in the production path: if a VPN/ADC crashes, the entire business line goes down. Pick an off-peak window and validate on a non-critical node first.
4. First thing after gaining access to a device: export the config (including local accounts and hashes), grab the `sslvpn_websession` / `SESSID` tables, and use them to move laterally into the intranet.
