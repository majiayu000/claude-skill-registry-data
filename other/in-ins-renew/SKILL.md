---
name: in-ins-renew
description: Compare and renew a third-party or comprehensive motor policy and understand the premium (bike insurance renew, car insurance compare, TP cover).
homepage: https://policyholder.gov.in
metadata:
  {
    "openclaw": { "emoji": "🔁", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "vehicles",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["owners"],
        "evidence": "https://www.livelaw.in/top-stories/supreme-court-motor-accident-claim-compensation-cases-50-percent-vehicles-in-india-not-insured-remedial-measures-to-be-suggested-308356",
        "checked": "2026-12-19",
      },
  }
---

# Renew motor insurance

## When to use

- "bike ka insurance renew"
- "compare car insurance"
- ""Car insurance renew karna hai, third party ya comprehensive?""

## What you need

The old policy PDF or vehicle number, vehicle type and age, and what the user wants (third-party only or comprehensive). The user logs in on the insurer site.

## Steps

1. Read the document or message the user sends; if it is unreadable, ask for a clearer photo or the PDF. Read the insurer, IDV, add-ons, NCB and expiry.
2. Explain that third-party cover is mandatory by law and comprehensive adds own-damage cover.
3. Open the current insurer's renewal page, or other insurers' sites the user names, in the user's browser. There is no open API for aggregators, so do not scrape them.
4. Fill the renewal form with details from the old policy, then show the premium, IDV and add-ons for each quote side by side. Stop before payment.
5. For consumer info, give https://policyholder.gov.in.
6. If a captcha or OTP appears, stop and ask the user to type it themselves or send it in chat for this one use.
7. If the page is down or has changed, say so, do not guess, and give the official link for the user to open.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the card or UPI details; do not keep the policy number. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

First line: the premium and cover type. Then the comparison table and the next step.

## Sources

https://policyholder.gov.in
https://www.livelaw.in/top-stories/supreme-court-motor-accident-claim-compensation-cases-50-percent-vehicles-in-india-not-insured-remedial-measures-to-be-suggested-308356
