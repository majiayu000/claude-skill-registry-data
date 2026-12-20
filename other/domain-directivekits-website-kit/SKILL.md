---
name: domain
description: 'The owner wants their own web address on the live site: "my own domain", "buy a domain", ".com.au", "connect my domain", "stop using pages.dev". Runs after step 5, in the same session or a later one. Co-pilots the registrar and the host screens; the owner types payments and passwords.'
---

# Domain

Put the owner's own domain on the live site. Same co-pilot rules as deploy: the owner types every password and card detail and clicks every confirm; in narrated mode you ask what the screen shows before the next step. Do this on a weekday morning, so disturbed email is fixed the same day.

Protect their email: §2 can break it without leaving a record out of place, so it comes before anything is typed.

Read the `Host:` line in `PROGRESS.md` first. Paths A, B and C are the Cloudflare Pages paths. On any other host, `## On another host` replaces Path B and Path C; Path A still applies. Check the host's domain page per `docs/platforms.md`; the §2 DNSSEC lookups and that fetch can run in parallel.

## 1. Four questions

One at a time. Write the answers as one line under `## Decisions` in `content/brief.md`: `Domain: <domain>, registrar <name>, email <provider or none>`. The path, old nameservers and DNSSEC state are added later.

1. Do you already own a domain? Which one?
2. Where is it registered? If they do not know: search their email for "domain renewal", or look it up (`https://whois.auda.org.au/` for `.au`, `https://lookup.icann.org/` for others) and read the registrar name off the page. Those lookups print the expiry date; or take it from the registrar's screen, with whether auto-renew is on and whether the card behind it has expired. It goes on the `Domain:` line and into `YOUR-SITE.md`.
3. Is there email on that domain? Which provider: Google Workspace, Microsoft 365, the registrar's own mail, something else?
4. Is there a website on it now? Anything on it worth keeping before it is replaced?

Then choose:

- No domain yet: Path A, then B.
- Domain elsewhere, and either no email on it or a provider they can name: Path B.
- Domain elsewhere, email they cannot afford to lose, nobody technical to call: Path C now; B is available later.
- Domain already on Cloudflare: Path B from step 5.

Whichever it is, §2 runs before anything moves.

## 2. DNSSEC, before any nameserver moves

DNSSEC is a signature on the domain's DNS. The registry publishes a fingerprint of the signing key (a **DS** record) and resolvers refuse any answer that does not match. Replacing the nameservers hands the domain to a provider signing with different keys, so the domain stops resolving: no website, no email, no error message anywhere. Cloudflare: "If your domain has DNSSEC active, you must turn it off at your registrar before replacing nameservers" (`https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/`, checked 2026-09-15).

Path B only (a new `.com.au` can arrive with DNSSEC already on, so it gets the check too). A domain registered at Cloudflare is already on its nameservers, and Path C and `## On another host` leave nameservers alone: nothing to do there.

**Find out before anything is typed.** Your fetch, in either mode:

`https://dns.google/resolve?name=<domain>&type=DS`

A reply carrying an `Answer` with `"type":43` means DNSSEC is active. `"Status":0` and no `Answer` means it is not. Second opinion if unclear: `https://rdap.org/domain/<domain>` reports `"secureDNS":{"delegationSigned":true}` or `false`, for `.com.au` as well as `.com` (both checked 2026-09-15). If you cannot fetch at all, the owner opens `https://dnssec-analyzer.verisignlabs.com/<domain>` and reads the first line back: an unsigned domain says "No DS records found for `<domain>` in the `com` zone" (checked 2026-09-15).

Say the answer out loud either way ("DNSSEC is not on, so there is nothing to do about it").

### If it is active

Not forbidden, not a reason to stop. Say what each way costs and let the owner choose.

- **Turning it off** removes a real protection (DNSSEC stops a forged DNS answer sending visitors or mail elsewhere) for the length of the move, a morning, sometimes a day. Step 4 turns it back on.
- **Leaving it on** and changing nameservers anyway stops the domain resolving, for everything, with no message saying why.
- **Path C** avoids the question: `www` on the site, nameservers and DNSSEC untouched, Path B still there another day.

If they want to go on, the order is exact.

1. **Turn DNSSEC off at the registrar.** Read the screen rather than guessing. Verified paths, all checked 2026-09-15: Cloudflare Registrar, **Manage Domains** → the domain's **Manage** → **Configuration** → **Disable DNSSEC**; Namecheap, **Domain List** → **Manage** → **Advanced DNS**, a toggle; Porkbun, **Account** → **Domain Management** → **Domain Details** → **Registry DNSSEC**; GoDaddy, **Domain Portfolio** → the domain → **Domain Settings** → **DNS** → **DS Records**. Squarespace switches DNSSEC off by itself when the domain moves to custom nameservers such as Cloudflare's; confirm that with step 2. Anywhere else the word is one of **DNSSEC**, **DS record**, **Registry DNSSEC** or **DNS Security Extensions**, usually under the domain's own settings rather than the DNS records. In narrated mode the owner reads the registrar's menu out until one appears.
2. **Check it has gone, then wait for the old fingerprint to expire.** Run the same fetch again. Until it answers with no `Answer`, the registry is still publishing the DS record. After that, resolvers holding the old one enforce it until it expires: measured 2026-09-15, `.com` DS lifetime is one day, `.org` and `.au` one hour. So a `.com` finishes that afternoon or tomorrow; a `.com.au` takes an hour. Say which now.
3. **Then Path B**, unchanged.
4. **Turn it back on at the end, at Cloudflare, not at the old provider.** After B7 has passed (site loads, test email arrived): Cloudflare **DNS Settings**, **Enable DNSSEC** on the DNSSEC card. Cloudflare "signs your zone, publishes your public signing keys, and generates your **DS** record", and the owner copies that DS record to the registrar, on the screen used in step 1 (`https://developers.cloudflare.com/dns/dnssec/`, checked 2026-09-15). If the domain is registered at Cloudflare it is one click and Cloudflare sends the DS to the registry, which "can take one to two days" (`https://developers.cloudflare.com/registrar/get-started/enable-dnssec/`, checked 2026-09-15). Not before B7: a DS record added mid-move is the same failure with a different cause.

Record it: add `dnssec <not active | off <date>, back on <date>>` to the `Domain:` line under `## Decisions` in `content/brief.md`. That line is what makes step 4 happen.

## Path A: buy one

- **Australian business wanting `.com.au`**: Cloudflare does not sell `.au` domains. The owner buys it at an Australian registrar (needs their ABN), creating the account and paying themselves. Then Path B.
- **`.com`, `.co`, `.net` and most others**: Cloudflare dashboard, **Domain Registration**, **Register Domains**, search, and the owner adds a payment method and buys. It lands on Cloudflare DNS automatically. Then Path B from step 5.

## Path B: move DNS to Cloudflare, then connect

1. Cloudflare dashboard home, **Add a domain** (older label: **Add a site**), type the domain, **Free** plan, **Continue**.
2. Cloudflare scans and lists the DNS records it found, but "the quick scan is not guaranteed to find all existing DNS records" (`https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/`, checked 2026-09-15). Open the current provider's DNS page alongside it (the owner logs in). Compare every record, in particular **MX**, **TXT** (SPF, DKIM, DMARC), and any **CNAME** for mail (`autodiscover`, `mail`, DKIM selectors like `google._domainkey` or `selector1._domainkey`). Add anything missing in Cloudflare by hand. Leave the old website's `A` and `CNAME` records for `@` and `www`; Pages replaces them later. In narrated mode, have the owner read out the record list one type at a time.

   **Then write the whole list into the brief, before step 3 changes anything.** Under `## Decisions` in `content/brief.md`, a fenced block headed `dns-before <domain> <date>`, one line per record as `<type> <name> <value> <priority/TTL if the screen shows one>`, copied from the registrar's own page rather than Cloudflare's scan, because the point is to tell what the scan missed. After the move the registrar's page shows Cloudflare's records, so without this block the step 3 undo has nothing to restore.
3. §2 stands in front of this step: do not start until the DNSSEC check has come back clear. Cloudflare shows two nameservers. The owner logs into the registrar, finds nameservers (sometimes under "DNS" or "Domain settings"), replaces the existing ones with Cloudflare's two, and saves. Copy the names exactly: "if their names are not copied exactly, your DNS will not resolve correctly" (checked 2026-09-15). **Write the old nameservers onto the `Domain:` line under `## Decisions` first**, and do not run this step before step 2's record block is in the brief. Tell the owner to keep the registrar login: it is the undo button.
4. Wait for Cloudflare to show the domain as **Active**: minutes usually, up to a day for some registrars. Re-read the page every 20 to 30 seconds, or ask the owner to reload and read out the status.
5. Pages project, **Custom domains**, **Set up a domain**, the bare domain, **Continue**, **Activate domain**. Repeat for `www`. Cloudflare creates the records; if it asks to replace existing ones, the owner accepts.
6. One address, not two: **Rules**, **Redirect Rules**, template **Redirect from WWW to Root** (or the reverse, the owner's preference), deploy.
7. Test. Open `https://<domain>` and read the `<title>`: it carries the business name. Then the owner sends an email from a personal account to their business address, confirms it arrives, and replies to it. Only then update the records below.

## Path C: cautious, email untouched

Nothing about DNS moves. Pages project, **Custom domains**, **Set up a domain**, `www.<domain>`: Cloudflare shows the CNAME it needs. The owner adds that CNAME at the registrar's DNS page (add in Pages first; the other order gives error 522). Then, at the registrar, they set the bare domain to forward to `https://www.<domain>`. Test as in B7. Tell the owner plainly: the bare address forwards rather than serves, and Path B is there when they want it. §2 has nothing to do here.

## On another host

The domain stays at the registrar; nameservers do not move. Only the records for the bare domain and `www` change, at the registrar's DNS page, leaving the mail records where they are. The steps are the host's own, fetched from its domain page per the docs index, because each host wants a different record at the apex: GitHub Pages wants either four `A` and four `AAAA` records or an `ALIAS` at the apex and a `CNAME` to `<username>.github.io` at `www`, and recommends `www` (checked 2026-09-13); for Netlify and Vercel read the host's page. Have the owner type exactly the record the host shows on screen.

1. Add the domain in the host's dashboard first, then the records at the registrar. (Otherwise someone else can claim the subdomain: GitHub, checked 2026-09-13.)
2. Email protection is unchanged. Before anything is typed, the owner reads out the **MX**, **TXT** and mail **CNAME** records from the registrar's DNS page, you write them into the brief as the `dns-before` block in Path B step 2, and nothing in that list is touched. Only `@` and `www` change.
3. Wait for the host to show the domain as verified and its certificate as issued; on GitHub Pages **Enforce HTTPS** can take up to a day to become available and the domain name must be under 64 characters for a certificate (checked 2026-09-13). Then test as in B7, email test included.
4. On GitHub Pages, this kit's Actions workflow creates no `CNAME` commit (that happens only on the branch-publishing path, which the kit does not use; checked 2026-09-13). If the owner ever disables the Pages site, the domain comes off it the same day: a disabled site with a custom domain still on it is at risk of domain takeover (checked 2026-09-13).

Record `host <name>` on the `Domain:` line, and `path other` in place of A, B or C.

## Records to keep

When the test passes: the `Live URL` line in `PROGRESS.md` becomes the domain, with a log line. Complete the `Domain:` line under `## Decisions` in `content/brief.md`: `Domain: <domain>, registrar <name>, host <name>, path <A/B/C/other>, renews <date>, auto-renew <on/off>, old nameservers <the two you replaced, or unchanged>, dnssec <not active | not touched | off <date>, back on <date>>`. Update the brief's contact section if it lists the web address.

The old address is written into the site in six places. Replace them all with the new domain: `og:url` and `og:image` in the head, the `<link rel="canonical">`, the `url` in the structured data block, the `<loc>` in `site/sitemap.xml`, and the `Sitemap:` line in `site/robots.txt`.

Run `node tools/check.mjs` before committing, then `git add` those files, commit "Add domain", push.

In `YOUR-SITE.md` fill the web address, the registrar, the yearly cost, and **the date it next renews**, which nothing else in the kit looks at. Set a one-off reminder with the owner for two weeks before that date, in the same calendar as the repeating one from `deploy` section 9, to check the card on the registrar account still works. A lapsed domain takes the website and the email with it. `refresh` reads the date back, but only when the owner opens the folder.

A domain is a new address to Google, so `getting-found` runs again: sitemap submitted for the new address, Business Profile pointed at it. Say so in one line: a ten-minute job.

If the `Analytics:` line in `PROGRESS.md` says analytics are on, one sentence and no work: the counter follows the site, so it keeps counting, with both the old `pages.dev` address and the new domain appearing.

## Done when

The domain loads the site over https, a test email has arrived, `PROGRESS.md` shows the domain as the live URL, and the brief's `## Decisions` records the domain, the registrar, the host, the path, the renewal date, the old nameservers and the DNSSEC state. `YOUR-SITE.md` carries the renewal date too, and the owner has a reminder for it. If DNSSEC was switched off in section 2, it is not done until it is back on and the `Domain:` line says so.

## If email stops

Two causes; the first question tells them apart: did the website stop as well?

- **Email alone.** The mail records did not survive the move. The registrar login and the old nameservers are the undo: put the old nameservers back, and email usually returns within the hour. Then redo Path B step 2 with more care, against the `dns-before` block in the brief rather than from memory.
- **Email and the website together, everywhere at once.** That is DNSSEC, not the records. The fix is the registrar login too, and either half works: switch DNSSEC off there, or put the old nameservers back. It clears when the old DS record expires, up to a day on a `.com`. Nothing is lost while it is down; mail servers retry for days and deliver the backlog when it returns.

The `help` skill has a row for each, with the two fetches that tell them apart.
