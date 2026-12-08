---
name: site-delta
description: "Delta site guide: cash fares, SkyMiles awards, or booking a picked flight, not check-in or changes."
---

# Site guide: Delta

Read this before you dispatch a computerUse subagent to this site. Follow the Fastest path, fill in every URL you know, then paste the Dispatch snippet into the Task text as written. The subagent does not read skills, so every rule it needs is in the snippet, including the ground rules at its end. Secrets never go in the Task text. They come through `RequestUserForm`.

Jobs in this file: Delta flight search; Delta award search; Delta booking a picked flight.

Akamai fronts delta.com, and its bot check refuses Find Flights when the booking form has had no typing or clicking: a form filled from URL parameters and submitted with no input is refused, often with HTTP 444 or Access Denied. The block comes on the way to results; the form page and the checkout pages load. On any delta.com task, enter a trip through the site's form and never put it in a URL. This file has no check-in or change job.

## Delta flight search

### When to use

A read-only check of Delta's cash fares runs without this section: read Delta's rows with the `site-google-flights` skill. Dispatch this section only when the user asks for delta.com itself or for a fare column Google Flights does not show. The parent needs origin and destination IATA codes, dates, and the count of seated travelers. The user gets each outbound flight's times, duration, stops, flight numbers, and the price in each fare column. Awards have their own section below.

### Fastest path

Results load on a session-bound `/flightsearch/search-results` URL.

The search takes the count of every traveler with a seat, children and infants in a seat included; seniors count as adults. Children's ages and lap infants go on the passenger page.

### Dispatch snippet

```
Read delta.com's cash fares for <ORIGIN> to <DEST>, <One way|Round trip>, departing <YYYY-MM-DD>, returning <YYYY-MM-DD or none>, for <SEATED TRAVELERS> passengers.
delta.com's bot check refuses Find Flights when its form has had no typing or clicking, so do not put the trip in a URL. Open https://www.delta.com/flightsearch/book-a-flight, let the form finish loading, enter the trip through its controls, leave flexible dates off unless a date grid is asked for, and press Find Flights once. Dismiss a cookie banner, or a SkyMiles prompt that lets you continue without signing in. Name in your report anything the form would not take.
When flight rows with prices show, read each outbound row: depart and arrive times (+1 = next day), duration, stops with connecting airports, flight numbers, and the price in every fare column, named as the page header names them. A sold-out or missing cell is not available.
If the page says no flights match, report an empty result. If the grid stays empty, report empty_grid with the URL and stop.
Return a table sorted by price, the page URL, and one screenshot path. Read only: never click a fare, and press Continue only once, on a flexible dates calendar, to open the requested date's flights.
If you see Access Denied, an HTTP error page, a captcha, a sign-in that cannot be skipped, a password, 2FA, or payment wall, stop and report the URL.
Site guide ground rules. If a page asks you to sign in, enter a 2FA code, solve a captcha, or pay, stop there and report its URL and what it asks for: the agent that sent you handles those with the user. Report as soon as a stop rule is met, one line per item, only the fields asked for, no page dumps.
```

### Read the result

On the routes checked, the columns were Main, Comfort, First, and Delta One, with Premium Select on routes that have it, and no Basic column by default; other routes may show other columns, so take the names from the header. Prices are per traveler unless the page says total, and round trip cells read "From $X Round Trip". Round trip pages show outbound rows first; return rows render only after an outbound is picked, which this search must not do.

### When blocked

- Tells are an "Access Denied" page with a Reference number, an HTTP 444 error, a captcha, or a results page that never fills.
- After a block or `empty_grid`, do not dispatch again. Read Delta's rows with the `site-google-flights` skill.

## Delta award search

### When to use

The user wants SkyMiles award pricing (miles plus taxes and fees) for a route and date. Google Flights shows cash fares only. Award prices may sit behind a SkyMiles sign-in. This section stops at that wall and reports; do not read award prices off the cash results.

### Fastest path

When the subagent reports `award_signin_required`, the parent decides: a sign-in on the cloud computer by the `sign-in` skill's order (FillVaultLogin, the Secure Form, then Take over) and the same snippet again, or cash fares from Google Flights with a note that award pricing needs the user's sign-in. SkyMiles credentials never go in the Task text.

### Dispatch snippet

```
Read delta.com's award prices in miles for <ORIGIN> to <DEST>, <One way|Round trip>, departing <YYYY-MM-DD>, returning <YYYY-MM-DD or none>, for <SEATED TRAVELERS> passengers.
delta.com's bot check refuses Find Flights when its form has had no typing or clicking, so do not put the trip in a URL. Open https://www.delta.com/flightsearch/book-a-flight, let the form finish loading, choose its miles option, enter the trip through its controls, leave flexible dates off unless a date grid is asked for, and press Find Flights once. Dismiss a cookie banner, or a SkyMiles prompt that lets you continue without signing in. Name in your report anything the form would not take.
If a SkyMiles sign-in that cannot be skipped blocks the page, stop and report award_signin_required with the URL. Do not type a username or password.
When flight rows with miles show, read each outbound row: depart and arrive times (+1 = next day), duration, stops, flight numbers, cabin, miles, and the cash taxes and fees.
If the page says no award seats are available, report award_no_results; if nothing renders, report award_results_unreadable with the URL.
Return a table sorted by miles, the results URL, and one screenshot path. Read only: never click a fare, and press Continue only once, on a flexible dates calendar, to open the requested date's flights.
If you see Access Denied, an HTTP error page, a captcha, password, 2FA, or payment wall, stop and report the URL.
Site guide ground rules. If a page asks you to sign in, enter a 2FA code, solve a captcha, or pay, stop there and report its URL and what it asks for: the agent that sent you handles those with the user. Report as soon as a stop rule is met, one line per item, only the fields asked for, no page dumps.
```

### Read the result

Report miles and cash taxes and fees side by side per cabin, with flight numbers and stops read as in the cash section. If the page rendered only after sign-in, say the prices are for that account.

### When blocked

- `award_signin_required` is a normal outcome for a logged-out cloud computer.
- After a stop code or a block, do not dispatch again; the search runs again only after a signed-in hand-off.
- Same Akamai tells as the cash section.

## Delta booking a picked flight

### When to use

The user picked a Delta flight, from Google Flights or the search section, and none of your tools books it in chat. The parent needs the flight numbers and departure time of each leg, the dates, the fare column, and the count of seated travelers. The search takes only a seated-traveler count, so the parent gives children's ages and adds lap infants on the passenger page. Fill `<CHECKOUT LINK>` with a link to these flights that the user sent only when its host is delta.com or a subdomain of it; otherwise leave the slot as is. Fill `<EXTRAS>` as the `flight-booking` skill's extras step says. The subagent selects those fares and stops at the first page that asks for travelers, a sign-in, or payment. The parent fills that page as the `flight-booking` skill says and resumes the same subagent.

Fill `<GOOGLE FLIGHTS LINK>` with the Google Flights link for these flights from a read of Google Flights when you have one and it is on `www.google.com/travel`; otherwise leave the slot as is, and the subagent skips that way in. Do not build a link for this dispatch.

### Fastest path

The subagent clicks Google Flights' Book with Delta handoff itself, from `<GOOGLE FLIGHTS LINK>`, only when the checkout link is missing or fails, and searches delta.com's own form last. The Book with Delta handoff lands on delta.com's trip summary with those flights, past the search step where most blocks happen.

### Dispatch snippet

```
Goal: on delta.com, reach the first page that asks for traveler details, a sign-in, or payment, with flights <DL flight numbers>, <ORIGIN> to <DEST> on <YYYY-MM-DD> at <HH:MM> (return <RETURN YYYY-MM-DD HH:MM>), selected in the <fare column> fare for <SEATED TRAVELERS> passengers; lap infants wait for the passenger page.
delta.com's bot check refuses Find Flights when its form has had no typing or clicking, so apart from the link in 1, do not open a delta.com URL that carries the trip. Ways in, in order; take the next when one does not put you on delta.com with these flights:
1. <CHECKOUT LINK>, if it is a delta.com link. If it opens neither these flights nor a delta.com search page, also report checkout_link_failed with its URL. On a search form it filled in for you, change a field by hand before you press Find Flights.
2. <GOOGLE FLIGHTS LINK>, if it is a www.google.com/travel link: select these flights, follow Book with Delta, and wait for the delta.com page it opens.
3. The form on https://www.delta.com/flightsearch/book-a-flight, entered through its controls, then the <fare column> price for these flights.
On any way in, dismiss a cookie banner or a SkyMiles prompt you can skip.
If a flight or its fare is missing or sold out, report fare_not_available with the URL and stop.
Extras, before or after the traveler page: add exactly <EXTRAS> and decline every other offer, upgrade, and insurance. If one won't add, report extra_unavailable with the page's reason and continue.
Stop at the first page that asks for traveler details, a sign-in, or payment. Report its URL, the way in you used, the fields it shows, the flights and fares selected, each extra's price, and the total shown, with one screenshot path.
If the total isn't for <SEATED TRAVELERS> seated travelers or a flight differs from the ones above, report the difference and stop. Access Denied, an HTTP error page, a captcha, password, or 2FA prompt on any way in: stop and report the URL.
Site guide ground rules. If a page asks you to sign in, enter a 2FA code, solve a captcha, or pay, stop there and report its URL and what it asks for: the agent that sent you handles those with the user. Report as soon as a stop rule is met, one line per item, only the fields asked for, no page dumps.
```

### When blocked

- Same Akamai tells as the search section.
- After a block, a site error, a stop code, or the user skipping a help request, do not dispatch again. Send the user the link the `flight-booking` skill's stopped-booking step names.

## Working with the subagent

Recipe steps name actions, not tools. A page script, a scroll, or a fill lands on whichever browser tools the subagent holds, and the ground rules of a snippet with a page script say how to run it. A subagent without a page-script tool reads what the snapshot or a shell fetch shows and names that read in its report.

A bot wall on this site is rarer when the user's Mac route is on, since the browser then goes out through their own connection; the terminal never does. If a wall stops the work and the Mac route is off, say once that switching on "Browsing through this Mac" on Atlas's Connectors page on their Mac can help.

Fill in every URL you know before you dispatch. A dispatch that changes something on the site (a cart, a booking, a form) never goes out without its URL. A read-only lookup may start from a name and a place when its section allows it. When the Fastest path is a shell call, run it with a short timeout and never queue a second lookup behind it. A failed call follows the section's own rule for that response (a single retry, a fresh key, or stop and report); when the section has no rule for it, or the call hangs, dispatch the subagent at once. When the section says the call is unreliable from the cloud computer, dispatch in the same round and stop the subagent with `StopSubagent` if the call returns first. A change to a job in flight goes to the same subagent, with `MessageSubagent` while it runs and `Task` with `resume` after it reports. A fresh dispatch spends rounds finding a tab and re-reading the page before it does anything.
