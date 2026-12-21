---
name: in-png-apply
description: Check if piped natural gas (PNG) is available at an address and apply with documents (PNG connection, city gas, IGL, MGL, Adani Gas).
homepage: https://www.iglonline.net
metadata:
  {
    "openclaw": { "emoji": "🏠", "requires": { "config": ["browser.enabled"] } },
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

# Apply for piped gas connection

## When to use

- "PNG connection lena hai"
- "Piped gas available kya hai mere area mein?"
- How do I apply for a PNG connection?

## What you need

The full address with pin code and the city gas company, if the user knows it.
Documents the company asks for, usually an address proof and an ID; read the exact list from the company's page.
Whether the user owns or rents the home; ask if the form requires it.

## Steps

1. Pick the user's city gas company: IGL https://www.iglonline.net, MGL https://www.mahanagargas.com, Adani Total Gas https://www.adanigas.com, or the company named on the user's bill. Open its official site. Open the portal in the OpenClaw browser. The user logs in themselves; if a captcha or OTP appears, ask the user to type it. Never ask for or store the password.
2. Find the new connection or availability check page. Enter the address and pin code and read whether the area is served.
3. If not served, say so and suggest checking the PNGRB page below for the area's authorised company. Do not promise a date.
4. If served, read the registration form and the document list. Fill the form with the user's details; leave blank any field the user did not give.
5. Do not submit. Show the filled form to the user (see Approval). Read the registration fee or deposit from the page and show it; do not state one from memory.
6. After submitting, note the request number and tell the user the company will contact them for a site survey.
7. If the portal is down or the page looks different from this description, say so, do not guess a value, and point the user to the linked official page to retry later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never keep Aadhaar, PAN or full account numbers; show only the last four digits.

## Reply

Say available or not available first, then documents and fee as shown on the page, then the next action.

## Sources

https://www.iglonline.net
https://www.mahanagargas.com
https://www.adanigas.com
https://www.pngrb.gov.in/data-bank/20260630-CGD-MIS-Report.pdf
