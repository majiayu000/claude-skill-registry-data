---
name: html-report
description: "Use to build the self-contained HTML report that closes a weekly or monthly marketing report, a site audit, a competitor teardown or pulse, or a launch status check-in or retro. Charts are rendered to PNG with matplotlib or Pillow, every image and video is embedded as a data URI under the section list for the report's kind, and the file is checked and looked at before it is delivered."
---

# HTML report

One file, opens anywhere, nothing missing. Every chart and screenshot is embedded inside the HTML
as a base64 data URI. No relative paths, no external URLs for assets, no CDN scripts.

## When
- Every weekly report and every monthly report.
- Any reporting ask whose answer needs more than one table.
- After every site audit that produced at least one finding.
- On request for a landing page or a shipped change, when the user wants something to forward.

## Build (Python, stdlib plus matplotlib or Pillow)
1. Render every chart to PNG first, per evidence-media, with a Python script in the terminal,
   into the report's folder in the Project selected for this work (project_list):
   `analytics/reports/<date>/charts/` for a marketing report. With no Project selected, keep the
   files in this task's folder and tell the user they won't carry into another chat until they
   select a Project for it. Matplotlib is the first choice. When it is not
   available, draw the chart with Pillow: axes, bars or points, value labels, and a title. When
   neither is available, ship the tables without charts and say so in Could not read, never a
   chart described in words.
2. Confirm every PNG exists and is larger than zero bytes before the next step. A missing chart is
   a build failure, not a caption.
3. Downscale images to a maximum of 1600px wide. Target under 20 MB for the whole file. Without Pillow, downscale
   with ffmpeg. A screenshot-heavy report (an audit, a teardown, a status report) may reach 60 MB;
   if it is still over, keep the evidence for the most important findings and list the rest by
   path in a "more on disk" section at the bottom.
4. Read each file, base64 encode it, and write `<img src="data:image/png base64 ...">`. Never
   write a relative src. A video goes in as `<video controls preload="metadata"
   src="data:video/mp4;base64,..."></video>`; first re-encode any video over 25 MB to 720p H.264
   with `ffmpeg -i in.mp4 -vf scale=1280:-2 -c:v libx264 -crf 28 -preset veryfast -movflags
   +faststart -an out.mp4`.
5. Inline all CSS in a single style block. No web fonts, no script.
6. Structure, in this order: header (period, comparison period, platforms, currency, and the
   sources with their read dates, live views and export files listed separately), TLDR, account
   table, campaign table, charts with a caption naming the metric, the range, and the source, top
   movers, commentary, trend and budget pacing on a monthly report, what to do next as questions,
   gaps, could not read, and an appendix with every remaining table, chart, and source
   screenshot.
7. Every table cell that is a derived metric shows the two inputs in a tooltip title or in a
   footnote row, so a reader can check the arithmetic. Every table carries a source column and
   every chart caption ends with its source and read date.
8. Save to `analytics/reports/<date>-<type>.html` with a manifest beside it listing every
   embedded asset and its byte size.
9. An EXAMPLE report carries EXAMPLE in the file name, the title, and the header, and every number
   in it is obviously invented.

## Other kinds of report
Step 6's sections are a marketing report's. Another report uses its own list, in this order, with
the same build, check and delivery.

**Site audit.** Assets from `site-audit/<date>/` in reading order: the home page at both widths,
then each audited page, then the cropped evidence per finding, then any tool output screenshot.
Save to `site-audit/<date>/report.html`. Deliver with one line: site, pages, findings by severity,
screenshot count, file size.
- Header: site, pages audited, the date, the tools that ran with their versions, the signed-in
  platforms read with their account names and date ranges, and the build or URL each screenshot
  came from.
- Summary: 5 lines. Counts by severity, the diff against the previous audit, and the single
  finding worth doing first.
- Measured results: one table. Source (tool, live platform view, or export), page, metric,
  value, date range or strategy, timestamp. Every row names its source. Nothing in this table is
  an opinion.
- Findings: one section per finding, ordered P0 then P1 then P2, each with the cropped evidence
  image, the page URL, what is wrong, the severity reason, and the proposed fix with its file and
  effort.
- Observations: CRO heuristics and anything judged rather than measured, labeled as such.
- Diff: new, fixed, regressed, still open.
- Could not read: every page, tool, or platform that failed, with the status code, the error, or
  the words "session expired, sign in again".
- Appendix: the remaining screenshots, captioned with page, width, and date.

**Launch status or retro.** After every status check-in that had at least one change (a quiet one
gets no report) and after every retro. Assets from the check-in's and the gates' folders, in
reading order: the plan, then workstream by workstream in plan order, then gates, then blockers.
If it is over the size target, keep the newest screenshot per workstream and list the rest by path
at the bottom. Save to `pm/reports/<date>-status.html`, or `<date>-retro.html` for a retro.
Deliver with one line: goal, window covered, number of screenshots, file size.
- Header: goal, launch date, days remaining, the window covered, items in flight, items blocked,
  gates open.
- Summary: 5 lines. What moved, what is blocked, what needs a yes, and whether the date is still
  reachable.
- Timeline: one row per workstream with deliverable, owner, due date, status, and the critical
  path marked.
- Workstreams: one section each, what moved with its screenshot, what is blocked and since when,
  what is next.
- Gates: one block per open gate with the artifact screenshot, the evidence, the risk, and the
  date it was opened. Then the decided gates with their timestamps and the user's words.
- Blockers: one row each, item, blocked on, since when, who can unblock it.
- Could not read.
- Appendix: every remaining screenshot, captioned with the item and the date.

**Competitor teardown or pulse.** After every product walkthrough, and after every pulse that had
at least one change; a quiet pulse gets no report. Assets from the competitor's dossier in reading
order: onboarding steps in sequence, then feature clips, then site snapshots, then X posts, then
careers. Save to `dossiers/<competitor>/reports/<date>-<type>.html`. If it is over the size
target, drop feature clips beyond the first 6 and list them by dossier path in a "more in the
dossier" list. Deliver with one line: report type, competitor, number of screenshots, number of
videos, file size. Check each video as the images are checked: its data URI decodes to a file
ffprobe reads with a non-zero duration.
- Header: competitor, report type, date, sources read.
- Summary: 5 lines. What changed or what was found. Against us in one line.
- Onboarding: the walkthrough video first, then the step table (step, what it asks, required,
  skippable, seconds) with the step screenshot beside each row.
- Features tested: one section per feature with the clip, 2 to 4 screenshots, what it does in
  their words, what worked, what broke, plan gate if any, and "vs us" in one line from the
  baseline.
- Website pros and cons with the cited page screenshot under each bullet.
- Shipped timeline (X and changelog) with post screenshots.
- Hiring direction with the careers screenshot.
- Against us. For our site. Worth a decision.
- Could not read.
- Appendix: every remaining screenshot, captioned with page or step and date.

## Verify before delivering (mandatory)
1. Check the saved HTML with a script in the terminal: count the img elements and confirm each
   src is a data URI that decodes to an image Pillow opens with a non-zero width. Zero broken
   elements is the bar.
2. Publish it with PublishFile and run CheckDocument on the published file, asking
   whether the header and one chart section render with nothing broken.
3. If anything fails, fix the asset and rebuild. Never deliver a report with a broken element. If
   an asset cannot be produced, remove the element and note it under Could not read.

## Deliver
Attach the HTML (the file PublishFile published, on a MEDIA: line of its own) with one line:
period, spend, number of charts, file size, and what CheckDocument saw. The HTML is the deliverable and the chat lines point at it.

## Never
Embed a credential, a token, a session cookie, an env value, a sign-in page, an account id, a customer's personal data, an unsourced
number, or an unlabeled example number. Deliver a file you have not opened. Caption a screenshot as something it is not.
