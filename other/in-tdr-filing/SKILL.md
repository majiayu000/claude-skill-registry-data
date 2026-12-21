---
name: in-tdr-filing
description: Help file a TDR (Ticket Deposit Receipt) on IRCTC for a cancelled train, late train or failed AC to claim a refund (TDR, refund, train late).
homepage: https://www.irctc.co.in
metadata:
  {
    "openclaw": { "emoji": "📝", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "trains",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["everyone"],
        "evidence": "https://contents.irctc.co.in/en/RefundCancellationRules.pdf",
        "checked": "2026-12-19",
      },
  }
---

# File a TDR on IRCTC

## When to use

- "train late thi, TDR file karna hai"
- "How do I file a TDR for a cancelled train?"
- "AC kharab tha, refund ke liye TDR kaise bharun?"

## What you need

The PNR, the reason (train cancelled, very late, AC failed, partial journey, no-show), and the user signed in on their own machine.

## Steps

1. Ask the user to sign in at https://www.irctc.co.in themselves and open My Transactions, then the booked ticket history.
2. Select the ticket and find the TDR option. Read the reasons offered and pick the one that matches the user's case.
3. Check the rules and time limits in https://contents.irctc.co.in/en/RefundCancellationRules.pdf; state a deadline only if you read it there.
4. Fill the form fields with the user's reason and PNR. Show the filled form to the user before submitting.
5. After filing, note the TDR reference shown and tell the user to track the refund (see `in-refund-status-2`).
6. If a captcha appears, show it to the user and ask them to type the answer or send it in chat; never try to bypass it. If the page is down, times out or has changed so the fields are not where this skill says, say so, do not guess, and give the link so the user can check it.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Show only the last four digits of any bank or card number.
Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.
Do not keep passwords, OTPs or captcha answers.

## Reply

Reply in the user's language, short, with the key fact first, then the next action. Say what will be filed first, then the reference number and next step.

## Sources

https://www.irctc.co.in
https://contents.irctc.co.in/en/RefundCancellationRules.pdf
