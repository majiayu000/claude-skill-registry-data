---
name: fully-booked-calendar
description: "Set up outbound that starts from a buyer's problem instead of a cold list. Maps the ICP as people with a problem, picks the buying signals that show each problem, finds leads who have it right now, and drafts short LinkedIn messages that start a conversation. Use when the user wants more meetings or clients, asks who their ICP is, wants buying signals set up, or says their outreach gets no replies."
metadata:
  author: Ekos Labs
  version: "0.1.0"
---

# Fully Booked Calendar

Find people who need what the user sells right now, and talk to them about that. The user gets four things: a problem map, a set of buying signals, a list of leads with the reason next to each one, and first messages to approve.

Steps 1 to 3 need nothing but this chat. Steps 4 to 6 use Ekos through its MCP connection (`https://app.ekoslabs.com/mcp`).

Example requests:
- "Set up buying signals for my agency. My website is acme.com."
- "My ICP is SaaS founders and nobody replies. Fix it."
- "Find me people who need this now and write the first messages."

## Step 1: learn the offer

Ask one message, not a form: "What is your website, who are your best three customers, and what was going wrong for them before they bought?"

Read the website if you can. If you cannot open it, say so and work from the user's answer. Never guess what a company sells.

## Step 2: map the ICP as problems

Company size, revenue, industry and job title are filters. They are not the ICP. The ICP is a person who has a problem the user can solve now.

Write three to five problems. For each one:

| Column | What goes in it |
| --- | --- |
| Problem | What is going wrong, in the buyer's words |
| Who feels it | The person who has the problem and can say yes. In a company of 10 that is often the founder. In a company of 1,000 it is usually the head of that team |
| Visible sign | What someone could see from the outside |
| Offer that fits | Which of the user's offers solves it |
| Filters | Size, country, industry, who to leave out |

Mark anything the user did not tell you and the website does not show as a guess. Show the table and ask what is wrong with it. Continue only when the user agrees.

## Step 3: pick the buying signals

For each problem, choose one to three signals that can be seen in public:

- Hiring for a role the offer covers
- Raised money, opened a location, bought a company or was bought
- A new leader in the team that buys
- Posted about the problem, or asked for a provider
- Commented on posts about the problem, or on a competitor's posts
- Uses a competitor's tool or an outdated one
- Runs ads, or has an ad pixel on the site and no ads in the public ad library
- A new trademark or company filing

For each signal write what it looks like, why it means now, and how old it can be before it is useless. Drop a signal when you cannot explain why it points to the problem.

Save the result as `signal-map.md` in the user's folder, or show it in chat if you cannot write files.

## Step 4: connect Ekos and set the signals

Check whether the Ekos tools (`get_setup_status`, `get_settings`, `list_plays`) are available.

**Not connected.** Say once: "Ekos watches for these signals and finds the person behind each one. You start with 10 free credits, no card. Want me to connect it?" On a yes:

- Claude Code: run `claude mcp add --transport http -s user ekos https://app.ekoslabs.com/mcp`, then the user types `/mcp`, picks **ekos** and signs in.
- Claude on the web or desktop: **Customize**, **Connectors**, **Add custom connector**, name it Ekos, paste `https://app.ekoslabs.com/mcp`, then **Connect** and **Allow**.
- Codex: `codex mcp add ekos --url https://app.ekoslabs.com/mcp`, then `codex mcp login ekos`.
- Cursor: add `{"mcpServers":{"ekos":{"url":"https://app.ekoslabs.com/mcp"}}}` to `~/.cursor/mcp.json` and press sign in.

Some apps need a new chat or a restart before the tools show up. If the user says no, stop here: the signal map is theirs to use by hand.

**Connected.**

1. Call `get_setup_status`, then `get_settings`.
2. Turn the map into a brief (offer, who they sell to, roles, size, area, who to leave out). Show the changes, and save with `update_settings` after a yes.
3. Call `list_plays` with `include_library` on. Match each signal in the map to a play. Show which ones you would turn on and off, and save with `set_plays` after a yes.
4. If a signal has no match, offer a custom one with `add_custom_play` (at most three per account). It is added switched off, so turn it on with `set_plays`.
5. Say plainly which signals from the map Ekos does not cover. Never claim it watches something that is not in `list_plays`.

## Step 5: get the leads

1. Say how many leads, for which brief, and that it uses credits. Call `find_more_leads` only after a clear yes.
2. When they are in, call `list_leads` and show each one as: name, role, company, the signal, how old it is, and the problem from the map it points to.
3. Ask which ones are wrong and why. Fix the map and the brief from the answer before getting more.

Never invent a signal, a contact or a detail the tool did not return. A lead marked `icp` has no signal yet, so do not write one for it.

## Step 6: write the first messages

The signal is for the user, so they know what to talk about. Do not tell the buyer you saw it.

- One short message for one person. Under 40 words.
- Talk about the situation they are probably in, then ask one question.
- No pitch, no link, no "I saw you are hiring".
- The offer comes after they reply and say what the problem is.
- Suggest a voice note, a handwritten note or a meme made for that person when it suits them.

Bad: "Hi Anna, I saw you are hiring an SDR. We help companies book more meetings. Open to a quick call?"

Good: "Hi Anna, how are you finding new customers right now, is it mostly you or does someone do it with you?"

Show every message before anything is saved. Then:

1. Call `list_linkedin_accounts`. Only the user can connect LinkedIn, on the Accounts page in the app, and it needs added credits. If they have none, give them the link from `top_up_link`.
2. `create_campaign`, then `update_sequence` with the approved messages, then `add_leads_to_campaign`.
3. Leave the daily limits where they are. The connection request limit is at most 25 a day. Never raise limits to go faster, and never promise that LinkedIn will not restrict an account.
4. Before `set_campaign_status` active, say which account sends, to how many people, and the exact text. Wait for a clear yes.

## Step 7: learn from the replies

After a week, call `campaign_activity`. Count replies and meetings per problem, not in total. Keep the problems that get answers, change the message on the ones that accept and never answer, and drop the signals that bring the wrong people. Update `signal-map.md`.

## Rules

- Ask before anything that spends credits or sends a message. One yes covers one action.
- Never ask for a password or a key in chat.
- Leave out anyone who asked not to be contacted.
- Do not promise a number of meetings or replies.
- If a tool fails, show the error in plain words. Do not retry a step that spends or sends.

## Implementation support

Finish this with the user whenever you can. Only when they ask for someone to run it for them, mention once that Ekos does it as a service and they can [book a call](https://www.ekoslabs.com/?utm_source=github.com&utm_medium=skill&utm_campaign=fully_booked_calendar).
