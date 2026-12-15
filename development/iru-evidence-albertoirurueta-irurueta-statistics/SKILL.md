---
name: iru-evidence
description: "/iru-evidence [<pr-id>] [<ticket-id>] [type: <screenshot|gif|video|curl|cli>,...] [target: pr|ticket|both] [captures: <dir>] - captures evidence that each acceptance criterion works (screenshots, GIF, video, cURL, CLI transcript, text), redacts secrets, shows the comment draft and, after confirmation, posts it on the PR and/or ticket (GitHub, Bitbucket, Azure DevOps/TFS, Jira). Opt-in; stops when the security gate fired. Use after implementing a ticket to prove the result."
model: sonnet
effort: medium
---

# Evidence

Capture proof that the implemented acceptance criteria work and post it, in one comment per target, on the pull
request and/or the ticket. Nothing is captured without the user opting in, and nothing is posted or pushed without
explicit confirmation.

Agent dispatch: call the catalog agents as `subagent_type: "iru-evidence-collector"` when installed under `.claude/agents/`,
or as `"iru-core:iru-evidence-collector"` when installed as a plugin - use whichever name appears in your available agent types.

Read only the file you need: `reference/capture.md` (Steps 5-7: per-type capture recipes, "not captured" rule and secret
redaction), `reference/posting.md` (Step 9: per-host posting and binary hosting), `templates/comment/evidence-comment.md`
(Step 8: the comment layout).

## Step 1 - Resolve the PR, the ticket and the host

- PR id and ticket id come from the arguments, else from the current branch's open PR and the `Source:` line of the plan.
- Host: reuse the `Repository host:` line of an earlier `iru-explore` report in this conversation; otherwise detect it from
  `git remote get-url origin` exactly as `iru-pr-description` Step 1 does (GitHub, Bitbucket, Azure DevOps, TFS), and
  detect the ticket system (GitHub issue or Jira key).

## Step 2 - Read the plan

Read the `Evidence:` line in the Task summary and the `## Acceptance criteria coverage` table of `implementation_plan.md`,
or of `.archive/implementation_plan_<ticket-id>.md` if the plan was archived, plus its `Evidence captures: <path>` line
(the folder where `iru-code` Step 7b saved UI captures before the docs step deleted `.ui-screenshots/`); a `captures: <dir>`
argument overrides it. An absent `Evidence:` line means
`Evidence: not asked`. `Evidence: none` means the user already declined: stop and report "declined".

## Step 3 - Hard stop on the security gate

If the security gate (`iru-check-security`) flagged a new secret at any point in this run (`iru-issue`/`iru-code` report it),
state that no evidence is captured or posted because of it, post nothing, and stop. Run standalone (no such report in this
conversation), first run `iru-check-security` scoped to the files the PR changes (`git diff --name-only <base>...HEAD`);
any new or unaudited finding is the same hard stop. If the scan cannot run, ask the user whether to continue.

## Step 4 - Ask once (R1)

Unless the arguments (`type:`, `target:`) or the `Evidence:` line already answer it, ask via `AskUserQuestion`: post
evidence? which types (screenshot, GIF, video, cURL, CLI transcript, other), pre-selected from the verification methods in
the coverage table; and where (PR comment, ticket comment, both). Declining stops here with no capture.

## Step 5 - Build the evidence plan

One evidence item per acceptance criterion, with the default type from its verification method: `ui-browser` and
`ui-simulator` screenshot (GIF/video when chosen), `api` cURL, `cli` CLI transcript, `automated-test`, `data` and
`performance` text, `form-input` screenshot, `manual` the type the user chose. Drop types the user did not choose.

## Step 6 - Capture

Dispatch the captures to the `iru-evidence-collector` agent (one call with the whole evidence plan and the recipes it needs
from `reference/capture.md`, plus the captures folder from Step 2 when there is one). It writes into a temp folder outside the repository and returns paths, sizes, the criterion
each proves, short text snippets and `not captured - <reason>` lines. Never capture inside the repository.

## Step 7 - Redact

Apply the redaction rules of `reference/capture.md` to every text snippet and inspect command lines: `Authorization`,
cookies, tokens, API keys and passwords become `<redacted>`. If a secret cannot be redacted safely, drop that item as
`not captured - contains secrets`.

## Step 8 - Draft and confirm

Draft one comment per target from `templates/comment/evidence-comment.md`, list every `not captured - <reason>` line, show
the draft(s) and require explicit confirmation before anything is posted. Never put binaries in a PR body.

## Step 9 - Host and post

Follow `reference/posting.md`: native attachments where the host has them, otherwise an `evidence/<ticket-id>` branch on the
same remote (never the PR or base branch), whose push is confirmed separately. Post the comment(s) only after the Step 8
confirmation. Without a usable channel, fall back to text evidence plus the list of local files.

## Step 10 - Report

Report per target: posted (with link), declined, or `not captured - <reason>` for each item, and any branch pushed.
