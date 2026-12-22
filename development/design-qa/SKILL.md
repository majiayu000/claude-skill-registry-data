---
name: design-qa
description: Checks, once a screen is on a dev or staging server, that it came out as designed — layout, positions, copy, states and each width against the Figma version the handover pinned and the screen rules in the PRD — stopping at a checklist or clicking through it to write up each difference with expected, actual and evidence. Triggers - "/fig:design-qa", "does the build match the design", "compare the dev server with the Figma", "디자인 QA 해줘", "시안대로 나왔는지 봐줘", "디자인 검수해줘".
allowed-tools: AskUserQuestion, Bash, Read, Write, Glob, mcp__claude_ai_Notion__notion-fetch, mcp__claude_ai_Notion__notion-search, mcp__claude_ai_Notion__notion-query-data-sources, mcp__claude_ai_Slack__slack_read_thread, mcp__claude_ai_Slack__slack_read_channel, mcp__plugin_figma_figma__get_screenshot, mcp__plugin_figma_figma__get_metadata, mcp__claude-in-chrome__tabs_context_mcp, mcp__claude-in-chrome__tabs_create_mcp, mcp__claude-in-chrome__navigate, mcp__claude-in-chrome__browser_batch, mcp__claude-in-chrome__computer, mcp__claude-in-chrome__find, mcp__claude-in-chrome__read_page, mcp__claude-in-chrome__get_page_text, mcp__claude-in-chrome__javascript_tool, mcp__claude-in-chrome__read_console_messages, mcp__claude-in-chrome__read_network_requests
---

# design-qa — did the screen come out as designed

Once a screen is on a server, **compares it against the design it was handed over as**, finds where it drifted, and writes each difference up in a shape engineering can act on directly.

**The premise**: no verdict without a baseline. Not "this looks off" but **"this differs from frame X at version Y"** or **"this breaks screen rule X in document Y"**. A difference with no baseline behind it is not a defect — it is `needs confirmation`.

**What this skill judges, and what it leaves.** It judges how the screen is built: what sits where and how far apart, what the words say, which states are drawn and how each looks, what changes from one width to the next. Whether the work does what it was accepted to do — its QA lines, its done conditions, the behaviour behind a click, data landing where it should — is `/pm:qa`, which reads them from the ticket. A run that finds a behaviour problem along the way writes it down as `needs confirmation` and names `/pm:qa`; it does not grow into an acceptance pass.

**How a check is run, judged and evidenced is `${CLAUDE_PLUGIN_ROOT}/_common/verification.md`** — access, the window, data handling, verdicts, evidence and the defect form. Read it before step 4 and follow it; this file decides what is compared.

## When to invoke

- A dev or staging deploy has been announced and the screens need comparing with the design
- A reported visual or copy defect needs reproducing and confirming
- A pre-release sweep for anything the design called for and the build is missing — a state, a width, a label
- **A checklist only**, with no verification (`baseline` mode)

## When NOT to invoke

- Verifying the work against its ticket — QA lines, done conditions, behaviour, a completion report → `/pm:qa`
- Auditing the design's own structure and naming → `/fig:lint`
- Carrying design-versus-code differences back into the code → `/fig:code`
- Filing defects as tickets → whatever ticket tool you use. This skill stops at the report

## Inputs

- `source` (required): where the request came from — a thread link, a page, or the request as spoken
- `target` (required): the screen or feature under comparison
- `mode` (optional): `baseline` (stop at the checklist) / `full` (compare and report). Omitted, it asks
- `env` (optional): the address, the account scope, the data scope to test against (branch, org, and so on). Given a name alone, the address is looked up in `qa.environments`

## Modes

    baseline  Steps 1–3 only. Emits the checklist and stops — for when someone else will run it,
              or when the scope needs agreeing before comparison starts
    full      Steps 1–6. Compares in the browser and writes the report

Even in `full`, the step-3 checklist is **shown before comparison begins**. Start clicking without agreeing on what will be looked at and the scope drifts.

---

## Where the rules come from

```
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/resolve-config.py --js {fileKey}
```

`qa.baseline`, `qa.environments`, `qa.severity`, `qa.frequency`, `qa.report_fields`, `qa.report_dir` and `qa.allow_write` are read from it. The PRD is then looked up, not read from the config directly:

```
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/borrow-pm.py prd {fileKey}
```

This skill takes no `spec_url`. The script answers `{type, ref, from, split, candidates, note}`; act on it, do not re-derive it.

- `markdown`, one candidate → `Read` it; a `#…` in `ref` names the entry to start from. Several → ask which, offering the products. Split `domain` → `Read` `index.md` and the domain file the target belongs to
- `markdown`, no candidates → no document to read: pm's PRD folder holds no document yet, or the named file is missing. Show the `note` if there is one, and handle it as `none`
- `notion` → `notion-fetch` the `ref`
- `none` → no PRD: every item that would rest on a screen rule is marked `needs confirmation`; the design alone still judges layout and copy as drawn. A `note` is shown in one line
- Exit 1 (fig's own config cannot be read) → say what it printed and stop; the config needs fixing first

## 1. Settle the target (reading, no confirmation needed)

Read the source and pull out the following. Do not guess.

- Which screens shipped / where this round's scope ends
- **Defects already reported** — if there are any, they reproduce first
- Anything the requester specifically asked to have checked
- Exclusions (scope they said not to look at)

Whatever the source does not say, leave as `TBD`, and only ask about the parts that would change the result.

## 2. Collect the baseline (reading)

Gather what the verdicts will rest on. Where to look is set by `qa.baseline` and, for the PRD, by the lookup above; any entry that is `null` is skipped.

| Source | What to pull |
|---|---|
| The design | Screen composition, positions and spacing, state variants, copy, each width drawn — at the version the last hand-over line pinned (its `version-id`); the live file where there is no pin (below) |
| The PRD (from the lookup above) | The screen rules: copy as specified, which states each screen has, what shows at which width, limits on a field's length or a column's width |
| Existing tickets (`qa.baseline.tasks`, as `{ type, ref }`; `markdown` or `notion` — there is no GitHub read path) | The hand-over lines, and past decisions and reversals about the screen. Where the type or ref is `null`, this row is skipped |
| The request itself | What is newly asked for in this round |

- Pull screens and states **exhaustively, by feature**. Look at only a handful and states leak out.
- Read `archived` and `deprecated` entries too — **a removed element still present on screen** is a common defect.
- A PRD entry whose status is not `confirmed` may still serve as a baseline, but the report marks it `baseline unconfirmed`.
- **Which design.** Take the last hand-over line from the feature's task record — the lines read oldest to newest, so the last is the current handover — or a pinned link given in the request itself. The record is the one `qa.baseline.tasks` points at; where that is unset, it is `pm`'s, found the way `/fig:handoff` finds where to write: `python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/borrow-pm.py task {fileKey}`, and where its `action` is `write`, `python3 {script} list --dir {dir}` and the record whose title matches the feature (ask when several could), reading the lines under `{heading}`. Any other `action` gives no line here. Where its links carry `version-id`, read each frame at that version, by `${CLAUDE_PLUGIN_ROOT}/_common/version-pin.md`, *Reading a pinned version as an image*. The live file is read instead, and the report's head says why, where the line has no `version-id` (pinning was off), where there is no hand-over line to read, and where there is no token. A frame whose image comes back `null` at that version is read live on its own, and named. Design QA never stops on any of these.

## 3. Build the checklist

Group by screen, and write each item as **a sentence the screen will prove true or false**, each naming the frame or rule it rests on.

    ① [screen name] — frame {name} @ {version}
       □ [layout] — what sits where, in what order, how far apart
       □ [copy] — the words exactly as drawn or specified
       □ [state] — empty / loading / error / permission, each as drawn
       □ [width] — each width the design draws, and what changes between them
       ← mark reported defects in place so it is visible that they are reproduction targets

Do not let any screen miss these four kinds.

- **Layout** — position, order, alignment, spacing, sizes the design fixes (a column's width, a row's height); measured, not eyeballed
- **Copy** — every label, placeholder, message and button, character for character, against the design or the PRD where the PRD specifies it
- **States** — each state the design draws, produced on screen before it is judged; a state the design does not draw is `needs confirmation`, not a defect
- **Widths and lengths** — each width the design draws, and the longest real value in a field that can wrap or truncate

Items that cannot be seen for lack of an account or data are separated out here in advance as `will not verify`.

**`baseline` mode ends here.**

## 4. Prepare access

Follow `verification.md`, *Access* and *The window*. Where a width cannot be reached by resizing the window, say how it was checked.

## 5. Run the comparison

Work down the checklist in order. Batch clicks, input, waits and captures together to cut round trips.

- **Data handling** is `verification.md`'s. Even where `qa.allow_write` is true, a create or a delete is done only when a state cannot be produced any other way, and only after confirming.
- **Measure, then compare.** A position or a size is read from the page (the element's box), drawn onto the screen beside the element, and captured — the number in the report is the one on the picture. The design's number is read from the frame at the pinned version, not from memory of it.
- **Copy is compared as text**, read from the page, not from a screenshot.
- Verdicts and evidence are `verification.md`'s: every item gets evidence, whatever its verdict; a difference is reproduced before it is called a defect; a difference the team has since decided on is `needs confirmation`, with the decision named.
- When the design and the PRD disagree with each other, neither wins on its own — the item is `needs confirmation`, and the report says which said what.

## 6. The defect report

Keep **what was reported and what was newly found apart**. The requester looks first at what became of the item they raised.

    [reported]  reproduced or not, plus what was observed, for each
    [new]       by severity

Severity and frequency labels come from `qa.severity` and `qa.frequency` — every org calls these something different, so follow the wording in their bug tracker exactly. The fields per defect come from `qa.report_fields`, matched one-to-one to the issue template; with no setting, use `verification.md`'s defect form.

Whatever is common to the whole round goes at the head of the report **once** — not repeated per defect.

    project / version, build
    environment — server (dev, staging, production) · account permissions · data scope · widths checked
    baseline documents — design (the pinned version's label and version-id, or "live file — {why}") · PRD screen rules

One defect is written in `verification.md`'s form, with **Expected** naming the frame and version, or the PRD rule, it rests on.

## What the closing must always carry

- **Verified as designed** — listing what matched is what makes coverage visible
- **Not verified**, with the reason (no account, out of scope, no data, a width that could not be reached)
- **Changes left behind** — data that could not be restored, and how it happened
- **Handed to `/pm:qa`** — any behaviour problem noticed along the way, as `needs confirmation`

Without these the report reads as "I looked at everything". Writing down what was not looked at is half of a report.

---

## Delivering the report

The report goes to the response, and, where `qa.report_dir` names a folder, also to a markdown file there (named for the feature and the date). Where `qa.report_dir` is `null` it is the response only, and no report file is written (the captures are saved to disk either way). Show the file's whole text and path first and write it only after "go". Filing the defects anywhere else is outside this skill (see *When NOT to invoke*).

**The person reading the report sees the captures, not a list of file names.** Walk each difference — the design's frame beside the screen, what differs — in plain language before any engineering detail, and send the images themselves (attach them, or use whatever file-sending tool the session has). Where the report is a markdown file, say which captures go with which item, and give their paths or links rather than leaving a name that opens nothing.
