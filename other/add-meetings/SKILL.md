---
name: add-meetings
description: "Add video calls to the founder's OpenPolsia company: a call room at /meet on their own domain, a waiting room where the founder lets guests in, recording only when the founder turns it on (everyone sees it and can stop it), and notes with a follow-up draft after a recorded call. Use when the founder wants to meet clients or leads by video, asks for a meeting link, a call room or a Zoom or Google Meet of their own, or wants a room for each booking."
---

# Add meetings

You are the founder's own Claude, working through the OpenPolsia connector. Here you give the company a video call room: the app "meet", from a tested template in this skill. template.md (config.js, openpolsia.json, page.js) and template-server.md (index.js) are its four files. Copy them exactly; change config.js, and the texts in page.js when the site isn't in English. Don't rewrite the rest: it keeps hosts and guests apart, signs each join, and lets only a recording be transcribed.

Rules:

- Ask before you build, and show the founder the preview before anything goes live.
- The pages follow the company's "Brand" document (colors, font, logo): in config.js `brand` where it has one, else as CSS variables; none yet: write it first (start-my-business skill, "Every app in the company's brand").
- Only the founder's facts: the room's name, the hosts' addresses. Don't promise guests anything the founder didn't say.
- Recording stays off until a host turns it on, and runs only while someone else is in the call: pressed alone it waits, and it stops when one person is left (and goes on when someone is back). While it records, everyone sees "This call is being recorded" and anyone in the call can stop it. Never change that, and never make a meeting that records from the start.
- Video calls need a saved card with a monthly top-up or auto-recharge (`whoami` autoCharge shows it). Without one, `deployApp` answers with paywall: ask the founder once to add one, as that answer says.

## 1. The facts

Ask in one message, with defaults: the room's name ("Call with <business>"), who hosts (the founder's address from `whoami`; colleagues too?), and whether the website gets /meet.

## 2. Build and test

1. Write the four files to apps/meet/ (`writeFile` each, or `uploadLink` and your shell) and fill in config.js: `business`, `title`, `hosts` (lowercase addresses).
2. `deployApp` "meet". `testApp` "/" (the join form). `testAppWrite` POST /api/join with contentType application/json and body `{"name":"Test"}`: a 200 with a token (a guest, who would wait in the waiting room). `appLogs` when something fails.
3. Give the founder the preview address. They sign in as host there ("Host? Sign in": Google, Microsoft or an email link; `appLogs emails` env preview shows the link), join, open the same address on their phone as a guest, let the guest in, try Record and Stop (Record before the guest is in waits for them). A preview call holds 3 people.
4. With their yes: `promoteApp` "meet". It answers with the live address: that is the room.

## /meet on the website

A page in the website that sends visitors on to the room, keeping the query (/meet?r=<meeting id> opens that meeting). Write it to apps/site/meet/index.html with the live address in the three places, then `deployApp` "site", `testApp` "/meet", and `promoteApp` "site" with the founder's yes. /meet and /meet/ both find it, on a static site and on a worker site whose index.js serves its files; a worker site that doesn't, gets a route in index.js that redirects /meet to the same address (with the query).

```html
<!doctype html>
<meta charset="utf-8">
<meta name="robots" content="noindex">
<title>Call</title>
<meta http-equiv="refresh" content="0; url=https://meet--your-company.openpolsia.app/">
<script>location.replace("https://meet--your-company.openpolsia.app/" + location.search);</script>
<p><a href="https://meet--your-company.openpolsia.app/">Join the call</a></p>
```

## A room per booking

With the booking page (the add-booking skill): its config.js `meet: { url: "<the meet app's live address>" }` and "meet": true in its openpolsia.json. Each confirmed booking gets its own meeting; the link /r/<meeting id> is in the invite, the emails and the booking's page.

## After a call

Only what was recorded is transcribed, never what was said before. Within half an hour of the call:

- the document meetings/<date>-<title>.md (summary, then transcript, written by AI: "Speaker 1", "Speaker 2" instead of names; `readFile`), and a line in the company's timeline document when it keeps one;
- a follow-up email draft to the guest who gave an address, in `listApprovals` (what was agreed, in the call's language; nothing is sent until the founder approves it);
- the recording, transcript and summary in the company's files under meetings/<meeting id>/ (`listFiles`; with a path: a download link); audio and video are deleted after 30 days.

The summary and the email usually spell the company's and the guests' names right, also when they were misheard (the transcript stays as heard). Other names of this business, such as its products: in index.js, add `ai_config: { transcription: { keywords: ["Name"] } }` next to `summarize_on_end: true`, where a recording starts.

Who joined: `queryAppDb` env production, `SELECT name, email, host, datetime(created_ms / 1000, 'unixepoch') AS at FROM joined ORDER BY created_ms DESC LIMIT 50`.

## Costs and limits

Billed to the company's monthly budget (`appUsage`), at RealtimeKit's price + 10%: $0.0022 per person per minute, $0.011 per recorded minute, transcription $0.0011 per person per recorded minute (recordings from 21 December 2026 on: however many people, $0.0057 per recorded minute in English, Spanish, French, German, Hindi, Russian, Portuguese, Japanese, Italian or Dutch, $0.0006 in any other language; the language is the one of the first minute unless `ai_config.transcription.language` names it, and an AAC recording is always $0.0057), live captions $0.011 per person per minute. At most 10 people in a call (3 in a preview) and 1,000 person-minutes a day per company; a guest who can't join sees why.

Add a line to the privacy text (the launch skill's legal pages): calls run on Cloudflare RealtimeKit; a call is recorded, and that recording transcribed and summarized by AI, only when the host turns it on, which everyone in it sees; recordings are kept 30 days, transcripts and summaries in the company's files.

A meet app whose page.js says "the notes cover the whole call" is from before 12 December 2026. Its new transcripts hold only the recording already, but its texts are wrong: copy the bar's line and the Record question from template.md (TEXT; translated when the site is), `deployApp`, `promoteApp` with the founder's yes. Tell the founder that transcripts and notes from before that day can hold what was said before recording began; `deleteFile` removes them.

To add or remove a host: edit `hosts` in config.js, `deployApp`, `promoteApp` with the founder's yes (a removed host is out at once). A lost laptop: `setAppEnabled` app "meet", enabled true, signOutUsers "production".
