---
name: in-pmfby-apply
description: Guide a farmer to enrol a crop in PMFBY crop insurance before the cut-off, with documents (fasal bima kaise karwayein, rabi bima form, PMFBY apply).
homepage: https://pmfby.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🌱", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "farming",
        "access": "browser_login",
        "languages": ["hi", "mr", "gu", "te"],
        "users": ["farmers"],
        "evidence": "https://pmfby.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Enrol in PMFBY crop insurance

## When to use

- "fasal bima kaise karwayein"
- "rabi fasal ka bima form kahan bharein"
- "How do I enrol my kharif crop in PMFBY?"

## What you need

The crop, the season, the state and district, and whether the farmer has a crop loan (loanee) or not.
Documents the user keeps ready: land record, Aadhaar-linked bank account details, sowing certificate or declaration, and a passport photo if asked. The user types any OTP and captcha.

## Steps

1. Open https://pmfby.gov.in/ in the OpenClaw browser and go to the Farmer Corner. Check the notice board for the cut-off date for the user's state and season; read it and quote it. If you cannot find it, say to check the page.
2. Say the routes: the portal, the bank, a CSC, or an insurer agent. A loanee farmer is usually enrolled through the bank; ask if the user wants to opt out (see `in-pmfby-loanee-optout`).
3. If the user chooses the portal, open the Farmer Corner enrolment form. The user types the OTP. Fill only what the user gives: name, mobile, state, district, season, crop, land details, bank details.
4. Use the premium calculator on the site to show the farmer's share. Quote the figure shown.
5. Show the draft and wait for the user to submit it. After submitting, tell the user to save the application receipt number; it is needed for `in-pmfby-policy-status`.
6. If the portal is down, shows captcha trouble or has changed, say so and send the user to the bank, a CSC or the agriculture office. Official steps on the portal could not be read in our check, so confirm them on the page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the bank or Aadhaar numbers; show only the last four digits.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Say the cut-off date first (if found), then the route and documents, then the next action.
Answer in the user's language.

## Sources

https://pmfby.gov.in/
