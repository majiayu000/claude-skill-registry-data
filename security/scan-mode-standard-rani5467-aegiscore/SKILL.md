---
name: scan-mode-standard
description: Standard depth reconnaissance scan mode with comprehensive port scanning,
  service enumeration, and initial vulnerability fingerprinting
domain: reconnaissance
subdomain: network-scanning
tags:
- scan-mode
- standard
- reconnaissance
- nmap
- enumeration
version: 1.0.0
author: aegiscore-strix
license: MIT
---
# Standard Scan Mode

Standard mode balances **coverage and speed** — all TCP ports, service versions with default scripts, and basic vulnerability detection.

## Methodology

1. **All-ports TCP** — `nmap -sT -p- -T4 --open <target>`
2. **Service + script** — `nmap -sT -sV -sC -T4 -p <open-ports> <target>`
3. **OS fingerprint** — `nmap -sT -O -T4 -p <open-ports> <target>` (requires at least one open TCP and one closed)
4. **UDP top-100** — `nmap -sU --top-ports 100 -T4 <target>` (optional, add if UDP services suspected)
5. **Web tech stack** — `whatweb -a 3 <target>:<port>` for each HTTP service
6. **Initial vulnerability probes** — `nmap --script vuln -p <open-ports> <target>` (can be slow; run in parallel)

## Phases

| Phase | Tool | Flags | Time |
|-------|------|-------|------|
| 1. All-ports | nmap | `-sT -p- -T4 --open` | 120s |
| 2. Versions | nmap | `-sT -sV -sC -T4` | 60s |
| 3. OS detect | nmap | `-sT -O -T4` | 30s |
| 4. Web tech | whatweb | `-a 3` | 10s/port |
| 5. Vuln scripts | nmap | `--script vuln` | 120s |

## When to Use

- Single-target comprehensive assessment
- CTF challenges where all ports matter
- Pre-exploitation baseline scan
- Post-quick-scan deep-dive on live hosts
