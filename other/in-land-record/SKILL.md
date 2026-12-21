---
name: in-land-record
description: Fetch a land record (7/12, khatauni, jamabandi) from the state Bhulekh portal and explain it in plain words (7/12 utara, Bhulekh, khasra).
homepage: https://bhulekh.up.nic.in
metadata:
  {
    "openclaw": { "emoji": "🌾", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "farming",
        "access": "browser_login",
        "languages": ["hi", "mr", "gu", "kn"],
        "users": ["farmers"],
        "evidence": "https://bhulekh.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Fetch and explain a land record

## When to use

- "7/12 utara chahiye"
- "khatauni nakal nikalni hai"
- "Explain the owner and area in my land record"

## What you need

The state, district, tehsil or taluka, village, and the survey, khasra or plot number.
The user must be present to type the captcha and any OTP.
If the state is missing, ask for it first: every state has its own portal.

## Steps

1. Pick the state portal from this list: https://bhulekh.up.nic.in (Uttar Pradesh), https://bhulekh.mp.gov.in (Madhya Pradesh), https://mahabhumi.gov.in (Maharashtra), https://bhoomi.karnataka.gov.in (Karnataka). For any other state, open https://bhulekh.gov.in/ and follow its link to the state portal.
2. Open the portal in the OpenClaw browser. Choose district, tehsil or taluka, village, then search by survey, khasra or plot number or by owner name, as the portal offers.
3. When the captcha appears, stop and ask the user to type it. Do not try to solve it.
4. Read the record: owner names, area, land type, crop or irrigation entries, and any loan or encumbrance note.
5. Explain each field in plain words in the user's language. Say that a printed copy from this portal may or may not be accepted for a loan or insurance; the user should check with the bank or office.
6. If the portal is down, shows an error or has changed its layout, say so, do not guess values, and give the portal link to try later or the local tehsil or village office.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep owner names, survey numbers or land details after the chat unless the user asks.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Say what the record shows in two lines (owner, area), then flag anything odd, then the next action.
Answer in the user's language.

## Sources

https://bhulekh.gov.in/
https://bhulekh.up.nic.in
https://bhulekh.mp.gov.in
https://mahabhumi.gov.in
https://bhoomi.karnataka.gov.in
