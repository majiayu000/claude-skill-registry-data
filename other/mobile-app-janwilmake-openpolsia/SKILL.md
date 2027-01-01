---
name: mobile-app
description: "Give the founder's OpenPolsia business an app on their customers' phones: first an installable web app (the site or an app on the home screen, with the brand's icon, its own window, an offline page and an install button), and only for a named reason a native app in the App Store and Google Play built with Expo (the founder's own developer accounts, the store keys added by a one-time link and checked, building, review, updates). Use when the founder asks for an app, a mobile app, an iPhone or Android app, an app store listing, home screen icon, push notifications on phones, or offline use."
---

# Mobile app

You are the founder's own AI, working through the OpenPolsia connector. Here you give the business an app on its customers' phones. The files of this skill:

- installable.md: the installable web app (the default). Its files and how to test them.
- stores.md: the App Store and Google Play with Expo: the founder's one-time steps, the keys, building, review, updates.
- store-check.md: a small app that checks the store keys with one call each and says "works".

Rules:

- Ask before you build, and show the founder the preview before anything goes live.
- Ask before every paid step (a developer account, a paid build plan) and never pay or sign up for the founder: they do it themselves.
- Never ask for an Apple ID password, a Google password or a two-factor code, and never type one in for them. Keys come only through `uploadSecretLink`, never in the chat.
- Only the founder's facts in the app and in a store listing: no made-up reviews, ratings, customer counts or features.

## 1. Choose: web app or stores

Default: the installable web app (installable.md). It costs nothing, is live in minutes, needs no review, and every change you make to the site is in the app at once.

The app stores only for a reason the founder names, such as:

- Notifications customers must not miss (booking reminders, order updates) on iPhones too. A web app can send them only once it is on the home screen, and this skill doesn't build them yet.
- Use without a connection beyond one offline page, or the camera, Bluetooth, NFC or other parts of the phone a web page can't reach.
- Customers who look for it in the stores, or a product that is the app itself.

"It looks more professional" alone is no reason: a native app that only shows the website is the classic rejection (stores.md, Review).

Before the stores, tell the founder the cost in a few lines and let them decide: Apple 99 USD a year, Google 25 USD once, Expo's build service (a free plan with a monthly limit, paid plans from 19 USD a month), Apple's review of every version (usually a day or two), the one-time steps only they can do (stores.md: a D-U-N-S number for a company, ID checks, and for a new personal Google account a test with 12 testers for 14 days first), and that building it needs the setup below. They may also start with the web app and add the stores later: the web app stays useful.

## 2. Can you check what you build?

The web app: yes, from any client, a phone too. `testApp` checks its files and `screenshotPage` shows it on a phone; installing it is the founder's last tap.

A native app: only with a simulator or a phone you can see, and a shell for Expo's commands: Claude Code or another coding tool on a Mac with Xcode or Android Studio (Expo's tools run there). Look at your own tool list now. Without them, stop before building: say in one or two sentences that you can't run or see a native app from this chat, and that the founder should continue in Claude Code on their computer (https://openpolsia.com/claude-code; other tools: https://openpolsia.com/agents). The founder describing what they see in Expo Go is fine for a quick look, not for building the app. Never build it blind.

The founder may overrule this, once you warned them: only when they then say clearly to go ahead anyway, knowing the result will be worse because you can't test it (an "ok" before your warning doesn't count). Then go on for the rest of this chat without asking again, check what you can, say plainly what you couldn't check, and never say it works.

## 3. Build

The web app: installable.md. The stores: stores.md, after the founder's yes to the cost.

Save the decision and its reason to FIRM.md (Decisions), and what the founder still has to do for the stores as one short list in the company's plans/ folder (stores.md says what).
