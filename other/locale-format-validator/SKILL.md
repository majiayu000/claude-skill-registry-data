---
name: locale-format-validator
description: "Use when a product shows dates, numbers, currencies, times or durations to users in several locales and needs proof each locale formats them correctly (5/4/2026 vs 04.05.2026, 1,234.56 vs 1.234,56, $ vs EUR placement)."
---

# locale-format-validator

## Overview

Locale-specific formatting is a common bug source:

- US user sees `5/4/2026` and reads "May 4." Spanish user sees the
  same string and reads "April 5."
- German user sees `1,234.56` and may interpret as 1.23456 (the
  comma is a thousands separator, the period a decimal in DE).
- Japanese user sees a price in dollars instead of yen.

This skill verifies the app uses the right format per locale.

## When to use

- The product displays dates, numbers, currencies, or times.
- A bug report says "the date is in the wrong format."
- Pre-release: scheduled locale-format check.

## How to use

1. Identify the formatting library the app uses (Step 1); prefer Intl APIs that delegate to CLDR.
2. Fix the expected date, number, and currency strings per target locale from CLDR (Steps 2-4, Step 8).
3. Author tests asserting the rendered date / number / currency per locale (Step 5).
4. Add timezone assertions so timestamps render in the user's timezone (Step 6).
5. Run the tests across the full locale matrix in CI (Step 7).
6. Trace any failure back to CLDR conventions, not hand-coded assumptions.

## Step 1 - Identify the formatting library

| Stack          | Library                                                |
|----------------|--------------------------------------------------------|
| JS / browser    | `Intl.DateTimeFormat` / `Intl.NumberFormat` (built-in) |
| React           | `react-intl` (FormatJS) `<FormattedDate>`               |
| Python          | `babel.dates` / `babel.numbers`                          |
| Java            | `DateTimeFormatter` / `NumberFormat` with Locale         |
| Ruby on Rails   | `I18n.l(date, format: :long)` / `number_to_currency`    |
| .NET            | `CultureInfo` + `ToString("d", culture)`                  |

The Intl APIs (browser-native) are recommended - they delegate to
the underlying ICU library for canonical CLDR-based formatting.

## Step 2 - Date format expectations per locale

| Locale  | Short date | Medium     | Long                         |
|---------|------------|------------|------------------------------|
| en-US   | 5/4/26     | May 4, 2026 | May 4, 2026                  |
| en-GB   | 04/05/2026 | 4 May 2026 | 4 May 2026                   |
| de-DE   | 04.05.26   | 04.05.2026 | 4. Mai 2026                  |
| fr-FR   | 04/05/2026 | 4 mai 2026 | 4 mai 2026                   |
| ja-JP   | 2026/05/04 | 2026/05/04 | 2026年5月4日                  |
| zh-CN   | 2026/5/4   | 2026年5月4日 | 2026年5月4日                  |

US and DE date formats look superficially similar (differ only in
separator) but are unambiguously interpreted only in their locale.

The columns are CLDR's `dateStyle` values (`short` is `M/d/yy` in en and
`dd.MM.yy` in de). The `5/4/2026` and `4.5.2026` forms are what
`toLocaleDateString()` prints with no options; pin one style per field.

## Step 3 - Number format expectations

| Locale  | 1234.56          | 1234567        |
|---------|------------------|----------------|
| en-US   | 1,234.56         | 1,234,567      |
| en-GB   | 1,234.56         | 1,234,567      |
| de-DE   | 1.234,56         | 1.234.567      |
| fr-FR   | 1 234,56          | 1 234 567       |  (NB: narrow no-break space, U+202F)
| ar-SA   | ١٬٢٣٤٫٥٦         | ١٬٢٣٤٬٥٦٧      |  (Arabic-Indic digits)
| hi-IN   | 1,234.56         | 12,34,567      |  (Indian grouping: lakh, crore)

The Indian grouping (lakh = 100,000 displayed as `1,00,000`) is a
common bug source for apps using only Western thousands grouping.

## Step 4 - Currency expectations

| Locale  | $1234.56 USD   | €1234.56 EUR   | ¥1234 JPY    |
|---------|----------------|----------------|--------------|
| en-US   | $1,234.56      | €1,234.56      | ¥1,234       |
| de-DE   | 1.234,56 $     | 1.234,56 €     | 1.234 ¥      |
| fr-FR   | 1 234,56 $US   | 1 234,56 €     | 1 234 JPY    |
| ja-JP   | $1,234.56      | €1,234.56      | ￥1,234       |

Notes:
- Euro symbol position varies (€-DE vs DE-€ in some renderings).
- JPY has no decimals.
- Currency symbol may precede or follow per locale.
- The symbol itself varies: ja-JP uses the full-width yen sign `￥`
  (U+FFE5), en and de use `¥` (U+00A5), and fr-FR prints `$US` and `JPY`.
- The space before a trailing symbol is a no-break space (U+00A0), and
  fr-FR groups digits with U+202F. Exact-equality asserts need those
  characters (`'1.234,56\u00a0€'`); Playwright's `toHaveText` folds all
  whitespace to a plain space, so the Step 5 strings match either.

## Step 5 - Author tests

```typescript
import { test, expect } from '@playwright/test';

test('date format per locale', async ({ page }) => {
  // the app formats with Intl.DateTimeFormat(locale, { dateStyle: 'short' })
  // en-US
  await page.goto('/orders/123?lng=en-US');
  await expect(page.getByTestId('order-date')).toHaveText('5/4/26');

  // de-DE
  await page.goto('/orders/123?lng=de-DE');
  await expect(page.getByTestId('order-date')).toHaveText('04.05.26');

  // ja-JP
  await page.goto('/orders/123?lng=ja-JP');
  await expect(page.getByTestId('order-date')).toHaveText('2026/05/04');
});

test('currency format per locale', async ({ page }) => {
  await page.goto('/orders/123?lng=de-DE');
  await expect(page.getByTestId('order-total')).toHaveText('1.234,56 €');

  await page.goto('/orders/123?lng=ja-JP&currency=JPY');
  await expect(page.getByTestId('order-total')).toHaveText('￥1,235');   // no decimals; ja-JP yen is U+FFE5
});

test('number format per locale', async ({ page }) => {
  await page.goto('/dashboard?lng=hi-IN&users=1234567');
  await expect(page.getByTestId('user-count')).toHaveText('12,34,567');   // Indian grouping
});
```

## Step 6 - Time + timezone

A separate concern: timestamps must show in the user's timezone:

```typescript
test('order time displays in user timezone', async ({ page }) => {
  await page.goto('/orders/123?lng=en-US&tz=America/New_York');
  await expect(page.getByTestId('order-time')).toContainText('EDT');   // order 123 is from May: daylight time, not EST

  await page.goto('/orders/123?lng=ja-JP&tz=Asia/Tokyo');
  await expect(page.getByTestId('order-time')).toContainText('JST');
});
```

## Step 7 - Locale matrix in CI

```yaml
- name: Locale-format tests
  run: |
    for locale in en-US en-GB de-DE fr-FR ja-JP zh-CN ar-SA hi-IN; do
      LOCALE=$locale npx playwright test e2e/locale-formats/
    done
```

Or via Playwright projects:

```typescript
// playwright.config.ts
projects: [
  { name: 'en-US', use: { locale: 'en-US' } },
  { name: 'de-DE', use: { locale: 'de-DE' } },
  // ...
],
```

## Step 8 - CLDR as source of truth

The Unicode Common Locale Data Repository (CLDR) is the canonical
source for locale data. Modern Intl libraries delegate to ICU
which delegates to CLDR.

For verification, consult the CLDR data at `cldr.unicode.org/`.
The format conventions in this skill come from CLDR; the actual
expected strings should be derived from CLDR per locale, not
hand-coded.

## Worked example

A de-DE user reports the order total renders as `$1,234.56` - US grouping with a
leading dollar sign. The expected de-DE rendering (Step 4) is `1.234,56 €`.

Author a Playwright test (Step 5): `goto('/orders/123?lng=de-DE')` and assert
`order-total` reads `1.234,56 €`; add a `ja-JP` case asserting `￥1,235` (no
decimals, full-width yen) and a `hi-IN` case asserting `12,34,567` (Indian lakh
grouping). Run the matrix in CI (Step 7). The de-DE case fails because the app hand-coded a
universal `1,234.56` grouping. Replacing the format call with `Intl.NumberFormat`
(Step 1) makes all three locales pass.

## Anti-patterns

| Anti-pattern                                                          | Why it fails                                                              | Fix |
|-----------------------------------------------------------------------|---------------------------------------------------------------------------|-----|
| Hand-coded format strings                                              | Drift from canonical CLDR; locale assumptions break.                     | Use Intl APIs / `Intl.DateTimeFormat`. |
| Universal "1,234.56" thousands grouping                                | Wrong for de-DE, fr-FR, hi-IN, etc.                                      | Per-locale via Intl. |
| US-only date format                                                     | "5/4/2026" ambiguous internationally.                                    | ISO 8601 (`2026-05-04`) for storage; locale-specific for display. |
| JPY with decimals                                                       | JPY has no decimal subdivision.                                           | Per-currency precision; Intl handles automatically. |
| Timezone-naive timestamps                                               | "Order placed at 14:00" - but in whose timezone?                        | Always include TZ; convert to user's TZ for display (Step 6). |

## Limitations

- **Bicultural users.** A Hindi user with English UI prefers
  Indian grouping; user-preference UI overrides locale auto-detection.
- **CLDR updates.** New CLDR releases sometimes change formatting;
  pin a CLDR version for stable test expectations.
- **Server-vs-client formatting.** Inconsistent if both render
  formats with different libraries; pick one.
- **Intl API gaps.** Some niche locales / formats are
  underrepresented in browser Intl; libraries like FormatJS fill
  some gaps.

## References

- W3C i18n at `w3.org/International/`.
- CLDR at `cldr.unicode.org/`.
- CLDR JSON data (accessed 2026-12-19): date patterns
  https://github.com/unicode-org/cldr-json/blob/main/cldr-json/cldr-dates-full/main/en/ca-gregorian.json
  and `.../main/de/ca-gregorian.json`; currency symbols
  https://github.com/unicode-org/cldr-json/blob/main/cldr-json/cldr-numbers-full/main/fr/currencies.json
  and `.../main/ja/currencies.json`; separators and the no-break space in the currency pattern
  https://github.com/unicode-org/cldr-json/blob/main/cldr-json/cldr-numbers-full/main/fr/numbers.json;
  zone names (`EST` / `EDT`, `JST`)
  https://github.com/unicode-org/cldr-json/blob/main/cldr-json/cldr-dates-full/main/en/timeZoneNames.json.
- Character names (U+202F NARROW NO-BREAK SPACE, U+FFE5 FULLWIDTH YEN SIGN):
  https://github.com/unicode-org/unicodetools/blob/main/unicodetools/data/ucd/dev/UnicodeData.txt
  (accessed 2026-12-19).
- Playwright whitespace folding in `toHaveText`:
  https://github.com/microsoft/playwright/blob/main/packages/isomorphic/stringUtils.ts
  (`normalizeWhiteSpace`, accessed 2026-12-19).
- `i18n-string-coverage`,
  `pseudo-localization-runner`,
  `rtl-rendering-tester` - 
  sibling skills for the broader l10n test surface.
