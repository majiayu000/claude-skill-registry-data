---
name: in-voter-up
description: Check a name in the UP electoral roll and find the polling booth (voter list, EPIC, matdata suchi, UP CEO, booth, voter ID)
homepage: https://voters.eci.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🗳️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-up",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["everyone", "rural", "urban"],
        "evidence": "https://ceouttarpradesh.nic.in/",
        "checked": "2026-12-19",
      },
  }
---

# Check a name in the UP voter list

## When to use

- "voter list mein naam"
- "Mera booth kahan hai?"
- "Is my name in the UP voter list?"

## What you need

Voter ID (EPIC) number, or name, relative's name, age and assembly constituency.
Ask for what is missing.

## Steps

1. Open https://ceouttarpradesh.nic.in/ and follow its electoral roll search link. If it does not work, open https://voters.eci.gov.in/ and use its electoral roll search.
2. Search by EPIC number, or by details (name, relative's name, age, state, district, constituency).
3. Read out: name, part or booth number, polling station and serial number as the page shows.
4. If the name is not found, say so and point to the form or help option on https://voters.eci.gov.in/ for adding or correcting a name. Do not file anything.
5. On captcha, ask the user to type it. If the page is down or changed, give both links.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the EPIC number after the search; show only its last four characters back.

## Reply

Hindi or Hinglish. First line: found or not found, then part number and booth. End with the link for corrections.

## Sources

https://ceouttarpradesh.nic.in/
https://voters.eci.gov.in/
