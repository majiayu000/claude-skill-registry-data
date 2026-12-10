---
name: website-security-check
description: Grades a website you own A+ to F on HTTPS, TLS certificate, security headers (HSTS, CSP), cookies and exposed files like .git, with a shareable grade card and exact server fixes. Use when asked to check a site's security headers or SSL setup.
---

# Website Security Check

A quick, passive health check for a site the user runs: what a browser sees, graded, with the exact config line that fixes each problem. It is not a penetration test, and it must never be pointed at someone else's site.

## 1. Confirm authorisation first

Before any request, ask: **"Do you own this site, or have written permission to test it?"** Run only on a clear yes. Refuse, and don't run the script, when:

- the user says no, hedges, or the site plainly belongs to someone else (a competitor, a bank, a big platform, "my ex's blog");
- they want to "see if X is hackable" or to find weaknesses in a site they don't control.

Shared hosts are fine for the user's own part: `you.github.io/project`, `yourapp.vercel.app`, `yoursite.netlify.app`. Offer the other way in when it fits: for a site they don't own, they can send the owner a link to its `/.well-known/security.txt` contact.

## 2. Run it

```bash
python3 scripts/check_site.py https://example.com/
python3 scripts/check_site.py https://example.com/ --json                 # every finding, for tooling
python3 scripts/check_site.py https://example.com/ --md                   # table for an issue or PR
python3 scripts/check_site.py https://example.com/ --svg card.svg         # also write the 1200x630 grade card
python3 scripts/check_site.py https://example.com/ --svg card.svg --theme light --no-credit --show-domain
```

What it sends, all with a User-Agent naming the tool, a 10 s timeout and a hard limit of 25 requests (a normal run uses about 14):

- the URL, following up to 5 redirects on the same host or its `www.` twin; the `http://` version once, to see whether it redirects;
- one random path as a soft-404 baseline, then the fixed probe list at the site root: `/.git/HEAD`, `/.env`, `/.DS_Store`, `/wp-config.php.bak`, `/server-status`, `/phpinfo.php`, `/.svn/entries` (GET, redirects never followed), `/backup.zip` and `/backup.sql` (HEAD only, never downloaded), `/` for a directory listing, and `/.well-known/security.txt`.

A file counts as exposed only with status 200, the file's own content signature (`ref:` for `.git/HEAD`, `KEY=VALUE` lines for `.env`, the `Bud1` magic for `.DS_Store`...) and a body that differs from the baseline. Sites that answer 200 to everything don't produce false alarms. The output gives only the path, status and size: never the contents, and never cookie values.

If the certificate fails verification, the script records that and carries on without verification, so the remaining checks still run. If the handshake fails, it retries once allowing TLS 1.0/1.1, only to detect old TLS. Some OpenSSL builds refuse old TLS outright; then the site counts as unreachable.

Exit codes: `0` report written, whatever the grade · `2` invalid URL, or the site couldn't be reached.

**Limits:** probes go to the origin root, so a site under a sub-path (`you.github.io/project/`) shares the root's results. It checks one page's HTML for mixed content, not the whole site. It can't see server config, application bugs (XSS, SQL injection, auth), DNS or anything behind a login. A good grade means the basics are in place, not that the site is secure.

## 3. Grade

Heuristic, kept in one `GRADING` dict in the script: start at 100, deduct per distinct finding id (critical 40, high 15, medium 8, low 3, info 0; five cookies without `Secure` count once). Letters: A+ ≥ 95, A ≥ 85, B ≥ 70, C ≥ 55, D ≥ 40, else F. Caps override the score: an exposed `.git`, `.env`, `.svn` or `wp-config` backup, or an invalid or expired certificate, means **F**; plain HTTP only caps at D, an exposed backup at D, TLS below 1.2 or an exposed `server-status`/`phpinfo` at C, and no HTTP-to-HTTPS redirect at B. Say it's a heuristic if the user treats the letter as a certification.

## 4. Explain each finding with the exact fix

Critical first. For each one, say in a sentence what it lets someone do, then give the fix **for the user's actual stack**. Ask which they use, or tell from the `Server` header and the repo: nginx, Apache, Caddy, Cloudflare, Vercel, Netlify, Express, Next.js. Copy the matching block from [references/fixes.md](references/fixes.md) and keep only the headers that are missing.

- **Exposed `.git`/`.env`/backups:** block the path *and* treat whatever was in it as leaked. Rotate the credentials, since anyone may already have downloaded them. If secrets were committed to the repo, hand off to a secrets clean-up.
- **CSP:** never paste a strict policy straight into production. Start with `Content-Security-Policy-Report-Only`, watch the browser console, then enforce. A `'unsafe-inline'` finding is low because the policy still helps; nonces or hashes are the real fix.
- **HSTS:** `includeSubDomains` breaks any subdomain that still serves only HTTP, and `preload` is hard to undo. hstspreload.org asks for max-age ≥ 31536000 plus `includeSubDomains` and `preload`. The script's 15552000 (180 days) is a lower, softer bar.
- **Hosts that don't let you set headers** (GitHub Pages, some static hosts): say so plainly. What still works: a `<meta http-equiv="Content-Security-Policy">` tag (it ignores `frame-ancestors`) and `<meta name="referrer">`, or putting Cloudflare in front of a custom domain. Findings about the platform's own domain (HSTS on `github.io`) are outside the user's control. Mark them that way rather than counting them against the user.

Offer to apply the fix when the config lives in the repo (`nginx.conf`, `vercel.json`, `netlify.toml`, `_headers`, `next.config.js`, the Express app). Show the diff first.

## 5. Rerun to confirm

After the change is deployed, run the script again and show the before and after grade. Caches and CDNs can serve old headers for a while; if nothing changed, check the response with `curl -sI URL` before assuming the fix failed.

## 6. Card and caption (optional)

The card shows the grade, the score and the top 3 issues. It says **"my site"** unless the user passes `--show-domain`. A shared card that names the domain also advertises its open issues, and the script warns when critical or high issues remain. Open the SVG for the user. If they want to post it, offer one short caption built from the real before and after:

> Took my site from C to A+ in 20 minutes: HSTS, a real CSP, and no more framing. Checked with a passive, owner-only scan.

## Do not

- Scan a site the user doesn't own or isn't authorised to test, or keep going after they admit it isn't theirs.
- Add probes, payloads, brute force, crawling or retries beyond the fixed list. Never raise the request budget.
- Open, download, print or quote the contents of an exposed file. Report that it is reachable and its size, and push for rotation.
- Help post a card that names the domain while critical issues are unfixed.
- Call a good grade "secure" or a pass of a pentest, audit or compliance check.
