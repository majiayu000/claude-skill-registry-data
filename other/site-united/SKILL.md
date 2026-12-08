---
name: site-united
description: "United site guide: cash fares, awards, or booking a picked flight, not a booked trip, upgrades or check-in."
---

# Site guide: United

Read this before you dispatch a computerUse subagent to this site. Follow the Fastest path, fill in every URL you know, then paste the Dispatch snippet into the Task text as written. The subagent does not read skills, so every rule it needs is in the snippet, including the ground rules at its end. Secrets never go in the Task text. They come through `RequestUserForm`.

Jobs in this file: United Airlines flight search; United award search; United booking a picked flight.

## United Airlines flight search

### When to use

United's own results page is for what Google Flights cannot give: the price under each United fare brand, a flight it doesn't list, or a user who asks for united.com. Plain cash fares and schedules go to the `site-google-flights` skill; this page fails from the cloud computer far more often than Google Flights does. The parent needs origin and destination IATA codes, depart date, return date for round trips, passenger count, and cabin. MileagePlus award searches have their own section below.

### Fastest path

`OpenUrl` the results deep link. It skips the homepage typeahead, date picker, and trip type radio.

```
https://www.united.com/en/us/fsr/choose-flights
  ?f={ORIGIN_IATA}
  &t={DEST_IATA}
  &d={DEPART_YYYY-MM-DD}
  &r={RETURN_YYYY-MM-DD}          # omit for one-way
  &tt={0|1}                        # 0=round-trip (needs r), 1=one-way (omit r)
  &sc=7                            # search-class, keep 7 for cash fares
  &px={PASSENGER_COUNT}            # integer, 1 to 9
  &taxng=1                         # show all-in (taxes included) pricing
  &clm=7                           # cabin: 7=Economy, 6=Premium Economy, 4=Business, 3=First
  &st=bestmatches                  # bestmatches | priceasc | departtime | arrivetime | duration
```

Examples, a round trip and then a one-way search.

```
https://www.united.com/en/us/fsr/choose-flights?f=SFO&t=JFK&d=2027-07-15&r=2027-07-22&tt=0&sc=7&px=1&taxng=1&clm=7&st=bestmatches
https://www.united.com/en/us/fsr/choose-flights?f=SFO&t=JFK&d=2027-07-15&tt=1&sc=7&px=1&taxng=1&clm=7&st=bestmatches
```

`tt=1` runs a one-way search even when `r` is set, and the results then say the fares are for a one-way trip. `tt=0` without `r` stays a round-trip search with an empty return date, so a one-way search needs `tt=1`.

Airports are IATA codes only. City names get coerced to a "no flights" state, so resolve them from a static IATA table first. Dates must be `YYYY-MM-DD`, not in the past, and within United's 11 month window.

### Dispatch snippet

```
Open https://www.united.com/en/us/fsr/choose-flights?f=<ORIGIN>&t=<DEST>&d=<YYYY-MM-DD>&r=<RETURN or omit>&tt=<0 round trip|1 one way>&sc=7&px=<ADULTS>&taxng=1&clm=<7 economy|6 premium|4 business|3 first>&st=priceasc
Goal: <WHAT TO READ, such as every outbound flight, or flight UA nnn>. For each flight report depart and arrive times (+1d = next day), stops, flight numbers, and the all-in USD price under each fare brand shown. A * on a price marks a saver or mixed-cabin fare; say so.
Page facts: flight cards fill in after the page loads, so wait for cards or a no-flights message. The header shows the route, dates, and trip type the page applied; if they differ from the link, report what it shows and stop. A round trip lists outbound flights only.
Read only: a cabin's price tile shows only its cheapest fare, so to report fare brand prices expand it on each flight you report; when many are asked for, expand the cheapest few and say which. Never press a fare's Select or Continue. If an error banner shows in place of the flight cards, or a captcha, an access-denied page, or a sign-in, 2FA, or payment page appears, stop and report the URL and what the page says.
Site guide ground rules. If a page asks you to sign in, enter a 2FA code, solve a captcha, or pay, stop there and report its URL and what it asks for: the agent that sent you handles those with the user. Report as soon as a stop rule is met, one line per item, only the fields asked for, no page dumps.
```

### Read the result

Round trip pages render outbound cards only. Return cards render after selecting an outbound, which this skill must not click. For return leg pricing run a second one way search with `f` and `t` swapped and `d=<return date>`.

### When blocked

- This page often shows an error banner in place of the flight cards. A captcha, a "verify you are a human" page, or an Akamai 403 is a wall.
- After an error banner or a wall the parent does not dispatch the deep link again. When Google Flights has not been tried for the route, use it; otherwise tell the user United's page could not be read and give what it showed.
- The edge resets curl on every united.com path, so the browser is the only way in.
- If the page asks for a password, 2FA code, captcha, or payment, stop. Do not solve or bypass. Report which wall appeared and the URL it was on.

## United award search

### When to use

The user wants MileagePlus award pricing (miles plus a cash copay) for a route and date. The subagent searches from the home page's own form with the miles option, not the fsr cash page, and award prices may sit behind a MileagePlus sign-in.

### Fastest path

Start at the home page; the award results path fails from the cloud computer. Expect a MileagePlus sign-in wall or the results after the search. On the wall the subagent reports that sign-in is required and the parent decides: a sign-in on the cloud computer by the `sign-in` skill's order (FillVaultLogin, the Secure Form, then Take over) and the same steps again, or cash fares with a note that award pricing needs the user's sign-in. MileagePlus credentials never go in the Task text.

### Dispatch snippet

```
Open https://www.united.com/en/us
Goal: MileagePlus award prices for <ORIGIN> to <DEST>, departing <YYYY-MM-DD>, returning <YYYY-MM-DD or none>, for <ADULTS> adults. For each outbound flight report depart and arrive times (+1d = next day), stops, flight numbers, cabin, miles, and the cash copay, and note a saver or waitlist mark.
In the home page's search form, choose the miles option, enter the trip, and search once. If sign-in is required before any award price shows, report that with the URL and stop; never type a username or password.
Read only: never press Select or Continue. If no award seats show, say so. On a captcha, an access-denied page, or a 2FA or payment page, stop and report the URL.
Site guide ground rules. If a page asks you to sign in, enter a 2FA code, solve a captcha, or pay, stop there and report its URL and what it asks for: the agent that sent you handles those with the user. Report as soon as a stop rule is met, one line per item, only the fields asked for, no page dumps.
```

### Read the result

Report miles and cash copay side by side per cabin. If the page rendered only after sign-in, say the prices are for that account.

### When blocked

- Do not re-dispatch the same URL.
- Same tells and rules as the cash section. If the page asks for a password, 2FA code, captcha, or payment, stop. Do not solve or bypass. Report which wall appeared and the URL it was on.

## United booking a picked flight

### When to use

The user picked a United flight, from Google Flights or the cash section, and none of your tools books it in chat. The parent needs each leg's departure time and its flight numbers when the pick shows them, the dates, the fare brand, the cabin, the adult count, and each child's or lap infant's age. Children and lap infants are not URL params, so the subagent adds them in the traveler selector on the results page. Fill `<CHECKOUT LINK>` with a link to these flights that the user sent only when its host is united.com or a subdomain of it; otherwise leave the slot as is. Fill `<EXTRAS>` as the `flight-booking` skill's extras step says. The subagent selects those fares and stops at the first page that asks for travelers, a sign-in, or payment. The parent fills that page as the `flight-booking` skill says and resumes the same subagent.

### Fastest path

Start from `<CHECKOUT LINK>` when it is filled in; it should open on those exact flights. When it is not, or it opens neither the trip nor the search, start from the search link. There is no link past the results, so selecting the flight and fare takes clicks.

### Dispatch snippet

```
Goal: select United flights <UA flight numbers> departing <HH:MM> on <dates> in the <fare brand> fare for <ADULTS> adults, <CHILDREN> children, and <LAP INFANTS> lap infants, and stop before any traveler's name or contact details are entered. Match a flight by its numbers, or by departure time when none are given.
Start at <CHECKOUT LINK> when it is a united.com link. If it opens neither that trip nor a united.com search, report checkout_link_failed with its URL and start here: https://www.united.com/en/us/fsr/choose-flights?f=<ORIGIN>&t=<DEST>&d=<YYYY-MM-DD>&r=<RETURN or omit>&tt=<0 round trip|1 one way>&sc=7&px=<ADULTS>&taxng=1&clm=<7 economy|6 premium|4 business|3 first>&st=departtime
Page facts: the link carries adults only, so children and lap infants are added with their ages in the traveler selector on the results page. Each flight card has one price per fare brand. Return flights show after the outbound is selected.
If the flight or fare is not offered, or the travelers cannot be set, report what the page shows and stop.
Extras, before or after the traveler page: add exactly <EXTRAS> and decline every other offer, upgrade, and insurance. If one won't add, report extra_unavailable with the page's reason and continue.
Stop at the first page that asks for traveler details, a sign-in, or payment. Report its URL, the fields it shows, the flights and fares selected, each extra's price, and the total shown.
If the total isn't for <ADULTS + CHILDREN> seated travelers or a flight differs from the ones above, report the difference and stop. On a captcha, an access-denied page, or a password or 2FA prompt, stop and report the URL.
Site guide ground rules. If a page asks you to sign in, enter a 2FA code, solve a captcha, or pay, stop there and report its URL and what it asks for: the agent that sent you handles those with the user. Report as soon as a stop rule is met, one line per item, only the fields asked for, no page dumps.
```

### When blocked

- Same error banner and walls as the cash section.
- After a block, a site error, a stop code, or the user skipping a help request, do not dispatch again. Send the user the link the `flight-booking` skill's stopped-booking step names.
- If the page asks for a password, 2FA code, captcha, or payment, stop. Do not solve or bypass. Report which wall appeared and the URL it was on.

## Working with the subagent

Recipe steps name actions, not tools. A page script, a scroll, or a fill lands on whichever browser tools the subagent holds, and the ground rules of a snippet with a page script say how to run it. A subagent without a page-script tool reads what the snapshot or a shell fetch shows and names that read in its report.

A bot wall on this site is rarer when the user's Mac route is on, since the browser then goes out through their own connection; the terminal never does. If a wall stops the work and the Mac route is off, say once that switching on "Browsing through this Mac" on Atlas's Connectors page on their Mac can help.

Fill in every URL you know before you dispatch. A dispatch that changes something on the site (a cart, a booking, a form) never goes out without its URL. A read-only lookup may start from a name and a place when its section allows it. When the Fastest path is a shell call, run it with a short timeout and never queue a second lookup behind it. A failed call follows the section's own rule for that response (a single retry, a fresh key, or stop and report); when the section has no rule for it, or the call hangs, dispatch the subagent at once. When the section says the call is unreliable from the cloud computer, dispatch in the same round and stop the subagent with `StopSubagent` if the call returns first. A change to a job in flight goes to the same subagent, with `MessageSubagent` while it runs and `Task` with `resume` after it reports. A fresh dispatch spends rounds finding a tab and re-reading the page before it does anything.
