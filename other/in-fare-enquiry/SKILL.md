---
name: in-fare-enquiry
description: Quote the train fare for a route, class, quota and concession from IRCTC or NTES (train fare, kiraya, sleeper fare, Tatkal fare)
homepage: https://www.irctc.co.in/nget/train-search
metadata:
  {
    "openclaw": { "emoji": "💰", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "trains",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["everyone", "farmers"],
        "evidence": "https://pib.gov.in/PressReleasePage.aspx?PRID=2133796",
        "checked": "2026-12-19",
      },
  }
---

# Train fare enquiry

## When to use

- "Sleeper ka kiraya kitna hai Delhi to Lucknow"
- "3AC fare for train 12004?"
- "Tatkal me kitna extra lagega?"

## What you need

From and to stations or the train number, class, quota, number of passengers and concession if any.

## Steps

1. Open https://www.irctc.co.in/nget/train-search in the OpenClaw browser. The search page shows fares without login. For another source, use the fare enquiry on https://enquiry.indianrail.gov.in/ntes/.
2. Fill From, To, date, class and quota. Select the train and read the fare shown for that class.
3. If the user has a concession (senior, disabled, student), choose the concession option on the page and read the changed fare. Do not calculate it yourself.
4. Show the base fare as a total for the passengers. Say whether the price includes reservation, Tatkal or other charges only if the page shows it; otherwise say charges and GST may be added at booking.
5. If a captcha shows, ask the user to solve it. If the page is down or has changed, say so; do not use third-party fare sites.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Fare queries need no personal data. Do not store the route unless the user wants a reminder.

## Reply

First line: the fare per passenger for the class, with the train and date. Then any extra charges shown, and offer to book.

## Sources

https://www.irctc.co.in/nget/train-search
https://enquiry.indianrail.gov.in/ntes/
https://pib.gov.in/PressReleasePage.aspx?PRID=2133796
