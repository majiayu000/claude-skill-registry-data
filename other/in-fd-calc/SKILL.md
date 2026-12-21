---
name: in-fd-calc
description: Work out the maturity amount, interest and TDS on a bank fixed deposit (FD calculator, FD maturity, TDS, interest rate, tax slab).
homepage: https://www.incometax.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "🧮"
    },
    "india": {
      "area": "investments",
      "access": "document",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "elders",
        "homemakers"
      ],
      "evidence": "https://rbi.org.in/Scripts/BS_ViewBulletin.aspx?Id=24499",
      "checked": "2026-12-19"
    }
  }
---

# FD maturity and tax

## When to use

- "1 lakh FD 5 saal ka kitna milega"
- "FD pe TDS kitna kategi?"
- "What will Rs 2 lakh FD give after 3 years?"

## What you need

Principal, interest rate, tenure, how often interest compounds, and whether the user is a senior citizen.
For tax: the user's income tax slab, if they want the tax effect.

## Steps

1. Ask for principal, rate, tenure and compounding. Many banks compound quarterly; ask the user to check the FD receipt or the bank's page.
2. Compute maturity = P x (1 + r/n)^(n x t), where r is the yearly rate as a fraction, n is compounding periods a year and t is years. Show interest as maturity minus principal.
3. For TDS, say that banks deduct TDS above a yearly interest limit; the limit and rate are on https://www.incometax.gov.in/ and the bank's page. Do not quote them from memory.
4. For the tax effect, say the interest is added to income and taxed at the user's slab; show an amount only if they give the slab, and label it an estimate.
5. Say that the bank's own figure is final. Everything is computed from user input; no external system is used.

## Privacy

Never store full Aadhaar, PAN, bank account, demat or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short, with the key fact first.
Maturity amount and interest first, then TDS and tax notes, then what to check with the bank.

## Sources

https://rbi.org.in/Scripts/BS_ViewBulletin.aspx?Id=24499
https://www.incometax.gov.in/
