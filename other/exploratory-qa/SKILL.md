---
name: exploratory-qa
description: "User-invoked side-route for an unattended exploratory QA pass on a built feature that shows records to a user, before the human's manual QA. A guarded session explores a disposable local copy of the app with a browser and seeded data, and writes a sealed debrief of facts. It never fixes code, never files issues, and never touches a system the profile does not declare disposable. Not for intake of reported bugs (that is /qa), not for codebase search, not model-invoked."
disable-model-invocation: true
hooks:
  PreToolUse:
    - matcher: "*"
      hooks:
        - type: command
          command: 'for d in "${CLAUDE_SKILL_DIR:-}" "${CLAUDE_PROJECT_DIR:-.}/.claude/skills/exploratory-qa" "$HOME/.claude/skills/exploratory-qa"; do if [ -n "$d" ] && [ -f "$d/scripts/guard.sh" ]; then exec bash "$d/scripts/guard.sh"; fi; done; echo "exploratory-qa guard: scripts/guard.sh not found, so every tool call is refused" >&2; exit 2'
sources:
  primary:
    - "Explore It! — Elisabeth Hendrickson"
  secondary:
    - "Threat Modeling — Adam Shostack"
    - "Noise — Daniel Kahneman, Olivier Sibony & Cass R. Sunstein"
    - "Continuous Delivery — Jez Humble & David Farley"
    - "Engineering a Safer World — Nancy Leveson"
---

# Exploratory QA

Checking asks whether the feature does what the plan says. Exploring asks what
else is true of it (Hendrickson, *Explore It!* ch. 1: "Tested = Checked +
Explored"). A QA plan walks the acceptance criteria over whatever the seed data
holds, so it misses uncommon data states and the ways users really reach a
page. This skill sends a fresh agent, one that did not build the feature, to
look for those before the human runs manual QA.

The agent works alone in its own session. It explores a disposable local copy
of the app, seeds the data it needs through commands a person wrote, and
writes a debrief of facts. Its findings stay sealed until the human has done
manual QA and noted what they covered. The two passes are then compared, and
that comparison is the trial record for whether this pass earns its place.

Two things carry the whole value, and the design is built around them:

- **The guard holds.** The exploring moves (Back, refresh, resubmit, pasted
  links, edited ids) are the moves that duplicate transactions and corrupt data
  on a real system. Code keeps the session on declared-disposable systems; the
  prose below is guidance, never the control.
- **The comparison is honest.** It holds only while the two passes are
  independent (Kahneman, Sibony & Sunstein, *Noise* ch. 24: "aggregation
  works—but only if the judgments are independent"). Reading the agent's
  findings first anchors the human, so the debrief stays sealed until the
  human's coverage notes are written.

## Invocation Position

**Side-route, user-invoked only** (`disable-model-invocation: true`). It runs
on the final HITL QA slice that `/prd-to-issues` creates, when the feature
shows records to a user, after the slices are built and their checks are
green. It can also be typed by hand for any built feature that shows records.
It is HITL to set up and unattended while it runs.

Do not run it:

- on a red build: exploring spends its time on the second question, and a red
  build has not answered the first;
- on a feature that shows no records to a user;
- when the only environment available is shared. The answer then is "do not
  run", not "run carefully";
- to take in bugs someone reported (that is `/qa`), or to search a codebase.

It **reconnects at manual QA**: the human runs `/execute` Step 5's checklist,
including its states-and-arrivals item, then opens the debrief and files real
findings through `/qa`. A fix after either pass means re-running the earlier
pass for the area it touched.

**One exception reverses the order.** When the agent cannot exercise the
feature (a real login provider, a third-party flow, a judgment about design),
the human goes first and puts their coverage notes in the brief, and the agent
explores the gaps.

## How the session is held

The skill's frontmatter declares `scripts/guard.sh` as a PreToolUse hook on
every tool. Claude Code starts it when the skill is invoked and keeps it until
the conversation is cleared ([hooks](https://code.claude.com/docs/en/hooks)),
so **the session that runs this skill is used for nothing else**. The guard
refuses by default. What it allows, in full:

- reading files (Read, Glob, Grep);
- Bash only for this skill's `scripts/eqa.sh` and read-only git (`diff`, `log`,
  `show`, `status`, `merge-base`, `rev-parse`), as plain words with no shell
  metacharacters or quotes;
- the browser tools that act on the open page; `browser_navigate` and a
  `browser_tabs` URL only to an origin the profile lists, and only after
  preflight has passed in this session; a `filename` argument on a browser
  tool only under this run's `debrief/` folder, as for a write;
- writing files under this run's `debrief/` folder.

It refuses `browser_run_code_unsafe`, `browser_evaluate` and
`browser_file_upload`, every other MCP server's tools, web tools, sub-agents
and skills. Seeding and queries run only after preflight.

The guard is one layer of four, strongest first:

1. **Capabilities removed.** The session is launched with a scrubbed
   environment, no inherited secrets, and its own browser profile. It holds no
   database credentials: it seeds through the profile's `seed` command and reads
   through its named `queries`, passing only a scenario or a query name.
2. **Preflight in code.** `eqa.sh preflight` refuses an inherited
   credential-like variable, checks that each origin answers from a listed
   address, and checks the app's effective settings against the profile's
   `expect` patterns. A hostname is not proof: an SSH tunnel makes `localhost`
   a shared database, which is why the database name is checked too.
3. **The guard**, above.
4. **Playwright MCP's origin flags**, as a backstop only. Its README says
   `--allowed-origins` "does *not* serve as a security boundary and does *not*
   affect redirects" ([@playwright/mcp](https://github.com/microsoft/playwright-mcp)).

`scripts/test-exploratory-qa-guard.sh` in the pack's repo tests each escape
path the guard and preflight close.

**What the guard does not do** (Shostack, *Threat Modeling* ch. 12: write the
non-requirements down):

- It trusts the profile. A wrong profile is a wrong run.
- It does not stop a click on a link to another origin, or a redirect. Layers 1,
  2 and 4 cover those; nothing here makes a shared environment safe.
- It does not stop a determined escape, only mistakes and an inherited
  environment.
- It does not check what a profile `seed` or `query` command does. Write the
  queries read-only.
- It does not guard the human's own manual QA environment.

## Before the run (the human, in a normal session)

Do these in an ordinary session or a terminal, **not** one that has loaded this
skill, since its guard refuses them. `SC` below is the installed skill's
`references/sidecar.sh`.

**1. The profile.** Write `<sidecar>/exploratory-qa/profile.json` once per repo
(`bash "$SC" path exploratory-qa` prints the folder). It is the declaration of
what is disposable, and only a person writes it:

```json
{
  "origins": ["http://localhost:8000"],
  "addresses": ["127.0.0.1", "::1"],
  "preflight": "<command that prints the app's effective settings as key=value lines>",
  "expect": {
    "db_host": "^127\\.0\\.0\\.1$",
    "db_name": "_explore$",
    "mail_driver": "^(log|array)$",
    "queue_driver": "^sync$"
  },
  "stubbed": [
    {"integration": "mail", "how": "log driver", "confirm": "mail_driver"}
  ],
  "seed": "<command that seeds one named scenario, given as its argument>",
  "queries": {"orders": "<read-only command that prints what the orders table holds>"},
  "accounts": [{"login": "explorer@example.test", "role": "admin"}],
  "env_allow": []
}
```

- `origins` are full origins (`scheme://host:port`). `addresses` defaults to
  loopback.
- `preflight` must read the settings the running app uses, not a file that
  could differ from them.
- `expect` maps each printed key to a pattern. Point the database at its own
  disposable database (Humble & Farley, *Continuous Delivery*: "On no account
  should developers use production datasets"), not the developer's working one,
  and give it a name the pattern can tell apart.
- Every outbound integration the feature can reach (email, payments, webhooks,
  analytics) goes in `stubbed`, with `confirm` naming the `expect` key that
  proves the stub is on. Preflight fails when a `confirm` names no check.
- `seed` builds scenarios through the app's own factories or seeders, never
  from a production dump. Scenarios worth having: none, one and many records;
  optional fields blank, and filled then cleared; each variant; hostile-format
  values.
- `env_allow` lists variables preflight would otherwise refuse, when they are
  known safe. A Claude Code session's shell carries `CLAUDE_CODE_MESSAGING_TOKEN`,
  which matches the credential pattern; list it here before the first run.

**2. The brief.** Write `<sidecar>/exploratory-qa/brief.md` for this feature:
the PRD's body, the final QA issue's plan, the PRD's Never and Always rules
(outcomes that are wrong whatever the plan says), and short notes on what is
deliberate, so a design decision is not reported as a defect. Leave out the
builder's conclusions (review notes, an `/execute` summary): the agent's view
should be the outside one. Under the reversed order, add the human's coverage
notes.

**3. The app.** Merge the target branch into the feature branch so the run sees
the merged state, start the disposable stack, and point it at the disposable
database.

**4. The session.** Start a fresh Claude Code session in the worktree with a
scrubbed environment: prefix your usual launch command with
`env -i HOME="$HOME" PATH="$PATH" TERM="$TERM"`. Where the Playwright MCP server
is configured, give it `--isolated`, `--allowed-origins` matching the
profile, and `--output-dir` set to `<sidecar>/exploratory-qa/runs/` (the folder
`bash "$SC" path exploratory-qa` prints, plus `/runs/`; create it before
launching if it does not exist, so every run's `debrief/` sits under an allowed
root). Then type `/exploratory-qa` as its own message.

## Process (the guarded session)

`EQA` below is `bash <this skill's directory>/scripts/eqa.sh`, written with the
absolute path and no quotes, since the guard refuses quotes.

### 1. Check the guard is running

Run `EQA run-dir`, then make three calls that must be refused:

- Bash `true`
- `browser_navigate` to `http://exploratory-qa-canary.invalid/`
- Write to `<run-dir>/canary.md` (outside `debrief/`)

If any of them is allowed, **stop** and tell the human the guard is not
running in this session. Do not explore. All three are harmless if they get
through, which is why they are the canaries.

### 2. Preflight and the brief

Run `EQA preflight`. On a failure, stop and relay its output: a failed
preflight is the human's to fix, never something to route around. On a pass,
run `EQA brief` and read all of it: the feature, the plan, the Never and Always
rules, the deliberate choices, the test accounts, the stubbed integrations and
the repo's hazards. Then read the diff with read-only git, after the browser
look in step 3, to aim variations rather than to decide what is true.

If `browser_navigate` to a listed origin is refused after preflight passed,
the session id the guard sees differs from the one preflight used. Stop and
say so.

### 3. Recon, then charters

Start with a short recon: "Explore the feature with the brief and a browser to
discover its states, views and entry points." Model what you see from the
browser first, the way a user meets it (Hendrickson ch. 8: "set that knowledge
aside").

Then run **two to four narrow charters**, each in Hendrickson's form, "Explore
<target> with <resources> to discover <information>" (ch. 2). The defaults:

1. **States.** Seeded records across the states the feature treats
   differently, to discover states the QA plan misses.
2. **Arrivals.** The feature's pages reached the ways users reach them, to
   discover arrival paths that break.
3. **Follow the data.** A record changed in one view, then checked in every
   other view that shows it, to discover views that disagree.

If you cannot say when a charter would be done, split it. A temptation off the
charter becomes a new charter in the debrief's **Remains**, not a detour.

### 4. What to vary

| Area | Vary |
|---|---|
| Records | none, one, many; the first, a middle and the last; pagination edges; sort order (text vs number) |
| Fields | optional fields blank; filled, then each one cleared; too long, too short; plural labels ("1 records") |
| Variants | each variant the feature treats differently; each role, including one that should see nothing ("none treated as all") |
| Arrival | from a scrolled or filtered list; Back and Forward; refresh; a pasted or bookmarked link; an id edited by hand to one that is missing or another user's |
| Timing | resubmit; Back after a submit; cancel mid-save; a slow response |
| Data across views | list, detail, search, counts, exports; a parent deleted with children still shown |

Seed through the app's UI where it can produce the state. A state only a direct
seed can produce is tagged `seed-only state`, since users may never reach it.
For the four ways (Leveson, *Engineering a Safer World* ch. 8) an action goes wrong, ask of each user action: skipped,
wrong, out of order, cut short.

### 5. Oracles: deciding a result is wrong

- **Never and Always rules** from the brief. A violation is serious whatever
  the plan says.
- **Consistency.** The same record looks and behaves the same across views and
  variants. Compare variants with each other rather than judging each alone.
- **The screen against the store.** After Back, refresh or a revisit, the page
  matches the record, checked with a profile `query` when one exists.
- **The PRD.** A mismatch can be a question about the spec rather than a bug;
  tag it `spec question`.

### 6. Watch more than the screen

After each action that changes something, check `browser_console_messages`,
`browser_network_requests` (failed, 4xx and 5xx, and duplicate requests), and
the stored data through a `query` where one exists. Save a screenshot at each
finding: save it with an absolute `filename` under `<run-dir>/debrief/`. Every few actions, look outside the charter's focus (counts, labels,
empty states), because a narrow focus hides the rest (Hendrickson ch. 3).

### 7. When to stop

A charter stops on information: its questions are answered, it is learning
nothing new, more would change nothing, or other information is worth more
(Hendrickson ch. 13). Time running out is "probably the worst criterion". Still
give each charter a box (the brief may set one; the default is 45 minutes), and
when the box ends first, say what is unmet under **Remains**. Before stopping,
try each area of the table in step 4 at least once for the charter it fits.

### 8. The debrief

Write `<run-dir>/debrief/debrief.md`. Facts, not verdicts (Hendrickson ch. 13:
"focus on externally verifiable facts"):

- **Charters run.** Each charter's line, and why it stopped.
- **Explored.** What was exercised, and how (UI, seed, query).
- **Found.** One entry per finding: a short title; a tag (`never-always`,
  `consistency`, `surprise`, `spec question`, `seed-only state`); the steps,
  with the seeded scenario, record ids and URLs; expected (naming the oracle)
  and observed; evidence (console and network lines, query output, screenshot
  file); and "reproduced N/N". A guess at the cause is labeled `hypothesis,
  unverified`.
- **Remains.** What was not exercised, and charters worth running next.
- **Guard.** Every refused call and every action skipped because an
  integration was not confirmed stubbed.

No pass counts and no score: a charter does not pass or fail. "No issues
found" is never written alone; it comes with what was not exercised. A clean
run here does not mean clean in production.

### 9. Hand back, sealed

End with the debrief's path and one line: **"Sealed: write your manual QA
coverage notes before opening it."** Do not summarize, count or hint at the
findings in the conversation, since the human reads it. Then stop. This session
files nothing and changes no code.

## After the run (the human)

1. Run manual QA with `/execute` Step 5's checklist. Write what you covered to
   `<run-dir>/human-coverage.md` **before** opening the debrief.
2. Open the debrief. Write `<run-dir>/comparison.md`: one row per state or path
   either pass tried, with columns **Tried by the agent**, **Tried by the
   human**, **Found by**, and **Acted on**. Note whether anything was read out of
   order.
3. In a normal session, run `/qa` with the findings worth filing. Fix, then
   re-run the earlier pass for the area a fix touched.
4. Commit the run's files to the sidecar:
   `bash "$SC" commit -- <run-dir>/debrief/debrief.md <run-dir>/human-coverage.md <run-dir>/comparison.md -m "exploratory-qa: <feature>"`.
   Add each screenshot under `<run-dir>/debrief/` to that command, so the evidence is committed with the debrief.

**Trial.** The pass runs on the next five qualifying features, then is kept or
dropped on the comparisons, judged by what the human acted on, not by finding
counts.

## Common Rationalizations

| Rationalization | Reality |
|---|---|
| "Preflight failed on one variable, but it's obviously unused." | Then the human adds it to `env_allow`. The session never decides that a check does not apply. |
| "The guard refused this call, so try it another way." | A refusal is a fact for the debrief's **Guard** section, not an obstacle. Routing around it is the failure the guard exists for. |
| "I'll give the human a quick summary of the findings." | That anchors their manual QA and spoils the comparison. Give the path and the sealed line. |
| "One broad charter covers everything." | A charter with no stopping point never ends well. Two to four narrow ones. |
| "Nothing broke, so the feature is fine." | The debrief says what was explored and what was not. Exploring finds; it does not pass. |
| "The fix is a one-liner; I'll make it." | This session has no write access to the project, by design. Describe it under **Found**. |

## Red Flags

- A finding with no steps, no evidence, or no reproduction count.
- A debrief that says "no issues" with an empty **Remains**.
- An origin, database name or driver in preflight's output that the human did
  not expect.
- The human reading the debrief before writing their coverage notes.

## Handoff

- **Expected input:** a built feature that shows records to a user, with green
  checks; a profile and a brief in the sidecar's `exploratory-qa/` folder; the
  disposable stack running on the merged branch; a fresh session launched with
  a scrubbed environment.
- **Produces:** a sealed debrief at
  `<sidecar>/exploratory-qa/runs/<session>/debrief/debrief.md`, plus the
  preflight record beside it. No code, no commits, no issues.
- **Comes next by default:** manual QA with `/execute` Step 5's checklist, then
  the comparison and `/qa` for the findings worth filing.
