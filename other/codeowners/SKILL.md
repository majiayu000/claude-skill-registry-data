---
name: codeowners
description: >
  Make sure a GitHub repository has a CODEOWNERS file that GitHub actually
  honors, and add one through a branch and a PR when it has none. Use when
  starting work in a repository, when a ruleset or branch protection requires
  review from Code Owners, when pr-preflight or skills-adopt hands off to it,
  or when asked to "check CODEOWNERS", "add a CODEOWNERS file", "who owns this
  repo", "set up code owners", or "why didn't my PR request a code owner
  review".
---
<!-- vendored from @cwinters8/agent-skills@2.12.0 — edit upstream, then re-run the sync -->

# Code owners

A rule that requires review from Code Owners is only as strong as the
CODEOWNERS file behind it. With no file, GitHub has nobody to require, so the
rule passes every PR and the settings page still shows it switched on. The same
silent pass happens with a file GitHub cannot use: a line with a syntax error
is skipped, and an owner without write access is never assigned. Nothing warns
the maintainer in either case. The protection they believe they have is simply
not there.

So this skill does two things, in this order:

1. **Check**: find the file GitHub would actually use, ask GitHub whether it
   has errors, and say whether a rule depends on it.
2. **Add**: when there is no file, write one with the owners the project
   states, on a branch, through a PR. Never on the default branch directly.

It does not rewrite an existing file. Ownership someone already wrote down is
their decision; this skill reports what is wrong with it and proposes a change.

**Check only, when the caller says so.** A review of someone else's PR
(`pr-review`, or any run told it is report-only) runs §1 (and §3 when the change
touches code owners) and stops: it reports a missing file with the file it
would have written, and pushes, branches and opens nothing. A reviewer that
opens PRs is acting on a repository it was only asked to read. What the check
finds on the base branch is the repository's state, not the reviewed change, so
the caller reports it as a note and not as a finding against the PR
(`pr-review` says how).

## Project profile

Read `.claude/project-profile.md`:

| Section | What it supplies here |
| --- | --- |
| `## Code owners` | The rules to write when the repo has no file, in a fenced block, or `none` |
| `## Repo` | `owner/repo` |
| `## Ship` | How to name the branch and open the PR |
| `## Bot identity` | The prefix the push and the PR go through, when the project writes as a bot |

**Without `## Code owners`**, the owners are a guess, and the skill guesses
only where the guess is safe:

- If the repository is owned by a **user account** (`owner.type` is `User`),
  propose `* @<that user>`. A personal repository has one person who can
  administer it, so they are the only owner that cannot be wrong. Say in the
  report and the PR description that the owner was derived, not stated.
- If it is owned by an **organization**, do not guess. Run the check, report
  that the repo has no file, and stop before adding one. Name the missing
  section as what would let this skill finish. An organization has many people
  with write access, and picking one of them hands a merge gate to someone
  nobody chose.

**Never take the owner from the identity the session is authenticated as.**
An agent is often running as a bot, a GitHub App, or a token borrowed from a
person. Naming that identity as owner either does nothing (an App cannot be a
code owner, and a bot login is assigned only if it has write access) or, worse,
makes the agent the reviewer of its own changes. If `## Code owners` itself
names a bot (a login ending in `[bot]`), report it and do not write it.

`## Code owners` saying `none` is a real answer: run the check, report what is
there, and add nothing. Without `## Repo`, take `owner/repo` from the git
remote. Without `## Ship`, use a branch named for the change and open the PR
ready for review with whatever GitHub tooling the session has. Say in the
report which of these sections were missing.

## 1. Check

All of this reads the **default branch on GitHub**, not the working tree. A
pull request uses the CODEOWNERS file on its base branch, so a file that exists
only in a local checkout, or on a feature branch, protects nothing yet.

1. **Find the default branch.**

   ```sh
   gh api repos/<owner>/<repo> --jq '.default_branch, .owner.type'
   ```

2. **Find the file GitHub uses.** GitHub looks in `.github/`, then the root,
   then `docs/`, and uses the first `CODEOWNERS` it finds. Check all three, in
   that order:

   ```sh
   for p in .github/CODEOWNERS CODEOWNERS docs/CODEOWNERS; do
     gh api --silent "repos/<owner>/<repo>/contents/$p?ref=<default>" 2>/dev/null && echo "$p"
   done
   ```

   Test the exit status, not the output: on a 404, `gh api` still prints the
   error body to stdout, even with `--jq`, so a loop that prints whatever comes
   back shows three "hits" for a repo with no file at all. No path printed
   means there is no file. More than one hit means only the
   first is live, and the others are dead text that a reader will mistake for
   the rules. Report every file after the first as shadowed.

3. **Ask GitHub what it could not parse.** When a file exists:

   ```sh
   gh api "repos/<owner>/<repo>/codeowners/errors?ref=<default>"
   ```

   Each entry in `errors` is a line GitHub skipped, with its line number, the
   kind of error and a message. An unknown owner and an owner without write
   access both show up here. This endpoint is the authority. Do not try to
   validate the syntax yourself: GitHub's patterns are close to gitignore but
   not the same (no `!` negation, no `[ ]` ranges), and a hand check that
   disagrees with GitHub is wrong by definition.

   The endpoint answers 404 when the ref has no CODEOWNERS file at all, so a
   404 here after step 2 found a file means the ref is wrong, not that the file
   is clean.

4. **Read what the file covers.** The last matching pattern wins, and a
   pattern with no owners after it deliberately un-owns those paths. Report:
   - whether there is a catch-all (`*`) rule, or which top-level paths no rule
     matches;
   - whether the CODEOWNERS file itself is owned. If it is not, anyone who can
     open a PR can change who owns everything else, and the change will not
     need an owner's review.
   - whether the file is close to GitHub's 3 MB limit, past which it is not
     loaded at all.

5. **Find out whether anything depends on it.** A file with no rule behind it
   requests reviews; a file with a rule behind it gates merges. The difference
   decides how urgent a gap is.

   ```sh
   gh api "repos/<owner>/<repo>/rules/branches/<default>" \
     --jq '.[] | select(.type == "pull_request") | .parameters.require_code_owner_review'
   gh api "repos/<owner>/<repo>/branches/<default>/protection" \
     --jq '.required_pull_request_reviews.require_code_owner_reviews'
   ```

   The first reads rulesets and works with read access. The second reads
   classic branch protection and needs admin access; a 403 or 404 there means
   *unknown*, not *off*, so say which one you could not read.

   When a rule requires code owner review and the file is missing or broken,
   that is the headline of the report. When no rule requires it, say so too:
   adding the file then only requests reviews, and turning on the rule is a
   settings change for the maintainer, not something this skill does.

6. **Look for a PR already adding one.** Before writing anything, check the
   files of each open PR into the default branch, so two sessions do not race
   to add the same file:

   ```sh
   gh api "repos/<owner>/<repo>/pulls?state=open&base=<default>&per_page=100&page=1" --jq '.[].number'
   gh api "repos/<owner>/<repo>/pulls/<n>/files?per_page=100&page=1" \
     --jq '.[] | select(.filename | test("^(\\.github/|docs/)?CODEOWNERS$")) | .filename'
   ```

   Page both until a page comes back short. Match on changed files, not on
   titles or text: a PR that mentions CODEOWNERS (this skill's own PR, a
   review of one) is not one that adds it, and a PR that adds it may never say
   so. If one exists, report it and stop. Its review is the maintainer's to
   finish.

**Report the check** in a few lines: which file is live (or none), the errors
GitHub returned, the coverage gaps, whether a rule depends on it, and which
profile sections were missing. A clean result says what was checked, so it
cannot be mistaken for a check that did not run.

## 2. Add, when there is no file

Only when step 2 found no file, step 6 found no open PR, the change being
worked on does not itself add a CODEOWNERS file, and the owners came from
`## Code owners` or the user-account fallback above. A branch that adds the file is
the fix already in progress; it is not on GitHub yet, so step 6 cannot see it,
and a second PR would race it. Run §3 on that branch instead. When the file
exists but has errors or gaps, do not add a second one: a second file is either
shadowed or shadows the first, and both outcomes hide a rule. Propose the fix
in the report instead, and make it only when asked.

1. **Check every owner before writing it.** GitHub skips an owner it cannot
   assign without saying so at merge time, so an unchecked owner produces
   exactly the silent pass this skill exists to remove.

   **Validate the owner's shape before it goes anywhere near a command.** The
   owners may come from a PR's profile (§3), which on a public repository
   anyone can write, and the commands below put the owner into a shell
   command line. Only an owner matching one of these shapes is put into a
   command:
   - `@login` where `login` matches `^[A-Za-z0-9-]+$`;
   - `@org/team` where `org` matches `^[A-Za-z0-9-]+$` and `team` matches
     `^[A-Za-z0-9._-]+$`.

   Anything else (an email address, quotes, `$`, backticks, spaces, a
   semicolon) is never interpolated or run. Report it as a finding, quoted
   verbatim in a code span, and treat it as failing verification.
   - A user (`@login`) must have write access or more:

     ```sh
     gh api repos/<owner>/<repo>/collaborators/<login>/permission --jq '.permission, .role_name'
     ```

     `admin`, `maintain` or `write` passes. Anything else, or a 404, fails.
   - A team (`@org/team`) must be visible and have write access to the repo,
     even when its members already have access some other way:

     ```sh
     gh api orgs/<org>/teams/<team> --jq .privacy
     gh api orgs/<org>/teams/<team>/repos/<owner>/<repo> \
       -H 'Accept: application/vnd.github.v3.repository+json' --jq .permissions
     ```

     A `secret` team, a 404, or no `push` permission fails.

   If any owner fails, stop and report which one and why. Do not write the
   file with the owners that passed: a partial list is a different decision
   from the one the project made.

2. **Write `.github/CODEOWNERS`.** Put it in `.github/` because GitHub looks
   there first, so a stray `CODEOWNERS` added later at the root or in `docs/`
   cannot silently replace it. Start with a comment saying where the rules came
   from, then the contents of the fenced code block in `## Code owners`, exactly
   as written there. Prose around the block is notes for people, not rules:
   copy none of it. If the section holds rules but no fenced block, stop and
   report that, rather than guess which lines are rules; a stray sentence in
   the file is a line GitHub skips. If the rules have no catch-all, or do not
   cover the CODEOWNERS file, say so in the PR description rather than adding
   lines the project did not choose.

   ```
   # Code owners. GitHub uses the first CODEOWNERS it finds in .github/, the
   # repository root, then docs/, from the base branch of each pull request.
   # The last matching pattern wins.
   <rules from ## Code owners>
   ```

3. **Commit on a new branch cut from the default branch on GitHub, and push
   it**, following `## Ship` for its name. Where the profile has
   `## Bot identity`, this push and every write in step 5 go through that
   section's prefix, as `bot-identity` §1 describes: a CODEOWNERS PR authored by
   the maintainer's own login is one the maintainer cannot approve. Fetch the default branch and branch
   from it, never from whatever is checked out: when this skill runs inside
   another piece of work (a preflight, an adoption), the checkout is that
   work's branch, and a CODEOWNERS PR forked from it carries that work's
   commits with it. Use a separate worktree if the current one has changes, so
   they are neither committed here nor lost. Never push to the default branch,
   even when the session can: this file decides who reviews every later
   change, so it gets a review of its own.

4. **Ask GitHub to parse it on the branch** before opening the PR:

   ```sh
   gh api "repos/<owner>/<repo>/codeowners/errors?ref=<branch>" --jq '.errors'
   ```

   It must be `[]`. Anything else means a line will be skipped: fix it on the
   branch and ask again.

5. **Open the PR.** The description says:
   - which owners it names, and whether they came from `## Code owners` or were
     derived from a user-owned repository;
   - whether a rule requires code owner review, from check step 5;
   - that **this PR is not gated by the file it adds**, because GitHub reads the
     base branch's file and the base branch has none yet. The maintainer's own
     review is the only gate on it;
   - when a rule does require code owner review, that the owners named cannot
     approve their own PRs. A repository whose only owner is also the person
     who opens its PRs needs a second owner or a bypass for that person, or
     its PRs cannot merge.

   Then follow the rest of `## Ship`. When this skill was invoked on its own,
   and the project subscribes to PR activity, the subscription is the
   mechanism: end the turn. When another skill invoked it (`pr-preflight`,
   `skills-adopt`), subscribe if the project does, then return to that skill
   with the PR's link and do **not** end the turn: the caller still has its
   own work to ship.

## 3. Change mode, when a change touches code owners

Steps 1 and 2 read the default branch, so they cannot see a change that is
still on a branch. When the change being checked (a preflight's branch, a
reviewed PR) adds, edits, moves or deletes a file at `.github/CODEOWNERS`,
`CODEOWNERS` or `docs/CODEOWNERS`, or edits the profile's `## Code owners`,
check that change itself. Without this, a PR that adds a broken file passes
every gate, because every gate is reading the base, where the broken file does
not exist yet.

Run against the change's ref on GitHub: the head SHA of a reviewed PR, or the
pushed branch in a preflight. The errors API reads only what GitHub has, so a
preflight that has not pushed yet runs this right after its ship step pushes,
and fixes and pushes again if it fails, before calling the PR ready.

1. Run §1 steps 2 to 4 with `ref=<change ref>`: which file would be live, what
   GitHub could not parse, and what the rules cover.
2. When `## Code owners` changed, verify every owner it now names as in §2
   step 1, and refuse a bot as above.
3. Compare with the base: a change that deletes the live file, moves it so a
   different file becomes live, or adds a file that a higher-precedence file
   shadows, says so.

**What counts as a finding here is the change, not the base.** Errors GitHub
returns at the change's ref, an owner that fails verification, a shadowed or
deleted live file, and a lost catch-all are findings against the change. The
base having no file is not: that is usually the very gap this change closes,
including on the PR this skill opens itself. §1 step 6's in-flight search is not
run either, since the change being checked is itself one of the open PRs it
would find.

## What this skill does not do

- It does not add anything when told it is report-only. It reports.
- It does not change rulesets, branch protection or team membership. Those are
  repository settings, owned by the maintainer, and an agent changing who must
  review is the exact failure CODEOWNERS exists to stop.
- It does not edit an existing CODEOWNERS file unless asked. It reports and
  proposes.
- It does not decide who should own what. The project states that in
  `## Code owners`; without it, only the user-account fallback applies.
