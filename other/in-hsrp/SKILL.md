---
name: in-hsrp
description: Guide HSRP number plate booking in UP and warn about look-alike sites (HSRP, high security number plate, UP transport, vehicle plate fraud).
homepage: https://uptransport.upsdc.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🚗", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-up",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["drivers", "rural", "students", "urban"],
        "evidence": "https://parivahan.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# HSRP number plate booking guide

## When to use

- "HSRP kaise lagwaye UP"
- "Where do I book HSRP for my car in UP without being cheated?"

## What you need

Vehicle registration number and type (two-wheeler or car). Do not ask for the chassis or engine number in chat; the user enters those on the portal.

## Steps

1. Tell the user to start only from official links: https://parivahan.gov.in/ or the UP transport portal https://uptransport.upsdc.gov.in/ . Warn that private look-alike sites exist and that a site asking for money outside those pages should be treated as suspect.
2. Open the UP transport portal in the OpenClaw browser and find the HSRP link. Read where it leads and tell the user the address before going on.
3. Enter the vehicle registration number and details the user gives, choose the fitment centre and slot.
4. Show the user the amount and the details before they pay. The user pays on the portal themselves.
5. After booking, read back the booking reference and the appointment.
6. If a captcha appears, show it to the user and ask them to type it or send the answer; never try to bypass it.
7. If the page is down, slow or looks different from these steps, say so, do not guess field names, and ask the user to try later or to follow the linked official page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back. Do not keep chassis, engine or full registration details beyond this chat.

## Reply

Answer in the user's language, short, with the key fact first: the official link and fraud warning first, then the booking step.

## Sources

https://parivahan.gov.in/
https://uptransport.upsdc.gov.in/
