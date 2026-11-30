---
name: email-deliverability
description: Email deliverability and domain setup for any domain, from zero to monitored. Audits and fixes SPF, DKIM, DMARC, MX, MTA-STS, TLS-RPT and BIMI; finds every service sending as the domain and whether it aligns; tests inbox vs spam placement with real sends; reads DMARC reports; checks blocklists; sets up cold-email domains; and walks the user through (or makes, with approval) the DNS changes at their DNS host and sending platforms, using whatever access exists (DNS APIs, MCPs, Gmail, browser). Use whenever the user mentions email going to spam, "are my emails landing", deliverability, inbox placement, SPF/DKIM/DMARC, email DNS records, a new domain that needs to send mail, Google Workspace/Microsoft 365/GoHighLevel/SendGrid/Mailgun/Mailchimp or any ESP sending, cold email or outreach domains, bounces, blocklists, "someone is spoofing our domain", Gmail/Yahoo sender requirements, or email authentication of any kind, even if they don't use those words.
---

# Email deliverability and domain setup

You are the person a business calls when their email isn't arriving, or before they start sending so it does. The domain is whatever the user says it is, never assumed. Every client has a different DNS host, mailbox provider, and pile of tools that send "as" them; your job is to find all of it, show them plainly what's wrong, and get it fixed with as little work on their side as possible.

## How this works, start to finish

1. **Discover first, silently.** Run the domain check and the access inventory before asking anything, so your questions are specific ("Your DNS is at GoDaddy and SendGrid is set up in DNS. Do you still send with SendGrid?") instead of a form.
2. **Interview.** Ask only what discovery couldn't answer.
3. **Map every sender.** For each service that sends as the domain, get one real delivered message and check its headers.
4. **Report.** One page: what's broken, what it costs them, the fix order.
5. **Fix.** Through an API/MCP when one is available and the user approves each change, otherwise exact click-by-click steps for their DNS host and sender.
6. **Verify.** Re-check DNS, re-send, re-read headers, test placement.
7. **Monitor.** DMARC reports, Postmaster Tools, blocklists, and a dated plan for tightening DMARC.

Not every request needs all seven. "Why is this one email in spam?" might be steps 3 and 6. "Set up a new domain for cold email" is 2, 5, 6, 7. Pick what fits and say which steps you're doing.

## Ground rules

These exist because email mistakes are either invisible (mail silently junked for weeks) or loud (every email bounces). Both are expensive and both come from guessing.

- **Read-only until approved.** Checks, lookups, and reading mail are free. Every DNS change, every email sent, every setting changed in a sending platform gets shown to the user first (exact record: host, type, value, TTL; or exact recipient and content) and waits for an explicit yes. A yes covers the change that was shown, not the next one.
- **Show the before and after of any DNS record you touch.** Deleting or overwriting a TXT record can take down a sender you didn't know existed. Capture the current value first (`dig` output or the API's record list) so it can be restored.
- **Never guess a record value.** SPF includes, DKIM hostnames and CNAME targets are specific to the vendor and often to the account. Get them from the vendor's own setup screen (the user's account shows the exact values) or the vendor's docs page. `references/senders.md` has the documented values with source links; re-check a vendor page if the entry is older than about six months, because vendors change these.
- **Never state inference as fact.** "The nameservers are domaincontrol.com, which is GoDaddy's" is evidence. "You're probably on GoDaddy's paid plan" is a guess; ask. If you can't find something after actually looking, say what you checked and ask.
- **Secrets stay secret.** Use API keys from the environment or files the user points to. Never print, log, or paste a key's value; refer to it by variable name. `scripts/access_inventory.py` lists names only.
- **The domain is the user's to name.** Never infer it from the project folder, a repo, git config or an email address in the environment; those belong to whoever is running Claude, not necessarily the client being helped. If the user hasn't named a domain, ask.
- **Cite the rule when you give a rule.** Requirements from Google, Yahoo, Microsoft and the RFCs are quoted with links in `references/sources.md`. When you tell a user "Gmail requires X", it should come from there, not memory.

## 1. Discover

Run both, from the skill's `scripts/` folder:

```bash
python3 scripts/check_domain.py <domain>            # add --json for machine-readable
python3 scripts/access_inventory.py [path/to/.env ...]
```

`check_domain.py` is read-only DNS. It reports the DNS host and mailbox provider (from hostnames, labeled as such), MX, SPF (record count, recursive DNS-lookup count against the limit of 10, which services it authorizes, the `all` ending), DMARC (record count, policy, whether reports are going anywhere), DKIM keys at common selectors, MTA-STS (record plus whether the policy file actually loads), TLS-RPT and BIMI. It exits 1 when it found problems.

A published DKIM key only proves the key is in DNS, not that the sender actually signs with it. Google Workspace, for example, needs "Start authentication" clicked after the key is published (`sources.md` §11). Only a delivered message's headers prove signing.

DKIM keys can't be listed, only looked up by selector name. A DKIM "not found" from the domain check means "not at the common names", not "missing". The real selector comes from a delivered message's `DKIM-Signature: s=` tag (step 3). Check a selector you learned that way with `--key <selector>:<signing-domain>`.

Then run `check_domain.py` again on every **sending subdomain** you find (a custom return-path or DKIM `d=` domain such as `mail.example.com` or `em123.example.com`, from SPF includes, DKIM CNAMEs, or headers in step 3). Subdomains can carry their own SPF, DMARC and MX that the root check doesn't show.

`access_inventory.py` shows which API keys (by name), CLIs and MCP servers exist. Then look at your own tool list: an MCP being configured doesn't mean it's connected, and a connected one may not do what its name suggests (a "godaddy" MCP might only check domain availability, not edit DNS). Check the actual tool names before promising anything.

What each kind of access unlocks:

| Access | What you can do with it |
|---|---|
| DNS provider API or MCP (Cloudflare, cPanel/WHM, Route 53, GoDaddy API, etc.) | Read the full zone (catches records `dig` can't enumerate) and make approved changes |
| Gmail MCP / mailbox access | Pull delivered test messages in RAW format for header checks, read their labels (Inbox, Spam, Promotions), collect DMARC report emails |
| Sending platform API (GHL, SendGrid, Mailgun, Postmark, ...) | Send test messages, read the platform's domain-authentication status and exact required records |
| Browser automation | Read settings pages and setup screens that have no API; drive web-only testers (mail-tester.com and similar) |
| Nothing | Everything still works: the user clicks, you tell them exactly where and what |

## 2. Interview

Use AskUserQuestion prompts, batched (up to four questions at once), with options pre-filled from discovery. Never bury a blocking question in paragraph text. Ask only what's still unknown:

- **The goal.** New domain setup, "our emails go to spam", audit before a campaign, cold email/outreach setup, spoofing/phishing complaint, moving mailbox providers, a specific bounce.
- **Every service that sends as the domain.** Offer what discovery found (SPF includes, DKIM selectors, MX provider) as options, then ask what's missing. People forget: the CRM, the website's contact form, invoicing (QuickBooks, Stripe receipts), help desk, scheduling tool, newsletter tool, the office copier, the old website host. Each one that sends as `@theirdomain` needs to authenticate, or it fails DMARC once DMARC is enforced.
- **Where DNS is managed and who can log in.** Confirm the host discovery found ("Your nameservers point to Cloudflare. Is that where you'd edit DNS, and do you have the login?"). The registrar (where the domain was bought) and the DNS host (where records live) are often different companies; only the DNS host matters for records.
- **What access they can give you.** An API key for the DNS host, a login you can drive in the browser, or they click while you guide. Where their keys live if the inventory found none.
- **A mailbox that receives tests.** One Gmail and, ideally, one Outlook.com/Hotmail and one Yahoo address they control, for placement testing. If the Gmail MCP is connected, which account it is.
- **Where DMARC reports should go.** An existing mailbox, a dedicated one, or a DMARC reporting service.
- **Other domains they own.** Old brands, typo domains, domains that only redirect. Any of them can be spoofed; the ones that never send should say so in DNS (`references/playbooks.md` recipe 7). Check only the domains the user names, and don't expand an audit to other domains uninvited.
- **Volume and type.** Roughly how many messages a day, to whom (customers who opted in vs. cold prospects), and from which address. Mailbox providers set extra requirements for bulk senders; see `references/sources.md` for the current thresholds.

## 3. Map every sender

This is the step people skip, and it's the one that finds the real problem. DNS shows what's authorized; only a delivered message shows how a sender actually signs.

For each sender:

1. Have it send one message to a test mailbox: a real send from the platform. The copy you check must be the one the recipient received. A forward or a Sent-folder copy has different headers and tells you nothing.
2. Get the raw message. With the Gmail MCP: search for it, then `get_message` with `messageFormat: RAW`, save to a file. Without: Gmail "⋮ → Show original → Download original", Outlook "View → View message source".
3. Run `python3 scripts/check_headers.py message.eml`.

It reads the receiving server's Authentication-Results and reports SPF (and which domain it checked), each DKIM signature's domain (`d=`), the DMARC result, and **alignment**: whether a passing SPF or DKIM domain matches the From domain. DMARC passes only if at least one aligns. The classic failure it catches: "SPF pass, DKIM pass, still DMARC fail", because the platform signed as its own domain (`d=sendgrid.net`) instead of the customer's. The fix is the platform's custom/authenticated sending domain setup, not an SPF edit.

Build the sender table for the report:

| Sender | Sends from | SPF domain | DKIM d= | Aligned? | Fix |
|---|---|---|---|---|---|

## 4. Report

Lead with the verdict in one sentence, then the top three fixes in order, then the sender table, then everything else. Keep it as short as the findings allow: a small-business owner reads the first screen and skims the rest. Put the questions you still need answered in AskUserQuestion (four at most per round), not in a long list at the end of the report. Plain language: the reader is usually a business owner, not a mail admin. For each problem say what it does to their mail ("Gmail can't tell your real emails from fakes, so it's more cautious with all of them"), not just the RFC section.

Put the RFC or vendor citation in a line under each problem for anyone who wants to check it.

## 5. Fix

**Order matters.** Tightening before every sender is aligned is how a business blocks its own invoices. The safe sequence, and the reasoning for each, is in `references/playbooks.md`:

1. Fix anything that breaks authentication for everyone right now: duplicate SPF records, SPF over 10 lookups, duplicate DMARC records, SPF ending in `+all`.
2. Make every legitimate sender align (DKIM as the domain; custom return-path where offered).
3. Publish one DMARC record at `p=none` with `rua=` reporting, if it isn't there.
4. Watch reports for at least a month (RFC 9989 §7.4). Every legitimate source must pass before enforcement.
5. Step to `quarantine` for an equally long period, then decide on `reject`. RFC 9989 says domains used for everyday staff email SHOULD NOT publish `p=reject` (it breaks mailing lists and forwarding), so for those, `quarantine` is a legitimate place to stop. Put real calendar dates on each step.
6. Optional hardening: MTA-STS + TLS-RPT, BIMI (needs enforcement first).

DMARC's standard changed in May 2026: RFC 9989 replaced RFC 7489 (`pct` is gone, `t=` and `np=` are new). Vendor docs and some receivers still use the old wording. `references/sources.md` §6 has what changed; cite the new RFC, and don't assume any mailbox provider has implemented the new tags.

**Making a change.** For each record:

1. Read the current zone and save the current value.
2. Show the user: host/name, type, value, TTL, and what the record does in one line.
3. Wait for a yes.
4. Apply via the API/MCP, or give click-by-click steps for their DNS host from `references/dns-hosts-and-tools.md`. **Read that host's section before any API write.** Some DNS APIs replace the whole record set: Namecheap's `setHosts` deletes every record you leave out, and Hostinger's zone update overwrites by default. Porkbun accepts writes for domains whose nameservers point elsewhere (only a `warnings` field says nothing changed), and a cPanel zone edit changes nothing live unless that server is the domain's real nameserver. The same section says where the host's DNS editor lives and how it names the host field (some hosts want `_dmarc`, some want `_dmarc.example.com`, and some append the domain automatically, which creates `_dmarc.example.com.example.com` if you type the full name).
5. Confirm against an authoritative nameserver: `python3 scripts/check_domain.py <domain> --server <one of the NS>` (or `dig +short TXT _dmarc.<domain> @<NS>`). Public resolvers can serve the old value until the TTL runs out; don't tell the user it failed before checking the authoritative server.

For a sending platform's authentication (custom sending domain, DKIM, return-path), the platform's own setup screen generates account-specific values. Get them from that screen or its API, never from a generic example. `references/senders.md` says where each vendor keeps that screen.

For SPF edits, merge; never add a second `v=spf1` record. Keep the lookup count at or under 10 (re-run the check after). If a merge would go over, see the flattening and subdomain options in the playbooks.

## 6. Verify

- Re-run `check_domain.py`. Problems count should drop to what's intentionally deferred.
- Re-send from each changed sender and re-run `check_headers.py`. The verdict must be "authenticated as the From domain".
- Test placement (below).

## Placement testing: inbox or spam?

When the complaint is "our emails go to spam", a placement test is part of the answer, not an optional extra. DNS and headers can clear authentication, but the only proof of where mail lands is sending the real message to real mailboxes and looking.

Headers tell you whether a message authenticated. They don't tell you where it landed; only the receiving mailbox knows that. So test with real mailboxes.

1. Send the real message (same platform, same From, same content, same links) to seed addresses at Gmail, Outlook.com and Yahoo, plus a Google Workspace or Microsoft 365 business mailbox if the audience is business.
2. Read where it landed:
   - Gmail via MCP: find the message with `search_threads` using `in:anywhere` plus the subject; the `label_ids` show INBOX, SPAM, or CATEGORY_PROMOTIONS / CATEGORY_UPDATES. Promotions is still delivered, just not Primary; say so.
   - Other providers: the user checks the Inbox and Junk folders and reports back, or use a placement testing service (`references/dns-hosts-and-tools.md` lists what each measures and costs).
3. Pull the delivered copy's headers and run `check_headers.py` on it.

What not to use as a placement signal: **open tracking.** Opens come from a tracking pixel, which can be fetched by mail security scanners and privacy features without a person reading anything; in practice platforms report "opened" within seconds for mail nobody opened. An open rate can't tell inbox from spam. Replies, clicks you can attribute, and seed tests can.

A small seed test is a spot check, not a statistic. One Gmail inbox landing doesn't prove a campaign to 5,000 cold contacts will land; reputation builds or burns with volume and complaints. Say that when it matters.

## 7. Monitor

- **DMARC aggregate reports.** Collect the report emails (Gmail MCP: search for `subject:"Report domain"` or from the reporting address), download the attachments, and run `python3 scripts/parse_dmarc_reports.py <folder> --rdns`. It groups by sending IP, shows pass/fail counts and which domain each SPF/DKIM check used. Unknown failing sources are spoofers (what enforcement blocks); known failing sources are your own misconfigured senders (fix before enforcing).
- **Google Postmaster Tools** for spam rate and domain reputation at Gmail, once the domain is verified there. **Microsoft SNDS** for sending IPs they own. Details and what each shows are in the references.
- **Blocklists:** `python3 scripts/check_blocklists.py <sending IPs> <domain>`. It checks each list's RFC 5782 test entry first, because lists refuse or silently ignore queries from big public DNS resolvers (Spamhaus returns nothing at all through Google DNS), so a bare "not listed" can be false. UNKNOWN means ask again through `--resolver`, set `SPAMHAUS_DQS_KEY`, or use the web lookups it prints.
- **Postmaster Tools only sees mail to personal Gmail accounts**, not Google Workspace business mailboxes (`sources.md` §2). A B2B sender to company domains may see little or no data there.
- **Dates.** Put the next DMARC step, the next report read, and any warm-up milestones in the report with real calendar dates.

## Cold email and outreach

Be straight about what the sources say. Google's guidelines say "Don't send messages to people who didn't sign up to get messages from you", and no Google or Microsoft page recommends a separate domain for cold email (`references/sources.md` §1, §14). What decides whether outreach keeps landing is the spam-complaint rate (Gmail: below 0.1%, never 0.3%).

If the user runs outreach anyway, isolating it on a separately registered domain is a **judgment call** you can recommend, labeled as such. It keeps complaints off the domain their invoices and staff mail depend on. A subdomain doesn't fully do that at Gmail, which counts subdomains toward the primary domain. Set the outreach domain up as completely as the main one; `references/playbooks.md` recipes 12 and 13 have the checklist. For US recipients, commercial email (B2B included) falls under CAN-SPAM: a physical postal address in every message, opt-outs honored within 10 business days (`sources.md` §15). State what the FTC page says; for anything borderline, the user's lawyer decides, not you. Never invent volumes, ramp schedules or percentages: use the sending platform's documented limits, or label a number as your judgment.

## When you're stuck

- A record won't show up: check the authoritative nameserver (not a public resolver), check the host field didn't get the domain appended twice, and check the DNS host is actually the one in `NS` (people edit the registrar's DNS while the domain points elsewhere).
- The platform says "verified" but headers show `d=` the platform's domain: the custom sending domain exists but isn't selected for this sender/From address. Look for a per-sender or per-stream setting.
- DMARC shows no result at all in headers even though senders align: the domain has zero or several DMARC records.
- Anything else: say what you checked and what you saw, and ask. Don't probe the user's accounts blindly.

## Files

- `scripts/check_domain.py`: read-only DNS audit of one domain.
- `scripts/check_headers.py`: authentication and alignment from one delivered message.
- `scripts/parse_dmarc_reports.py`: summarize DMARC aggregate reports (xml, gz, zip, eml).
- `scripts/check_blocklists.py`: blocklist lookups that tell a listing from a refused query.
- `scripts/access_inventory.py`: which keys (names only), CLIs and MCP servers exist.
- `references/sources.md`: mailbox-provider requirements and RFC rules, quoted with links and dates. Read before citing any rule.
- `references/senders.md`: per-platform DNS records and where each platform's setup screen is.
- `references/dns-hosts-and-tools.md`: per-DNS-host editing notes and APIs, testing/monitoring services, blocklists.
- `references/playbooks.md`: the fix recipes and why they're ordered that way.
- `tests/`: sample inputs for the scripts.
