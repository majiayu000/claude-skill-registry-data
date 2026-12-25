---
name: data-formatting
description: "Format numbers, dates and units"
license: MIT
metadata:
  reviewed: "2026-12-21"
  sources: "Batuhan Karasakal, batuhankarasakal/Skills @ 13b8cc03768e03fa30c6b4f65ff233ab5667dac5, skills/data-formatting"
---

# Data formatting

Most products show data the way the database stores it. The revenue tile says 1234567.891. The table says "1 items", and "0 item" in the row below. A price is `"$" + amount.toFixed(2)`, so a German customer reads "$1234.50" between German words, and the yen plan shows ¥1200.00 for a currency that has no cents. The conversion rate is 0.1234, or 12.340000000000002%. "Updated 2026-12-20T10:00:00.000Z". The storage meter divides by 1024 and calls it MB, so the 4.4 MB file reads 4.2. The file list cuts every name at 20 characters and adds "...", so all six exports read "q4-revenue-by-region..." and none shows that it's a .csv. The numbers in the table are left-aligned in proportional figures, so 1,204 and 98 don't line up. The page renders on a server in Virginia with `toLocaleString()` and flips to the visitor's format as it hydrates. None of it is a bug anyone files. All of it tells people that nobody decided.

This skill decides every value: **each value goes through one formatter that knows the locale, the kind of value and where it is shown. The data keeps its exact value and unit; the screen gets the shortest true form for that place; and the words, separators, digits and order around it come from the locale's own rules (Intl), never from string concatenation.**

## The formats

The same value in English (US), German, Japanese and Arabic (Egypt), all from the runtime with no per-locale code:

| Kind | en-US · de-DE · ja-JP · ar-EG | The rule | Function |
| --- | --- | --- | --- |
| Count | 12,480 · 12.480 · 12,480 · ١٢٬٤٨٠ | the locale groups the digits (en-IN: 12,34,567); integers never show decimals | `f.integer(n)` |
| Compact | 48.2K · 48.200 · 4.8万 · ٤٨٫٢ ألف | at most **3 significant digits and at most 1 decimal** (`roundingPriority: "lessPrecision"`): 1.2K, 48.2K, 123K, 1.2M, never 1.23K or 123.5K | `f.compact(n)` |
| Money | $1,234,567.89 · 1.234.567,89 $ · $1,234,567.89 · ‏١٬٢٣٤٬٥٦٧٫٨٩ US$ | the currency comes from the data, its decimals from the currency (USD 2, JPY 0, KWD 3); compact ($1.2M · 1,2 Mio. $ · $123万) only on tiles and axes | `f.money(v, "USD")` |
| Percent | 12.3% · 12,3 % · 12.3% · ١٢٫٣٪ | the input is a ratio (0.123); **1 decimal at most**; under 0.1% say "<0.1%", never "0%" | `f.percent(r)` |
| Change | +8.2% · +8,2 % · +8.2% · ؜+٨٫٢٪ | a sign on every change except zero, never "-0%"; colour and an arrow on top of the sign, never instead of it | `f.delta(r)` |
| Bytes | 4.4 MB · 4,4 MB · 4.4 MB · ٤٫٤ م.ب | base 1000 (what macOS, iOS and every drive maker count), 3 significant digits, 1 decimal at most; "512 bytes" under 1 kB | `f.bytes(n)` |
| Duration | 1m 24s · 1 Min., 24 Sek. · 1m24s · ١ د و٢٤ ث | the **two largest units**; under 10 s one decimal (4.2s); under 1 s milliseconds (380ms); media as a clock (1:24) | `f.duration(s)` |
| Date | Dec 20 · 20. Dez. · 12月20日 · ٢٠ ديسمبر | the month as a word, the year only when it isn't this year, in a named time zone | `f.date(d)` |
| Relative | 2 hours ago · vor 2 Stunden · 2 時間前 · قبل ساعتين | "now" under 45 s, minutes under 45 min, hours under 22 h, calendar days under a week, then the date; the exact time in a title | `f.relative(d)` |
| Range | Dec 14 – 20, 2026 · 14.–20. Dez. 2026 · 2026/12/14～2026/12/20 · ١٤–٢٠ ديسمبر ٢٠٢٦ | `formatRange` writes the shared month and year once, with the locale's dash | `f.range(a, b)` |
| List | Ada, Noah, and 3 others · Ada, Noah und 3 weitere · Ada、Noah、他3人 | `Intl.ListFormat` joins; show 2 names (3 if they're short), then a count; never "and 1 other", the name fits in its place | `f.list(names, { max: 2 })` |
| Plural | 1 row · 12,480 rows · 1 Zeile · 12,480行 · صف واحد · صفان · ٣ صفوف · ١١ صفًا | `Intl.PluralRules` picks the form; the number inside is formatted by the same locale; "=0" gets its own message ("No rows") | `f.plural(n, forms)` |
| Name or ID | q4-revenue-by…approved.csv · inv_8f3a…c91e | files, paths and IDs are cut in the **middle**, at a word boundary, keeping the extension and the last characters people compare; prose and people's names are cut at the end | `fit(el)` · `truncateMiddle` |
| Column | 12.25 · 82.40 · 64.00 | numbers end-aligned in tabular figures, one number of decimals and one unit per column, the unit in the header | `f.column(values, kind)` |

Out of scope here, and owned by sibling skills: typing and parsing dates, pickers, time zone switching and relative labels that update on their own (date-craft: this skill's `f.relative` is the one-off formatter; date-craft's `relative(root)` keeps it true), numbers that animate when they change (text-motion), table sorting, resizing and the hidden-zeros decimal alignment (table-behaviors' `alignDecimals`), mirrored layouts, text expansion and message catalogs for translated copy (i18n-layout), masked currency and phone inputs and steppers (input-craft), the words themselves (ux-writing), and chart axes and their motion (chart-motion).

### By surface

The same $1,234,567.891 is written differently depending on where it sits. Decide per surface, not per component.

| Surface | Precision | Example |
| --- | --- | --- |
| KPI tile, badge, chart axis | compact: 3 significant digits, 1 decimal at most; the exact value in a title or tooltip | $1.2M |
| Table cell | the full value with the column's fixed decimals; the unit or currency code in the header when every row shares it | 1,234,567.89 |
| Detail, tooltip, confirmation | exact, with the currency spelled when two dollars could meet | US$1,234,567.89 |
| Prose, notifications, emails | words where they read better: "about 1.2 million", "2 hours ago" | "You earned $1.2M this month" |
| Input | the raw editable value; input-craft formats while typing | 1234567.89 |
| CSV, API, URL, file name | machine form: dot decimal, no grouping, no symbol, ISO 8601, UTC | 1234567.891 · 2026-12-20T10:00:00Z |

## The style

- **One locale per request, decided once.** The user's setting, then their account's region, then `Accept-Language`, then `<html lang>`; never a guess per component. The server renders with that locale and time zone, the client hydrates with the same, so the first paint and the hydrated page agree. A bare `toLocaleString()` or `new Intl.NumberFormat()` uses the server's en-US for the first paint and the browser's language after hydration, and the text flips. Put one formatter on context and read it everywhere.
- **Use the full locale tag.** Language and region both change the format: en-US writes 12/20, en-GB 20/12, en-IN groups 12,34,567, de-CH writes 1’234.50. Keep the user's tag as it is (`en-GB`, `ar-EG`, `ja-JP`) rather than trimming it to a language. If people can choose a "region format" separate from their language, pass that tag to the formatter and the language to the copy.
- **The currency belongs to the amount.** A price in dollars stays in dollars when a German views it: "1.234,50 $", not "1.234,50 €". Never derive the currency from the locale. Store amounts in minor units as integers (cents, yen), convert with the currency's own digits (`resolvedOptions().maximumFractionDigits`), and let `style: "currency"` place the symbol. Where two dollars can meet (USD beside CAD, or any marketplace), use `currencyDisplay: "symbol"`, which writes "US$" outside the US, or the ISO code; `narrowSymbol` ("$") only on single-currency screens. Finance tables may use `currencySign: "accounting"`, "($1,234.50)".
- **Significant digits for size, decimals for precision.** At a glance (tiles, badges, axes, chips) people read magnitude: at most 3 significant digits and at most 1 decimal, so 1.2K, 48.2K, 123K, 1.2M and 5.4 GB. In a column people compare: a fixed number of decimals for the whole column. In a detail: everything stored. Never show more precision than the data has (a survey of 48 people is "23%", not "22.917%"), and never round 0.0004 to "0%" or 99.96% done to "100%": say "<0.1%", and floor progress (`roundingMode: "floor"`).
- **Compact is not always shorter, and that's fine.** German has no short word for thousand, so 48,213 compacts to "48.200"; Japanese counts in 万 (10⁴), so 1,234,567 is "123万"; Indian English uses lakh and crore (1.2L). Let Intl decide; never hard-code "K" and "M".
- **Percents take ratios.** Pass 0.123 and let `style: "percent"` multiply. The locale spaces and orders it ("12,3 %" in German and French, "%12,3" in Turkish). Changes get a sign on every value except zero (`signDisplay: "exceptZero"`), so a drop that rounds to nothing reads "0%", never "-0%". Pair the sign with colour and an arrow for meaning, not colour alone.
- **Plurals come from PluralRules, not from "s".** English has two forms, French treats 0 as singular, Polish and Russian have three, Arabic six (zero, one, two, few, many, other). Every count message has its forms (`{ one: "# row", other: "# rows" }`), the number inside it formatted in the same locale; give zero a message of its own ("No files yet") with `"=0"`; ordinals (1st, 22nd) use `type: "ordinal"`. A string library's `pluralize()` is English only.
- **Units are Intl's.** Use `style: "unit"` for the sanctioned units (kilometer-per-hour, celsius, liter, megabit-per-second, gigabyte…), short display in UI, long in prose. Intl joins the value and unit with a no-break space, so they never wrap apart; don't replace or trim it.
- **Bytes count in thousands.** 1 kB is 1,000 bytes and 1 MB is 1,000,000, as macOS, iOS and every drive maker count; a file the system calls 4.4 MB must not read 4.2 MB in your app. Use base 1024 only for memory and only with KiB, MiB, GiB labels (`binary: true`). Three significant digits, one decimal at most, "512 bytes" and "1 byte" spelled out under a kilobyte.
- **Durations in two units.** "1m 24s", "2h 3m", "3d 4h": the two largest non-zero units, rounded, never "1h 0m 12s". Under 10 seconds one decimal ("4.2s"), under one second milliseconds ("380ms"); media and timers use a clock ("1:24", "1:02:05") in the locale's digits. `Intl.DurationFormat` writes the unit words per locale; the runtime falls back to unit formatting where it's missing.
- **Dates name the month.** "Dec 20" in the current year, "Dec 20, 2025" otherwise, a weekday when it helps planning, a time only when the time matters. Numeric dates (12/20/26) read differently by region and stay out of UI; ISO 8601 is for machines. Let the locale choose 12- or 24-hour (don't force `hour12`), and always set the time zone on the server. Parsing, pickers and zones in depth are date-craft's.
- **Relative times have thresholds.** "now" under 45 seconds, minutes under 45 minutes, hours under 22 hours, then calendar days ("yesterday", counted in the viewer's zone, not 24-hour blocks) under a week, then the date. Use `numeric: "auto"` for "yesterday" and "tomorrow". Every relative time carries the exact date and time in its `<time datetime>` and title. Labels that must stay true while the page is open belong to date-craft's `relative(root)`.
- **Ranges collapse what they share.** "Dec 14 – 20, 2026", "Dec 28, 2026 – Jan 3, 2027", "3–5", "$1.2–3.4K": `formatRange` on dates and numbers writes the shared parts once, with the locale's dash and spacing. Never two formatted ends with a hyphen between them.
- **Lists stop at two names.** `Intl.ListFormat` writes "Ada, Noah, and Mira" with the locale's comma and conjunction (the Oxford comma in en-US, "und" without it in German, "、" in Japanese). Past three, show two and a count, "Ada, Noah, and 3 others"; when one would be left, show the name, never "and 1 other". The count's words are a plural message.
- **Numbers in tables line up.** Every numeric column, header included, is end-aligned (`text-align: end`, so RTL mirrors it) in tabular figures (`font-variant-numeric: tabular-nums`), with one number of decimals for the whole column and one unit, named in the header ("Size, MB" or a code: "Amount (USD)"). Text and dates stay start-aligned. File browsers that mix units per row (4.4 MB, 812 kB) still end-align, so the units stack.
- **Cut names in the middle, prose at the end.** File names, paths, URLs, emails, branch names and IDs keep their start and their end: "q4-revenue-by…approved.csv", "inv_8f3a…c91e". Cut at a word boundary (- _ . / or a space) when one is within a few characters, so neither side starts mid-word ("invoices_2026_12…reconciliation.pdf", not "…nciliation.pdf"), keep the extension whole, and measure the real width with the element's own font (`fit(el)`), never a character count. People's names, titles and sentences end-truncate with CSS (`text-overflow: ellipsis`). Either way, the full value stays for screen readers and copy, and a tooltip shows it only when it was cut (table-behaviors' `truncation()`).
- **Unknown is an em dash; zero is zero.** A value that doesn't exist yet prints "—" in the muted colour with accessible text ("No value"), never 0, "NaN", "null", "undefined" or "N/A". A real zero prints "0", "$0.00" or "0%". `?? 0` before a formatter turns "we don't know" into "nothing", a different fact.
- **The locale chooses the digits; content keeps its own direction.** ar-EG writes Arabic-Indic digits (١٢٬٤٨٠), ar-SA and ar-AE often Latin; take the locale's default unless the user chose otherwise (`-u-nu-latn`). A user-supplied name or file name inside a sentence of another script goes in `<bdi>` (or `unicode-bidi: isolate`) so the punctuation around it stays put. Mirroring the layout itself belongs to i18n-layout.
- **Build formatters once.** Constructing an `Intl.NumberFormat` costs 20–100× a `format()` call, and `toLocaleString(locale, options)` builds a new one every time. Create them per locale and options and reuse them (the runtime caches); in React, memoize the formatter per locale, not per row.
- **Keep the machine value beside the human one.** `<data value="1234567.891">$1.2M</data>`, `<time datetime="2026-12-20T10:00:00Z">2 hours ago</time>`, the raw value in CSV exports and copy. Style parts (a muted currency sign, smaller decimals, a unit) with `formatToParts`, never by splitting a formatted string at "." or ",".

## The look

The CSS file is small: `.df-num` sets tabular figures, `text-align: end` and `nowrap`; `.df-kpi` keeps tabular figures and tightens big numbers by 2%; `.df-unit` and the `[data-part]` spans from `paint()` mute a currency sign, unit or compact suffix; `.df-up` and `.df-down` tint a change with the project's `--option-green` and `--destructive`; `.df-empty` mutes the em dash; `[data-truncate]` keeps a name on one line for `fit()`; `.df-id` sets IDs in the project's mono face; `bdi, .df-iso` isolate direction; `.df-sr` is the visually hidden full text. Colours read shadcn-style variables first (`--muted-foreground`, `--option-green`, `--destructive`), then fall back to a neutral foundation.

## Workflow

### 1. Find what is formatted by hand

```bash
node <this-skill>/scripts/check-data-formatting.mjs src
```

It lists plurals glued from strings ("1 items", and `n > 1 ? "s"` that says "0 item"), money printed with `toFixed` or a hard-coded "$", percents built from × 100 and "%", dates and times assembled from `getMonth()` and `getHours()` or month-name arrays, ISO strings cut and shown, `toLocaleString()` and Intl formatters with no locale (a `✗` where the page renders on a server), number cells with no end alignment or tabular figures, byte sizes and durations divided out by hand, text cut with `slice()` and "...", and Intl formatters built inside loops. `✗` is almost certainly a problem; `?` needs a look in context (server logs, English-only products, API formats). `?` findings fold per file; `--all` lists each one. Read every finding before changing anything.

### 2. Write the format sheet

Before touching code, write one line per kind of value the product shows: what it is (a count, money, a ratio, a size, a duration, an instant, a plain date, a name or ID), its unit or currency and where that comes from, its precision on each surface (tile, table, detail, export), what unknown looks like, and an example in English, German and one right-to-left or CJK locale. Most products need ten to fifteen lines. Then one line for the locale: where it comes from, how the server learns it, and the time zone.

### 3. Bring in the runtime

Copy `scripts/data-formatting.js` (and `scripts/data-formatting.css` if you want its hooks) into the project (e.g. `src/lib/`) so it doesn't depend on this skill being installed. It is one ES module with no dependencies (about 24 KB of commented source, 9 KB gzipped). If the project already uses an i18n library (react-intl, next-intl, i18next, vue-i18n, Lingui), keep its message plurals and use its locale for the runtime; the runtime adds the presets, the column alignment, the truncation and the cache.

```js
import { formatter, localize, fitAll } from "./lib/data-formatting.js";

const f = formatter({ locale: user.locale, currency: "USD", timeZone: user.timeZone });
f.money(1234567.891, { compact: true })     // "$1.2M"          de-DE "1,2 Mio. $"   ja-JP "$123万"
f.compact(48213)                            // "48.2K"          de-DE "48.200"       ja-JP "4.8万"
f.delta(0.0823)                             // "+8.2%"          de-DE "+8,2 %"
f.bytes(4404019) · f.duration(84.2)         // "4.4 MB" · "1m 24s"
f.relative("2026-12-20T10:00:00Z")          // "2 hours ago"    de-DE "vor 2 Stunden"
f.plural(rows, { "=0": "No rows", one: "# row", other: "# rows" })
f.list(names, { max: 2, others: n => f.plural(n, { one: "# other", other: "# others" }) })
const { values, unit } = f.column(sizes, "bytes")                       // one unit for the column, in the header

localize(document.body, f);                 // every [data-format="money"][data-value="1234.5"] element
fitAll(document.body);                      // every [data-truncate] cut in the middle to its width, kept up to date
```

```html
<td class="df-num"><data data-format="money" data-value="1234567.891" value="1234567.891"></data></td>
<td><span data-truncate="middle">q4-revenue-by-region-final-v3-approved.csv</span></td>
```

### 4. Wire it in React and on the server

Create the formatter once per locale and share it; render the same text on the server and the client.

```jsx
import { formatter } from "./lib/data-formatting.js";
const FormatContext = createContext(formatter({ locale: "en-US" }));

export function FormatProvider({ locale, timeZone, children }) {             // locale and zone come from the request
  const f = useMemo(() => formatter({ locale, timeZone, currency: "USD" }), [locale, timeZone]);
  return <FormatContext.Provider value={f}>{children}</FormatContext.Provider>;
}
export const useFormat = () => useContext(FormatContext);

function RevenueTile({ amount }) {
  const f = useFormat();
  return <data value={amount} title={f.exact(amount, "money")} className="df-kpi">{f.money(amount, { compact: true })}</data>;
}
```

- **Next.js, Remix, SvelteKit, Nuxt:** read the locale on the server (cookie, user setting, `Accept-Language`), set `<html lang>`, pass the locale and time zone to the provider, and never format in a client component with a different default. Relative times rendered on the server use the server's `now`; date-craft's `relative(root)` corrects them after hydration without a mismatch.
- **React Server Components:** a formatter is a plain object; build it in the server component and pass formatted strings, or pass the locale and build it again on the client.
- **Vue and Svelte:** provide the formatter with `provide` / `setContext` and read it in components.
- **Charts:** pass `f.compact` as the axis tick formatter and `f.number` with fixed digits for tooltips; every tick of one axis gets the same number of decimals.

### 5. Verify

- **Locales.** Switch the formatter to de-DE, ja-JP, ar-EG and en-IN and read every screen: no "$" before a German number, no English unit letters next to Japanese, Arabic-Indic digits in ar-EG, lakh grouping in en-IN, nothing assembled from pieces in the wrong order.
- **Counts.** Render each count message with 0, 1, 2, 5, 11, 21 and 101: English never says "1 items" or "0 item", zero has its own message, and in ar-EG all six forms appear.
- **Edges.** Feed every formatter null, undefined, NaN, 0, -0.0001, 999,950, 1e15 and a negative amount: unknown shows "—", zero shows zero, nothing says "-0%", "NaN" or "1000K" (999,950 compacts to "1M").
- **Precision.** Tiles show three significant digits at most with the exact value in a title; a table column has one number of decimals; 0.0004 reads "<0.1%"; progress at 99.96% reads 99.9%.
- **Tables.** Every numeric column is end-aligned in tabular figures, header included; in RTL the numbers move to the left edge.
- **Truncation.** Resize a file list narrower and wider: names cut in the middle with the extension whole, re-fit on resize, and the full name is read by a screen reader and copied on copy.
- **Server and client.** Load a server-rendered page with the browser in another language: no hydration warning, no text changing after load.
- **Run the checker again** and report what is fixed and what is left as `?` on purpose.

State what you could not check (a native speaker's review of the messages, Safari's Intl, a screen reader reading compact numbers), rather than implying it was.

## Edge cases

- **Big and exact numbers.** Beyond `Number.MAX_SAFE_INTEGER` (and for money you must not round), pass a decimal string or a BigInt: `Intl.NumberFormat#format` formats "12345678901234567890.12" exactly (Chrome 106, Safari 15.4, Firefox 116). Never `parseFloat` a money string to display it.
- **Compact rounding up a unit.** 999,950 becomes "1M", not "1000K"; Intl handles it, a hand-written divider doesn't. 0.9995 GB bytes become "1 GB" the same way.
- **Negative and accounting.** Intl writes the locale's minus; finance can use `currencySign: "accounting"` for parentheses. Never prefix "-" to a formatted string, which gives "-$5" in some locales and "$-5" in others.
- **Several currencies on one screen.** Show the code or "US$" style symbols (`currencyDisplay: "symbol"` outside the currency's home locale, or `"code"`), and never total amounts in different currencies without converting them first and saying so.
- **Units that differ by region.** Fahrenheit, miles and pounds are a user preference stored with the account, not a property of the locale tag; convert the value, then format it with the matching unit.
- **Phone numbers, card numbers, IBANs.** Not Intl's job: format them with a library that knows the national rules (libphonenumber), and mask them in inputs with input-craft.
- **Sorting formatted values.** Sort by the raw value, never the string ("$1.2M" < "$900K" alphabetically); compare names with `Intl.Collator(locale, { numeric: true })` so "file 10" follows "file 9".
- **Search and copy.** People search for "1234" and paste "1,234.50" or "1.234,50": normalise digits and separators in the search index, and copy the raw value (or both).
- **Old engines.** `roundingPriority` (Chrome 106, Safari 15.4, Firefox 116) falls back to significant digits only; `Intl.DurationFormat` (Chrome 129, Safari 16.4, Firefox 136) falls back to joined units; `formatRange` falls back to two values and an en dash; Node needs full ICU (the default since Node 13; check `Intl.NumberFormat.supportedLocalesOf(["ja"])` in slim Docker images).

## Runtime reference

```
formatter({ locale, currency: "USD", timeZone, now, empty: "—" }) → f       one per locale; every Intl object is cached
  f.number(v, { digits })        1,234,567.89               f.integer(v)             12,480
  f.compact(v)                   48.2K · 1.2M (3 sig, ≤1 decimal)
  f.money(v, currency?, { compact, accounting, digits })     $1,234,567.89 · $1.2M · ($1,234.50)
  f.percent(ratio, { digits, atLeast })                      12.3% · <0.1%
  f.delta(ratio)                 +8.2% · -3.1% · 0%         f.unit(v, "kilometer-per-hour")   88 km/h
  f.bytes(n, { binary, unit })   4.4 MB · 512 bytes · 5 GiB
  f.duration(s | { hours, minutes, seconds }, { style: "narrow" | "short" | "long" | "clock", units: 2 })   1m 24s · 1:24
  f.date(d, "date" | "long" | "time" | "datetime" | "month" | "weekday" | options, { year: "auto" | "always" | "never" })
  f.time(d) · f.dateTime(d)      10:00 AM · Dec 20, 10:00 AM
  f.relative(d, { absoluteAfter: 7, style })                 now · 24 minutes ago · yesterday · Dec 10
  f.range(a, b, "date" | "number" | "money" | "percent" | "compact", { preset, compact })   Dec 14 – 20, 2026 · 3–5
  f.list(items, { max, type, style, others(n) })             Ada, Noah, and 3 others
  f.plural(n, { "=0", zero, one, two, few, many, other })    "#" is n in the locale's digits
  f.ordinal(n, forms?)           22nd (English forms by default)
  f.column(values, "number" | "money" | "percent" | "bytes", { maxDigits }) → { values, digits | unit }
  f.parts(kind, v, …) → formatToParts                        f.exact(v, kind) → the full value for titles
truncateMiddle(text, max, { keepExtension, tail: 0.4 })      q4-revenue-by…approved.csv (graphemes, word boundaries)
truncateId(id, { head: 4, tail: 4 })                         inv_8f3a…c91e
fit(el, { mode: "middle" | "end", text }) → cut?             measured with the element's font; full text kept for screen readers
fitAll(root, { selector: "[data-truncate]" }) → { refresh, destroy }    re-fits on resize
localize(root, f)                                            [data-format][data-value] → text (+ title for compact and relative)
paint(el, parts)                                             spans with data-part="currency" | "unit" | "compact" | "fraction" …
pageLocale(fallback)                                         <html lang>, then navigator.language
constants   EMPTY "—" · PRESET (compact, percent, bytes, date presets) · RELATIVE { now: 45, minute: 2700, hour: 79200 } (seconds)
CSS hooks   .df-num .df-kpi .df-unit .df-up .df-down .df-empty .df-id .df-iso .df-sr [data-truncate] [data-cut] [data-part]
            --df-muted --df-up --df-down --df-mono
```

## Checker reference

```
node scripts/check-data-formatting.mjs [dirs…] [options]
  --only <rules>   comma separated: plural, money, percent, dates, no-locale, numbers-left, units,
                   truncate, rebuilt
  --json           machine-readable output
  --check          exit 1 when there are ✗ findings (CI, pre-commit)
  --all            list every ? finding instead of folding them per file
```

It reads JS/TS, JSX/TSX, Vue, Svelte, Astro and HTML, skips `node_modules`, build folders, dot-folders, tests, fixtures, stories, scripts, migrations, locale files and minified bundles, and ignores comments. Project facts are per package: a Next.js, Remix, Nuxt, SvelteKit or Astro dependency makes a locale-less formatter a `✗` outside `"use client"` files; an i18n library (react-intl, next-intl, i18next, vue-i18n, Lingui, Paraglide…) makes an English-only plural a `✗`. Glued plurals and cut strings in server code are `?` unless the line is UI copy (a toast, a title, a message), and log lines and thrown errors are skipped. It knows `$${…}` from a GraphQL variable by the name inside it, and percents used as CSS widths and offsets from percents shown as text. It is a regex heuristic, not a parser: it can't see a formatter applied by a parent component or a design-system cell that aligns numbers from column metadata, and it can't tell a string shown to people from one sent to an API. Confirm each finding in context.
