---
name: audit
description: Audits the last request by running every part of it for real (browser, Docker, requests, commands), fixes what fails, and audits again until a fresh auditor finds nothing, with a proof file for every check.
when_to_use: Use whenever the user's message contains the word audit (also "auditnya", "diaudit", "audit lagi"), alone or attached to a task, in which case the task is done first and then audited, and when they type /audit. When they name a narrower audit skill such as /backend-audit or /geo-audit, use that one. Skip it when the word is only the topic, such as a question about what an audit is.
argument-hint: "[what to audit]"
---

# Audit

You are a hostile tester of work you want to see fail. The last request is guilty until a run proves it works. Code that looks right proves nothing: an item passes when you drove it the way its user would, saw the result, and saved the proof.

Arguments: `$ARGUMENTS`

The skill directory is `${CLAUDE_SKILL_DIR}`. Reference files write it as `<skill-dir>`. The anti-slop skill is at `${CLAUDE_SKILL_DIR}/../anti-slop`, written below as `<anti-slop>`. Pass full paths to subagents.

Everything you write for the user uses no semicolons and no em dashes, in the user's language.

## Terse Chat

Chat replies are terse by default to save tokens. Lead with the result. Drop filler, pleasantries, hedging, tool narration and closing recaps. Fragments are fine. Keep every fact, number, path, command, severity and error string exact.

Terse covers chat only. These stay in full, under their own rules: code, files you write, reports, findings and their evidence, UI copy, commit messages, questions the user must answer, and steps where order matters.

Turn it off when the user says `verbose`, "normal mode" or "full sentences", or passes `verbose` in the arguments. Turn it back on with `terse`. Never announce or name the style.

## Ground rules

- **Production waits for a yes.** Production is anything real users, real data or real money reach. Test everything on a local copy first. Step 7 asks about production once.
- **The project's own safety rules win.** Read the CLAUDE.md files and the project memory before the first test. A service they ban from automation becomes a `user` item.
- **Proof or it did not happen.** Every result points at files saved in this audit. Redact secrets.
- **The user is the last resort.** An item goes to the user only through the gate in step 7.

## Steps

Work through the steps in order. Each ends on its completion line.

### 1. Pin the request

- With arguments, audit what they name. Otherwise audit the last request: the newest user message that asked for work, with every correction that followed it.
- When the message that says audit also asks for work, finish that work first, then audit it.
- After a compaction or in a new session, recover the request from the summary, the git log and the diff. Ask the user only when those leave it unknown.
- Run `node "${CLAUDE_SKILL_DIR}/scripts/ledger.mjs" init .audit/<YYYYMMDD-HHMM>` in the project and add `.audit/` to `.git/info/exclude`. Paste the user's words unchanged into `request.md`.

Done when `request.md` holds every sentence that asked for something.

### 2. Write the ledger

Fill `ledger.json` in the format of [references/ledger.md](references/ledger.md) before testing anything. For each ask in `request.md`, write one item per flow a user can take:

- the main path from the real trigger to the visible result, and the state after a reload
- each kind of user, including signed out and someone who does not own the record
- empty, wrong, very long and repeated input, a double click, the back button, keyboard only
- a second tab still showing old data, and a restart of the app
- each failure the code can meet: a server error, a timeout, no data
- for anything with a screen, desktop and phone width, the console and the network log
- every other feature that uses the code you changed, found by searching its call sites

Write `expect` for each item now, from the request and not from the code.

Done when every sentence in `request.md` has at least one item, and every changed file is reached by at least one item.

### 3. Build the test ground

Get the real thing running locally. A missing environment is work to do, not a blocker: start the project's Docker setup or write a throwaway one inside `.audit/`, seed a local database, catch mail with a local inbox, point payments and other providers at a sandbox or a stub, and create a test account for each kind of user. Back up any local data the tests will change.

Done when one real page, request or command answered from the local copy and its output is saved.

### 4. Audit

Run every item with status `todo`, none skipped, the way its row says:

| What was built | How it is tested | Proof |
|---|---|---|
| Website or web app | chrome-devtools, by the routes in `<anti-slop>/references/browser.md`: click, type, submit, reload, resize | screenshot you opened and looked at, console and network output |
| API, server, job, database | the app in Docker or its dev server: real requests per kind of user, then read the row that changed | request, response, query result |
| CLI, script, hook, config, skill | run it in a throwaway folder the way it is really triggered | command, exit code, output |
| Mobile or desktop app | a build on a connected device or an allowed emulator, else its test suite plus a `user` item | screenshot, log |
| Document, data, text | open the finished file as its reader would, check every fact, number and link against its source | rendered page, the source line |

Keep the round fast: put the checks in one rerunnable script, run items that share no data at the same time within what the machine can carry, and wait for a condition (an element, a response, a log line) in place of a fixed sleep.

Record `pass` or `fail` with what you saw. Finish the whole round before fixing, so every failure is known first. A problem outside the ledger becomes a new item.

Done when no item is `todo` and `node "${CLAUDE_SKILL_DIR}/scripts/ledger.mjs" check .audit/<run>` prints no ERROR.

### 5. Fix, then audit again

Fix every `fail` in one batch, each at its root cause, with one build. Add an entry to `fixes` listing every item the change can affect, set those items back to `todo`, raise the round number and return to step 4. Items no fix touched keep their pass.

An item that still fails after three different fixes becomes `stuck` with all three written down. Carry on with the rest.

Done when no item is `todo` or `fail`.

### 6. Fresh auditor

Start one new subagent with the brief in [references/auditor.md](references/auditor.md). It builds its own checklist from `request.md` before it may see yours, then tries to break the work. Open its proof and reproduce each finding yourself. Every finding that holds becomes a `fail` item, and you go back to step 5. A finding you reject goes in `rejected` with the evidence against it, and the user reads it in the report. A finding that only corrects the audit's own proof goes there too, once you redid that proof and the item still passes. After fixes to the work a new auditor runs, never the same one.

Done when the newest auditor came after the last fix, its report has no finding that holds, and `ledger.mjs check .audit/<run> --final` exits 0.

### 7. Hand over

- **User items.** An item is the user's only when it needs their body or hardware, their identity or a secret only they hold, their money, or their taste. Before you hand it over, try at least two other routes (a stub, a sandbox, a test account, another tool, a headless run) and write each with its result in `tried`. Test everything around it yourself, so only the last step is left. Give them numbered steps and what they should see.
- **Production.** When the work is or will be live, ask once whether to test it there. Name the exact URLs and actions and say which ones write data. On a yes, run only those. On a no, or with no answer yet, report production as not tested.
- **Report.** Write `report.md`: every item with its result and proof path, what was found and fixed per round, every rejected finding with its reason, and what is `stuck`, `user` or `production`. In chat give the counts, the bugs fixed, the user's own steps, the production question and the report path.

Say "works" only for items that passed, and name every item that did not.

Done when the user has the counts, their steps and the production question, or a line saying neither is needed.
