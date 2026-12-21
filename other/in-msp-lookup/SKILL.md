---
name: in-msp-lookup
description: State the current MSP of a crop and season and compare with the local mandi price (gehu MSP, paddy MSP 2026-27, minimum support price).
homepage: https://pib.gov.in
metadata:
  {
    "openclaw": { "emoji": "🌾" },
    "india":
      {
        "area": "farming",
        "access": "document",
        "languages": ["hi", "en", "pa"],
        "users": ["farmers", "students"],
        "evidence": "https://cacp.da.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# MSP of my crop

## When to use

- "gehu ka MSP kitna hai"
- "paddy MSP 2026-27"
- "Is mandi price below MSP for my moong?"

## What you need

The crop, the season (kharif or rabi) and year, and the mandi if the user wants a price comparison.
If the user sends a notice or a cabinet decision, ask for a photo or PDF.

## Steps

1. Open https://cacp.da.gov.in/ with web_fetch and find the latest MSP table or the cabinet decision on MSP for the season. Also check the PIB announcement if the table is not found.
2. Read the MSP for the crop and variety (for example common or grade A paddy). Quote the figure and the page it came from; do not use a number from memory.
3. If the user names a mandi, get the modal price with the `in-mandi-price-today` skill and compare. Say if the market price is below MSP.
4. If it is below MSP, say that government procurement at MSP is done through state agencies, usually after a farmer registers on the state procurement portal. Ask the user's state and say to check the state food or agriculture department site for dates and centres; do not name a portal you have not confirmed.
5. If the site is down or the figure is not found, say so and link the CACP page.

## Privacy

Nothing personal is needed; do not keep the user's mandi or location.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Say the MSP with unit, crop, season and source first. If compared, say above or below, then the next action.
Answer in the user's language.

## Sources

https://cacp.da.gov.in/
https://pib.gov.in
