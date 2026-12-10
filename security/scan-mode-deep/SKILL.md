---
name: scan-mode-deep
description: Deep full-spectrum reconnaissance with exhaustive port scanning, advanced
  enumeration, vulnerability scanning, and exploitation preparation
domain: reconnaissance
subdomain: network-scanning
tags:
- scan-mode
- deep
- reconnaissance
- enumeration
- vulnerability-scanning
version: 1.0.0
author: aegiscore-strix
license: MIT
---
# Deep Scan Mode

Deep mode is **maximum thoroughness** — all ports TCP+UDP, all NSE script categories, aggressive version detection, fuzzing, and exploitation preparation.

## Methodology

1. **Full TCP all-ports** — `nmap -sT -p- -T4 -v --open <target>`
2. **Full UDP top-500** — `nmap -sU --top-ports 500 -T4 -v <target>`
3. **Deep service fingerprint** — `nmap -sT -sV --version-intensity 9 -T4 -p <open-ports> <target>`
4. **OS + traceroute** — `nmap -sT -O --traceroute -T4 -p <open-ports> <target>`
5. **All NSE categories** — Run each category separately:
   - `nmap --script safe -p <open-ports> <target>`
   - `nmap --script default -p <open-ports> <target>`
   - `nmap --script vuln -p <open-ports> <target>`
   - `nmap --script exploit -p <open-ports> <target>`
   - `nmap --script discovery -p <open-ports> <target>`
   - `nmap --script intrusive -p <open-ports> <target>` (use with caution)
6. **Full web tech stack** — `whatweb -a 4 <target>:<port>` for each HTTP service
7. **Directory/file brute-force** — `ffuf -w /usr/share/wordlists/dirb/common.txt -u http://<target>:<port>/FUZZ`
   or `gobuster dir -u http://<target>:<port> -w /usr/share/wordlists/dirb/common.txt`
8. **SSL/TLS audit** — `nmap --script ssl-enum-ciphers -p <ssl-port> <target>`
   `testssl.sh <target>:<ssl-port>` if available

## Phases

| Phase | Tool | Flags | Time |
|-------|------|-------|------|
| 1. Full TCP | nmap | `-sT -p- -T4 -v --open` | 300s |
| 2. UDP top-500 | nmap | `-sU --top-ports 500 -T4 -v` | 300s |
| 3. Deep version | nmap | `-sV --version-intensity 9 -T4` | 120s |
| 4. OS + route | nmap | `-sT -O --traceroute -T4` | 60s |
| 5. NSE categories | nmap | `--script safe/default/vuln/...` | 600s |
| 6. Web full | whatweb | `-a 4` | 30s/port |
| 7. Directory | ffuf/gobuster | common.txt | 120s |
| 8. SSL audit | nmap/testssl | ssl-enum-ciphers | 60s |

## When to Use

- Final exhaustive assessment before exploitation
- Bug bounty deep-dives
- CTF challenges with hidden services
- Compliance / audit scanning requirements
- Targets where every open port matters and speed is not a concern
