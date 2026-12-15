---
name: pr-monitor
description: >
  Monitor PR status — CI checks, review bot findings, unresolved conversations — and
  address + resolve bot comments. After pushing fixes, waits for and handles new bot
  review comments before declaring merge-ready.
  Use when asked to "check PR status", "monitor this PR", "check CI", "resolve PR
  comments", "address review comments", "mark conversations resolved", or when waiting
  on a PR to be merge-ready.
  NOT for: initial code review (use pr-review), post-merge cleanup (use land-task), or
  reviewing the diff itself.
skills:
  - fable-mode
allowed-tools:
  - mcp__sequential-thinking__sequentialthinking
---

# PR Monitor

Follow Steps 1-5 in order. **You may NOT report merge-ready or "ship" until Step 5,
and Step 5 has prerequisites that reference every prior step.** Skipping ahead means
the prerequisites fail and you must go back.

This skill evaluates, replies to, and resolves bot review threads (qodo,
CodeRabbit) as part of the authorized workflow. When ship-check carries `--report`,
or its orchestrator's own model is outside Anthropic and OpenAI, evaluate and report
only: do not edit, commit, push, reply, resolve, post PR comments, or write Inbox
notices or their checkpoints. Preserve that restriction in every wake prompt.
Keep unfixed security findings and attack details in private session records
(session logs or private notes) in every mode. This overrides this
skill's public replies and non-thread finding instructions; public output carries
only coverage and safe change/test descriptions.

## Step 1: Determine the PR

- If a PR number or URL is given, use that.
- If on a feature branch:
  ```
  gh pr view --json number,title,url,state,statusCheckRollup,reviewDecision,comments
  ```
- If no PR exists, say so and stop.

Record `owner`, `repo`, and PR `number` for API calls below.
Use that repository throughout: add `-R OWNER/REPO` to the `gh pr` and `gh run`
commands below. The REST paths and GraphQL query already name the repository.

## Step 2: Run a full status pass

Run all five checks. You re-run this exact step during follow-up (Step 4), so be
consistent. A finding about a cost the maintainer dismissed in an earlier round (a
tradeoff they chose) is reported once as one line citing the dismissal, and is not
argued again in a later pass unless the evidence it rested on changes.

In OpenCode, begin each pass by reading the PR's state and head SHA, for example
with `gh pr view <PR-URL> --json state,headRefOid`. Stop this run's identified loop
if the PR is merged or closed, before handling findings or scheduling another pass.
For an open PR, use the head SHA in **OpenCode loop scheduling** below.

### 2a. CI checks
```
gh pr checks <number>
```
Report: passed / failed / pending. For failures: `gh run view <run-id> --log-failed`.

### 2b. Review decision
```
gh pr view <number> --json reviewDecision,reviews,latestReviews
```
Report: approved / changes-requested / pending. List reviewers.

### 2c. Unresolved review threads
```
gh api graphql --paginate -f query='query($endCursor: String) {
  repository(owner: "OWNER", name: "REPO") {
    pullRequest(number: NUMBER) {
      reviewThreads(first: 100, after: $endCursor) {
        nodes {
          id isResolved
          comments(first: 5) {
            nodes { databaseId author { login } body path position createdAt }
          }
        }
        pageInfo { hasNextPage endCursor }
      }
    }
  }
}'
```
The query paginates all threads and previews the first five comments per thread.
Read every inline comment from 2d's paginated endpoint for the complete replies;
the preview does not establish full comment coverage.

List each UNRESOLVED thread: author, file/line, summary, and classify as one of:
- **Bot** -- author is a known review bot (qodo-merge-pro, coderabbitai, umm-actually, etc.)
- **Claude** -- author is a human account but the comment body contains a Claude
  footer (see classification rules below)
- **Human** -- everything else

**Record the unresolved count** -- you compare it after follow-up in Step 4.

#### Claude comment detection

Classify a comment as Claude only when its own unquoted attribution footer contains
one of these strings (case-insensitive):
- `Claude Code`
- `Co-Authored-By: Claude`
- `Generated with Claude`

A prose mention or quoted footer remains Human unless agent authorship is established.

These comments come from human-owned GitHub accounts but were authored by a Claude
agent. They are classified separately so they can be auto-handled like bot comments.

### 2d. Findings outside inline threads (reviews + issue comments)

Inline threads are not the only surface bots use: Sourcery puts "Overall
Comments" in the review BODY, and qodo and others post PR-level issue
comments. Neither appears in `reviewThreads`, so a thread-only pass silently
misses them. **This step is mandatory** — it is not supplementary to 2c.

Fetch all three surfaces with pagination: review bodies, PR-level issue comments,
and inline review comments. The inline endpoint supplements 2c's thread view.

```
gh api repos/OWNER/REPO/pulls/NUMBER/reviews --paginate --jq '.[] | {id, user: .user.login, submitted_at, body}'
gh api repos/OWNER/REPO/issues/NUMBER/comments --paginate --jq '.[] | {id, user: .user.login, created_at, body}'
gh api repos/OWNER/REPO/pulls/NUMBER/comments --paginate --jq '.[] | {id, user: .user.login, created_at, path, body}'
```

**Classify every comment** — not just bot-authored ones. Use the same
classification as 2c review threads:
- **Bot** — author is a known review bot (qodo-merge-pro, coderabbitai,
  sourcery-ai, umm-actually, etc.)
- **Claude** — author is a human account but the body contains a Claude
  footer (see 2c classification rules)
- **Human** — everything else
- **Pipeline** — the body contains this pipeline's own footer
  (`🔍 ship-check`) — these are the pipeline's own prior replies, skip them

**Proof-of-work listing.** For each non-pipeline comment found, output a
one-liner before evaluating:
```
Issue comment #<id> (<author>, <classification>): <first-line summary>
Review body #<id> (<author>, <classification>): <first-line summary>
Inline comment #<id> (<author>, <classification>): <path> — <first-line summary>
```
This listing is mandatory — it proves you fetched and read every comment.
If the listing is empty, state "0 issue comments, 0 review bodies with
findings, 0 inline comments" explicitly.

**Review bodies are NOT summaries — parse them for embedded findings.**
Bot review bodies routinely contain findings that were NOT posted as inline
threads — nitpicks, low-value suggestions, and "Overall Comments" that the
bot triaged below its inline-comment threshold. These body-only findings
are invisible to the 2c thread pass and are the most commonly missed class
of bot feedback. A review body is never pure boilerplate if it contains
code suggestions, diff blocks, or file-specific recommendations.

How to parse review bodies:
1. **Look for the "Prompt for AI agents" section** (or equivalent). Bots
   like CodeRabbit include a machine-readable flat list of ALL findings —
   both inline-thread and body-only — formatted specifically for AI
   consumption. This is the canonical finding list. Dedupe against 2c
   threads: anything in this list that does NOT have a corresponding
   inline thread is a body-only finding that needs evaluation.
2. **Expand `<details>` blocks.** Findings are often nested inside
   collapsed sections labeled "Nitpick comments", "Suggestions",
   "Low-priority", or similar. Do not skip collapsed sections — they
   contain actionable items the bot deliberately included.
3. **Ignore the bot's own severity labels** (`Trivial`, `Low value`,
   `💤`) when deciding whether to evaluate. The pipeline evaluates every
   finding on its own merits — a "trivial" nitpick may be a real
   simplification worth applying. Only the valid/false-positive assessment
   matters, not the bot's priority label.

**Record the count per review body**: "Review #<id>: N body-only findings,
M already covered by inline threads." A disposition of "summary — no
findings" for a review body containing specific code suggestions or diff
blocks is a miss — this is the primary failure mode for review body
handling.

Dedupe against 2c — a finding that also exists as an inline thread is
handled once, in the thread flow. Skip items already handled: compare
against the review/comment IDs recorded on prior passes and against your
own footer-marked replies. **Record the IDs of items you handle** so
follow-up passes don't re-litigate them.

**Evaluate every unhandled ID, regardless of timestamp.** After any re-review
event, list comments from BOTH endpoints (inline review comments and issue
comments) with `id` and `created_at`. Use timestamps to associate comments with
re-review or push events, never to exclude an unhandled ID. Repeated body text
alone does not establish that you re-read the same comment — a "duplicate posting"
verdict requires two distinct comment IDs. The known failure this prevents: an
issue-comments-only query re-read a round-1 comment as a "duplicate" on
two consecutive re-reviews while the bot's actual new findings — posted as
inline review comments — went unseen and unhandled.

### 2e. Merge readiness
```
gh pr view <number> --json mergeable,mergeStateStatus
```
Summarize blockers: failing CI, missing approvals, unresolved threads,
unanswered non-thread bot findings, conflicts. Unknown mergeability remains a blocker.

**Merge a moved base branch only when the PR needs it.** Being behind the base is
NOT a reason to merge: the base's commits had their own reviews, GitHub merges the
PR onto the current base, and a merge restarts CI, the review bots and any live test.
On every pass, fetch the base and check whether the PR branch already contains it:
`git fetch origin <base>` then `git merge-base --is-ancestor origin/<base> HEAD`.
When it does not, merge the base only when one of these holds:
- `gh pr view <number> --json mergeStateStatus` reports `DIRTY` (a conflict) or
  `BEHIND` (a branch rule requires an up-to-date branch).
- `git diff HEAD...origin/<base>` touches a file the PR changes, a function or type
  the PR calls, shared configuration, a dependency or the build.

Otherwise leave the branch alone and report "behind <base> by <n> commits,
independent of this PR; no merge" (`<n>` from `git rev-list --count HEAD..origin/<base>`).
- Wrong: merging main because it gained unrelated commits, which restarts every
  check and any live test for nothing new.
- Right: a `CLEAN` PR whose files don't overlap the new base commits stays at its head.

When a merge is needed, apply these exceptions before taking it on:
- When the project's instructions or a coordinating lead own base updates, report
  the moved base to them and follow their instructions instead.
- When the project has live-test rules for the PR, follow those.

If this run will merge the base into a formerly merge-ready PR, first follow
`${CLAUDE_SKILL_DIR}/references/merge-ready-inbox.md`'s withdrawal steps. Merge the
base into the PR branch (never rebase: a merge needs no force push and keeps every
commit ID). If the merge conflicts, abort it (`git merge --abort`) and ask the
maintainer. Otherwise push and run Step 4's follow-up check.

In OpenCode, complete the required Step 3 work this pass is authorized to perform.
If checks or approvals remain pending, follow Step 5's **Blocked verdict withdrawal**.
Then use **OpenCode loop scheduling** and end the turn. Do not repeatedly poll
inside a busy turn.

## Step 3: Handle findings

> **Every reply this step posts carries the pipeline attribution footer**
> (`\n\n---\n*🔍 ship-check · pr-monitor · <model-id>*`) — never the
> generic direct-post "Claude Code" line. If you were posting outside a
> pipeline earlier in the session, the footer switches the moment this
> skill is running — re-read this line before the first reply of every
> monitoring cycle.

When the run's permitted operations are report only (a `--report` run, or a
ship-check whose orchestrator's own model is outside Anthropic and OpenAI), this
step edits, pushes, replies and resolves nothing and lists each fix as a
recommendation with its exact change.

Before the first local edit on a formerly merge-ready PR, read and follow the
withdrawal steps in `${CLAUDE_SKILL_DIR}/references/merge-ready-inbox.md`. Skip
withdrawal in report-only runs.

A user's hold on PR changes ("no PR updates", "only fix high-priority bot comments")
stops commits, pushes and other description edits; it NEVER stops this step's replies
and resolves, or the PR's Live Test Results section. Answer and resolve each bot
thread as usual, and report a finding the hold keeps from being fixed with its
recommendation.

- Wrong: under "no PR updates", leave a bot thread unanswered because a reply would
  update the PR.
- Right: reply with the finding's disposition, resolve the thread, and push nothing.

In a run that may edit, when the project keeps a task board and this round's fixes
are a batch of proposals, check the board for a card covering the same change before
applying them; report each overlap and apply the rest.

### Every valid finding goes through `triage-finding`, when it is available

If a `triage-finding` skill is available, evaluate every finding in this round first
(item 1 under "Bot threads"), then run it once with every valid finding in the
round, before you fix any of them: the ones you expect to fix, the ones you will
not fix in this PR, false positives included, and every finding a person raised.
Pass each finding's author (bot, Claude-authored, or person) and what this run may
do: edit, push, reply, resolve. Act on its result for each finding: fix only what it
returns as `Fix`, and do not fix, reply, resolve or ask again on your own. A pending
finding is not routed again until it settles. Where the steps below say to fix a
valid finding or to ask the user, its result replaces that step. Without the skill,
continue as below.

### Findings that would restore a cut

A cut list holds the pieces the user decided to remove this session (the ship-check
skill's "Design pass", step 6). A session holds one in a ship-check run, and after
the design pass that Step 5 (Final report) runs when this skill runs outside
ship-check. When this session holds a cut list, NEVER apply a finding that would
put a listed piece back: not from a bot thread, not from the item-4 sweep under
"Bot threads", and not in "After handling all threads".
- **With `triage-finding`:** pass it the cut list as a standing disposition (a
  decision already made, which covers every finding this session), and post the
  reply its result gives, as the section above says.
- **Without it:** reply "The maintainer decided not to change this: [reason]" with
  the footer, and resolve a bot thread after the reply.

New evidence that the cut's case is common after all goes to the user, and the
piece stays cut until the user decides.

### Bot threads (qodo, CodeRabbit, etc.)

For each unresolved bot thread, do items 1–4 in order. Items 5 and 6 (reply, then
resolve) run after the round's fixes are committed and pushed ("After handling all
threads"), so each fix reply names a commit the PR already has.

1. **Evaluate**: valid finding or false positive? Check against AGENTS.md conventions.

   **There are only two outcomes: valid or false positive.** Do NOT invent a third
   category. The three checks below do not add outcomes: they decide whether item 3
   fixes a valid finding in this PR.
   - **New handling with no realistic scenario is a finding this PR won't fix.** A
     **defect** is code wrong for what its own contract covers (its signature, every
     documented promise, the failure behavior of the operations it performs),
     whatever today's callers do; items 3 and 4 fix it. **New handling** is code, a
     test or a doc paragraph for a scenario outside that contract (an action the
     docs don't support, an unlikely chain of events). When nothing shows the
     scenario is realistic (a traced code path, the owner's recorded usage, an
     issue, a documented workflow), or it is realistic but costs little when hit,
     the finding goes to `triage-finding` with the round's other findings; without
     that skill, ask the user, stating the scenario, its cost and what evidence
     was searched. However small the fix, never write the handling unless
     `triage-finding` returns `Fix` or the user approves it. A security finding's
     scenario is the attacker's cheapest path, which counts as evidence.
   - **After the review cap, small fixes with no user-visible impact stop.** This
     skill carries a default cap on bot review rounds per PR (see "The review
     cap", at the end of item 4). From the round after the cap, a valid finding
     whose small fix changes nothing a user can see (wording, a comment, a name, a
     formatting choice) is reported with the round count, not fixed; behavior
     defects are still fixed. A test that changes what is asserted, and a wrong
     fact in a doc or an error message, are user-visible, so they are still fixed.
   - **A doc sentence is wrong only when it misleads its reader.** The ship-check
     skill's "Copy and claims" holds the test: name the document's reader, the case
     they meet and what they would do differently. When one has no answer, the
     sentence stays, in any round, even though the code has a case the sentence does
     not cover. Give `triage-finding` the missing answer with the finding. Without
     that skill, reply "Not changing this: [what the reader does with the sentence,
     and why that is right]." and resolve the bot's thread.

   On valid versus false positive, in particular (the fix guidance in these bullets
   applies without `triage-finding`; with it, its result decides each fix):
   - **"False positive" means the finding is factually wrong** — the code pattern it
     describes does not actually exist, or the behavior it warns about cannot happen.
     "The code was already like this" is NOT a false positive — it's a valid finding on
     pre-existing code. If the finding describes a real issue (unsafe cast, missing
     validation, incorrect type), it is valid regardless of when the code was written or
     why it appears in the diff.
   - **"Pre-existing" is not a reason to skip.** If the PR touches the code path a
     finding describes — even if the underlying pattern existed before — it is in scope.
     A PR that widens a filter or adds a code path inherits the obligations of that path.
   - **Formatter-exposed code is in scope.** When prettier, eslint --fix, or any
     formatter brings pre-existing lines into the diff, and a bot flags something real
     about those lines, that is a valid finding — not a false positive. The formatter
     created an opportunity to fix it. Evaluate fix effort the same way you would for any
     valid finding: if the fix is straightforward, fix it now.
   - **"Out of scope" is not yours to declare.** Only the user decides scope. With
     `triage-finding`, its result settles each valid finding. Without it: if a
     finding is valid and the fix is reasonable effort, fix it; if it's genuinely high
     lift (major refactor, new async boundary, architectural change), describe the effort
     and ask the user — don't defer it unilaterally.
   - **"Cross-cutting" requires a count.** Before dispositioning a valid finding as a
     cross-cutting refactor or too large, grep the actual sites and state the numbers:
     files touched, import sites, net line change. A contained, net-neutral move — a
     handful of files, no interface or behavior change — is reasonable effort; do it
     now. (A fixture-consolidation finding dispositioned "valid but out of scope" was
     implemented by the author 4 minutes later: 4 import sites, net-neutral diff.)
   - **"Belongs in a separate PR" is not a valid disposition.** Assess the lift. If
     it's a few lines, fix it now. If it's large, present the tradeoff to the user, or
     follow `triage-finding`'s result when it ran. A superseded approach, one a planned
     follow-up would replace, is a different case from lift: it is reworked in the open
     PR whatever the size, even when the PR is merge-ready, because "merge now, fix in
     the next PR" asks the user to review an approach that will not survive.

2. **Report as a one-liner** before acting:
   ```
   Thread 1 (callback naming): Valid — AGENTS.md requires descriptive params → fixed
   Thread 2 (broken-link guidance): Valid — vault_find_orphans is wrong tool → fixed
   Thread 3 (truncated sentence): False positive — line 621 is complete
   ```

3. If `triage-finding` returned `Fix` for it, or, without that skill, if it is valid,
   a defect or evidenced handling, and not a small no-impact fix past the
   review cap (all three as item 1 defines them): **make the code fix**.
   Before writing it, read what the unit it lands in is responsible for and who it
   serves (the function's docstring, the module's header, the doc section's lead);
   a fix that does not fit that sentence goes to the unit that owns it, or changes
   the sentence and says so. A finding describes a symptom; it never says what a
   unit is for, and a fix shaped only by the finding (a shared helper for two
   sites, a caveat in the document's wrong vocabulary) is how the next round's
   findings are made.
   If the lift is unclear, assess it first (how many lines? does it need tests? does it
   change an interface?) and state it in the one-liner. Without `triage-finding`, fix
   anything that's reasonable effort and escalate to the user only when the fix is
   genuinely high lift.
   Every fix to prose or a diagram, a bot's wording suggestion included, follows the
   ship-check skill's "Copy and claims" instruction.

4. **Sweep the class repo-wide, before you commit.** A bot flags instances; the next
   pass flags the sibling you left, and the point-fix loop is how a PR ends up with
   100+ comments. Generalize each valid finding to the pattern it represents — the
   same claim on another doc surface, the same code shape in another function, the
   same missing guard on another entry point — then fix every instance in the SAME
   commit. When you sweep a document claim to sibling documents, judge separately what
   each document's reader needs ("Copy and claims").

   **Run the search, don't recall it.** Name a search term that finds the flagged
   pattern, such as the old value or the code shape, then search the whole repo:

   ```
   rg -n "<the flagged term, path, default, env var, or code shape>" .
   ```

   The search is repo-wide and unfiltered. Do NOT narrow it to the PR's changed files,
   to the file the bot flagged, or to a single directory — a sibling surface outside
   the diff is exactly the one the review bots flag on their next pass. A doc fact (a
   path, a default, an env var, a tool name) typically lives in the README, the example
   env file, the server config, and inline comments at once, so enumerate every hit,
   then separate the ones carrying the flagged claim from coincidental matches of the
   same string.

   Print the receipt before committing — this line is mandatory:
   ```
   Sweep "<search term>": N hits repo-wide — fixed in <surface, surface>; M hits already correct; K coincidental matches
   ```

   **Wrong:** fix the README, commit, push. `.env.example` and `server.json` still
   carry the old value, so the review bots flag them on their next pass and the PR
   costs another full round.
   **Right:** `rg -n "<old value>" .` returns 3 files; fix all 3 in one commit; the run
   output reports "Sweep "<old value>": 3 hits repo-wide — fixed in README, .env.example, server.json".

   A class-wide fix converges the review; a point fix buys another full bot cycle for
   each sibling. The sweep never reopens or fixes a finding `triage-finding` logged, or
   one the user deferred or dismissed.

   **The review cap.** From the round after the cap, item 1's second bullet applies:
   no-impact small fixes are reported, not made. Count a PR's bot review rounds: one
   bot's batch of review comments on one pushed head (its inline and PR-level
   comments posted within a few minutes) is a round, so two bots reviewing the same
   push are two rounds. The default cap is **4** rounds. That default comes from a
   sample of 11 PRs, counted this way: the median PR's last round that changed behavior was round 3, and the
   cap adds one round to that. A test that changes what is asserted counted as a
   behavior change. Every Step 5 report states the round count and the cap in
   force. Override the default on a PR when you give the reason in that report:
   raise it while a round still finds behavior defects; lower it when the late
   rounds are all wording. Write an override as `cap=<N>: <reason>` in the report,
   so the next wake keeps it. Past the cap, item 4's sweep fixes only the siblings
   item 1 still fixes past the cap; no-impact siblings are reported with the finding.

   **The step-back.** After two consecutive fix rounds (a bot round or an audit round,
   then its fixes, then the next round) whose new findings fall in the same function
   and whose fixes touch the same guard or mechanism, stop before the next fix. For
   docs, skill text and templates, the test is instead two consecutive rounds whose
   new findings break the same rule in different passages (one class in the triage
   criteria's words, such as a conditional capability stated as universal); unrelated
   findings in one file do not count. A
   comment with no file and line does not count toward either test. Write the step-back
   in chat: do the findings share a cause; would a different approach remove the
   class, and what would it cost beside the next fix; is a class card cheaper than
   another round; has non-test code changed since the last design pass; has each
   finding been through `triage-finding`. Then offer the cap (fix this round, card
   the class) to the user; under a delegated run, decide it with the model guide's
   advisor and log the consult. This is the "stop and co-plan" rule placed where it
   applies; the class sweep above converges one finding's siblings, and the
   step-back converges the rounds.

5. **Reply to the comment** -- after the round's fixes are pushed, and BEFORE
   resolving, for EVERY bot comment.

   Since `gh` posts as the user's account, every reply MUST include an attribution
   footer. Use the pipeline's verified `Attribution model ID` when ship-check supplied
   one. A standalone run uses the current session's exact runtime model: Claude reads
   the family ID from system context; OpenCode uses its exact runtime identifier.
   Codex finds its own rollout under `~/.codex/sessions/` by matching its full
   `CODEX_THREAD_ID` to `session_meta.payload.id`. Read `turn_context.payload.model`
   from the latest turn at or before the post. Use
   `session_meta.payload.base_instructions.provenance.model` only when that turn
   has no model and no later rollout entry records a change of model. Never select
   a rollout by recency, cwd, or display name. If the exact ID cannot be verified,
   keep monitoring but stop before posting and report the attribution blocker.
   The footer format is:
   `\n\n---\n*🔍 ship-check · pr-monitor · <model-id>*`

   ```
   gh api graphql -f query='mutation {
     addPullRequestReviewThreadReply(input: {
       pullRequestReviewThreadId: "THREAD_ID",
       body: "YOUR_REPLY\n\n---\n*🔍 ship-check · pr-monitor · MODEL_ID*"
     }) { comment { id } }
   }'
   ```
   - **Valid finding** -- reply with the pushed commit that carries the fix, then what changed:
     *"Fixed in [short SHA]: [brief description of the change and why].\n\n---\n🔍 ship-check · pr-monitor · MODEL_ID"*
   - **A finding whose reply would have to explain what a sentence the PR added means**
     -- treat it as a valid finding at item 1 and reword that sentence in the PR, even
     when the finding's premise is wrong. Reply:
     *"Fixed in [short SHA]: reworded.\n\n---\n🔍 ship-check · pr-monitor · MODEL_ID"*.
     Text already on the base branch follows the ship-check skill's "Copy and claims"
     instruction.
   - **False positive** -- reply explaining why:
     *"This is intentional -- [reasoning].\n\n---\n🔍 ship-check · pr-monitor · MODEL_ID"*
   - **Result from `triage-finding`** -- post the reply it gives, with the same footer:
     *"Not changing this: [the deciding evidence]."* for a finding it logged,
     *"Already handled in [PR or commit]."*, *"The maintainer approved deferring this to
     a follow-up change."* for a deferral the user approved, or *"The maintainer decided
     not to change this: [reason]."* for a valid finding the user dismissed. A pending
     finding gets no reply and stays unresolved.
   - **No-impact finding past the cap** (item 1's second bullet) -- reply and then
     resolve the thread, with the same footer:
     *"Not changing this in round N of a cap of M: the fix changes nothing a user sees."*

   **Keep the reply call plain.** A sandboxed session (a Claude Code worktree
   session, for one) refuses a command it cannot analyze, and each refusal costs
   a retry:
   - **Never build the body with `$(…)`** -- no `"$(cat file)"`, `$(printf …)`, or
     `$(jq …)`. Write the body text directly in the query.
   - **When the body mentions `git` (a git command, or the word itself), holds an
     apostrophe (it would end the single-quoted `query='…'`), or the sandbox
     refuses the call once, post from a file instead.** Write the reply,
     footer included, to a file with the file-write tool, then post it as its own
     command:
     ```
     gh api repos/OWNER/REPO/pulls/NUMBER/comments/COMMENT_ID/replies -F body=@/absolute/path/reply.md
     ```
     `COMMENT_ID` is the `databaseId` of the thread's first comment (from 2c).
     Write the path out in full, not through a shell variable. Put the file in
     your session's scratchpad directory when the runtime gives you one;
     otherwise put it in a `probe-pr-NUMBER/` folder directly under `/tmp`, for
     example `/tmp/probe-pr-642/reply-registry.md`. The `probe-` prefix marks the
     file as a throwaway posting copy: once posted, the PR holds the text.
     Do NOT pair a body file with the GraphQL mutation above -- the sandbox
     refuses that form.
   - **Not a reason to switch:** backticks in the body (inside the single-quoted
     query the shell leaves them alone), or a reply chained to its resolve call
     with `&&`. Both run inline.

6. **Resolve the thread** (AFTER replying):
   ```
   gh api graphql -f query='mutation {
     resolveReviewThread(input: {threadId: "THREAD_ID"}) {
       thread { isResolved }
     }
   }'
   ```

> **Never resolve a thread without replying first.** A silently resolved thread looks
> like the feedback was dismissed without reading. The reply provides context for anyone
> reviewing the PR history and is how the reviewer (human or bot) knows their comment
> was addressed.

### Claude threads (human account with Claude footer)

Handle the same way as bot threads -- evaluate, fix if valid, then after the push reply
and resolve. These are from another Claude instance and do not require user approval.
Include in your reply that you're addressing feedback from another Claude session, e.g.:
*"Fixed in [short SHA]: [description]. (Responding to Claude-authored review.)\n\n---\n🔍 ship-check · pr-monitor · MODEL_ID"*

### Bot and Claude findings without a thread (review bodies, PR-level comments — from 2d)

Evaluate each body-only finding exactly like a bot thread — same
valid/false-positive rules, same fix-or-escalate bar. This includes
**nitpicks and suggestions embedded in review bodies** — items the bot
triaged below its inline-thread threshold but still reported. They are
findings, not decoration.

There is no thread to resolve, so the disposition must land on the PR as
a reply instead: post one `gh pr comment` covering the body-only findings
you handled — name each finding by its review ID and description, state
fixed (with the pushed commit) or intentional with the reasoning, include the same
attribution footer.
A finding answered nowhere on the PR is indistinguishable from one that was
never read. When `triage-finding` ran, state each outcome it returned, leave
pending findings out, and resolve nothing.

The plain-call rule from the bot-thread reply step (item 5 under "Bot threads")
applies to this comment too: never build the
body with `$(…)`, and when the body mentions `git` or the sandbox refuses the
call once, write the comment to a file and post it with
`gh pr comment NUMBER --body-file /absolute/path/comment.md`. Put that file
where item 5 says: your scratchpad directory, or `/tmp/probe-pr-NUMBER/` when
the runtime has no scratchpad.

### Human findings without a thread (issue comments from 2d classified as Human)

If `triage-finding` is available, pass these to it with the round's other findings,
as "Human threads" below says. Otherwise:

Present each to the user — the same way you handle human review threads.
Quote the comment text and author. Do NOT auto-resolve, auto-reply, or
dismiss human issue comments without explicit user approval. If the user
provides a response, reply on their behalf via `gh pr comment` (with the
attribution footer).

### Human threads

If `triage-finding` is available, pass these to it with the round's other findings
(the first section of this step). It fixes and answers only a defect whose fix is
cheap, asks the user about anything else, and never resolves a person's thread
before the user has responded. Otherwise:

Present each to the user. Do NOT auto-resolve human comments without explicit approval.
If the user provides a response, reply on their behalf and resolve.

### After handling all threads

**Before pushing, run one final repo-wide pass over every class the bot has
flagged on this PR so far** — this cycle's and earlier cycles'. Item 4's sweep
searches the whole repo for one flagged pattern; this pass is the same kind of
search across the union of classes, not a diff review. Each push triggers a
complete re-review, so any instance the per-finding sweeps missed comes back as a
review bot comment on the next pass. The target is convergence in one or two
cycles, not a comment-per-instance conversation. Like item 4's sweep, this pass
never reopens or fixes a finding `triage-finding` logged, or one the user
deferred or dismissed.

If you fixed any code: stage, commit, push. Then post the replies and resolve the
threads (items 5 and 6 under "Bot threads", the Claude-thread replies and the
body-only comment), each fix reply naming the pushed commit that carries it, and
**go to Step 4** -- this is mandatory.

If no fixes were needed and no code was pushed: post the replies and resolutions the
same way, then **go to Step 5.**

## Step 4: Follow-up check after pushing (MANDATORY)

> **You are NOT done.** Bot review tools re-analyze the entire PR after every push.
> New comments arrive within 2-5 minutes. If you skip this step, those new comments go
> unresolved and you have failed the task.

"CI is green right now" means nothing if you just pushed -- bots haven't run yet.
Do NOT go to Step 5 without completing at least one follow-up pass after the last push.

### Procedure

1. Tell the user: *"Pushed fix(es). Waiting for bot reviews (~3 min)..."*

2. **Arrange the follow-up for the active runtime.** In Claude Code, call
   ScheduleWakeup — `/loop` context is NOT a prerequisite:
   ```
   ScheduleWakeup(delaySeconds: 180, reason: "waiting for bot reviews after push",
     prompt: "/pr-monitor")
   ```
   In Codex, use the active-turn `clock.sleep` procedure below. In OpenCode, use
   **OpenCode loop scheduling** below: arm a `3m` follow-up after this push.

3. On wake: **re-run Step 2 in full** — all five checks (2a through 2e), including
   **all three endpoints in 2d** (`pulls/NUMBER/reviews`, `issues/NUMBER/comments`,
   `pulls/NUMBER/comments`). Do not narrow to threads and inline comments only.
   The issue-comments endpoint (`issues/NUMBER/comments`) is where bots like
   umm-actually post PR-level findings; dropping it in steady state misses them
   entirely. Compare the unresolved thread count to what it was before pushing,
   and compare 2d's review/comment IDs and per-surface timestamps
   (`submitted_at` for review bodies, `created_at` for issue and inline comments)
   against the ones you've already handled. Evaluate every unhandled ID regardless
   of timestamp; timestamps associate findings with review events (see 2d).

4. **New unresolved threads or new non-thread bot findings exist** -- go to Step 3
   (reply, fix, resolve, push). If Step 3 pushes more code, return here and repeat
   Step 4 from the top.

5. **Nothing new** -- go to Step 5.

### OpenCode loop scheduling

Use this procedure for post-push follow-up and continuous monitoring in OpenCode.
It uses the optional `loop_start`, `loop_list`, and `loop_stop` tools. If any needed
tool is absent or refuses the operation, run the immediate full Step 2 pass and
report the concrete scheduling limit. Never claim a wake was armed from a failed
tool result, or recommend `/loop` when its underlying tools are absent.

**Preflight once in the attended pass.** Verify lasting permission for the status
checks, a real clock (`date +%s`), and UUID generation (for example,
`node -p 'require("node:crypto").randomUUID()'`). A one-time permission answer is
insufficient for later wakes. Inspect the matching session permission rules or
the user's explicit always-approval; a successful probe alone does not prove
lasting permission. Do not broaden global permissions. A new operation needed for
a later fix can still need approval and remains a visible blocker.

**Recover this run before creating a loop.** Call `loop_list`, which lists loops
across the current project instance. Reuse the carried run marker if present;
generate a UUID only for a genuinely new run. Another checkout has an independent
registry, so this check does not establish ownership across checkouts.

- Match an existing loop by the exact `pr-monitor-run:<UUID>` marker in its prompt.
  Retain its returned ID; a PR URL alone is not ownership proof.
- A native fired prompt that exactly matches one unique listed prompt can recover
  that loop's ID and marker. For a legacy user-armed loop, preserve its interval
  as an explicit override when adopting it.
- When neither an exact marker nor a unique native-prompt match establishes
  ownership, treat any possible monitor for this PR as ownership-unknown, including
  one with a different marker after context loss. Ask for the exact loop ID before
  arming alongside it, adopting it, or stopping it.
- An existing loop ID explicitly supplied by the user may be adopted after checking
  it in the list. Preserve the user's interval as a continuous-monitoring override.
- If a marker or exact prompt matches multiple loops, report the ambiguity instead
  of selecting one. Never stop all loops or another session's loop.

**Carry the run in every wake prompt.** Include the exact PR URL and this record:

```text
pr-monitor-run:<UUID>
quiet_since=<epoch seconds>; last_head=<PR head SHA>
mode=<continuous|one-shot-follow-up>; cadence_override=<interval|none>
```

For a new run, initialize `quiet_since` from the real clock and `last_head` from
the head read at the start of this pass. A recovered run retains its carried values
until a reset condition below applies.

The prompt must tell this same session to load pr-monitor, run Step 2 in full, and
continue Steps 3-5 within the existing user-authorized scope. Preserve handled
finding IDs, attribution, pipeline review state, user decisions and cuts through
compaction. Footer-marked GitHub replies help reconstruct handled findings; they
do not replace user decisions. Reference the skill rather than copying its
checklist or a personal command-file path.

**Choose the next interval from real state:**

| State | Next interval |
| --- | --- |
| A fix was pushed, or a changed PR head was discovered | Arm a `3m` follow-up after the push or discovery |
| Continuous monitoring with less than one quiet hour | `4m` |
| Continuous monitoring after at least one quiet hour | `30m` |
| User specified a continuous-monitoring interval | That interval; retain the post-push follow-up |

The `3m` interval starts when `loop_start` successfully arms the timer, after the
push or head discovery. Its wake therefore occurs at least 180 seconds after that
event, even when preparing the prompt takes time.

Compare the head read at the start of Step 2 with `last_head`. A changed head,
including another author's push, resets `quiet_since` and gets the `3m` follow-up.
After this pass, set `last_head` to the latest observed head, including any fix
this pass pushed. Reset `quiet_since` after a push or new actionable finding;
unchanged CI state does not reset it. Compute quiet time from the real clock.

Before changing the timer, check `loop_list` again. Reuse the known owned loop only
when its interval and carried state are current. Otherwise stop that exact ID and
start its replacement with the updated prompt. A changed quiet timestamp or head
requires replacement even when the interval is unchanged, so a later wake cannot
restore stale state. Check actual tool output and the list before reporting success.

**Stopping and one-shot runs:**

- User stop or a merged/closed PR stops only this run's identified loop.
- A merge-ready or held snapshot whose inbox delivery has settled (Step 5) also stops only this
  run's identified loop. A blocked snapshot keeps it armed.
- A one-shot invocation arms no continuous loop. If it pushes a fix, use a temporary
  `3m` follow-up with `mode=one-shot-follow-up`. Stop that loop at the start of its
  fired pass, then run the full check. Another push gets another temporary follow-up;
  otherwise finish with no monitor armed.
- If the delayed follow-up cannot be armed, the immediate pass does not satisfy
  Step 4. Follow Step 5's **Blocked verdict withdrawal** before reporting the
  incomplete follow-up. Do not claim merge-ready.

Before reporting a blocked snapshot, follow Step 5's **Blocked verdict withdrawal**.
After successfully arming or reusing the next wake, report the status snapshot and
**end the OpenCode turn** so the session becomes idle. The loop skips busy sessions;
remaining in the active turn prevents unattended checks. The wake returns to the
same session, including ship-check's inline Phase 6 session.

### If ScheduleWakeup is not available

**Codex:** ScheduleWakeup is not a Codex tool. Stay in the active turn and use
`clock.sleep({ duration_ms: 50000 })` in repeated intervals until at least 180
seconds have elapsed since the last push. Send a concise commentary update
between waits so the user is not left without an update for more than 60
seconds. A sleep interrupted by new user input is steering, not a stop request;
respond and resume monitoring unless the user says to stop. Count the elapsed
time reported by each sleep, not its requested duration. Then re-run Step 2
in full. **Do not end the turn with a final response while the verdict is blocked**
— that stops the timed checks. A merge-ready or held verdict whose inbox delivery has
settled (Step 5) ends monitoring, so end the turn then. If `clock.sleep` is also unavailable, run Step 2
immediately and say that continuous monitoring cannot run in this session;
never claim a background check was scheduled.

**Claude Code:** ScheduleWakeup is available in normal sessions. Use the
fallback below **only when the ScheduleWakeup tool call itself returns an
error** — not when you reason it "shouldn't be needed" or "the pipeline is
finishing." If in doubt, call it — a rejected tool call is cheap, a missed bot
comment is not.

Never substitute your own judgment for this step. "CI was already green before I pushed"
and "bots already commented" are not reasons to skip — bots re-analyze the entire PR
after every push.

If `ScheduleWakeup` genuinely errors in Claude Code (tool not found, permission denied):
- Run an **immediate re-check** (Step 2) right after pushing -- this catches fast bots.
- If no new comments yet, tell the user: *"Bot reviews typically take 2-5 minutes. Run
  `/loop /pr-monitor` for continuous monitoring, or say 'check' when you want me to
  look again."*
- When the user responds, re-run Step 2.

## Step 5: Final report

**Readiness prerequisites -- ALL must be true before either verdict:**
- All CI checks passing (or only known-flaky / unrelated failures); a check queued or
  in progress on the head is not passing
- No missing required approvals or merge conflicts; mergeability is known
- All bot threads resolved (each one replied to before resolving), except findings
  `triage-finding` left pending, which stay unresolved and are listed as blockers
- A dismissed cost appears only as Step 2 says (once, with the dismissal cited),
  never as a reopened finding
- **Every fix in this run reports its sweep receipt.** A fix with no
  `Sweep "<term>": N hits repo-wide` line means the Step 3 item-4 sweep never ran —
  go back to Step 3 and run the repo-wide search.
- All non-thread findings (2d: review bodies, PR-level comments — bot, Claude, AND
  human) evaluated and replied to on the PR (human findings presented to user)
- **Issue comment coverage check**: the number of issue comments evaluated plus
  pipeline-own replies equals the total issue comment count on the PR. If counts
  don't match, re-fetch with `--paginate` before proceeding
- If code was pushed during this run: at least one follow-up check (Step 4) completed
  after the most recent push with no new unresolved threads
- **Follow-ups offered:** each tracked follow-up for this PR's work (an issue, or a
  card on the project's task board) has been offered to the maintainer once for
  absorbing into the open PR when its cost is reasonable
- **Tool text**, in a run outside ship-check: when the PR changes MCP tool text
  (descriptions or input schemas), run a tool-definition review before the first
  merge-ready verdict, and again only when tool text changed since the tool-review
  commit that review records. Pure reorders are exempt. Read the ship-check skill's
  "Tool-definition review (conditional)" section and run it from there.
  In ship-check's Phase 6, that skill's "Pre-merge delta review", step 6, covers it.
- **Docs text**, in a run outside ship-check: when the PR changes a document a
  person reads (the ship-check skill's docs gate), run a docs review before the
  first merge-ready verdict, and again only when such a document changed since
  the docs-review commit that review records; typo fixes and in-width rewraps are
  exempt, a reorder is not. Read the ship-check skill's "Docs review
  (conditional)" section and run it from there. In ship-check's Phase 6, that
  skill's "Pre-merge delta review", step 6, covers it. In both, every passage its
  `passage-growth.ts` lists at this head is settled from a committed cut (that
  section's Verdict).
- No new unresolved threads in the most recent status pass
- **Pipeline context only (ship-check Phase 6)**: the pre-merge delta review has run
  against the current head — the diff from the reviewed SHA was checked,
  and if substantive, a delta review was dispatched and completed (see the ship-check
  skill's "Pre-merge delta review" section). Fixes this monitoring loop wrote are part
  of that delta, not exempt from it.
- **Design pass**, in ship-check's Phase 6 and in a standalone run: the final design
  pass ran once this session, its trigger did not fire before the first merge-ready
  verdict or the first request to test the change live, or the user said not to run
  it. A head move alone never re-runs it. One more pass may be offered, once per
  PR, when a later delta adds a function or conditional branch (the ship-check
  skill's "Design pass" → When it runs, "Offered extra"); read the latest Step 5
  report's `Design pass:` line and the PR's latest session log first, and never
  repeat a recorded offer. In ship-check's Phase 6, that skill's "Pre-merge delta
  review", step 6, runs the final pass.
  A standalone run with no design pass yet this session, on a PR whose diff changes
  non-test code, CI, config or shipped agent instructions, runs one before its first
  merge-ready verdict. A diff that changes only dependency versions, overrides or
  lockfile entries needs none. Run the pass from the ship-check skill's "Design pass"
  section:
  - Take the base and the `Growth:` block as its step 1 does in PR mode (a fresh
    merge base).
  - Run its steps 2 to 4 (dispatch, edit check, coverage) and step 6 (cut list),
    with the model and effort controls from that skill's Execution section.
  - Treat the pass as a final pass: every proposal goes to the user, and none is
    fixed through triage. Fixes the user approves go through Step 3's sweep and Step 4's
    follow-up check, like this skill's own fixes. The sweep removes no guard, check,
    catch or option the user did not approve: each one it finds goes to the user as a new
    proposal.
- **Security audit**, in ship-check's Phase 6 and in standalone monitoring: before
  every readiness verdict, run the bundled ship-check skill's "Security audit
  (conditional)" selection and readiness procedure after
  design/tool-definition/docs triage. Reselect profiles even after a negative
  trigger or a one-profile audit; new relevant behavior starts the newly
  applicable profile before reusing any unaffected evidence. Use that section's
  pinned per-profile checkouts, modes,
  private triage and coverage states. Missing/incomplete required coverage blocks
  readiness; an explicit skip is recorded as a waiver, and a `capped` state is a
  disclosed cap stated with the verdict. Route resulting fixes through Step 3's
  sweep, commit and push, then Step 4's follow-up, batching a round's fixes into one
  re-audit as that section says. Withhold readiness until the PR head matches the
  audited content, or the `capped` state names every fix since its SHA. When that
  section is not in context (after a compaction), reload the ship-check skill before
  the readiness check. Never copy the method here.
- **Verification**, in ship-check's Phase 6 and in a standalone run, checked last.
  Read the project's `CLAUDE.local.md` `## Verification profile` fresh on every pass,
  as the ship-check skill's "Verification (conditional)" step 1 reads it, following a
  `Profile:` line; a profile that step reads as `profile unreadable` withholds the
  verdict. When the profile exists and its `Gate:` script reports `artifact change` or
  `local change` for the PR's range, all of these hold:
  - the PR body carries the profile's `Evidence:` section, its first line
    `Head: <full SHA>`. The PR's author can edit the body, so the SHA must be 40 hex
    characters and the run id below digits only; any other value is missing evidence
    and goes into no command;
  - its "On the instance" paragraph names a test-deploy run id, the image revision and
    the digest, and `gh run view <id>` shows the profile's test-deploy workflow at
    that head with `status: completed`, `conclusion: success` and a job that built
    the image; the local route writes `Image: none (local probes)` instead and has no
    run to check;
  - the gate script with `--range tested --from <Head> --to <headRefOid>` reports
    `no artifact change` or `exempt`, or a `Reuse:` line in this session's log (the
    session log the checkpoint skill keeps, NEVER the PR body) names `<headRefOid>`
    with either the maintainer's words (`approved by the maintainer <date>: "<the maintainer's
    words>"`) or a judged basis (`judged <date>: <the delta and why the probes
    don't depend on it>`). A judged reuse applies only after a merge whose delta
    clears the "Behind main" section of the rules note (the note the profile's
    `Rules:` line names); when the line's stated delta changes anything the probes
    exercise or feed, the evidence is stale;
  - every line of the `Stand-in audit:` in this session's log reads `probed live`,
    `probed locally` or `read from source` (an `unverified` line is a deferred finding).

  A gate that cannot run, or that exits non-zero, withholds the verdict with its
  error, as ship-check's Verification step does.

  Read the `Reuse:` line, the `Verification skipped at` line and the `Stand-in audit:`
  lines from this session's log, never from the PR body: the PR body is public, so its
  section carries only `Head:`, the probe table and the "On the instance" paragraph.
  A session that cannot see such a record (no session log yet, or a log without the
  line) treats the evidence as stale and redeploys.

  Refresh `headRefOid` and the body right before the verdict; fetch a missing
  `<Head>` with `git fetch origin <Head>`, and fail closed if it is still missing.
  `--skip verification` records "the user declined it" and satisfies this entry. So
  does a `Verification skipped at <headRefOid>, <date>: "<the maintainer's words>"` line in this
  session's log: the maintainer declined the retest at that head. A skipped line naming any
  other SHA satisfies nothing.
  Otherwise the snapshot names what is missing, and a standalone run runs ship-check's
  "Verification (conditional)" section in default mode; a `--report` run reports the
  gap and stops.

After all readiness prerequisites pass, a merge hold changes the verdict to
`ready for review — on hold: <reason>` (a held verdict). A hold waives no prerequisite.

- **User hold:** a hold stated in user context persists until the user explicitly
  lifts it; green CI never lifts it.
- **Body warning:** a PR body opening with a do-not-merge warning holds the verdict
  until the warning is confirmed removed and no user hold remains.
- **Unchanged hold:** reuse the reason verbatim from the existing notice or checkpoint.

For a new, changed or lifted hold, follow the Inbox reference's withdrawal and fresh
verdict procedure before replacing an existing notice. Add `--hold "<reason>"` to a
held notice; after the hold lifts, post the plain notice without `--hold`.
Report-only runs write no notices.

**Blocked verdict withdrawal:** If a blocker invalidates a prior notice for the
current head and this run may write to the Inbox, follow the withdrawal steps in
`${CLAUDE_SKILL_DIR}/references/merge-ready-inbox.md` before reporting. A head move
alone leaves the earlier verdict in history. On a configured Console, a PR refresh
marks its notice read.

If a prerequisite is unmet, report the blocker and return to the relevant step.
Pending CI or approvals use the runtime's monitoring procedure and still get a status report.

Report:
```
PR #<number> status:
- CI: all passing / N failing (names)
- Reviews: approved / pending / changes-requested
- Bot threads: all resolved (N handled, all replied to)
- Bot review rounds: N of cap M (default 4, or raised/lowered: <reason>)
- Design pass: final at <sha> | not yet triggered; extra offer: none | offered at <sha>, <decision>
- Non-thread findings: N handled (review bodies / PR comments — bot: A, Claude: B, human: C)
- Claude threads: all resolved (N handled, all replied to)
- Human threads: N unresolved (listed above)
- Issue comment coverage: N/M evaluated (pipeline replies excluded)
- Docs: <the ship-check skill's "Docs:" line, at this head>
- Growth: <the ship-check skill's "Growth:" line, at this head>
- Tool Definitions: <the ship-check skill's "Tool Definitions:" line, when the Tool text entry ran a review>
- Docs review: <the ship-check skill's "Docs review:" line, when the Docs text entry ran a review>
- Security audit: <the ship-check skill's coverage state; this chat report only, never posted>
- Verdict: merge-ready / ready for review — on hold: <reason> / blocked by [specific blocker]
- Inbox: <helper result and exact notice identity when available; hold reason when held>
```

The `Docs:` line is the one ship-check's Reporting section defines, computed the same
way; when ship-check runs, both reports print the same value for the same head. So is
the `Growth:` line, computed as that section says, its trust rule and error line
included; from this skill's folder the script is
`${CLAUDE_SKILL_DIR}/../ship-check/scripts/function-growth.ts`.

At a fresh merge-ready or held verdict, read `${CLAUDE_SKILL_DIR}/references/merge-ready-inbox.md`
for posting and delivery before the checkpoint and report.

**Run the `checkpoint` skill on EVERY merge-ready or held verdict when available, except in report-only mode,**
in a standalone run and in ship-check's Phase 6 alike: after the inbox helper, before
the report. It records the merge-ready head, the exact notice identity when printed,
the helper's result, exact verdict and hold reason when held, and the merge still waiting on the maintainer in this session's
log, its history row and the PR's card,
so the next session reads the PR's current state. It creates the log when the session has none.
- Wrong: editing the session log's sections by hand before the verdict, so the
  skill's card reconciliation never runs. Right: run `checkpoint` itself.

**Either readiness verdict ends monitoring once its inbox delivery has settled.**
Once settled, end the report with
`Monitoring stopped at merge-ready. A push from this session, or "check", restarts it.`
For a held verdict, instead end with `Monitoring stopped at ready for review — on hold: <reason>. A push from this session, "hold lifted", or "check" restarts it.`, then:
- in Claude Code, arm no `ScheduleWakeup` and end the turn;
- in Codex, end the turn;
- in OpenCode, stop this run's identified loop (**OpenCode loop scheduling**).

Monitoring restarts when this session pushes again (Step 4 is mandatory after every
push, and Steps 2 to 5 follow it), when the user says the hold is lifted, asks for a check or invokes
`/pr-monitor`, or when new feedback arrives. A merge after the stop is
cleaned up when the user says the PR merged or when a later session's `land-task`
finds it landed.

A **blocked** verdict keeps monitoring (Continuous monitoring, below): pending checks,
an unanswered finding, a `triage-finding` question awaiting the user, a stale
verification or an undelivered notice.

## Continuous monitoring

One-shot runs finish after any required Step 4 follow-up. For continuous runs,
keep monitoring after a blocked Step 5 snapshot — whether invoked via `/loop` or not:
- In Claude Code, call `ScheduleWakeup` with `delaySeconds: 240` (stays in prompt cache).
- In Codex, remain in the active turn and use `clock.sleep({ duration_ms: 50000 })`
  in repeated intervals until 240 seconds have elapsed. Send commentary updates
  between waits, then run the full Step 2 pass. If new user input interrupts a
  wait, count only its elapsed time, respond, and resume unless the user
  explicitly stops monitoring.
- In OpenCode, use **OpenCode loop scheduling** to arm or reuse this run's loop,
  with `4m` checks during the first quiet hour and `30m` afterward. Preserve explicit
  user cadence overrides and restore the `3m` follow-up after a push. End the turn
  after scheduling; the timer, not an active-turn sleep, resumes this session.
- **On each wake, run Step 2 in full — all five checks (2a–2e) with all three 2d
  endpoints.** No shortened version of Step 2 exists. The dominant pr-monitor failure
  is steady-state narrowing: degrading to `gh pr view --json state` or CI + thread
  count because "nothing has changed." That assumption is exactly what the full check
  exists to verify — a finding sat unaddressed for 40 minutes under a narrowed check
  that never queried the thread or comment surfaces. If you are composing
  a status query that does not include the `reviewThreads` GraphQL call and all three
  2d endpoints, you are narrowing. If new findings, handle via Steps 3-4.
- **Stop the loop only when:**
  - The verdict is merge-ready or ready for review — on hold, and its inbox delivery has settled (Step 5)
  - The user explicitly says stop (or said "check once" / "one-shot" at invocation)
  - The PR is merged or closed
- **When the PR is merged, run the `land-task` skill (where installed) before
  stopping.** It confirms the merge, removes the PR's worktree and the items its work
  created, and fast-forwards main. A closed, unmerged PR keeps its worktree.
- **Never auto-terminate while the verdict is blocked** — not after clean checks with
  a bot run still in progress, not after silence, not because the user hasn't
  responded. The user may be away and expects a blocked PR to keep being watched
  until a readiness verdict has settled delivery.

### Pipeline context

When invoked as part of a pipeline (e.g., ship-check Phase 6), the pipeline's other
phases being complete does NOT mean monitoring is done. Phase 6 outlives the pipeline:
continue monitoring until either readiness verdict has its delivery settled, the
user explicitly says stop, or the PR is merged/closed.

If you feel pressure to "wrap up" because a reporting template exists — a blocked
snapshot's template is a status report, not a termination signal. Output the report,
then continue the monitoring loop.
