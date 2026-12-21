---
name: in-pnr-watch
description: Watch a PNR and message the user when the status, berth or chart changes (PNR watch, waitlist, chart prepared, confirmation alert).
homepage: https://www.indianrail.gov.in/enquiry/PNR/PnrEnquiry.html
metadata:
  {
    "openclaw": { "emoji": "👀", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "trains",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["salaried", "students"],
        "evidence": "https://pib.gov.in/PressReleasePage.aspx?PRID=1703201",
        "checked": "2026-12-19",
      },
  }
---

# Watch a PNR for changes

## When to use

- "mere PNR pe nazar rakho, chart bante hi batana"
- "Tell me when my waitlist ticket gets confirmed"
- "PNR confirm ho to bata dena"

## What you need

The 10-digit PNR, and how often to check. Suggest every few hours, and more often in the last day; do not poll faster than every 30 minutes.

## Steps

1. Check the PNR once now at https://www.indianrail.gov.in/enquiry/PNR/PnrEnquiry.html and record the current status in the chat. If a captcha appears, show it to the user and ask them to type the answer or send it in chat; never try to bypass it.
2. Ask the user to confirm the PNR, the check interval and when to stop (journey date or chart prepared).
3. Each time, compare the new status with the last one and message the user only on a change: WL number moved, RAC or CNF, berth assigned, chart prepared.
4. Stop watching after the chart is prepared and the final status is sent, or when the journey date has passed, or when the user says stop.
5. Because of the captcha, if you cannot get through it, ask the user to type it or tell them to check the link by hand. If the page is down, times out or has changed so the fields are not where this skill says, say so, do not guess, and give the link so the user can check it.
6. Do not use bots or fast repeated requests against the page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Keep only the PNR and last status while watching. Delete them when watching stops.
Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.
Do not keep passwords, OTPs or captcha answers.

## Reply

Reply in the user's language, short, with the key fact first, then the next action. Send a short alert: new status first, then what changed from before.

## Sources

https://www.indianrail.gov.in/enquiry/PNR/PnrEnquiry.html
https://enquiry.indianrail.gov.in/ntes/
