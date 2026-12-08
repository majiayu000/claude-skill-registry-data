---
name: site-alaska
description: "Alaska site guide: Alaska or Hawaiian fares, or booking a picked flight."
---

# Site guide: Alaska

Read this before you dispatch a computerUse subagent to this site. Follow the Fastest path, fill in every URL you know, then paste the Dispatch snippet into the Task text as written. The subagent does not read skills, so every rule it needs is in the snippet, including the ground rules at its end. Secrets never go in the Task text. They come through `RequestUserForm`.

Jobs in this file: Alaska Airlines flight search; Alaska booking a picked flight.

## Alaska Airlines flight search

### When to use

The user wants Alaska or Hawaiian cash fares and schedules for a route and date. Hawaiian flights are sold on alaskaair.com since the two airlines combined their reservations. The parent needs origin and destination IATA codes, dates, adult, child, and lap infant counts, and cabin. The user gets each outbound flight's times, duration, stops, flight numbers, and the Saver, Main, Premium, and First prices. Multi-carrier fare shopping belongs in the `site-google-flights` skill.

### Fastest path

`OpenUrl` the results deep link. It skips the home page form, and the page keeps the deep link as its URL, so it can be shared.

```
https://www.alaskaair.com/search/results
  ?O={ORIGIN_IATA}
  &D={DEST_IATA}
  &OD={DEPART_YYYY-MM-DD}
  &OT=Anytime
  &DD={RETURN_YYYY-MM-DD}              # round trip only
  &DT=Anytime                          # round trip only
  &RT={true|false}                     # true = round trip
  &A={ADULTS}                          # seniors count as adults
  &C={CHILDREN}
  &L={LAP_INFANTS}
  &UPG=none
  &ShoppingMethod=onlineprice          # cash; onlineaward is miles
```

If the page shows other dates or counts, fix them in the search form once. There is no cabin parameter; the cabin is a fare column.

### Dispatch snippet

```
Open https://www.alaskaair.com/search/results?O=<ORIGIN>&D=<DEST>&OD=<YYYY-MM-DD>&OT=Anytime&DD=<RETURN or omit>&DT=Anytime&RT=<true round trip|false one way>&A=<ADULTS>&C=<CHILDREN>&L=<LAP INFANTS>&UPG=none&ShoppingMethod=onlineprice
Wait 4 s, then snapshot. Check the page shows <ORIGIN>, <DEST>, the dates, and the passenger counts. If a field differs, fix it in the search form once and search once.
Wait until flight rows with prices appear (up to 10 s), then snapshot. The fare columns are Saver, Main, Premium, First; read the order off the page header.
For each outbound row read depart and arrive times (+1 = next day), duration, stops with connecting airports, flight numbers (AS nnnn, Hawaiian-operated flights included), and the price in each column. A sold-out or missing cell is not available.
If the page says no flights match, report an empty result. If the grid stays empty after the wait, report empty_grid with the URL and stop.
Return a table sorted by price plus the page URL and one screenshot path. Read only. Never click a fare or Continue.
If you see Access Denied, a Client Challenge, a captcha, sign-in or password, 2FA, or payment wall, stop and report the URL.
Site guide ground rules. If a page asks you to sign in, enter a 2FA code, solve a captcha, or pay, stop there and report its URL and what it asks for: the agent that sent you handles those with the user. Report as soon as a stop rule is met, one line per item, only the fields asked for, no page dumps.
```

### Read the result

Saver is the basic fare, Main is standard economy, Premium is extra legroom, and First is the front cabin, Hawaiian routes included. Hawaiian-operated flights, inter-island ones too, carry AS flight numbers. One-way prices are per passenger; round trip prices are the round-trip fare per passenger. Round trip pages show outbound rows first; return rows render only after an outbound is picked, which this search must not do.

### When blocked

- alaskaair.com runs a client challenge. A browser that exposes automation gets a "Client Challenge" page that says "Enter the characters seen in the image". That was a live check from a residential connection, not yet from a cloud computer. Other tells are Access Denied or a results page that never fills.
- After a block or `empty_grid`, do not dispatch the deep link again. Hand the route to the `site-google-flights` skill and read Alaska's rows there.
- If the page asks for a password, 2FA code, captcha, or payment, stop. Do not solve or bypass. Report which wall appeared and the URL it was on.

## Alaska booking a picked flight

### When to use

The user picked an Alaska flight, from Google Flights or the search section, and none of your tools books it in chat. The parent needs the flight numbers and departure time of each leg, the dates, the fare column, the adult, child, and lap infant counts, and each child's and lap infant's age. The search link carries the child and lap infant counts, and the parent gives their ages on the guest page. Fill `<CHECKOUT LINK>` with a link to these flights that the user sent only when its host is alaskaair.com or a subdomain of it; otherwise leave the slot as is. Fill `<EXTRAS>` as the `flight-booking` skill's extras step says. The subagent selects those fares and stops at the first page that asks for travelers, a sign-in, or payment. The parent fills that page as the `flight-booking` skill says and resumes the same subagent.

### Fastest path

Start from `<CHECKOUT LINK>` when it is filled in; it should open on those exact flights. When it is not filled in, or opens neither a trip summary nor the search page, start from the search section's deep link with the same route, dates, trip type, and passenger counts. There is no deep link past the results, so selecting the flight and fare takes clicks.

### Dispatch snippet

```
If <CHECKOUT LINK> is an alaskaair.com link, open it and dismiss any cookie banner. On a trip summary with flights <AS flight numbers> and the <fare column> fare already selected, go to the summary-page line below. On an alaskaair.com search form or results, stay there and skip the Open line. On anything else, also report checkout_link_failed with its URL.
Open https://www.alaskaair.com/search/results?O=<ORIGIN>&D=<DEST>&OD=<YYYY-MM-DD>&OT=Anytime&DD=<RETURN or omit>&DT=Anytime&RT=<true round trip|false one way>&A=<ADULTS>&C=<CHILDREN>&L=<LAP INFANTS>&UPG=none&ShoppingMethod=onlineprice
Wait 4 s, then snapshot. Check the route, dates, and the <ADULTS> adult, <CHILDREN> child, and <LAP INFANTS> lap infant counts. If one differs, fix it in the search form once and search once; if it won't take the children or lap infants, report children_not_set with the URL and stop. Wait for flight rows (up to 10 s).
If the outbound row for <AS flight numbers> at <HH:MM> is missing or its <fare column> cell is sold out, report fare_not_available with the URL and stop.
Click that price and confirm the selection. For a round trip, pick the return row for <AS flight numbers> the same way.
Continue past each summary page.
Extras, before or after the traveler page: add exactly <EXTRAS> and decline every other offer, upgrade, and insurance. If one won't add, report extra_unavailable with the page's reason and continue.
Stop at the first page that asks for traveler details, a sign-in, or payment. Report its URL, the fields it shows, the flights and fares selected, each extra's price, and the total shown, with one screenshot path.
If the total isn't for <ADULTS + CHILDREN> seated travelers or a flight differs from the ones above, report the difference and stop. If you see Access Denied, a Client Challenge, a captcha, password, or 2FA prompt, stop and report the URL.
Site guide ground rules. If a page asks you to sign in, enter a 2FA code, solve a captcha, or pay, stop there and report its URL and what it asks for: the agent that sent you handles those with the user. Report as soon as a stop rule is met, one line per item, only the fields asked for, no page dumps.
```

### When blocked

- Same tells as the search section.
- After a block, a site error, a stop code, or the user skipping a help request, do not dispatch again. Send the user the link the `flight-booking` skill's stopped-booking step names.
- If the page asks for a password, 2FA code, captcha, or payment, stop. Do not solve or bypass. Report which wall appeared and the URL it was on.

## Working with the subagent

Recipe steps name actions, not tools. A page script, a scroll, or a fill lands on whichever browser tools the subagent holds, and the ground rules of a snippet with a page script say how to run it. A subagent without a page-script tool reads what the snapshot or a shell fetch shows and names that read in its report.

A bot wall on this site is rarer when the user's Mac route is on, since the browser then goes out through their own connection; the terminal never does. If a wall stops the work and the Mac route is off, say once that switching on "Browsing through this Mac" on Atlas's Connectors page on their Mac can help.

Fill in every URL you know before you dispatch. A dispatch that changes something on the site (a cart, a booking, a form) never goes out without its URL. A read-only lookup may start from a name and a place when its section allows it. When the Fastest path is a shell call, run it with a short timeout and never queue a second lookup behind it. A failed call follows the section's own rule for that response (a single retry, a fresh key, or stop and report); when the section has no rule for it, or the call hangs, dispatch the subagent at once. When the section says the call is unreliable from the cloud computer, dispatch in the same round and stop the subagent with `StopSubagent` if the call returns first. A change to a job in flight goes to the same subagent, with `MessageSubagent` while it runs and `Task` with `resume` after it reports. A fresh dispatch spends rounds finding a tab and re-reading the page before it does anything.
