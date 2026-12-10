---
name: scan-mode-quick
description: Quick reconnaissance scan mode using aggressive timing, limited ports, and
  focused enumeration for rapid asset discovery
domain: reconnaissance
subdomain: network-scanning
tags:
- scan-mode
- quick
- reconnaissance
- nmap
- tcp-scan
version: 1.0.0
author: aegiscore-strix
license: MIT
---
# Quick Scan Mode

Quick mode is designed for **rapid discovery** — get the lay of the land in under 60 seconds per target. Trade depth for speed.

## Methodology

1. **Ping sweep** — `nmap -sn <target>` (or fall back to TCP connect against top-3 ports if ping blocked)
2. **TCP top-1000** — `nmap -sT --top-ports 1000 -T4 --open <target>`
3. **Service version on open ports** — `nmap -sT -sV -T4 -p <open-ports> <target>`
4. **HTTP quick-look** — if port 80/443/8080/8443 open: `curl -sI http://<target>:<port>` or `whatweb -a 1 <target>:<port>`

## Phases

| Phase | Tool | Flags | Time |
|-------|------|-------|------|
| 1. Alive check | nmap | `-sn -T4` | 10s |
| 2. Port scan | nmap | `-sT --top-ports 1000 -T4 --open` | 20s |
| 3. Versions | nmap | `-sT -sV -T4` | 15s |
| 4. Web glance | curl/whatweb | `-sI` / `-a 1` | 5s |

## When to Use

- Initial foothold on a new target range
- CTF with many hosts — triage quickly
- Before deep or standard scan to find live targets
- Rapid-fire enumeration across 10+ hosts
