---
name: issue
description: Work the homelab backlog on the Gitea board. Without an argument, review the board (due dates, drift, stale cards) and propose what comes next; with an issue, check its real state and implement it; other text finds the issue first; "next" walks the In progress and Next columns with the user and resumes or starts one issue; "add" files a new issue, "done" closes one after a verified deploy, "import" turns the findings of a review note into issues.
argument-hint: "[#<n> | <text> | next | add <text> | done #<n> | import <note>]"
disable-model-invocation: true
allowed-tools: Bash(git status *) Bash(git diff *) Bash(git log *) Bash(git show *) Bash(gt issue list *) Bash(gt issue view *) Bash(gt issue timeline *) Bash(gt issue comment list *) Bash(gt label list *) Bash(gt milestone list *) Bash(gt milestone view *) Bash(gt project list *) Bash(gt project view *) Bash(gt search issue *) Bash(ssh mnemosyne-ro *) Bash(ssh boreas-ro *) Bash(ssh hephaestus-ro *) Bash(ssh zephyros-ro *) Bash(ssh daidalos-ro *) Bash(ssh eos-ro *) Bash(flux get *) Bash(kubectl get *)
---

The backlog lives in the Gitea issues of this repo and on the board „Homelab“
(project 1). The conventions are in `CLAUDE.local.md`, section "Issues
(Gitea)": labels, milestones, columns, how to call `gt` and how to move a
card. Read that section first; this skill does not repeat it. Issues lag
behind the repo like any note did: points get fixed in passing. So every mode
starts by checking reality, not by trusting the issue.

## Ground rules

- **Reads are free, writes ask.** Every `gt` write (create, edit, comment,
  close, `gt api`) goes through the `ask` rule; never batch writes into a
  script that bypasses it.
- **Invoking this skill is the request to edit the issues**, and in `import`
  and `done` also the vault notes that link them (only the lines of the
  items concerned). Other notes a change makes stale: name them, don't edit.
- **The repo wins.** A point the repo or the live system shows as done is
  done; record that (comment with the evidence) instead of building it again.
- **Done means deployed and verified.** Only `done` closes an issue and moves
  its card to Done (as long as the board has no workflow for that).
- Live checks read-only, only via the `-ro` aliases (`CLAUDE.local.md`).
  Physical devices and anything outside the sandbox (device settings,
  `~/.ssh`, purchases, router UI, Gitea or Hetzner web UI) are user steps.
- **Keep `gt` output small** with `--jq`. Raw `--json labels,milestone`
  expands every label object; output that large is saved to a tool-results
  file under `~/.claude/projects/`, which the Bash sandbox hides
  (`FileNotFoundError`) but the `Read` tool reads (`offset`/`limit`).
  Narrow a JSON query and run it again; plain text that cannot be narrowed
  (Actions job logs) read from that file with `Read`. Never discard output
  with `2>/dev/null`, `|| true` or a `--jq` on plain text.
- Issue text in English; the report to the user in German.
- One issue, or one tight block of related issues, per session.

## Mode: no argument — board review

1. Read the board: the open issues as one TSV line each,

       gt issue list --state open --limit 200 --json number,title,labels,milestone,due_date,updated_at --jq '.[] | [.number, .title, ([.labels[].name] | join(",")), (.milestone.title // "-"), (.due_date // "-")[:10], .updated_at[:10]] | @tsv'

   and the issues per column (`gt api
   repos/<owner>/<repo>/projects/1/columns/<col>/issues --paginate --jq
   "[.[].number] | @csv"` with the repo written out as in `CLAUDE.local.md`,
   for 2 Next, 4 In progress, 3 Done; a read, but it goes through `ask` like
   every `gt api`).
2. Report, each with numbers:
   - **Due:** open issues due within 30 days or overdue.
   - **Drift:** closed issues not in Done; open issues in Done.
   - **Stale:** cards in In progress without an update for 14 days.
   - **Blocked:** issues with `Status/Blocked`, one line on what they wait
     for and whether that has changed (cheap check only).
   - **Labels:** issues without exactly one `Priority/*` or without `Kind/*`.
   - **Milestones:** open/closed per milestone (`gt milestone list`).
3. Pick 2–3 candidates for Next: Critical before High before Medium,
   milestones before loose items, smaller and self-contained first. Cheap
   reality check of the candidates only (one `grep`/`git log` each): drop
   or flag what is already done.
4. Propose them with: priority, one line why now, rough size, user step yes
   or no, and the command to start: `/issue #<n>`. Offer the drift
   fixes (card moves) as one list. Stop; don't start the work in this mode.

## Mode: `next` — resume or pick from Next

Goes through the started and the queued issues and starts one. Finish
before starting: In progress comes first.

1. Read column 4 In progress and column 2 Next as in the board review,
   step 1, and the open issues with one `gt issue list` call (same command,
   the filter starting `.[] | select(.number | IN(<n>,<n>,…)) | ` with the
   numbers of both columns). A card missing from the result is closed.
   Closed issues in either column: report them as
   drift. Both columns empty: say so, propose `/issue` for a board review
   and stop.
2. Cheap reality check per card (one `grep`/`git log` each, as in the
   board review, step 3): flag what is already done or overtaken. For an
   In progress card, also what is left: the last `Refs #<n>` commit and
   the last comment.
3. Always show two tables as text first, In progress above Next, each
   ordered as in the board review, step 3: number, title, priority,
   milestone, due date, rough size, user step yes or no, result of the
   check (for In progress: what is left). The dialog in step 5 never
   replaces them.
4. Below the tables, propose the card moves the check suggests as one
   list, each with its reason: a card step 2 shows as done gets
   `/issue done #<n>` (only `done` closes); an overtaken or stale card
   goes to Backlog (column 1), an In progress card that waits goes back
   to Next (column 2). No question per card: each move goes through
   `ask`, where the user can reject it.
5. Ask which issue to start with exactly one `AskUserQuestion` call
   holding one single-select question, never as a plain-text question.
   Options: up to 4 cards, In progress before Next in table order, the
   recommended one first with "(Recommended)"; label `#<n> Resume` or
   `#<n> Start`, description the title plus one line from the check, so
   the question stands on its own. Cards shown as done are no option;
   further cards are reached via "Other", which also takes extra moves.
6. Exactly one issue gets started or resumed; the others stay where they
   are unless a move from step 4 was confirmed. Continue with mode `#<n>`
   from step 1 for it; its full state check replaces the cheap one. A
   resumed card is already in In progress: skip the move in its step 5.

## Mode: `#<n>` — work it

1. `gt issue view <n> --json number,title,body,labels,milestone,state` and
   the comments. Closed: say so and stop.
2. **State check.** Turn the issue into concrete claims (file contains X,
   alert Y missing, mode is 644, service binds 0.0.0.0) and check each
   against the repo (`grep`, `git log -S`/`--grep` for a fix commit) and,
   where the claim is about the live system, read-only on the host. Report
   per claim: still true / fixed (with commit) / not checkable (why).
   - All fixed: propose `done #<n>` and stop.
   - Partly fixed: propose a comment that narrows the scope.
3. **Context.** Read only what the issue needs: the vault notes and repo
   files it names.
4. **Conflicts.** If the issue collides with a rule in `CLAUDE.md` or
   `.claude/rules/` (example: SOPS until the user changes that section), stop
   and name the rule. A design decision: options with a recommendation, ask
   before writing code.
5. **Start.** Propose moving the card to In progress (column 4).
6. **Implement** under the normal rules of `CLAUDE.md`: surgical changes,
   docs in the same change set, verification, diff first if more than one
   stack. The commit proposal ends with `Closes #<n>`, or `Refs #<n>` when
   only part is done (then propose a comment saying what is left).

## Mode: `<text>` — find it

For an argument that is neither `#<n>` nor a mode word (`next`, `add`,
`done`, `import`).

1. `gt search issue <words> --state all --limit 10 --json
   number,title,state,updated_at` with the repo written out as in
   `CLAUDE.local.md`. All words must match: no hit, retry once with the
   one or two most specific words.
2. Show the hits, open before closed. None: propose `/issue add <text>`
   and stop. One open hit: name it and ask to continue.
3. The user picks one: continue with mode `#<n>` from step 1.

## Mode: `add <text>`

1. **Duplicates.** `gt search issue` with keywords, file and service names,
   open and closed. Found: propose a comment or an edit on that issue
   instead, show it.
2. **Idea or task.** Undecided ideas stay in `_Ideas/` (`CLAUDE.local.md`):
   propose a note there and stop. Work that does not end in a change to the
   repo or to a host's managed state is a vault checklist, not an issue
   (same section): say so and stop.
3. **Facts.** Check claims in the text cheaply; write "verified YYYY-MM-DD"
   or "unverified" into the body.
4. **Draft.** Title (imperative, English), body (problem, evidence with file
   and line, "Done when:", source note), labels per `CLAUDE.local.md`,
   milestone if it serves one, deadline only for a real date. Show the draft.
5. On confirmation: write the body to a file in the scratchpad and create
   with `--body-file … --project 1`. Report number and URL.

## Mode: `done #<n>`

For an issue whose fix the user has pushed.

1. Verify it is live the way the `deploy-check` skill does (deploy log,
   container state, the metric/alert/route the fix added). Not live or not
   verifiable: report, leave the issue open. A fix to the CI itself is
   proven by its Actions job log: run id from `gt api
   "repos/<owner>/<repo>/actions/runs?limit=5"`, job id from
   `…/actions/runs/<run>/jobs`, log from `…/actions/jobs/<job>/logs`
   (plain text). The ids `actions/tasks` lists are task ids, not job ids.
2. Find the commit: `git log --oneline --grep "#<n>"`, else `-S` on the
   changed files.
3. Closed by the push (`Closes #<n>`)? Otherwise propose closing it with a
   comment: commit and evidence, one line each.
4. Propose moving the card to Done (column 3).
5. Vault notes that link the issue (`grep -rl "issues/<n>)"` in the vault
   subtree): name them; mark the line done only when this skill was invoked
   for it (`- … → [#<n>](…) ✅ YYYY-MM-DD`). Name notes the fix made stale.

## Mode: `import <note>`

Turn the open items of a vault note (review, host overview, topic note)
into issues. This is a one-pass migration per note.

1. Collect the open items: unchecked `- [ ]` lines and the measures section.
   Skip what is already linked to an issue.
2. **Classify each item** (rules in `CLAUDE.local.md`): task → issue;
   procedure step, personal setup, hobby or learning list, observation →
   stays a checklist; undecided idea → stays in the note. Already covered by
   an open issue → comment on that issue instead.
3. **Verify each task** against repo and live system like in `#<n>` step 2.
   Done → evidence for the vault, no issue.
4. **Draft list** in the scratchpad (absolute path in the report):
   A. done (evidence) · B. no issue, small (who does it) · C. issue drafts
   (title, priority, labels, milestone, evidence) · D. questions.
   Stop and let the user review it.
5. On approval: one body file per issue, then create them one call at a
   time, highest priority first; comments for the duplicates.
6. **Vault.** Back up the touched notes to the scratchpad (`tar`), then
   replace each migrated checkbox by its link (`- text → [#<n>](…)`), tick
   the done ones with evidence. Address each line by a unique substring and
   abort on zero or several matches. Set a review note's `status` to
   `Erledigt` once nothing in it is open.

## Report

German, informal "du"; identifiers, paths and commands in English.

```
## Issue: <#n Titel | Board-Review | Next | Import <Notiz>>

STAND
- <Behauptung> — noch offen | erledigt in <hash> | nicht prüfbar — <Beleg>

UMGESETZT / GITEA / VAULT
- <was geändert wurde: Repo, Issues, Karten, Notizen>

DEIN SCHRITT
- <manuelle Schritte, Geräte, Deploy>

NICHT GEPRÜFT
- <was und warum>

VERALTETE NOTIZEN
- <Notiz> — <welche Aussage>
```

For the board review, replace STAND with the sections of step 2 and end
with the candidates. For `next`, STAND is the tables of step 3, then the
moves of step 4 and the picked issue; the started issue then follows the
`#<n>` report. End
with the commit proposal when the repo changed.
