---
name: in-lost-luggage
description: Report items lost or left on a train to RPF, GRP and Rail Madad and draft the report (lost luggage, bag left in train, lost and found, RPF)
homepage: https://railmadad.indianrailways.gov.in
metadata:
  {
    "openclaw": { "emoji": "🧳", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "trains",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["elders", "everyone"],
        "evidence": "https://www.deccanherald.com/amp/story/india%2Frailways-received-over-40-lakh-calls-on-its-helpline-numbers-in-5-years-govt-963954.html",
        "checked": "2026-12-19",
      },
  }
---

# Lost luggage on a train

## When to use

- "bag train me chhut gaya"
- "I left my laptop in the train, what do I do?"
- "Train me samaan kho gaya, kahan report karu?"

## What you need

Train number, date, coach and seat, boarding and destination station, a description of the item (colour, brand, contents), the PNR, and when it was lost.

## Steps

1. Tell the user to act fast: report to the RPF or the station master at the next or the destination station, or to the nearest GRP or RPF post.
2. Open https://railmadad.indianrailways.gov.in in the OpenClaw browser and offer to file the report there. Login is by OTP typed by the user.
3. Fill the complaint with the train, date, coach, seat, and a clear item description. Attach a photo of the ticket only if the user sends one.
4. Stop at the review step and show the text for the yes.
5. If the item was stolen, not forgotten, use `in-fir-guidance`. Do not give a lost-and-found phone number from memory; take it from the linked page.
6. If the site is down, give the draft text for the user to take to the station.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep passenger names, ages, phone numbers or ID numbers after the task is done.
Keep only the PNR, train and date, and only if the user agrees.

## Reply

First line: where to report first. Then the filed reference or the draft text.

## Sources

https://railmadad.indianrailways.gov.in
https://www.deccanherald.com/amp/story/india%2Frailways-received-over-40-lakh-calls-on-its-helpline-numbers-in-5-years-govt-963954.html
