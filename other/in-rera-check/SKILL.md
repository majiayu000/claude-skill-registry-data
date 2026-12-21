---
name: in-rera-check
description: Check if a builder or project is registered on UP-RERA, and see complaints, before booking a flat (RERA, builder, UP-RERA, registered project).
homepage: https://up-rera.in/
metadata:
  {
    "openclaw": { "emoji": "🏗️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-up",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["farmers", "nris", "buyers", "rural"],
        "evidence": "https://up-rera.in/",
        "checked": "2026-12-19",
      },
  }
---

# Check builder on UP-RERA

## When to use

- "builder RERA registered hai?"
- "इस प्रोजेक्ट का RERA नंबर चेक करो"
- "Is this UP project registered with RERA?"

## What you need

The project name, builder name or RERA registration number, and the district.

## Steps

1. Open https://up-rera.in/. The public search of registered promoters, projects, agents and complaint status needs no login.
2. Search by project name, promoter name or registration number, as the user gave it.
3. Open the project page. Read: registration number, promoter name, registration validity dates, proposed completion date, and complaint status if shown.
4. If nothing is found, try another spelling once, then say it was not found. Do not say the builder is fake; say it was not found on the portal and the user should ask the builder for the RERA number.
5. If the registration has expired, say so plainly.
6. If a captcha appears, ask the user to type it; never solve it yourself.
7. If the site is down or looks different from these steps, say so, do not guess, and give the linked page so the user can retry later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in the user's language. First line: registered or not found, with the RERA number and validity. Then complaints and the next action.

## Sources

https://up-rera.in/
