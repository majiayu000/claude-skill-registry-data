---
name: in-shc-fetch
description: Download a Soil Health Card from the Soil Health Card portal and explain the results (soil health card download, SHC, mitti ka card, mitti jaanch)
homepage: https://soilhealth.dac.gov.in/
metadata:
  {
    "openclaw": { "emoji": "📄", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "farming",
        "access": "browser_login",
        "languages": ["hi", "te", "mr", "or"],
        "users": ["farmers"],
        "evidence": "https://www.newsonair.gov.in/over-25-crore-soil-health-cards-distributed-to-farmers-across-country-says-govt",
        "checked": "2026-12-19",
      },
  }
---

# Download my soil health card

## When to use

- "Meri mitti ka card dikhao"
- "Soil health card download karna hai"
- "Mera SHC number dalke card nikalo"
- The user sends a related document, photo or screenshot.

## What you need

The user's own login on the portal, or the card number or farmer details the portal asks for, and the state.
The portal shows a captcha.

## Steps

1. Open https://soilhealth.dac.gov.in/ in the OpenClaw browser.
2. Use the card lookup or the user's login. Ask the user for the state, and the card number or the farmer details the page asks for, field by field.
3. On the captcha, ask the user to type it. On an OTP, ask the user to type it.
4. Open the card and save it as a PDF only if the user asks; read the results from the page.
5. Explain the results as in `in-shc-explain`: pH, organic carbon, N, P, K and micronutrients with their ratings, and copy any recommendation printed on the card.
6. If the portal is down, shows no card or has changed, tell the user and suggest the local agriculture office or `in-soil-test-booking`.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Keep only the crop, state and district if the user agrees to follow-up.

## Reply

Answer in the user's language, short.
First line: the key fact (status, amount, price or yes/no), then the next action.

## Sources

https://soilhealth.dac.gov.in/
https://www.newsonair.gov.in/over-25-crore-soil-health-cards-distributed-to-farmers-across-country-says-govt
