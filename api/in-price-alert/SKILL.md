---
name: in-price-alert
description: Alert the user when a crop's mandi price crosses a target using Agmarknet data (mandi bhav alert, price alert, soyabean rate, eNAM)
homepage: https://www.global-agriculture.com/india-region/agmarknet-and-e-nam-empower-farmers-with-real-time-mandi-price-information/
metadata:
  {
    "openclaw": { "emoji": "🔔" },
    "india":
      {
        "area": "farming",
        "access": "public_page",
        "languages": ["hi", "mr", "te"],
        "users": ["farmers", "traders"],
        "evidence": "https://www.global-agriculture.com/india-region/agmarknet-and-e-nam-empower-farmers-with-real-time-mandi-price-information/",
        "checked": "2026-12-19",
      },
  }
---

# Crop price alert

## When to use

- "Jab soyabean 5000 se upar jaye to batana"
- "Mandi mein pyaaz ka bhav 2000 ke upar jaye to message karo"
- "Tell me when turmeric crosses 15000 in Nizamabad"
- The user sends a related document, photo or screenshot.

## What you need

The crop and variety, the mandi names, the target price in rupees per quintal, whether the alert is for above or below the target, and where to send it (the chat the user is writing from).
If any is missing, ask.

## Steps

1. Confirm the alert back to the user in one line: crop, mandi, direction, price per quintal.
2. Read prices from the Agmarknet mandi price data published through the government open data API. Use the API page linked in Sources; if you cannot confirm the exact endpoint, tell the user to check the linked page.
3. Use `web_fetch` for each check; never build a command from user text. Take the modal price for the crop and mandi for the latest date.
4. Schedule a check once a day after the mandi reports, and only with the user's yes. Send the alert in this chat when the price crosses the target, with the price, mandi and date.
5. If the mandi has no report that day, say 'no arrival reported' and do not guess. If the API is down or changed, tell the user and retry on the next schedule.
6. Stop the alert when the user says so, or after it fires once unless asked to repeat.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Keep only the crop, state and district if the user agrees to follow-up.

## Reply

Answer in the user's language, short.
First line: the key fact (status, amount, price or yes/no), then the next action.

## Sources

https://www.global-agriculture.com/india-region/agmarknet-and-e-nam-empower-farmers-with-real-time-mandi-price-information/
