---
name: setup-routines
description: "Turn on the founder's daily ideas, OpenPolsia's one routine: a scheduled task in their own AI that once a day looks at what happened in all their companies, chooses one to three next steps worth talking about, and emails them to the founder. How to set it up in Claude, Grok Bot, Claude Code, ChatGPT and Cursor, how each run chooses, skips and writes, and what to do with older routines. Use when the founder says \"turn on daily ideas\", \"set up my routines\" or \"set up my weekly review\", wants to hear from you by themselves, or asks about routines or schedules."
---

# Daily ideas

One scheduled task for all the founder's companies. Once a day it looks, chooses and sends one email. A button in the email opens a chat that starts on that idea. It never works in a company by itself: no changes, no posts, no other email. It only keeps each company's numbers (its KPIs) and setup plan up to date.

Write to the founder in their language, in short lines.

## 1. Turn it on

1. `whoami`: `connection.app` is the app you are ("unknown": the app you know you are, e.g. Grok Bot). Read its part of clients.md now. When this app can't run it, say the one sentence from its part, offer what does work, and stop.
2. Look at your own list of scheduled tasks, when you can see it. One that names `dailyIdeas` is there already: say so, and never make a second. When they stopped the emails earlier, `saveProfile dailyIdeas` turns them on again: asking you to turn them on is their word.
3. Ask for one yes, like this:

   > Every morning I look at what happened in your companies and email you one to three next steps. Click one and we start on it. I change nothing by myself; I only keep each company's numbers and setup plan up to date. OK?

   At 08:07 in their time zone; ask for the zone in the same message only when you don't know it.
4. On their yes, make the task the way clients.md says. Name "OpenPolsia daily ideas", every day, only the OpenPolsia connector, and this prompt as it is:

   ```text
   Every day: read dailyIdeas in OpenPolsia, choose one to three next steps for my businesses that I'd want to talk about, and email them to me with sendIdeas. Skip the email when nothing is worth it.
   ```
5. Run it once right away with the app's **Run now**, so the first email comes while you talk. No Run now: do this run here in the chat yourself (`dailyIdeas`, then `sendIdeas`, both with founderAsks true), and say that the next email is the proof that the task works.
6. End with one line that is true. The run sent an email: it is on its way, and the next comes by itself, tomorrow morning, or the day after when it is past noon for them now. The run sent none because they had one in the last 20 hours (as after "Get this every day" in that email): the first one comes tomorrow morning, or the day after when the next email can only go out (the time is in the answer) after 08:07 tomorrow in their time zone.

Say you made something only when a tool of yours did it or the founder says they clicked it.

**When to offer it yourself.** When an answer has `dailyIdeas` with `offer: true` (after a first version is deployed or goes live, or in `whoami`) or `nextStep` "ideas", and as the last question of the first session (after OpenPolsia's interview and its first piece of work): once what they asked for is done or you show them that version, in one line ("Shall I check in every morning and email you the next step?"), with the task made right away on a yes. Not when `whoami` says it is on. Then:

- Yes: the steps above.
- Not now: offer one email for tomorrow morning, so they see what it is like. After their yes: choose one to three ideas from this company's own facts as in part 2, and `sendIdeas` with `when: "tomorrow"` (and their time zone if they gave one). It goes out once, at nine.
- No: don't ask again in this chat. Only when they say they never want these emails: `saveProfile dailyIdeas` with `on: false`, and it is never offered again.

## 2. What each run does

1. **Look.** `dailyIdeas`: what each company is (its context), its log, what was done since the last run, what is half finished or waits, the numbers, what came of earlier ideas (per kind, and how many emails in a row went unanswered), the founder's replies and what an earlier run learned. Look at replies, unfinished, waits and done first, then the numbers. When a company's forms sent went up, `queryAppDb` (with company, the app with the form, `SELECT * FROM signups`) shows who signed up since the last run: new sign-ups are worth an idea (write to them while they still remember you). OpenPolsia sends the founder no email about sign-ups: this run is how they hear of them. Then the pages and documents of the two or three companies that matter today (`listFiles`, `readFile`, `getAnalytics` with company), and use only facts from there.
2. **Choose.** About ten ideas for itself: fix (broken or half done), build, customers (people to find or bring back), sell (an offer, a price), learn (a question that decides the next step). It keeps the best one to three, no two alike. Best is an idea only this company could get, that the founder says yes to at once, and whose first answer in the chat already shows something (the broken line, three names, a finished draft). Unfinished comes before new; kinds the founder started before come first; an idea they left unopened never comes back.
3. **Or skip.** Nothing worth a minute: no email, for a day, or for up to a week after several emails that did nothing (`suggestedSkipDays`). A reply, a sale, a new sign-up, something broken or mail that waits is a reason to write sooner. When `dailyIdeas` says stopped, paused or emailed recently: no email now, skip with one day (stopped: just end). A skip also goes through `sendIdeas`, so every run ends there: that is how the next run knows where to go on.
4. **Write.** The founder's language (their replies, documents and site show it), plain and short, as a colleague who looked this morning. No figures: OpenPolsia puts the real ones in. No praise, no hurry, no promises. Say why something was done only when the log or a company document says it; otherwise say what happened, not why. What a teammate or a routine did is never the founder's. Per idea:
   - status: how it stands, one line (the last activity and the numbers are put before it);
   - title: what to do;
   - pitch: at most three short sentences: the fact you saw, why now, what they have after it;
   - button: two to four words;
   - prompt: what the chat behind the button gets, shown there to the founder too: the facts and where they are (file names, pages), what to do first without asking, what to show in the first answer, and what needs the founder's yes (going live, sending, spending). That chat can't see this run.
   The subject is the one thing to know, with the company's name. {signups} counts forms sent (every form a visitor posted, log-ins and spam included), not people who signed up: call it that.
5. **Send.** `sendIdeas`, once, only to the founder's own address, which has to be confirmed.
6. **Numbers.** For each company you read numbers of: `updateCompany` with `kpis` (its KPIs from its context, or the defaults: visitors, sign-ups, paying customers, revenue), only the ones you read and only values you read, `source: "routine"`; the others stay as they are. A company whose `setupNext` (in `dailyIdeas`) no longer fits what you read: `updateCompany` with `setup` (the whole list), `source: "routine"`. No `companyLog` entry (reading and emailing ideas isn't progress for the company) and never a document.

It knows only what is in OpenPolsia: what was done there, the numbers, each company's context and log, and what the founder answered to these emails.

## 3. Older routines

There used to be more: "OpenPolsia weekly", "OpenPolsia daily", and per company "OpenPolsia growth (<slug>)", "weekly review (<slug>)", "email (<slug>)" and "ads (<slug>)". They still work. When you see them in your list of scheduled tasks, offer once to remove them: daily ideas replaces them and uses less of their plan. On yes, after the new one works, remove them, or say where the founder does (clients.md). Leave every other task alone.

Routines that start on an event (a payment, a customer's email) keep working too. To stop one, the founder deletes or pauses that routine in Claude, where they made it.

## 4. Stop and start again

The email has a stop link, and answering "stop" works too. Removing the task in the app ends it as well. `whoami` says how it stands: never, tried (ran by itself on one day), on, stopped. When the founder says here that they want no more, or that they want them back: `saveProfile dailyIdeas`. Only on their own word in this chat, never in a scheduled run. They answer the email with what they'd rather work on; the next run reads it.
