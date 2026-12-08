---
name: kit-hebrew-writing
description: "Write Hebrew that reads as Hebrew, from a formal book chapter or customer email to a social post: natural wording and syntax, agreement, full spelling, shekel prices, Israeli dates and phone numbers and right-to-left layout, with a local check."
---

# Hebrew Writing (בודק קופי בעברית)

For book chapters, customer emails, pages, product text and social posts written in Hebrew for readers in Israel. The skill writes or edits the copy as Hebrew, not as translated English, then runs a local check for the mistakes Israeli readers notice first.

Status: **v1.1** | Category: **Skills** | Price: **Free**

Read [the guide](GUIDE.md) before the first edit. Run the tool from this folder. Keep your texts in your own workspace.

## What this skill does

1. Writes or rewrites the text as Hebrew: concrete sentences, one speaker and one form of address, everyday words, no structures carried over from English.
2. Applies the standard forms: maqaf, gershayim, full spelling, number words, shekel prices, dates and Israeli phone numbers, one way through the whole text.
3. Runs a local check for what a spell checker misses: final letters, number and adjective agreement, mixed address, slash forms, placeholders, invisible marks, translated and office-formal wording.
4. Checks a promotional email for the sender's details and a way to refuse further messages.
5. Flags lines that will display left-to-right because they start with a Latin word.

## Route

- **Write new copy** → `GUIDE.md` steps 1 to 3, then run the check.
- **Edit a translation or machine-written text** → `references/translated-hebrew.md`, rewrite, then run the check.
- **A text in one person's name** → add `--author <first name>` so the check catches a switch to the third person.
- **Check a text** → `python3 tools/hebrew_writing_check.py copy.txt`.
- **Check a promotional email** → first line is the subject: `python3 tools/hebrew_writing_check.py email.txt --kind email --promotional`.
- **Prices, dates, phones** → `references/israeli-formats.md`.
- **Email rules** → `references/israeli-email-rules.md`.
- **See the tool at work** → `python3 tools/hebrew_writing_check.py --example > sample.txt`, then check `sample.txt`.

## Rules that are not negotiable

- Hebrew is written as Hebrew. A sentence that only makes sense once translated back to English is rewritten.
- Brand names, product names, code and web addresses stay as the owner wrote them.
- Every sentence names something the reader can picture. A line that leaves the reader asking "what exactly?" is rewritten.
- One speaker and one form of address through the text.
- One price form in a text: either ₪249 or 249 ש״ח.
- Every error from the tool is fixed or answered in one line before the text is delivered. Warnings and notes are judged one by one.
- The tool checks form, not law. The email reference summarises the published law and is not legal advice.
- No fact, price, date or promise is added that the owner did not supply.

## Files

| File | Use |
|---|---|
| `GUIDE.md` | The four steps, with examples before and after |
| `references/translated-hebrew.md` | Writing Hebrew that reads as Hebrew: concrete sentences, person and address, translated structures, word choice, agreement, rhythm |
| `references/israeli-formats.md` | Maqaf, gershayim, full spelling, shekel prices, VAT wording, numbers, dates, phone numbers, direction |
| `references/israeli-email-rules.md` | Section 30A in short: consent, the label, sender details, refusal |
| `tools/hebrew_writing_check.py` | The local check: errors, warnings and notes by line; exit 1 on errors |
