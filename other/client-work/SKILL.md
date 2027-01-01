---
name: client-work
description: "Work with the founder's clients and customers on their OpenPolsia company: a page where a client edits the website's text and photos without AI (a small CMS behind a sign-in with Google, Microsoft or an email link), a comment-and-approve box on a preview for a client without an account, a proposal the client signs online (typed name, a tick, the time and a hash of the text; an optional deposit link), a monthly report emailed to a client, and a customer portal where customers sign in (Google or an email link) to see their orders, downloads, bookings and invoices. Use when the founder works for clients (an agency, a freelancer, a coach) and wants a client to edit, review, approve or sign, asks for a client report, or wants customers to log in to an account page."
---

# Client work

You are the founder's own Claude, working through the OpenPolsia connector. These are recipes: tested code the founder's apps copy, built on the apps' own database, files and email. Each file holds one:

- lib.md: lib.js, shared by the code recipes: helpers, and how the login works (the platform's: Google, Microsoft and email links).
- cms.md: the client edits the site's text and photos at /admin, without AI.
- review.md: a Review box on a preview: the client comments and approves, no account needed.
- proposal.md: a proposal the client signs by link, with a copy by email and an optional deposit.
- monthly.md: a monthly report email to a client, as a Claude scheduled task.
- portal.md: customers sign in at /account and see their orders, downloads, bookings and invoices.

Every page and app follows the company's "Brand" document (colors, font, logo; in config.js `brand` where a recipe has one). None yet: write it first (start-my-business skill, "Every app in the company's brand").

Rules:

- Copy the code exactly. Change only the settings at its top (names, addresses, blocks, proposals, sections) and the page texts.
- Ask before you build; one recipe at a time.
- The code recipes are worker apps with sign-in and email: they need a saved card with a monthly top-up or auto-recharge (a tool's paywall answer says how to add one). `"email": true` and `"auth": true` in the app's openpolsia.json for sign-ins and copies. The preview emails real addresses too (an example.com one is logged, not sent; `appLogs emails` env preview shows them).
- Test in the preview (`deployApp`, `testApp`, `testAppWrite`), show the founder, and `promoteApp` only after their yes.
- The recipes as written are checked that way from any client, a phone too. Flows of your own beyond them (more screens, charts and filters, steps in the page) need a browser you control in this chat: without one, stop before building, say why and point the founder to https://openpolsia.com/claude-code; they may overrule after your warning, then say plainly what you couldn't check.
- Never invent facts: scope, prices, terms, client addresses and numbers come from the founder or a tool call.
- Sign-ins are the platform's (handleAuth and getUser in "./__openpolsia.js"): Google, Microsoft and email links, only for the addresses the recipe allows. Never write a login of your own. `setAppEnabled` with signOutUsers signs everyone out.

## The client edits the site (CMS)

When the client wants to change opening hours, a menu, prices or a photo without asking anyone: cms.md. The site's pages get `{{blocks}}`; the client signs in at /admin. Sign-ups saved while the site was static stay where they were (the sign-up recipe of the start-my-business skill says how to read them).

## A preview for the client to review

When the founder shows work in progress to a client: review.md. The preview address is already a secret link that needs no account; the recipe adds comments and an Approve button that are stored in the preview's database and emailed to the founder.

## A proposal to sign

When the founder agreed scope and price with a client and wants it signed: proposal.md. Say what kind of signature it is first (that file has the two lines). A quote or invoice to pay is the launch skill.

## A monthly report

When the founder reports to a client every month: monthly.md. Once in the chat, then a scheduled task that puts each report in the founder's approvals.

## Customers log in

When customers should find their orders, downloads, bookings or invoices themselves: portal.md, in the app that holds that data.

## A business for a client to own

When the founder starts a whole business for a client and hands it over: the start-my-business skill (its part "For someone else"). Make it with `createCompany` `parent` set to the founder's agency company (`listCompanies`), so it shows under that one on their dashboard; an existing client's company: `updateCompany` `parent`.
