---
name: in-dl-status
description: Check driving licence application status and guide DL renewal for a UP RTO on Sarathi (DL renew, Sarathi, Parivahan, licence status).
homepage: https://sarathi.parivahan.gov.in/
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

# Driving licence application status

## When to use

- "DL renew karna hai"
- "mere driving licence ka status batao"
- "Check my DL application status, UP"

## What you need

Application number and date of birth, or the DL number and date of birth. For renewal, the DL number, mobile number and the user's own login.

## Steps

1. Open https://sarathi.parivahan.gov.in/ in the OpenClaw browser. Select the state Uttar Pradesh when asked, then the RTO if needed.
2. For status: choose the application status option, enter the application number and date of birth as the page asks, and read the stage and remarks.
3. For renewal: choose the DL services option, enter the DL number and date of birth, and read the fees, medical or photo needs and the slot step the page shows. Do not quote fees from memory.
4. Fill details only from what the user gives. Ask them to type any OTP or captcha. Stop at review and show all fields.
5. If the status shows a pending step such as test or document verification, tell the user which one and what the page says to do next.
6. If the portal is down or the options have changed, say so; advise a later try or the local RTO. Parivahan main page: https://parivahan.gov.in/.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Show only the last four characters of the DL number back to the user. Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

Reply in the user's language, short, with the key fact first (status, amount, due date or the answer), then the next action.

## Sources

https://sarathi.parivahan.gov.in/
https://parivahan.gov.in/
