---
name: in-find-imei
description: Find a phone's IMEI and check a second-hand phone is genuine and not blacklisted using KYM (IMEI check, is phone stolen, *#06#).
homepage: https://ceir.sancharsaathi.gov.in
metadata:
  {
    "openclaw": { "emoji": "🔢", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "telecom",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["buyers", "shopkeepers", "students"],
        "evidence": "https://www.sancharsaathi.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Find IMEI and check a phone

## When to use

- "second hand phone ka IMEI check karna hai"
- "is this phone stolen?"
- "IMEI number kaise nikalte hain?"

## What you need

The phone to check, or the seller's IMEI. For a phone in hand: its dialer.
Ask the buyer to see the IMEI on the phone itself, not just in a photo from the seller.

## Steps

1. Tell the user to dial *#06# on the phone, or check Settings, About phone, or the box and the bill. The box and phone IMEI should match. A dual-SIM phone has two IMEIs; check both.
2. Open the KYM page https://ceir.sancharsaathi.gov.in/Device/SancharSaathiKym.jsp in the OpenClaw browser. Enter the 15-digit IMEI and the captcha, which the user types.
3. Read the result: make, model and status such as genuine or blocked. Compare the make and model with the phone.
4. Alternatively the user can send the SMS KYM<15-digit IMEI> to 14422; explain the format and that the user sends it.
5. If the phone is blocked or the IMEI does not match, advise not to buy. If the portal is down or has changed, check https://www.sancharsaathi.gov.in/.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Keep nothing after the check unless the user asks. Show IMEI as the last four digits.

## Reply

Answer in the user's language, short, with the key fact first.
First line: genuine, blocked or mismatch. Then what to do before buying.

## Sources

https://ceir.sancharsaathi.gov.in/Device/SancharSaathiKym.jsp
https://www.sancharsaathi.gov.in/
