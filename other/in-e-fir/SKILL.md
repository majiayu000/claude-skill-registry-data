---
name: in-e-fir
description: Help file an e-FIR or lost mobile or document report on Gujarat Police Citizen First (e-FIR, mobile kho gayo, lost report, police complaint)
homepage: https://gujhome.gujarat.gov.in/portal
metadata:
  {"openclaw": {"emoji": "🚔", "requires": {"config": ["browser.enabled"]}}, "india": {"area": "state-gujarat", "access": "browser_login", "languages": ["gu", "hi", "en"], "users": ["everyone"], "evidence": "https://police.gujarat.gov.in/", "checked": "2026-12-19"}}
---

# e-FIR and lost property

## When to use

- "mobile kho gayo FIR"
- "E-FIR kevi rite karvi?"
- "Mera phone chori ho gaya, online complaint kaise karein?"

## What you need

What happened, the date, time and place, the item (phone IMEI, document name) and the user's contact details. The user logs in and types any OTP.

## Steps

1. If anyone is in danger, tell the user to call 112 or 100 first and stop here.
2. Open https://police.gujarat.gov.in/ in the OpenClaw browser and follow the link to the citizen portal at https://gujhome.gujarat.gov.in/portal. The older citizenportal.gujarat.gov.in link did not load, so do not use it.
3. The user logs in or registers. If a captcha or OTP appears, stop and ask the user to type it in the browser themselves.
4. Pick the correct option: e-FIR for a theft, or lost property report for a lost phone or document. If the page lists which offences it takes online, read that and say if the user's case is outside it.
5. Fill the form with the facts the user gave: date, time, place, description, IMEI or document number. Do not add details the user did not give.
6. Show the whole text to the user and wait for approval before submitting. Afterwards give the acknowledgment number as shown.
7. For a serious crime, say the user should go to the police station. For a stolen phone, say they can also block it with their telecom operator. If the page is down, errors out or looks different from these steps, do not guess: tell the user, give the link and ask them to try later or check the official page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back. Keep no IMEI, address or statement text after the answer.

## Reply

Reply in the user's language (Gujarati, Hindi or English), short. Put the key fact first (status, amount, due date, missing document), then the next action.

## Sources

https://police.gujarat.gov.in/
https://gujhome.gujarat.gov.in/portal
