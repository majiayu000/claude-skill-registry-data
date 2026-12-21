---
name: in-png-bill
description: Check a PNG bill for SCM consumption, rate and due date, and pay it after your approval (piped gas bill, PNG bill payment, IGL, MGL).
homepage: https://www.iglonline.net
metadata:
  {
    "openclaw": { "emoji": "🧾", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "utilities",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["households", "shopkeepers"],
        "evidence": "https://www.pngrb.gov.in/data-bank/20260630-CGD-MIS-Report.pdf",
        "checked": "2026-12-19",
      },
  }
---

# PNG bill check and payment

## When to use

- "PNG ka bill kitna aaya?"
- "Gas bill kitna aaya, due date kab hai?"
- Check my PNG bill and pay it.

## What you need

The city gas company and the customer's login, or the bill PDF or photo.
The user logs in themselves.

## Steps

1. Pick the user's city gas company: IGL https://www.iglonline.net, MGL https://www.mahanagargas.com, Adani Total Gas https://www.adanigas.com, or the company named on the user's bill. Open its official site. Open the portal in the OpenClaw browser. The user logs in themselves; if a captcha or OTP appears, ask the user to type it. Never ask for or store the password.
2. Open the bill or payment section. Read: bill period, previous and current meter reading, SCM consumed, rate per SCM, total amount, due date and any late fee.
3. Check that current reading minus previous reading equals the SCM billed. If not, say so and offer in-png-meter.
4. Show the amount and due date to the user. If the user wants to pay, open the payment page and show the amount and payee (see Approval).
5. The user completes the payment in their own UPI or bank app. After payment, read the receipt or status and tell the user.
6. If the portal is down or the page looks different from this description, say so, do not guess a value, and point the user to the linked official page to retry later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep customer IDs, card or UPI details; show only last four digits.

## Reply

Say the amount and due date first, then SCM used and rate, then any mismatch and the payment step.

## Sources

https://www.iglonline.net
https://www.mahanagargas.com
https://www.adanigas.com
https://www.pngrb.gov.in/data-bank/20260630-CGD-MIS-Report.pdf
