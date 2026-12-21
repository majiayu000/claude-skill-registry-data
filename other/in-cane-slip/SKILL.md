---
name: in-cane-slip
description: Check UP sugarcane purchase slips (parchi), supply and payment status for a farmer (ganna bhugtan, cane slip, parchi, caneup).
homepage: https://caneup.in/
metadata:
  {
    "openclaw": { "emoji": "🌾", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-up",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["farmers", "rural"],
        "evidence": "https://caneup.in/",
        "checked": "2026-12-19",
      },
  }
---

# Sugarcane payment and slip status

## When to use

- "ganna bhugtan kab aayega"
- "meri parchi ka status batao"
- "Check my sugarcane payment status"

## What you need

The farmer's code or supplier number, the mill or society name and the season. Ask for what is missing.

## Steps

1. Open https://caneup.in/ in the OpenClaw browser. Look for the farmer or grower services: slip (parchi), supply and payment pages.
2. Choose the district, mill or society and season as the page asks. Enter the farmer's code or details the user gave.
3. Read the result: slips issued, quantity supplied, amount due and payments made with dates. Show them in a short list.
4. If the payment is not shown, say what the page shows and suggest the cane society or mill office. Do not promise a date.
5. If the page asks for a login, OTP or captcha, ask the user to type it. If the site is down or the layout changed, say so and ask the user to try later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not store the bank account number. Show at most the last four digits. Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

Reply in the user's language, short, with the key fact first (status, amount, due date or the answer), then the next action.

## Sources

https://caneup.in/
