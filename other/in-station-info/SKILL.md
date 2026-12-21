---
name: in-station-info
description: Look up a railway station's code and facilities such as retiring room, cloakroom and lifts (station code, retiring room, cloak room, lift).
homepage: https://enquiry.indianrail.gov.in/ntes/
metadata:
  {
    "openclaw": { "emoji": "🏛️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "trains",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["disabled-passengers", "elders", "pilgrims"],
        "evidence": "https://pib.gov.in/PressReleasePage.aspx?PRID=2133796",
        "checked": "2026-12-19",
      },
  }
---

# Station information

## When to use

- "Gaya station pe retiring room hai?"
- "What is the station code of Varanasi?"
- "Station par lift hai kya? Mere dada ji ko le jana hai"

## What you need

The station name or code, and the facility asked about.

## Steps

1. Find the station code with the NTES station search at https://enquiry.indianrail.gov.in/ntes/. This is a read-only look at a public page; no login is used.
2. For facilities, look for the station on https://indianrailways.gov.in and read what the zone's station page says; if nothing is listed, say it is not confirmed.
3. Retiring rooms are booked on IRCTC with the user's login; explain that and ask the user to sign in themselves if they want to look. Do not book.
4. For lifts, wheelchairs or help for disabled passengers, say the user should confirm with the station or the Rail Madad helpline 139 given in the linked source.
5. If a captcha appears, show it to the user and ask them to type the answer or send it in chat; never try to bypass it. If the page is down, times out or has changed so the fields are not where this skill says, say so, do not guess, and give the link so the user can check it.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.
Do not keep passwords, OTPs or captcha answers.

## Reply

Reply in the user's language, short, with the key fact first, then the next action. Answer the facility question first, then the station code and how to confirm.

## Sources

https://enquiry.indianrail.gov.in/ntes/
https://indianrailways.gov.in
https://pib.gov.in/PressReleasePage.aspx?PRID=2133796
