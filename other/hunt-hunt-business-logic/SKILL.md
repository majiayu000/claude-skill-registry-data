---
name: hunt-hunt-business-logic
description: Hunting skill for business-logic vulnerabilities (CWE-840 Business Logic Errors, CWE-841 Improper Enforcement of Behavioral Workflow,
sources: hackerone_public, github_advisories, github_deep, intigriti, huntr, bugcrowd, project_zero, securitylab_github, nvd_verified, seclists_disclosure, infosec_writeups
report_count: 8863
generated_at: 2026-05-04
---


# hunt-hunt-business-logic (Index)

The full playbook (94,466 bytes) is stored in `reference.md` in this skill directory to avoid blowing subagent context windows.
Read only the relevant line range from `reference.md` (or grep it for your target class/sink) instead of loading the entire file.

## Sections in `reference.md`

- L1: Crown Jewel Targets
- L27: Attack Surface Signals
- L32: Price/quantity fields trusted from client (negative-value / overflow vulnerable)
- L38: Discount/coupon application without usage tracking
- L42: TOCTOU patterns — read-then-write without transaction/lock
- L46: 2FA bypass via skip option (KhaledAhmed107 Jan 2026 pattern)
- L50: Subscription state transitions without payment validation
- L54: Email canonicalization missing (Mahmoud Magdy Dec 2025 alias-abuse pattern)
- L58: Race-prone endpoints (state mutations without locking)
- L62: OTP / phone change flow without ownership verification
- L66: Promo / referral abuse surface
- L70: Idempotency / replay controls missing on state-changing money flows
- L74: Client-controlled tenant / tier / channel dispatch
- L79: Final-state gates that trust a previous step flag
- L102: Insertion Point Taxonomy
- L130: Step-by-Step Hunting Methodology
- L158: Payload & Detection Patterns
- L163: AlegroCart 1.2.9 disclosure (Andrey Stoykov, SecLists Apr 2025)
- L164: Reference: https://seclists.org/fulldisclosure/2025/Apr/22
- L168: Response: cart subtotal = -$1,599.00 (system computed -100 × $15.99)
- L169: Reference: AlegroCart 1.2.9 disclosed at https://seclists.org/fulldisclosure/2025/Apr/22
- L170: Then proceed to checkout — system accepts negative total
- L202: Apply same coupon repeatedly
- L212: Apply multiple distinct coupons when UI shows only one allowed
- L220: Reorder discount application (changes calculated total when % vs fixed)
- L223: vs
- L231: Aditya Bhatt May 2025 InfoSec writeup pattern
- L232: Burp Suite Repeater → duplicate request 20× → group into tab group → "Send group in parallel"
- L241: 20 parallel requests → server processes all → 20 discount applications
- L242: Cart value = jacket_price - (discount × 20)
- L246: Python aiohttp version for higher concurrency
- L266: WWBN AVideo CVE-2026-34368 wallet TOCTOU pattern
- L267: transferBalance() reads → checks → writes without locking
- L268: Multiple PHPSESSID-bearing concurrent transfer requests all read same stale balance
- L279: All 20 read sender_balance=10, all pass check, only 1 deduction effective,
- L280: recipient credited 20× = $200 from $10 balance
- L281: Reference: GHSA-h54m-c522-h6qr / CVE-2026-34368 (WWBN AVideo wallet TOCTOU disclosed 2026)
- L285: OpenCart checkout race (KhanMarshaI Dec 2025 gist)
- L286: Concurrent guest-checkout on inventory of 1 → creates 3 orders, stock = -2
- L292: 3 parallel requests via Burp Repeater Parallel Execution
- L298: KhaledAhmed107 Jan 2026 — 2FA bypass via password reset
- L305: Pattern repeats across SaaS programs — always test password reset for 2FA enforcement
- L307: Keycloak CVE-2025-3910 (GHSA-5jfq-x6xp-7rw2)
- L308: org.keycloak.authorization circumvents required actions including 2FA setup
- L309: Affects 26.0 through 26.0.10
- L310: Fix: upgrade to 26.2.2+
- L312: Samsung Account 2FA bypass (Gregory Greekas 2024)
- L313: 2FA request API returned victim's IMEI to anyone with username
- L314: Compute deviceUniqueId from IMEI (deterministic transformation)
- L315: Submit auth request with computed deviceUniqueId → 2FA bypassed
- L316: Patched Dec 2024
- L320: Generic 2FA bypass test set for any account
- L321: Test each path:
- L329: Any path that lands you authenticated without 2FA → bypass
- L335: Doppler pattern (Aditya Sunny Dec 2024)
- L342: Email-alias unlimited trial (Mahmoud Magdy Dec 2025)
- L343: Gmail aliases: user+anything@gmail.com all deliver to user@gmail.com
- L344: Most apps treat as distinct registrations
- L351: 100 trials, 1 mailbox
- L353: Gmail dot variants (also same inbox)
- ... (83 more headings in reference.md)
