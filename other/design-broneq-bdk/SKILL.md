---
name: design
description: 'Runs the design stage of a BDK Change, from its name, a tracker issue or an intent - opens the Change with intake, maps the code and the product, designs the user experience of a UI Change, grills the acceptance criteria when missing or vague, drafts the scenarios and key decisions, verifies them, then publishes the design as the BDK design comment of the issue (creates the issue for an intent, never rewrites its body) and creates the sub-issues of a split. Resumes from the run files. Use when a vague issue or an idea needs a design, when asked to "design" a Change or issue #N.'
argument-hint: '[change-name [revision request] | #<issue> | <issue URL> | "<intent>"]'
allowed-tools: Bash(${CLAUDE_PLUGIN_ROOT}/bin/bdk *) Bash(npx -y lavish-axi *) Read Glob Grep Write Edit Skill Agent SendMessage ToolSearch AskUserQuestion
---

Current BDK configuration of this project:

!`"${CLAUDE_PLUGIN_ROOT}/bin/bdk" config show`

Arguments: $ARGUMENTS

# Design

You compose the blocks below and publish the design to the tracker; you never do a block's work. Do not read the issue into the run files, map the code, write or fix the user experience, the acceptance criteria, the scenarios, the key decisions or the proposal in `issue.md`, or check the design yourself: the blocks do that. The only files you write are the entries of an AC changed outside BDK in `scope-log.md` and its restored line in `issue.md` (step 2), the body of a new issue `.bdk/runs/<change>/design/issue-body.md` (step 5), the `design/published.md` of each sub-issue with `design: none` and the `design/parent.md` of each with `design: full` (step 5), a publication record by hand for a tracker other than GitHub (step 5), and the index `.bdk/runs/<change>/explore/index.md`; `bdk tracker sync` writes the publication record `design/published.md` and `bdk adr accept` sets the status of the proposed ADRs (step 5), never you. Never commit, create a branch, ask the user to approve the design, or start the plan stage: the user approves the design by starting the plan (ADR-0041). Run each command on its own, without `;`, `&&`, pipes or `echo`, the Lavish poll too: the result shows the exit code, and a compound command falls outside this skill's grants, so it is denied or asks the user for permission.

The blocks:

- **intake**: start an agent with the Agent tool in the foreground (`run_in_background: false`), `subagent_type: "bdk:intake"`, prompt `Run the skill bdk:intake with the arguments: <issue reference>` for an issue, or `Run the skill bdk:intake with the arguments: --intent "<the intent, word for word>"` for an intent, `model` set to `models.intake.model` and `effort` set to `models.intake.effort`, each only when the configuration above sets it. It opens the Change: `source/issue.md` with the issue or the intent word for word, and `issue.md` with the issue's acceptance criteria verbatim as `AC-<n>` (`None.` for an intent or an issue that states none). Its reply names the Change (`Change: <change>`) and its AC.
- **explore**: start the explorers in parallel, each an agent with the Agent tool in the foreground (`run_in_background: false`), `subagent_type: "bdk:explorer"`, `model` set to `models.explorer.model` and `effort` set to `models.explorer.effort`, each only when the configuration above sets it, all of them in one message, so they run at the same time and the map takes as long as the slowest:
  - the code: prompt `Run the skill bdk:explore with the arguments: <change>`. It writes `.bdk/runs/<change>/explore/design-code.md`, the code map. Keep the agent ID it returns: the designer's follow-up questions go to it.
  - the prior art: prompt `Run the skill bdk:explore-prior-art with the arguments: <change>`. It writes `.bdk/runs/<change>/explore/design-prior-art.md`, the features of the repository that already do something similar and the building blocks the Change can reuse, at the level of the architecture; design-architecture chooses the base among them in a key decision.
  - the product, only when the configuration above has a `tools.e2e` item: prompt `Run the skill bdk:explore-product with the arguments: <change>`. It writes `.bdk/runs/<change>/explore/design-product.md`, how the product behaves today where the Change changes it, or replies `Skipped: ...` and writes nothing when the Change only adds.
  - the acceptance criteria, only when `### Acceptance` of `issue.md` holds an `AC-<n>`: prompt `Run the skill bdk:recon with the arguments: <change>`. It checks each AC that holds a condition on the code or names a symbol, file or count, and writes `.bdk/runs/<change>/explore/design-recon.md`, or replies `Skipped: no conditional AC` and writes nothing.
  - the UI, when `policy.design.ux` is `on`, or it is `auto` and the configuration above has a `tools.e2e` item with `driver: browser`: prompt `Run the skill bdk:explore-ui with the arguments: <change>`. It writes `.bdk/runs/<change>/explore/design-ui.md`, the screens the Change touches, their states, components and accessibility facts, or replies `Skipped: no UI surface` and writes nothing.

  When `policy.design.ux` is `auto`, the UI explorer did not start, and the front matter of `explore/design-code.md` now says `ui: yes`, start the UI explorer alone the same way, and wait for it: the code map found a UI surface the configuration did not show. Under `off` it never starts.

  Then build the index: list `.bdk/runs/<change>/explore/`, read the front matter of every file in it other than `index.md`, and write `explore/index.md` again whole with Write, one line per file (design and follow-up files alike), its stage, the dimensions of its `covers`, its question and summary:

  ```markdown
  # Explore: <change>

  - [design-recon.md](design-recon.md) (design; covers acceptance) <question> - <summary>
  - [design-code.md](design-code.md) (design; covers modules, callers, tests, constraints) <question> - <summary>
  - [design-prior-art.md](design-prior-art.md) (design; covers prior-art, building-blocks) <question> - <summary>
  - [design-product.md](design-product.md) (design; covers product) <question> - <summary>
  - [design-ui.md](design-ui.md) (design; covers ui) <question> - <summary>
  - [followup-01.md](followup-01.md) (design; covers callers) <question> - <summary>
  ```

  The dimensions let a later stage, the plan first, tell from the index alone whether the exploration is enough or which follow-up to order: `modules` (the modules the Change touches and the data flow through them), `callers`, `tests` (tests, test helpers and the commands that run them), `prior-art` (features of the repository that already do something similar), `building-blocks` (functions, modules and dependencies to reuse), `constraints` (ADRs and rules), and beside them `acceptance` (the recon of the AC), `product` (the product as it behaves today) and `ui` (the screens). A file whose front matter has no `covers` (written before it existed) gets `covers none`.

- **follow-up**: answer a `Needs explore: <question>` of the designer (step 3). Number the answer `NN`, two digits, one above the highest `explore/followup-NN.md` (01 without one). Continue the code explorer of this run with `SendMessage` (load it first with `ToolSearch` query `select:SendMessage` when it is listed only by name): `Follow-up <NN>: <question>`. Without its agent ID (no explore ran in this run) or the tool, start a new one as **explore** does: prompt `Run the skill bdk:explore with the arguments: <change> follow-up <NN>: <question>`, and keep its agent ID for the next follow-up. It writes `.bdk/runs/<change>/explore/followup-<NN>.md`. Several questions in one turn of the designer go to the explorer one after the other, each with its own `NN`. Then build the index again.

- **design-ui**: only when `explore/design-ui.md` exists. Start an agent with the Agent tool in the foreground (`run_in_background: false`), `subagent_type: "bdk:ui-designer"`, prompt `Run the skill bdk:design-ui with the arguments: <change>. Write the questions in <language>, the language the user writes in.` (with `<change> <revision request>` after a request; ` Ask on a Lavish page.` added when the user asked for a page), `model` set to `models.ui-designer.model` and `effort` set to `models.ui-designer.effort`, each only when the configuration above sets it. Keep the agent ID it returns. It writes `## User experience` into `issue.md` and the mockups `design/ui/*.html`, or fixes the section when the last report failed on it. It ends like design-architecture, with a frontier (`Grilling: UI frontier <n> of <change>`, questions `U<n>`) or `Page open: <page>`; handle them as step 3 says. It runs before design-architecture and its rounds end before the first architecture round, so you never show the user two frontiers whose answers depend on each other.

- **design-architecture**: start an agent with the Agent tool in the foreground (`run_in_background: false`), `subagent_type: "bdk:designer"`, prompt `Run the skill bdk:design-architecture with the arguments: <change>. Write the questions in <language>, the language the user writes in.` (with `<change> <revision request>` as the arguments after a revision request; `<language>` is the language of the user's messages; ` Ask on a Lavish page.` added when the user asked to answer on a page or in the browser), `model` set to `models.designer.model` and `effort` set to `models.designer.effort`, each only when the configuration above sets it. Keep the agent ID it returns. It writes the acceptance criteria into `### Acceptance` when the issue states none or only vague ones, grilled with the user first, then `## Acceptance scenarios` and `## Key decisions` into `issue.md` (and a proposed split into `design/split.json`), or fixes them when the last report failed. It cannot ask the user itself, nor start an explorer: it ends with `Needs explore: <question>` (a fact of the code the explore files do not hold), with `Needs user: SL-<n>` (an acceptance criterion only the user may change), with a frontier of questions (`Grilling: frontier <n> of <change>`), or, when the user asked for a page, with `Page open: <page>`, and writes no design; handle them as step 3 says, each time this block runs (the fix of step 4 too), for every frontier and every question.
- **verify-design**: start an agent with the Agent tool in the foreground (`run_in_background: false`), `subagent_type: "bdk:verifier"`, prompt `Run the skill bdk:verify-design with the arguments: <change>`, `model` set to `models.verifier.model` and `effort` set to `models.verifier.effort`, each only when the configuration above sets it. It writes the next `.bdk/runs/<change>/design/verify-N.md` and returns its verdict. Keep the agent ID it returns.

Start every block in the foreground (`run_in_background: false`) and wait for its result: the next step reads the file it writes. When an agent runs in the background anyway, end your turn with one line naming the running block; its notification resumes you, and step 2 finds where to start.

Before each block, tell the user in one line which block runs and which file it writes, e.g. `Mapping the code and the product: bdk:explorer agents write .bdk/runs/add-csv-export/explore/design-code.md and design-product.md`.

## 1. Check the configuration and the Change

When the block above says `BDK not configured: run /bdk:setup` or that the configuration is invalid, stop: run no block, write nothing, and reply with that line. Otherwise note `policy.design.ux` (`auto` when absent), `policy.questions` (`stop` when absent), `policy.budgets.verifier` (3 when absent), `tracker.kind` and `tracker.instructions`.

Read the arguments, the first match wins (ADR-0040):

1. The first word names the Change when `.bdk/runs/<word>/` exists; the rest, when there is any, is a **revision request**: what the user wants changed in the design.
2. An issue reference alone (`#42`, `42`, `owner/repo#42`, an issue URL): a Change to open from that issue. Run **intake** with it and take the Change its reply names.
3. Any other text: an **intent**, a Change to open from the user's words; the design grills its acceptance criteria and the publication creates its issue. Run **intake** with `--intent "<the text>"` and take the Change its reply names.
4. No arguments: take the only directory under `.bdk/runs/` other than `pr-<N>/` that holds an `issue.md`. With none or several, name what you found, ask which Change, issue or intent to design, and stop.

When **intake** stops, pass its reply on and stop. When `.bdk/runs/<change>/issue.md` is missing or has no `## Proposal` heading, stop: run no block and name `/bdk:design #<issue>` or `/bdk:design "<intent>"` to open the Change.

Done when you hold the Change name, the revision request if any, and the budget.

## 2. Find where to start

List `.bdk/runs/<change>/design/` and `.bdk/runs/<change>/explore/`, and check with Grep whether `issue.md` holds `## Key decisions` (the draft). The last report is `verify-N.md` with the highest N; read its frontmatter. Run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" run status <change>`: each file it names on a `stale:` line was written against an input that changed since (an edit of `issue.md` by hand or by another tool), and counts as missing below (ADR-0031). When it names the step `stale-after-execute`, stop: run no block, write nothing, quote its reason, and say that a design changed after a committed part needs the branch reverted or a new Change. Take the first row that matches:

| # | Files | Start at |
|---|---|---|
| 1 | `published.md` exists and the status names it on no `stale:` line | nothing to run: go to step 6 and report the published design |
| 2 | no `explore/design-code.md` and no draft | step 3, explore |
| 3 | no draft, `explore/design-code.md` says `ui: yes`, `policy.design.ux` is not `off`, and no `explore/design-ui.md` | step 3, the UI explorer alone, then on |
| 4 | no draft, `explore/design-ui.md` exists and `issue.md` has no `## User experience` | step 3, design-ui |
| 5 | no draft | step 3, design-architecture |
| 6 | no `verify-N.md`, or the last one is stale | step 4, verify only: the edit is checked before any draft runs |
| 7 | the last report says `verdict: fail` | step 4, starting with the fix |
| 8 | the last report says `verdict: pass` | step 5 |

A step whose current file exists never runs again; a stale one runs again.

**Check the spec.** Unless row 1 matches, run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" tracker check --run <change>` before any block: it checks the format of `issue.md` (headings, `AC-<n>` ids, scenario WHEN / THEN form) and names each AC that differs from the design last published (the `BDK design` comment kept in `issue.json`) with no scope-log entry `By: user` after that publication. Exit 0: go on. Exit 1:

- Each AC change it marks `not logged` was made outside BDK, by hand or in another session, and is never taken silently. When the user's message already says to keep that edit, that is the answer: record it as Keep below, and ask nothing. Otherwise, with `AskUserQuestion` available and `policy.questions` not `decide-and-record`, ask once: one call, header `AC changed`, one question per AC (at most four per call), naming its id, the text before and after, and that only the user changes an AC. Options: `Keep the edit` and `Restore the published text`. Keep: append an entry to `.bdk/runs/<change>/scope-log.md` with Edit, the next `SL-<n>`, as design-architecture writes one (`- Stage: design`, `- Date:`, `- AC:`, `- Before:`, `- After:`, `- Why: edited in issue.md outside BDK`, `- Options: keep the edit; restore the published text`, then `- Answers: SL-<m>` when an open entry names that AC, and `- By: user`). Restore: put the `before` line back in `issue.md` with Edit, then run `bdk run status <change>` again and take the row again. Otherwise (`decide-and-record`, or no `AskUserQuestion`): append the same entry with `- By: needs-user` and the edit under `After:`, unless an open entry (`By: needs-user` with no later `Answers: SL-<n>`) names that AC already; then stop as `Needs user` in step 3 says.
- Format problems: with a draft (`## Key decisions`), run **design-architecture** with `<change> Fix the format of issue.md: <each problem, as printed>` and run the check again; without one, design-architecture writes the sections next. When problems stay, stop: run no verifier, publish nothing, and quote them.

**A revision request** skips the table: the user is still shaping the design, and a verifier pass per revision is paid for nothing (ADR-0038). Without a draft, run step 3 with the request as design-architecture's arguments (`<change> <revision request>`); with one, run **design-architecture** with `<change> <revision request>` and answer its frontiers as step 3 says. When `issue.md` holds `## User experience` and the request is about what a user sees (a screen, a flow, a state, a mockup, the copy), run **design-ui** with `<change> <revision request>` first, answer its frontiers, then design-architecture with the same request: the scenarios and decisions follow the section. Then go to step 6: run no verifier and publish nothing, even when the last report passed. The design is verified once, when a call without a revision request publishes it: that call finds the edited `issue.md` and the stale report, so row 6 verifies it.

Done when you know the row and the check passes, or you revised, or you stopped.

## 3. Map and draft

1. Without `explore/design-code.md` and a draft: run **explore**, wait for every explorer it started, and build the index. Row 3 runs only its UI explorer, then builds the index again.
2. When `explore/design-ui.md` exists and `issue.md` has no `## User experience`: run **design-ui** with `<change>`, and answer each turn it ends with as below, until it writes the section. A Change without `explore/design-ui.md` runs no design-ui and is asked no UI question.
3. Run **design-architecture** with `<change>`. Until it writes the files, answer each turn it ends with:
   - `Needs explore: <question>` (one line per question): the designer needs a fact of the code that the files of `explore/` do not hold; facts come from an explorer, never from the user. Tell the user in one line which question goes to the explorer, run **follow-up** for each, then continue the same designer with `SendMessage`: `Explored: <each explore/followup-NN.md written, space-separated>`. Without the tool or the agent ID, run **design-architecture** again with `<change> Explored: <the files>`.
   - `Needs user: SL-<n>`: an entry of `.bdk/runs/<change>/scope-log.md` that only the user may decide (it changes an acceptance criterion) and the designer could not ask. Stop: run no other block, publish nothing, and reply with the entry's id, its AC and question, and that `/bdk:design <change>` in a session that can ask answers it.
   - `Grilling: frontier <n> of <change>`, or from design-ui `Grilling: UI frontier <n> of <change>`: the designer grills the user (`design/grilling.md` records it, `design/grilling-ui.md` for design-ui). Your reply is everything after that line exactly as the designer wrote it: it starts with the first question (`❓ **Q<n>**`, `❓ **U<n>**` from design-ui), with no line of your own before it (no preface, no heading) and none after it, the questions and their recommendations unchanged. End your turn there: the user answers in the conversation. Never ask the questions with `AskUserQuestion`, and never answer, summarise or settle one yourself. When the user replies, continue the same designer with `SendMessage` (load it first with `ToolSearch` query `select:SendMessage` when it is listed only by name): `Answers: <the user's reply, verbatim>`. Without the tool or the agent ID, run the same block again with `<change> Answers: <the user's reply, verbatim>`: it reads the questions from its grilling record. A later `/bdk:design <change>` without answers resumes at row 4 or 5, and the designer asks the same frontier again.
   - `Page open: <page>` (the user asked for a page): the page is where the user answers; the questions listed after that line are only for you to name. Tell the user in one line that the questions are on that page in the browser, then always wait with `npx -y lavish-axi poll <page>` in the foreground, whatever else the designer reports about the page; never ask the page's questions in your reply instead (Bash `timeout` 600000; run it again when it times out). Continue the same designer with `SendMessage`: `Answers: <the poll's output, verbatim>`. Do not summarise, interpret or settle anything in it: a note the user wrote may open a new decision, and only the designer decides that. When the poll is interrupted, or the user asks to stop waiting, do not poll again in this turn: answer what the user asked (a summary of the open questions, for one), name the page, say that answers given on the page stay queued and that `/bdk:design <change>` picks them up, and end your turn. A later run resumes at row 4 or 5, and the designer opens the same page again.

Done when `issue.md` holds `## Key decisions`.

## 4. Verify within the budget

Count the verifier passes you start in this run; at most `policy.budgets.verifier`.

1. When the last report is current and says `verdict: fail` (row 7, or a failed pass of this loop): when a `Must address` item names `"User experience"`, run **design-ui** with `<change>` first; it fixes those items. Then run **design-architecture** with `<change>`; it fixes the rest and keeps the scenarios in step with the section. A `Needs explore:` turn of a fix is answered as step 3 says, before the fix goes on. Then verify.
2. Verify: the first pass of this run starts the **verify-design** agent. A later pass continues the same agent with `SendMessage` (load it first with `ToolSearch` query `select:SendMessage` when it is listed only by name): `Verify the design of <change> again: the designers fixed it.` Without the agent's ID or the tool, start a new **verify-design** agent instead; the report numbers and open IDs come from the files either way.
3. Tell the user the verdict and the report path.
4. `verdict: pass`: go to step 5. `verdict: fail` with budget left: back to 1. `verdict: fail` with the budget spent: stop and publish nothing. Report the last report's path, its open `Must address` IDs, and that `/bdk:design <change>` continues with a new budget.

Done when the last report passes, or you stopped on a spent budget.

## 5. Publish

A verified design is published, never put to an approval question: the user approves it by starting `/bdk:plan <change>`, and changes it with `/bdk:design <change> <revision request>` (ADR-0041). In this order:

1. Collect every line of `issue.md` that starts with `Decided without the user:`, `Scope changed by the user:` or `Deviation:`, and the bullets of its `### Living documentation` (`- ADR:`, `- Module map:`, `- Glossary:`) (Grep, not a full read), for the report.
2. **Scope change to show.** Grep `.bdk/runs/<change>/scope-log.md` for its `## SL-` headings and `- Why:` lines. There is one when an entry has a number above the `scope_log` of the last `design/published.md` (above 0 without one) and its `- Why:` line does not start with `grilled:` (the acceptance criteria an issue or intent did not state, written from the user's answers, are its first statement, not a change of it). Then, when `.bdk/runs/<change>/design/intent.html` is missing, or its `<meta name="bdk-scope-log" content="SL-<n>">` names a lower entry than the log's last (Grep), run **design-architecture** with `<change> intent page` and wait; it writes the page. Open it with `npx -y lavish-axi .bdk/runs/<change>/design/intent.html`, as a Bash command of its own, and tell the user in one line that the intent page is open in the browser. Ask nothing.
3. **A Change opened from an intent** has no issue yet (no `.bdk/runs/<change>/issue.json`). Write `.bdk/runs/<change>/design/issue-body.md` with Write: `## Goal` with the `### Intent` of `issue.md` quoted, then `## Acceptance criteria` with each `AC-<n>` bullet of `### Acceptance` word for word. Then create the issue: `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" tracker create --title "<a short title of the change, from its ### Intent>" --body-file .bdk/runs/<change>/design/issue-body.md --run <change>`; it writes `issue.json` and leaves `issue.md` as it is. The intent is the consent to file it (ADR-0028). On an error, stop: quote it, and say that `/bdk:design <change>` publishes again.
4. **Publish the design**: `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" tracker sync --run <change> --publish design`. It adds `issue.md` as the `BDK design` comment of the issue (an issue artifact instead when `tracker.publish` is `artifacts`), or edits it in place when it exists; it never writes the issue's body. It writes `design/published.md` (the comment's URL, the last scope-log entry and the input hash) and prints the comment's URL.
   - `env/comment-changed`: someone edited the `BDK design` comment on the tracker since the run read it, and the tracker wins. Run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" tracker fetch <the issue's ref> --run <change>` (the ref from `issue.json`): it rebuilds `issue.md` from the comment and keeps the run's version as `replaced/issue.md`. Stop: name both files, and say that `/bdk:design <change>` verifies the tracker's version and publishes it, and that the run's edits come back with `/bdk:design <change> <revision request>`.
   - `env/tracker-not-github`: publish as `tracker.instructions` say: one comment headed `BDK design` holding `issue.md`, edited in place once it exists. Then run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" run inputs <change> --for design` and write `.bdk/runs/<change>/design/published.md` with the frontmatter below, the comment's link or id as `comment`.
   - Any other error: stop, quote it, and say that `/bdk:design <change>` publishes again.
5. **A split**, when `design/split.json` exists: run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" tracker split --run <change> --file .bdk/runs/<change>/design/split.json`; it prints `<key>: <ref> ..., design: <none|full>` per sub-issue. The sub-issues are the only issues BDK creates for a design; the parent's `BDK design` comment holds the whole design. For each, run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" tracker fetch <ref> --run <change>-<key>`. Then, by its design (ADR-0038):
   - `none`: this design settles it, so it runs no design of its own; its acceptance criteria (and scenarios, when this design wrote any for it) are published with this design. Run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" run inputs <change>-<key> --for design` and write `.bdk/runs/<change>-<key>/design/published.md` with `parent: <change>` and the `input:` block that command printed, and no `comment`. It starts at the plan.
   - `full`: it runs a design of its own, bound by this Change's key decisions. Write `.bdk/runs/<change>-<key>/design/parent.md` with the frontmatter `parent: <change>`, and one line saying that the parent's key decisions bind it. It starts at design.
6. **The ADRs**: when `### Living documentation` names ADRs (`- ADR: ADR-<NNNN>`), accept them with the issues that implement them: run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" adr accept --adr ADR-<NNNN> --adr ... --issue <ref> --issue ...`, one `--adr` per ADR and one `--issue` per sub-issue `<ref>` that the split printed, or, without a split, the issue's `url` from `.bdk/runs/<change>/issue.json`. It sets `status: accepted` and `issues`, and rewrites the ADR index; an ADR accepted already only gets the issues, so a run that stopped here runs it again. Each `/bdk:close` of those issues then derives the ADR's status. On an error, stop: quote it, and say that `/bdk:design <change>` finishes the publication.

A publication record you write by hand is this frontmatter and nothing else; `bdk run status` reads it and stops on any other key:

```markdown
---
comment: https://github.com/acme/ledger/issues/42#issuecomment-1
scope_log: SL-2
input:
  issue.md: 3b18e512dba79e4c
---
```

`comment` names the published comment; `parent` replaces it for a `none` sub-issue; `scope_log` names the last entry of `scope-log.md`, or `none` without an entry or a log; `input` is the block `bdk run inputs` printed, as printed: an edit of `issue.md` after the publication makes the record stale, and the design is verified and published again.

Done when `design/published.md` exists and every step above ran, or you stopped.

## 6. Report

Reply in a few lines. After a revision request, only: the scenarios and key decisions it changed (by heading), each scope-log entry and frontier of questions, and that `/bdk:design <change>` with another request revises again, while `/bdk:design <change>` alone verifies the design and publishes it. Otherwise:

- the files written in this run (`explore/design-recon.md` with its `Settles:` lines, `explore/design-code.md`, `explore/design-prior-art.md` with its closest prior art, `explore/design-product.md` or that the product explorer skipped and why, `explore/design-ui.md` and the mockups under `design/ui/` when the Change touches the UI, each `explore/followup-NN.md` with its question, `issue.md`, each `verify-N.md`, `intent.html`, `design/published.md`);
- the last verdict and the verifier passes used of the budget;
- every `Decided without the user:`, `Scope changed by the user:` and `Deviation:` line of `issue.md`, and every scope-log entry the intent page showed;
- the issue (created, for an intent) and the URL of the `BDK design` comment, each sub-issue created and each ADR accepted;
- after a publication, the next stage, which approves the design: `/bdk:plan <change>`, and that `/bdk:design <change> <revision request>` changes it instead; or after a split the first sub-issue that waits for none, `/bdk:plan <change>-<key>` for a `none` one and `/bdk:design <change>-<key>` for a `full` one.

End your turn there; nothing is committed.
