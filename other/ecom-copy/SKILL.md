---
name: ecom-copy
description: >-
  Copywriter. Writes your product page in your own words from your own
  facts, then lints it for the claims that get stores fined or banned: fake
  scarcity ("only 3 left"), fake countdowns, reviews and star ratings you do
  not have, sold counts you cannot prove, fake "was" prices, health and
  safety claims, certification marks you do not hold, and the name of the
  store you studied. Also checks reading level and length, citing the FTC
  page for each rule. Use when the user says "write the product page",
  "write my copy", "check my copy", "is this claim ok", or "lint this".
argument-hint: "[outline --write | lint | lint --text \"...\" | lint --file F | grade --text \"...\"]"
---

# ecom-copy

The Copywriter fills `copy` in `store/product.json` from facts you can show:
your own sample, your supplier's spec sheet, your own numbers. Then it lints
every line. Copy that sold someone else's product is never pasted in.

`${CLAUDE_SKILL_DIR}` below is this skill's folder (where this SKILL.md lives).

```bash
python3 "${CLAUDE_SKILL_DIR}/copy_lint.py" outline [--write]     # honest page skeleton
python3 "${CLAUDE_SKILL_DIR}/copy_lint.py" lint                  # the copy in store/product.json
python3 "${CLAUDE_SKILL_DIR}/copy_lint.py" lint --text "Only 3 left!"
python3 "${CLAUDE_SKILL_DIR}/copy_lint.py" lint --file draft.md
python3 "${CLAUDE_SKILL_DIR}/copy_lint.py" grade --text "..."
```

Every command takes `--dir` (default `store`), `--json` and `--today YYYY-MM-DD`.
`lint` exits 2 when there is an ERROR.

## What it reads and writes

| file | what |
| --- | --- |
| `store/product.json` | `copy` (headline, subhead, bullets, description, features, faq, in_the_box, announcement), `reviews`, `evidence`, `certs`, `compare_at_check` |
| `store/config.json` | `ship.supplier_lead_days`, `ship.transit_days`, `ship.free_shipping_over`, `store.currency`, `store.returns_days` (defaults to 30 if missing) |
| `store/teardown/*.json` | the studied stores' names and domains (/ecom-spy), kept out of your copy |
| `store/product.json` | `outline --write` fills only the empty keys of `copy`; it never writes over your words |

## The rules (ERROR unless the proof is in product.json)

| claim | proof it needs | rule |
| --- | --- | --- |
| "only 3 left", "selling fast", "12 people viewing" | `evidence.stock`, and the number must match | FTC staff report "Bringing Dark Patterns to Light" (Sept 2022): False Low Stock, activity messages. https://www.ftc.gov/reports/bringing-dark-patterns-light |
| "ends tonight", "today only", a countdown | `evidence.sale_ends`, a real date today or later | same report: Baseless Countdown |
| stars, review counts, "customers love" | real reviews in `reviews`; numbers must match | Rule on Consumer Reviews and Testimonials, 16 CFR Part 465 (in force 2024-10-21). https://www.ecfr.gov/current/title-16/chapter-I/subchapter-D/part-465 |
| "212,000+ sold" | `evidence.units_sold` at least that | Part 465 and the FTC Act |
| "was $89", "50% off", "retail value" | /ecom-price passed the compare-at | 16 CFR 233.1. https://www.law.cornell.edu/cfr/text/16/233.1 |
| sleep, stress, anxiety, mood, "clinically proven" | none: remove it | "competent and reliable scientific evidence": https://www.ftc.gov/business-guidance/resources/health-products-compliance-guidance |
| "non-toxic", "100% safe", UL, CE, FCC | the mark in `certs`, the lab report in `evidence.claims` | FTC Policy Statement Regarding Advertising Substantiation: https://www.ftc.gov/legal-library/browse/ftc-policy-statement-regarding-advertising-substantiation |
| the studied store's name | none: remove it | your page never names them |

WARN only: "as seen on TikTok", "viral", "#1", "best seller", "guaranteed",
three or more "!", reading grade over 8 (Flesch-Kincaid, a guide not a law),
a headline over 60 characters, fewer than 3 or more than 6 bullets, a
description outside 40-250 words.

## Steps

1. Run `outline --write`. It fills facts it can prove (price, bundle,
   delivery time, returns) and leaves TODO where only the user knows.
2. Ask the user what their own sample does: size, power, materials, what is
   in the box. Write each TODO from their answers in short, plain sentences.
3. Run `lint`. Fix every ERROR. Explain each in one line with its rule link.
4. Lint again until it passes. Then /ecom-build.
5. When the user pastes a line from the store they studied, do not use it.
   Write a new line that says the same true thing in your own words.

## Example

Example data: copy in the style of the reel's invented viral store, linted
against a teardown of that invented store (Lumora). Real output, shortened:

```
ERROR text           scarcity    low-stock claim: "Only 3 left"
      fix: remove it, or put your real stock count in evidence.stock
ERROR text           urgency     deadline / countdown: "ends tonight"
ERROR text           reviews     star rating: "Rated 4.8"
      fix: remove it: there are no real reviews in product.json yet. Add them as they come in
ERROR text           reviews     review count: "18,240 reviews"
ERROR text           sold        units sold / customer count: "212,000+ sold"
ERROR text           was price   former-price / discount claim: "Was $89"
      fix: remove it, or run /ecom-price (price.py compare) until the compare-at passes
ERROR text           health      health claim: "Melts away stress"
ERROR text           health      health claim: "sleep better"
ERROR text           safety      safety claim: "100% safe"
ERROR text           safety      certification mark: "UL listed"
      fix: remove it, or add UL to product.json certs once you hold the certificate
WARN  text           borrowed    borrowed fame: ...: "viral"
ERROR text           borrowed    another store's name (from your teardowns): "Lumora"
FAIL. 13 errors, 1 warning, 43 words, reading grade 1.9.
```

The rewrite in the example `product.json` ("A warm sunset on your wall, any
hour", four plain bullets, an 83-word description about what the lamp does)
passes: `PASS. 0 errors, 0 warnings, 216 words, reading grade 1.9.`

## What it never does

- Never copies text from another store, and never names it.
- Never writes a review, a rating, a sold count or a stock number. Those come
  from real data or not at all.
- Never makes a health or safety claim, and never clears one: with evidence
  noted it drops to WARN so a lawyer can look.

## Fine print

Not legal advice. The FTC pages above were checked 2026-12-06; rules change,
and the EU, UK and other countries have their own. Platforms (Meta, TikTok,
Google) add their own ad policies on top. The grade level is an estimate from
a syllable rule.
