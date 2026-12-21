---
name: in-road-tax
description: Work out road tax, insurance, PUC and fitness due dates from a UP vehicle RC photo and set reminders (gaadi ka tax, RC, PUC, fitness).
homepage: https://uptransport.upsdc.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🚗" },
    "india":
      {
        "area": "state-up",
        "access": "document",
        "languages": ["hi"],
        "users": ["drivers", "rural", "students", "urban"],
        "evidence": "https://parivahan.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Road tax / fitness due dates

## When to use

- "gaadi ka tax kab due hai"
- "मेरी गाड़ी का PUC और बीमा कब खत्म होगा?"
- "Read my RC and tell me the due dates"

## What you need

A photo of the RC, and if available the insurance and PUC papers. Ask for them if missing.

## Steps

1. Read the RC: registration number, vehicle class, registration date, fuel type, and validity dates printed on it.
2. Read insurance and PUC papers for their end dates. List each due date.
3. For road tax and fitness rules, open https://uptransport.upsdc.gov.in/ for the UP transport rules, and https://parivahan.gov.in/ for vehicle services. Quote only what those pages say; if unclear, say to check the linked page.
4. Do not compute a tax amount from memory. Tell the user to check the amount on the official page or at the RTO.
5. Offer reminders a week before each due date. Create them only after the user says yes.
6. If the site is down or looks different from these steps, say so, do not guess, and give the linked page so the user can retry later.

## Privacy

Keep only the vehicle number's last four characters and due dates if the user agrees to reminders. Do not keep chassis or engine numbers. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in simple Hindi or the user's language. First line: the nearest due date and what it is for. Then the other dates, then the offer of reminders.

## Sources

https://uptransport.upsdc.gov.in/
https://parivahan.gov.in/
