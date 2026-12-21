---
name: in-land-map
description: Get a UP village map or plot shape (naksha) from the Bhulekh portal for a plot (khet ka naksha, land map, shajra, bhunaksha).
homepage: https://upbhulekh.gov.in/
metadata:
  {
    "openclaw": { "emoji": "📐", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-up",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["farmers", "nris", "property-buyers", "rural"],
        "evidence": "https://upbhulekh.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Plot map (naksha)

## When to use

- "khet ka naksha dekhna hai"
- "Khet ka naksha dekhna hai"
- "Show me the village map for my plot"

## What you need

District, tehsil, village and the khasra (plot) number.

## Steps

1. Open https://upbhulekh.gov.in/ in the OpenClaw browser and go to the Naksha section.
2. Choose district, tehsil and village. Enter the khasra number if asked.
3. If a captcha appears, show it to the user and ask them to type it.
4. When the map shows, describe what you can read: plot number, neighbouring plots and any shown area. Do not claim exact boundaries; tell the user a map view is not a legal survey.
5. If the map does not load, tell the user to check the page later or ask the lekhpal or tehsil for the map.
6. If the page is down, slow or looks different from these steps, say so, do not guess field names, and ask the user to try later or to follow the linked official page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back. Do not keep plot numbers and names beyond this chat.

## Reply

Answer in the user's language, short, with the key fact first: the plot as shown on the map first, then what to do next.

## Sources

https://upbhulekh.gov.in/
