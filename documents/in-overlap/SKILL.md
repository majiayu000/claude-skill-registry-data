---
name: in-overlap
description: Find overlapping funds and duplicate holdings in a mutual fund CAS statement (portfolio overlap, duplicate funds, CAS, AMC portfolio).
metadata:
  {
    "openclaw": { "emoji": "🧩" },
    "india":
      {
        "area": "investments",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["salaried"],
        "evidence": "https://www.reddit.com/r/IndiaInvestments/",
        "checked": "2026-12-19",
      },
  }
---

# Portfolio overlap and duplicates

## When to use

- "kya mere 5 funds same hain"
- "Do my mutual funds overlap?"
- "Mere funds me ek hi shares to nahi?"

## What you need

A consolidated account statement (CAS) PDF. If the user has none, use the `in-request-cas` skill first.
The fund names and the latest AMC monthly portfolio files for each, which the AMC publishes on its own site.

## Steps

1. Read the CAS and list each scheme with its plan (direct or regular), folio and current value.
2. Flag simple duplicates first: two schemes in the same category, or the same scheme in two folios.
3. For holdings overlap, ask the user to send each scheme's latest monthly portfolio Excel from its AMC site, or fetch it from the AMC's own public disclosure page when the user names the AMC.
4. Match stock names across the files and add up the weight of each shared stock in the user's money. Show the top shared stocks and the share of each fund that is common.
5. Say which schemes look redundant, but leave the decision to the user and an advisor. Do not predict returns.

## Privacy

Do not keep folio numbers or the full CAS after the answer.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short. First line: the key number or answer. Then the assumptions used, then the next action.

## Sources

https://www.reddit.com/r/IndiaInvestments/
