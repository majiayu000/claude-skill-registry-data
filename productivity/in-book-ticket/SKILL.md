---
name: in-book-ticket
description: Search trains and fill passenger details on IRCTC, then stop for your OK before payment (book ticket, IRCTC booking, Tatkal, train ticket)
homepage: https://www.irctc.co.in
metadata:
  {
    "openclaw": { "emoji": "🎟️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "trains",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["salaried", "shopkeepers", "students"],
        "evidence": "https://pib.gov.in/PressReleasePage.aspx?PRID=2133796",
        "checked": "2026-12-19",
      },
  }
---

# Book a train ticket on IRCTC

## When to use

- "kal ki Delhi Jaipur ticket book karo"
- "Book a sleeper ticket Pune to Nagpur for Friday"
- "Tatkal ticket chahiye, 2 log"

## What you need

From and to stations, date, class, quota (General, Tatkal, Ladies, Senior Citizen), train if chosen, and each passenger's name, age, gender, berth preference and ID if asked.
The user must be able to sign in to IRCTC.

## Steps

1. Check the date with `in-advance-booking-date` if the user asks for a far date.
2. Open https://www.irctc.co.in in the OpenClaw browser and ask the user to sign in. IRCTC has no public API for individuals, so use the OpenClaw browser, logged in as the user on their own machine.
3. On the train search page, fill From, To, date, class and quota. Read the list and show the user the trains with timing and seat status. Let the user pick.
4. Select the train and class, then Book Now. Fill passenger details only from what the user gave; leave anything else empty and ask.
5. Check boarding station, mobile number and the auto-upgrade and berth options as the user wants. Do not tick options the user did not choose.
6. Stop at the review page. Show train, date, class, passengers, fare and boarding station, and wait for the user's yes.
7. Payment: the user makes the payment themselves in the payment page. Never type a PIN, OTP or card number. Ask for captcha and OTP as in the Approval section.
8. If the page is slow, down or the layout has changed, stop and tell the user. Do not refresh in a loop. After payment, ask the user to send the ticket and read it with `in-train-ticket-read`.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep passenger names, ages, phone numbers or ID numbers after the task is done.
Keep only the PNR, train and date, and only if the user agrees.

## Reply

First line: ready for your OK, with train, date, class and total fare. Then the passengers. After payment: the PNR and status.

## Sources

https://www.irctc.co.in
https://pib.gov.in/PressReleasePage.aspx?PRID=2133796
