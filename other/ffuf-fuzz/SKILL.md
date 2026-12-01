---
name: ffuf-fuzz
description: "ffuf: content discovery, vhosts, param fuzzing, rate control"
metadata: 
tags: "ffuf,fuzz,directory,brute force,parameter,vhost,wordlist,web,directory scan,parameter discovery,fuzz testing"
category: "tool"
mcps: pentest mcp, autopen, context1337
---

# Complete Reference for the ffuf Fuzzing Tool

ffuf (Fuzz Faster U Fool) is the most flexible web fuzzing tool. Core concept: use the `FUZZ` keyword to mark the position to be substituted.

## Phase 1: Directory/File Discovery (most common)

```bash
# Basic directory scan
ffuf -u http://target/FUZZ -w /usr/share/seclists/Discovery/Web-Content/common.txt

# Specify extensions
ffuf -u http://target/FUZZ -w /usr/share/seclists/Discovery/Web-Content/common.txt \
    -e .php,.html,.txt,.bak,.zip

# Recursive scan (dig deeper after discovering a directory)
ffuf -u http://target/FUZZ -w wordlist.txt -recursion -recursion-depth 2

# Deep scan with a large wordlist
ffuf -u http://target/FUZZ -w /usr/share/seclists/Discovery/Web-Content/directory-list-2.3-medium.txt \
    -e .php,.asp,.jsp -t 50
```

### Wordlist Selection

| Scenario | Recommended wordlist |
|------|----------|
| Quick scan | `Discovery/Web-Content/common.txt` (4660) |
| Medium scan | `Discovery/Web-Content/directory-list-2.3-small.txt` (87k) |
| Deep scan | `Discovery/Web-Content/directory-list-2.3-medium.txt` (220k) |
| Backup files | `Discovery/Web-Content/common-and-backup.txt` |
| API paths | `Discovery/Web-Content/api/api-endpoints.txt` |
| CTF common | `/pentest/AboutSecurity/Dic/web/ctf/` |

---

## Phase 2: Parameter Fuzzing (discovering hidden parameters)

```bash
# GET parameter discovery
ffuf -u 'http://target/page.php?FUZZ=test' \
    -w /usr/share/seclists/Discovery/Web-Content/burp-parameter-names.txt \
    -fs 4242  # filter out the default response size

# GET parameter value fuzzing
ffuf -u 'http://target/page.php?id=FUZZ' \
    -w /usr/share/seclists/Fuzzing/integers-1-1000.txt

# POST parameter discovery
ffuf -u 'http://target/api' -X POST \
    -d 'FUZZ=test' \
    -H 'Content-Type: application/x-www-form-urlencoded' \
    -w /usr/share/seclists/Discovery/Web-Content/burp-parameter-names.txt \
    -fs 4242

# JSON parameter fuzzing
ffuf -u 'http://target/api' -X POST \
    -d '{"FUZZ":"test"}' \
    -H 'Content-Type: application/json' \
    -w /usr/share/seclists/Discovery/Web-Content/burp-parameter-names.txt \
    -fs 4242
```

**Dedicated CTF parameter wordlist**: `/pentest/AboutSecurity/Dic/web/ctf/param.txt`

---

## Phase 3: Virtual Host / Subdomain Enumeration

```bash
# Virtual host enumeration (via the Host header)
ffuf -u http://target/ -H 'Host: FUZZ.target.com' \
    -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt \
    -fs 4242  # filter out the default page size
```

---

## Phase 4: Multi-Position Fuzzing

ffuf supports multiple FUZZ keywords (distinguished by different names):

```bash
# Username + password brute-forcing
ffuf -u http://target/login -X POST \
    -d 'username=HFUZZ&password=WFUZZ' \
    -H 'Content-Type: application/x-www-form-urlencoded' \
    -w users.txt:HFUZZ -w passwords.txt:WFUZZ \
    -fc 401  # filter out 401 responses

# Directory + extension combination
ffuf -u http://target/W1FUZZ.W2FUZZ \
    -w dirs.txt:W1FUZZ -w extensions.txt:W2FUZZ \
    -mode clusterbomb  # all combinations (Cartesian product)
```

### Fuzz Modes

| Mode | Description | Scenario |
|------|------|------|
| `clusterbomb` | All combinations (default) | username × password |
| `pitchfork` | One-to-one pairing | already-paired known credentials |
| `sniper` | Single wordlist, one position at a time | single parameter, multiple positions |

---

## Phase 5: Filtering and Matching (critical!)

ffuf shows all responses by default; noise must be filtered out.

### Filters (exclude unwanted results)

| Parameter | Effect | Example |
|------|------|------|
| `-fc` | Filter by status code | `-fc 404,403,500` |
| `-fs` | Filter by response size | `-fs 4242` |
| `-fw` | Filter by response word count | `-fw 12` |
| `-fl` | Filter by response line count | `-fl 5` |
| `-fr` | Filter by regex match | `-fr 'not found'` |
| `-ft` | Filter by response time | `-ft '>3000'` (>3 seconds) |

### Matchers (show only desired results)

| Parameter | Effect | Example |
|------|------|------|
| `-mc` | Match by status code | `-mc 200,301,302` |
| `-ms` | Match by response size | `-ms 1234` |
| `-mw` | Match by response word count | `-mw 100-500` |
| `-mr` | Match by regex | `-mr 'flag\{.*\}'` |

**Tip**: run once without any filters first, observe the default response size, then filter it out with `-fs`.

---

## Phase 6: Common Options

```bash
# Thread count (default 40, can be raised)
-t 100

# Delay (avoid getting blocked, unit is seconds; 0.1 = 100ms)
-p 0.1

# Request rate limit (requests per second)
-rate 50

# Custom Cookie
-b 'session=abc123; token=xyz'

# Custom Header
-H 'Authorization: Bearer TOKEN'
-H 'X-Forwarded-For: 127.0.0.1'

# Proxy
-x http://127.0.0.1:8080
-x socks5://127.0.0.1:1080

# Output to a file
-o results.json -of json
-o results.csv -of csv
-o results.html -of html

# Auto-calibration (automatically detects the filtering baseline)
-ac

# Follow redirects
-r

# Timeout (seconds)
-timeout 10

# Silent mode (output results only)
-s
```

---

## Practical Scenario Quick Reference

| Scenario | Command |
|------|------|
| Quick directory scan | `ffuf -u URL/FUZZ -w common.txt -mc 200,301,302` |
| Scan for PHP files | `ffuf -u URL/FUZZ -w common.txt -e .php -mc 200` |
| Find hidden parameters | `ffuf -u 'URL?FUZZ=1' -w burp-parameter-names.txt -fs SIZE` |
| LFI parameter fuzzing | `ffuf -u 'URL?FUZZ=../../../etc/passwd' -w param.txt -mr 'root:'` |
| Subdomain enumeration | `ffuf -u URL -H 'Host: FUZZ.target' -w subdomains.txt -fs SIZE` |
| Brute-force login | `ffuf -u URL -X POST -d 'user=admin&pass=FUZZ' -w passwords.txt -fc 401` |
| API endpoint discovery | `ffuf -u URL/api/FUZZ -w api-endpoints.txt -mc 200,401,403` |
| Backup file search | `ffuf -u URL/FUZZ -w common.txt -e .bak,.zip,.tar.gz,.sql -mc 200` |

## Notes

- **`-ac` auto-calibration** is extremely useful — it automatically detects the default response and filters it out, reducing the hassle of manually setting `-fs`
- ffuf defaults to 40 threads, which may be too fast against a weak target and cause 429s/IP blocks; lower it to `-t 10 -p 0.1`
- Wordlist paths: SecLists is usually at `/usr/share/seclists/`; AboutSecurity wordlists are at `/pentest/AboutSecurity/Dic/`
- POST fuzzing must specify the Content-Type header, otherwise the server may fail to parse it
- Multi-position fuzzing defaults to clusterbomb (Cartesian product); with large wordlists the number of combinations explodes, so watch wordlist sizes
