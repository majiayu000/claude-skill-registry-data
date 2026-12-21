---
name: in-png-rate
description: Compare PNG monthly cost with an LPG cylinder cost for a household using public city gas rate pages (PNG rate today, PNG vs LPG, SCM price).
homepage: https://www.iglonline.net
metadata:
  {
    "openclaw": { "emoji": "⚖️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "utilities",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["households", "salaried"],
        "evidence": "https://www.pngrb.gov.in/data-bank/20260630-CGD-MIS-Report.pdf",
        "checked": "2026-12-19",
      },
  }
---

# PNG tariff and LPG comparison

## When to use

- "PNG sasta ya LPG?"
- "PNG rate aaj kya hai?"
- Is PNG cheaper than LPG for my family?

## What you need

The city, the city gas company if known, the last PNG bill (SCM per month) or the number of cylinders used per month, and the price paid per cylinder.

## Steps

1. Pick the user's city gas company: IGL https://www.iglonline.net, MGL https://www.mahanagargas.com, Adani Total Gas https://www.adanigas.com, or the company named on the user's bill. Open its official site. Open the portal in the OpenClaw browser. The user logs in themselves; if a captcha or OTP appears, ask the user to type it. Never ask for or store the password.
2. Find the public tariff or rate page and read the PNG rate per SCM and its effective date. Do not use an old or remembered rate.
3. If the user has an old PNG bill, use its SCM per month. If not, ask for their LPG cylinders per month and estimate only if the user accepts a rough figure; label it a guess.
4. Compute monthly PNG cost as SCM times rate, and LPG cost as cylinders times the price the user paid. Show both with the working.
5. Mention that PNG may have a one-time deposit and connection fee, read from the company page, and that availability depends on the area (see in-png-apply).
6. Do not recommend beyond the numbers; say the user decides.
7. If the portal is down or the page looks different from this description, say so, do not guess a value, and point the user to the linked official page to retry later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep customer IDs or addresses.

## Reply

Say which is cheaper per month for this household first, then the two figures with the rate date, then the next step.

## Sources

https://www.iglonline.net
https://www.mahanagargas.com
https://www.adanigas.com
https://www.pngrb.gov.in/data-bank/20260630-CGD-MIS-Report.pdf
