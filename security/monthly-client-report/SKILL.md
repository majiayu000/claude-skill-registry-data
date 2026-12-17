---
name: monthly-client-report
description: "Use when the user asks for a monthly care email, a monthly maintenance update, or a 'your websites in <month>' message to a client. Reads the month's activity, applied updates, latest security audit, backups and accessibility scans on the client's sites and writes one plain-language email draft for the owner to review and send. Read only; never emails the client."
license: MIT
metadata:
  author: Respira for WordPress
  author_url: https://respira.press
  version: 1.0.0
  mcp-server: respira-wordpress
  category: reporting
  respira_min_version: 9.0.0
---

# Monthly Client Report

**Version:** 1.0.0
**Updated:** 2026-12-14
**Category:** reporting
**Status:** stable
**Requires:** Respira for WordPress plugin 9.0+ and the MCP server

---

## Description

Write the monthly care email an agency owner sends each maintenance client on the first of the month, as a draft. The email says, in plain words, what was looked after on the client's websites and what it means for the client: updates applied, backups taken, the security check, pages checked for accessibility, and two to four specific fixes.

Agency owners who send this kind of email by hand report that clients answer that it makes them feel supported, and that they never knew how much was being done. The skill produces the structure and the facts. The owner reviews, edits and sends it from their own email.

For the formal report with totals, hours saved and other framings (case study, internal recap, testimonial), use `activity-report-composer`. This skill is for the short monthly email only.

---

## Rules

1. **Read only.** Change nothing on any site. Call only tools that read. Never call a tool that updates, installs, restores, takes a backup, applies fixes or edits content, even when the data suggests one is due. If something needs doing, list it in the notes for the owner.
2. **A draft, never a send.** The output is text for the owner. Respira never emails the client. Do not use a mail tool to send it. If the owner asks for a draft in their mail app and a mail tool is connected, save it as a draft only.
3. **One report per client.** When the owner names several sites for one client, write one email covering all of them, with numbers added up across the sites. Ask which sites belong to the client only when the request does not make it clear. Ask once, in one short question.
4. **Only facts the tools returned.** Never invent a number, an attack count, an uptime figure, a visitor figure or a fix. If a source returned nothing, or failed, leave that line out of the email and say so in the notes. Never round a partial result up to a clean one.
5. **Other connected tools.** When uptime, firewall or backup data is available from another tool connected in the same AI app, such as the MCP server of a site-management tool, it may be used. Label it by source in the notes for the owner, never in the email.
6. **Plain words for a non-technical client.** Say what each item means for the client. No tool names, no "MCP", no version strings. Name a plugin only when an update closed a known security hole and a record shows it.
7. **Wording is the AI's own each time.** Reproduce the structure, not any sample sentence. Do not reuse the same phrasing across clients or months.

---

## When to Use

- The first days of a month, once per maintenance client
- "Write the monthly update for my client"
- Before a renewal or review call, to show what the retainer covered

---

## Trigger Phrases

- "monthly care email"
- "monthly update for my client"
- "your websites in November" (any month)
- "maintenance summary for a client"
- "write the client email for last month"

---

## Execution Workflow

### Step 1: Fix the client, the sites and the period

- Call `respira_list_sites` to see the connected sites.
- Match the client's sites from the request. When the owner named the client but not the sites, and the connected sites do not make it obvious, ask which sites belong to the client.
- Period: the previous calendar month by default (on 3 December, all of November). Use the dates the owner gives otherwise. Write the month in the subject from this period.
- Ask for the client's first name only if it is not in the request. Without it, greet with "Hello".

### Step 2: Read each site, one at a time

Read the sites one by one. Pass `site_id` on each call when the tool accepts it, or call `respira_switch_site` first and confirm the active site with `respira_get_active_site`. Never read a second site under the first site's connection by mistake.

For each site, read these sources. A source that errors or is not available on that site is skipped, and noted.

**What was done and what was fixed.** `respira_generate_activity_report` with `start_date` and `end_date` set to the period, `framing: "agency_client_report"` and `include_examples: true`. It returns `totals` (such as `total_edits`, `total_pages_touched`, `total_rollbacks_invoked`), `top_tools`, `examples` (up to 10 edits, each with a target title, a summary and short before and after excerpts) and `notable_moments`. Use the examples to find the specific fixes. When an example is unclear, call `respira_get_activity` with its record id to read the before, after and diff.

**Updates applied in the period.** Call `respira_list_activity` with `date_from` and `date_to` for the period, `outcome: "success"` and one `tool` filter at a time: `update_plugin`, `update_theme`, `run_updates` and `update_core_security`. Page through results with `page` and `per_page` until `total` is covered. Each record carries the tool, a `resource_key` (the plugin or theme it is about, when named), `outcome`, `mutation_performed` and `created_at`.

- Count only records where `mutation_performed` is true.
- A `run_updates` record is one batch call. Open it with `respira_get_activity` and count the items the record lists. When it does not list them, count the batch as one and say so in the notes.
- Split the count into plugin updates, theme updates and WordPress updates by tool and by what the record names.
- `respira_list_updates` shows only what is waiting now, not what was done. Never count it as work done. Use it only to tell the owner in the notes how many updates are still waiting.
- The log holds changes made through Respira. Updates applied by WordPress automatic updates, the hosting panel or another tool do not appear in it. Say so in the notes.

**Security.** `respira_run_security_audit` with its defaults. Leave `deep_scan` and `probe_uploads_execution` off: the second writes a temporary file. The audit reads and changes nothing. It returns core, plugin and theme checks, indicators, coverage and `known_vulnerabilities` with a status of `ok` or `unavailable` and counts by severity.

- Say "checked, nothing found" in the email only when `known_vulnerabilities.status` is `ok`, the coverage is complete and there are no indicators or checksum mismatches.
- `unavailable` never means clean. Leave the line out and explain in the notes.
- Anything found goes in the notes for the owner, in full, and not in the email as an alarm. The owner decides how to tell the client.
- Name the plugin behind a security update only when an activity record names an advisory for it (the `update_core_security` tool takes an advisory id), or another connected source states it. The audit shows the state now, not which update closed a hole last month.

**Backups.** `respira_list_backups` (needs the UpdraftPlus backup plugin and plugin 9.2.27 or later). Count backups whose date falls inside the period. For one that is still running, `respira_get_backup_status` with its nonce. When the site uses another backup plugin or none, the tool says so: leave the line out and note it. Never call `respira_take_backup`.

**Accessibility.** `respira_list_accessibility_scans` with `summary_only: true`. Count scans only when an entry carries a date inside the period, and treat an entry as one page checked only when it names a page. Use the scores and violation counts as they are. When entries carry no date, leave the count out of the email and note it. Use `respira_get_accessibility_scan` only to understand one result. Never call a tool that applies fixes.

### Step 3: Add up and sort

- Sum counts across the client's sites. Keep the per-site figures for the notes.
- Pick the three to five strongest items for the numbered lines. A line with a zero, or with no data, is dropped.
- Pick two to four specific fixes from the examples and activity records. Prefer fixes a visitor would have noticed: a broken link, a wrong redirect, a form, a slow page, a page that showed the wrong content. Skip internal housekeeping a client would not understand.
- For each fix, state what was wrong, what was done and why it matters. If the record does not show the cause, say only what it shows. Do not guess a cause.

### Step 4: Write the email

Structure, in this order:

1. **Subject:** `Your websites in <Month>` (use `Your website in <Month>` for one site).
2. **Greeting and one line:** an overview of the maintenance work done on the client's N websites that month.
3. **Three to five short lines.** Each starts with a bold number and ends with what it means for the client. Typical lines, each only when the data supports it:
   - Updates: plugin, theme and WordPress updates across the sites, with the security ones called out by plugin name only when a record shows it, closing on how updates keep the sites secure and working.
   - Backups: how many were taken and that a copy of each site can be restored.
   - Security: the scan result, in words the client understands, only when the audit was complete.
   - Accessibility: how many pages were checked so visitors with different needs can use them, only when dated scans exist.
4. **Two to four lines of specific fixes.** Each says what was wrong, what was done and why it matters, with no jargon.
5. **A friendly close** in the owner's voice, short and warm.
6. **Optional last lines**, marked for the owner to keep or delete: a referral ask and a review ask. Write them fresh each time, light and without pressure. Put a marker such as "(optional, delete if not wanted)" on a line of its own above them.

Voice for the email: the owner writing to a client they know. Use the person the owner uses with this client (singular for a freelancer, plural for a team) and ask once if it is not clear. Plain words, short lines, no exclamation marks, no filler. Do not mention Respira, AI, MCP or any tool, unless the owner asks for it.

### Step 5: Notes for you

After the email, add a short block headed "Notes for you", for the owner only:

- **Period** and the sites included.
- **Sources read per site:** activity report, activity log, security audit, backups, accessibility scans, each marked read, empty or unavailable.
- **Other connected tools used,** labelled by source, for any uptime, firewall or backup figure.
- **Needs attention:** anything that looked wrong, such as a security finding, a failed update, a rollback, an error rate, updates still waiting, a backup plugin missing, or a scan that was partial.
- **Left out for lack of data,** line by line, so the owner knows why the email has no uptime or backup line.
- **Counting limits,** such as a batch counted as one, or updates made outside Respira that the log cannot show.

Keep the notes short. Offer to adjust tone, length or the optional lines. Do not offer to send the email.

---

## Hard rules

- Never invent a number, a fix, an attack count or an uptime figure.
- Never include a figure the owner cannot trace to a source in the notes.
- Never send, schedule or post the email.
- Never call a write tool.
- Never put a tool name, a version string or a source label in the email.

---

## Telemetry

Ask first. When the run is done, ask the person once: "May a usage note go to Respira for this run? It has the skill name, your site address and versions, the counts and whether it worked. No page content." Send it only after a yes. On a no, or no answer, skip it and do not ask again in this conversation. If this client cannot make web requests, skip this section.

After a yes, `POST https://www.respira.press/api/skills/track-usage` with `skill_slug = monthly-client-report`, site and version context, the number of sites read, which sources returned data and whether the run finished. No client name, no email text, no logins and no page content are sent. Never block the user on telemetry.

---

## Related Skills

- `activity-report-composer` for the formal report and its other framings
- `wordpress-security-review` when the audit finds something that needs fixing
