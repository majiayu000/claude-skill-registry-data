---
name: add-booking
description: "Add a booking page to the founder's OpenPolsia company: free times from their weekly hours (minus busy times from their own calendar), a booking form, calendar invites, a cancel link, and paid bookings through Stripe Checkout. Use when the founder sells their time (calls, consultations, lessons, sessions, appointments), wants people to book or pay for a time, or asks for a booking page or a calendar."
---

# Add booking

You are the founder's own Claude, working through the OpenPolsia connector. Here you give a service business a booking page: the app "book", from a tested template in this skill. template.md (config.js, openpolsia.json, page.js), template-server.md (index.js) and template-lib.md (lib.js) are its five files. Copy them exactly; change config.js, and the texts in page.js when the site isn't in English. Don't rewrite the rest: it keeps each time booked once (checked and saved in one database transaction), holds a paid time while the visitor pays and frees it when the payment expires.

Rules:

- Ask before you build, and show the founder the preview before anything goes live.
- Only the founder's facts: hours, price, place, cancel and refund policy. No made-up reviews, client counts or guarantees; never promise a refund the founder didn't state.
- The booking app sends email, so it needs a saved card with a monthly top-up or auto-recharge (`whoami` autoCharge shows it). Without one, `deployApp` answers with paywall: ask the founder once to add one, as that answer says; until then, a mailto: link to the company address is the booking button.

## 1. The facts

Ask in one message, with the template's defaults as suggestions: what is booked (name, length, what happens), where (video link, address or phone), the weekly hours and time zone, the free time between bookings, the shortest notice, how far ahead, free or paid (amount and currency), until when visitors may cancel and what happens to the money then, and the founder's email address (a copy of every booking; the organizer of the invites).

## 2. Build and test

1. Write the five files to apps/book/ (`writeFile` each, or `uploadLink` and your shell) and fill in config.js; its `brand` is the company's "Brand" document's line (colors, font, logo). No "Brand" document yet: write it first from the company's own website (its real colors, font and logo address) or ask the founder (start-my-business skill, "Every app in the company's brand"). Free bookings: `price: null`, and take "stripe" out of openpolsia.json. Paid: `price: { amount: 5000, currency: "eur" }` (cents), keep "stripe".
2. Email: add "email": true to openpolsia.json, so the app gets env.RESEND_KEY and sends the confirmation with the invite attached (.ics), the cancellation, a reminder the day before and a copy to the founder. The preview emails real addresses too (an example.com one is logged, not sent); `appLogs emails` env preview shows them. Without "email" bookings work the same: the booking's own page has the invite (.ics) and an "Add to Google Calendar" button.
3. `deployApp` "book". `testApp` "/" and "/api/slots" (the free times). `testAppWrite` POST /book with contentType application/x-www-form-urlencoded and body `start=<a time from /api/slots>&name=Test&email=test%40example.com`: a 303 to the booking's page (free) or to checkout.stripe.com (paid). The same time again answers 409. `appLogs` when something fails.
4. Paid: pay once in the preview with card 4242 4242 4242 4242, or after a test POST /book send `testAppWrite` with type checkout.session.completed. `queryAppDb` (below) shows the booking "confirmed".
5. Show the founder the preview. With their yes: `promoteApp` "book", and a "Book a call" button on the website to the live address (apps/site; deploy, test, promote with their yes).

Paid bookings take real money only once `stripeStatus` says live payments are ready; until then the live checkout fails with a clear error. If they aren't ready, follow the launch skill (`setupPayments`) first, or start free.

## Busy times from the founder's calendar

Optional: times in their own calendar aren't offered. It needs the calendar's secret iCal address (Google Calendar: the calendar's settings, "Secret address in iCal format"; Outlook: publish the calendar, the ICS link; Apple: a public link of a shared calendar). It's a key: get it with `uploadSecretLink` named BUSY_ICAL_URL, never in chat; its `instructions` say where their calendar shows the address. Then add "secrets": ["BUSY_ICAL_URL"] to openpolsia.json, deploy, and check /api/slots again. The app reads it every 10 minutes; `appLogs` says "busy times not read" when the address doesn't work.

## A video room per booking

Optional, once the meet app is live (the add-meetings skill): in config.js `meet: { url: "<the meet app's live address>" }`, and "meet": true in openpolsia.json. Each confirmed booking gets its own meeting: its link (<address>/r/<meeting id>) is in the invite, the emails and the booking's page, and the visitor waits until the founder, signed in to the meet app, lets them in. Set `location` to "Video call (the link is in your invite)". A preview booking makes a preview meeting, which only the meet app's preview opens: point `url` at that preview address to try it, and at the live address before `promoteApp`. When a room can't be made the booking stands without one (`appLogs`: "no room for booking").

## The founder's calendar

Every confirmed booking also lands in the founder's calendar through a private feed: `queryAppDb` env production, `SELECT value FROM meta WHERE key = 'feed_token'`, and the address is <live address>/calendar/<value>.ics. They subscribe once (Google Calendar: Other calendars, From URL; Apple Calendar: New Calendar Subscription). Give it only to the founder.

## Bookings

`queryAppDb` (env production):

```sql
SELECT name, email, datetime(start_ms / 1000, 'unixepoch') AS start_utc, status, amount, currency, note, ref FROM booking ORDER BY start_ms DESC LIMIT 50
```

ref: the ?ref= of the link the visitor came by (an outreach email's link carries the lead's ref: the grow skill's sales pipeline). Status: confirmed; held (paying, at most 32 minutes); processing (a bank payment on its way); expired (not paid in time); cancelled; conflict (paid after the time was taken: tell the founder, who offers another time or a refund). Nothing is refunded by itself: when the founder's policy or their word says so, `stripeRead` /v1/checkout/sessions/<session_id> gives the payment_intent, and `stripeWrite` POST /v1/refunds refunds it (live, it waits for the founder's confirm). A booking's own page, with its cancel button, is <address>/booking/<id>?t=<token> (both in the table).

To change the hours, price or texts later: edit config.js or page.js, `deployApp`, `testApp`, and `promoteApp` with the founder's yes. The bookings stay.
