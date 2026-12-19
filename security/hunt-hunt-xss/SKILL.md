---
name: hunt-hunt-xss
description: Hunting skill for Cross-Site Scripting (XSS) — DOM-based, stored, reflected, mutation-based (mXSS), and modern variants.
sources: hackerone_public, github_advisories, github_deep, intigriti, huntr, bugcrowd, project_zero, microsoft_msrc, securitylab_github, nvd_verified, cure53_advisories, portswigger_research
report_count: 1500
generated_at: 2026-05-04
---


# hunt-hunt-xss (Index)

The full playbook (89,046 bytes) is stored in `reference.md` in this skill directory to avoid blowing subagent context windows.
Read only the relevant line range from `reference.md` (or grep it for your target class/sink) instead of loading the entire file.

## Sections in `reference.md`

- L1: Crown Jewel Targets
- L31: Attack Surface Signals
- L36: DOMPurify usage with version pin (look for outdated)
- L40: Dangerous sinks (innerHTML, outerHTML, document.write, eval)
- L45: postMessage handlers — check origin validation
- L49: React dangerouslySetInnerHTML — every usage is a candidate
- L52: Markdown renderers (marked, markdown-it, markdown-to-jsx, remark)
- L58: Trusted Types policy creation — check for unsafe transforms
- L61: Server-side render with untrusted HTML (Next.js, Nuxt)
- L64: Prototype pollution gadgets that produce XSS
- L68: OAuth redirect_uri / returnTo / RelayState reflection
- L88: Insertion Point Taxonomy
- L109: Step-by-Step Hunting Methodology
- L135: Payload & Detection Patterns
- L140: Classic test payloads
- L151: Filter bypass set
- L160: CSP-bypassable inline event handlers (when script-src is restrictive)
- L209: CVE-2024-47875 nesting-based mXSS (DOMPurify <2.5.0, <3.1.3)
- L210: IcesFont disclosure via @cure53berlin Apr 2024
- L211: Deep-nesting mutation works on Firefox + Chromium + Safari (Kinugawa variant)
- L216: CVE-2024-45801 depth-bypass + prototype pollution weakening
- L217: Combine prototype pollution payload first to weaken DOMPurify config:
- L219: Then send the mXSS payload that DOMPurify now allows.
- L221: DOMPurify mXSS via Re-Contextualization (GHSA-h8r8-wccr-v5f2, 3.3.1)
- L222: Sanitized output reinserted via innerHTML into wrapper triggers second-parse mutation
- L223: Vulnerable wrappers: script, xmp, iframe, noembed, noframes, noscript
- L224: Application code pattern: el.innerHTML = `<xmp>${DOMPurify.sanitize(input)}</xmp>`
- L225: Payload: input that closes xmp early via attribute-context confusion
- L226: Reference: github.com/cure53/DOMPurify/security/advisories/GHSA-h8r8-wccr-v5f2
- L228: DOMPurify 3.2.1 non-default-config bypass (Yaniv Nizry @YNizry Dec 2024)
- L229: Trigger condition: ALLOWED_ATTR contains 'is'
- L230: https://yaniv-git.github.io/2024/12/08/DOMPurify%203.2.1%20Bypass%20(Non-Default%20Config)/
- L236: Generic mXSS test pattern (works against many sanitizers, see @SecurityMB writeups)
- L241: Detection: feed your payload through the target's sanitizer (open the JS console
- L242: on a page that loads DOMPurify), call DOMPurify.sanitize(payload), and inspect
- L243: the output. If the output is "safe-looking" but mutates when assigned to
- L244: .innerHTML, you have an mXSS bypass.
- L250: Auth0 nextjs-auth0 CVE-2025-67716 (returnTo parameter)
- L251: Versions >= 4.9.0 and < 4.13.0
- L252: Attacker injects unintended OAuth query parameters via returnTo
- L255: Generic OAuth redirect_uri XSS (Dropbox, Nextcloud, Uber, Polymail, WePay
- L256: all disclosed via HackerOne hacktivity)
- L258: Target's callback page reflects the error param into HTML
- L260: IDN homograph attack (Semrush case, $0 but technique disclosed)
- L262: Attacker registers IDN-confused domain; OAuth redirects there
- L264: RelayState (SAML) XSS
- L268: Common reflected sinks on OAuth pages
- L269: - /oauth/authorize?error=...
- L270: - /oauth/callback?error_description=...
- L271: - /oauth/fallbacks/error (ORY Hydra disclosed against Zomato)
- L272: - /oauth/logout?post_logout_redirect_uri=...
- L310: listmonk pattern (GHSA-jmr4-p576-v565, Jan 2026)
- L311: Attacker creates campaign with raw HTML body field:
- L324: Then enables campaign archive feature, shares URL:
- L326: Super admin visits → XSS fires automatically → backdoor admin created
- L328: Apple Discussions stored XSS pattern (ZombieHack May 2025, $5,000)
- L329: Payload in user-controlled field renders on discussions.apple.com/profile,
- L330: then mirrors to international sites and developer.apple.com/forums.
- L332: Generic admin-content XSS pattern
- L333: Test fields: profile name, profile bio, signature, ticket title,
- ... (42 more headings in reference.md)
