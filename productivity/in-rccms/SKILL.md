---
name: in-rccms
description: Check the next hearing date of a UP revenue court case by case number on RCCMS (zameen mukadma, tareekh, revenue court, RCCMS).
homepage: https://rccms.up.gov.in/
metadata:
  {
    "openclaw": { "emoji": "⚖️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-up",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["farmers", "nris", "buyers", "rural"],
        "evidence": "https://upbhulekh.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Revenue court case lookup

## When to use

- "meri zameen ke mukadme ki tareekh batao"
- "राजस्व न्यायालय में मेरे केस की अगली तारीख"
- "Find the next hearing date for my revenue case"

## What you need

The district, court and case number, or the party name if the portal allows it. Ask the user which of these they have.

## Steps

1. Open https://rccms.up.gov.in/ in the browser. The site showed a certificate error for the checker; if the browser warns, tell the user and ask whether to continue. Do not bypass it silently.
2. Use the case search. Choose district and court, then enter the case number as the user gave it.
3. If a captcha appears, ask the user to type it; never solve it yourself.
4. Read the case status, the next hearing date, the court and any order listed.
5. Do not give legal advice. For next steps, tell the user to ask their lawyer or the court office.
6. If the site is down or looks different from these steps, say so, do not guess, and give the linked page so the user can retry later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep case numbers or party names after the task. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in simple Hindi or the user's language. First line: next hearing date and court. Then the case stage, then the next action.

## Sources

https://rccms.up.gov.in/
https://upbhulekh.gov.in/
