---
name: in-enam-price
description: Show eNAM trade prices for a commodity at an integrated mandi (eNAM rate, mandi bhav, live price, wheat rate).
homepage: https://enam.gov.in/web/
metadata:
  {
    "openclaw": { "emoji": "📈", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "farming",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["farmers", "traders"],
        "evidence": "https://pib.gov.in/PressReleasePage.aspx?PRID=2251543",
        "checked": "2026-12-19",
      },
  }
---

# eNAM trade price

## When to use

- "eNAM par wheat ka rate"
- "What is the eNAM price of onion at Lasalgaon today?"
- "Aaj soyabean ka bhav kya hai eNAM par"

## What you need

The commodity, the mandi or state, and the date if not today.

## Steps

1. Open https://enam.gov.in/web/ in the OpenClaw browser and go to the live price page ("e-NAM Live Price Information"). It loads in the browser and has no documented open API.
2. Select the state, mandi and commodity, and read min, max and modal price and the arrival quantity with the date shown.
3. If a captcha or login is asked, ask the user to complete it. Do not bypass it.
4. If the commodity has no trade that day, say so and give the latest date shown. Do not fill a price from memory.
5. If the page is down or changed, say so and link it. Prices are per quintal unless the page shows another unit; copy the unit shown.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Keep nothing beyond the commodity and mandi, and only for this chat.

## Reply

Answer in the user's language. First line: modal price with unit, mandi and date. Then min and max and arrival.

## Sources

https://enam.gov.in/web/
https://pib.gov.in/PressReleasePage.aspx?PRID=2251543
