---
name: pr-stacks
description: >
  Ship several related pieces of work as a GitHub native stack of pull
  requests (each PR based on the one below it, reviewed as its own layer,
  merged together from the top) instead of parallel PRs that conflict, and
  keep that stack mergeable without force pushes or needless lost approvals.
  Use when one change builds on another that is not merged yet, when two
  planned PRs would edit the same code, when splitting a large change into
  reviewable layers, or when asked to "stack the PRs", "make these a stack",
  "stacked PRs", "this depends on my other PR", "put this on top of that
  PR", or "why do my PRs keep conflicting".
---
<!-- vendored from @cwinters8/agent-skills@2.12.0 — edit upstream, then re-run the sync -->

# PR stacks

When two pieces of work are related, opening them as two PRs against the
default branch goes wrong in one of two ways. Either the second PR contains
the first one's commits too, so its reviewer reads both changes and finds
defects that belong to the other, or the two PRs each change the same code
and whichever merges second conflicts. Folding them into one PR, or having one
PR absorb the others by merge commits, trades that for a review nobody can
read in one sitting, and it hides from the maintainer which change is which.

GitHub's native **stacked pull requests** fix both. A stack is an ordered chain
of PRs in one repository: the bottom PR targets the trunk (usually the default
branch), and every PR above it targets the branch of the PR below it. Each PR
shows only its own layer's diff, gets its own review and checks, and the
maintainer merges the whole stack by merging the top PR, every layer below it
coming with it, bottom up. The trunk's rules (required reviews, required
checks, code owners) apply to every PR in the stack, not just the bottom one.
GitHub's docs say stacks need no setup on github.com, but GitHub's own `gh stack`
tooling still treats a 404 from the stacks endpoints as stacks not being
available on that repository, so check before building on one (§3 step 4).

This skill decides when to stack, builds the stack, keeps it mergeable, and
hands it over. It never merges it.

## Project profile

Read `.claude/project-profile.md`:

| Section | What it supplies here |
| --- | --- |
| `## Repo` | `owner/repo` |
| `## Ship` | Branch naming and how PRs are opened |
| `## Bot identity` | The prefix every push and every PR or stack write goes through |

**Without `## Repo`**, take `owner/repo` from the git remote. **Without
`## Ship`**, name each layer's branch for its change and open each PR ready for
review. **Without `## Bot identity`**, writes go out as the session's own
identity. Say in the report which of these were missing. None of them changes
when to stack or how the chain is built.

Where `## Bot identity` is set, every write below goes through its prefix, as
`bot-identity` §1 describes: the pushes, opening and editing each PR, and the
stack endpoints, which need `pull_requests: write` and nothing more. A stack
created from the session's own login is the maintainer's own action on PRs the
bot authored; nothing gates on it, but it is still a write the profile said
comes from the bot.

## 1. Stack, or not

**Stack when the work forms a line:**

- **One change needs another that is not merged yet.** The upper layer calls,
  extends or tests code the lower layer adds. Code a layer depends on must be
  in that layer or one below it, never above.
- **Two changes edit the same code.** As parallel PRs, the second to merge
  conflicts, and resolving it changes a PR after its review. Stacked, the upper
  layer is written on top of the lower one, so there is nothing to resolve.
- **One change is too big to review.** Split it into layers that each make
  sense alone (a data model, then the code using it, then its UI), each small
  enough to read in one pass.

**Do not stack:**

- **Independent work.** Changes that touch different code and need nothing
  from each other go as separate PRs against the trunk. A stack forces an order
  on them: a lower layer that stalls in review holds every layer above it, and
  a fix to a lower layer costs every layer above it a push (§4).
- **A fix to an open PR.** Commit it on that PR's branch.
- **A tree.** A stack is one line. When C and D both build on B but not on each
  other, either order them (B, C, D) and accept that D waits for C, or stack
  B and C now and, once B merges, open D against the trunk (which then
  contains B), as a plain PR or the bottom of a new stack. GitHub does not
  support branching stacks.
- **Across repositories or forks.** Every branch in a stack must be in the
  same repository.
- **Someone else's PR**, without asking its author. Stacking retargets a PR's
  base and decides when it merges.
- **On top of a fully merged stack.** A stack closes when its last PR merges
  and cannot be extended. New work starts a new stack, or a plain PR.

When unsure whether two pieces depend on each other, open them as separate PRs.
Turning two open PRs into a stack later (§3) is cheap before anyone approves
them; splitting a stack apart is not.

## 2. Order the layers

**Dependencies decide the order.** The bottom layer is the one everything else
needs, the top layer the one nothing needs.

**Where dependencies leave the order free, put the most settled layer lowest
and the layer most likely to change on top.** A fix to a layer is a push to it
and to every layer above it (§4), and each push can dismiss an approval. A fix
to the top layer costs one push; a fix to the bottom one costs a push to the
whole stack.

## 3. Build the stack

1. **Cut each layer's branch from the one below it.** The bottom from the
   trunk as GitHub has it, never from whatever is checked out; each layer
   above from the layer below's branch. Name each per `## Ship`.

2. **Push each branch**, through the `## Bot identity` prefix where it is set.

3. **Open each PR with its final base**, bottom first: the bottom PR's base is
   the trunk, every other PR's base is the branch of the PR below it. Set the
   base when opening the PR, not afterwards: changing a PR's base after it is
   reviewed can dismiss the approval it has. Say in each PR's description which
   PR it sits on.

4. **Create the stack**, bottom to top:

   ```sh
   <prefix> gh api -X POST repos/<owner>/<repo>/stacks --input - <<'JSON'
   {"pull_requests": [<bottom>, <next>, <top>]}
   JSON
   ```

   A 422 means the PRs cannot form a stack: usually a base that is not the
   head branch of the PR below it, or a PR in another repository. A 404 means
   stacks are not available on this repository, or the token cannot see it:
   report the stack as blocked, with the PRs left open as they are, rather
   than retrying or working around it with merge commits between the PRs.
   Read the chain back before reporting it built:

   ```sh
   gh api "repos/<owner>/<repo>/stacks?pull_request=<top>" \
     --jq '.[] | {number, open, base: .base.ref, prs: [.pull_requests[].number]}'
   ```

   Add PRs to the top of an existing stack with
   `POST repos/<owner>/<repo>/stacks/<n>/add` and a body listing **only the
   new PRs**, lowest first (`{"pull_requests": [<new>]}`): the first one's
   base must be the current top PR's head branch, so repeating the whole
   stack fails with a 422. Remove every unmerged PR from a stack with
   `POST repos/<owner>/<repo>/stacks/<n>/unstack`.

**Stacking PRs that are already open.** Do it before anyone approves them.
Change each upper PR's base to the branch of the PR below, then bring each
upper branch on top of the one below it by **merging** the lower branch into
it, bottom to top, and pushing (a fast-forward of the upper branch). Then
create the stack as above.

**Merge up rather than rebase.** GitHub's docs ask for "a fully linear
history between every branch in the stack" before it merges, and describe
reaching it by rebasing. Every rebased branch must then be force-pushed, and
force pushes are what a repository's rules block first, and what a bot
identity is least likely to be allowed. Merging the lower branch into the
upper one instead makes every branch contain the branch below it with a
fast-forward push, and that has been observed to satisfy the merge box: a
stack whose upper branches carried merge-up commits was accepted at creation
and merged from the top with the merge-commit method. That is observed
behavior, not a documented rule, so:

- where the repository allows only squash or rebase merges, check that one
  stack merges before relying on it;
- if the merge box still calls the stack non-linear, leave it to the
  maintainer's **Rebase stack** (§4) rather than rebasing yourself;
- once a stack carries merge-up commits, keep using plain `git` for it: the
  `gh stack` extension refuses to restructure a stack whose history has merge
  commits, so do not switch tools mid-stack.

**GitHub's `gh stack` extension and the web UI** build the same chain. The
extension (`gh extension install github/gh-stack`) is quicker for new work, but
its `push` and `rebase` commands rewrite branches and push with
`--force-with-lease`. Use it only where force pushes to these branches are
allowed and no PR in the stack has an approval to keep. Otherwise use plain
`git merge` and `git push` as above, and the REST endpoints to create the stack.

## 4. Keep it mergeable

**Start from GitHub's copies of the branches.** Before any fix or merge-up,
fetch every branch from the layer being fixed to the top and work from those.
GitHub rewrites stacked branches server-side: **Rebase stack** force-pushes
each rebased branch, and merging a lower PR on its own rebases every branch
above it. A fix made on a local branch from before that rewrite is refused as
a non-fast-forward push. If a push is still refused that way, reset that local
branch to GitHub's and redo the change on it. Never merge the stale copy in:
that puts the pre-rebase commits back beside their rebased copies, so the
stack is non-linear again and every push costs another approval.

**Fix a layer on its own branch, then merge it up.** Commit the fix to the
layer it belongs to, push it, then merge that branch into the one above,
push, and so on to the top. Until every layer above contains the fix, the
stack is not linear and will not merge. Never fix a lower layer's code in an
upper layer: the lower PR would merge without it.

**Every push to a PR can cost its approval.** Where the trunk dismisses stale
approvals or requires approval of the most recent push, a merge-up push resets
the PR it lands on, though its own diff is unchanged. So:

- **Push only to PRs that must change**: the layer being fixed and those above
  it. Never push to a layer below the fix.
- **Get every layer's review clean before asking for any approval.** Fixes
  found while no layer is approved cost nothing but the pushes; the same fix
  after the maintainer has approved costs every approval above it.
- **Say which approvals a push reset**, by PR number, when handing back.

**When the trunk moves**, the stack needs updating before it merges. If nothing
conflicts, leave the branches alone: the maintainer's **Rebase stack** button
in the merge box rewrites them server-side and keeps every approval whose diff
did not change, which no push of the session's can do. If the trunk now
conflicts with a layer, or the repository's rules refuse the button, merge the
trunk into the bottom branch, resolve any conflict there, and merge up as
above; every PR pushed to needs approving again.

**Never force-push a stacked branch, delete one, or retarget a stacked PR to
skip a layer.** Each of those changes what the maintainer approved or breaks
the chain the stack is built on.

## 5. Review each layer against its own base

Every PR in the stack is reviewed as its own layer: its diff against the branch
below it, not against the trunk. A review of an upper PR against the trunk
re-reviews every lower layer and reports their defects as this layer's.

- Run `pr-review-cycle` on each PR, bottom first, where it is vendored; it
  starts a fresh review of each head and repeats until clean. `code-review` and
  `docs-currency` already take a PR's base from its metadata, so a stacked PR
  is reviewed against the branch below it. Without `pr-review-cycle`, run
  `pr-review` on each PR the same way; where neither is vendored, say so and
  name the review the stack did not get.
- A finding in an upper PR that is really in a lower layer's code is fixed in
  the lower layer (§4), and the upper PR's report says where it went.
- A clean review of an upper layer covers that layer only. The stack is ready
  when every PR in it is clean with checks green.

## 6. Hand it over

Hand off to `pr-handoff` for each PR in the stack, where it is vendored, so
every layer gets its own summary and map. Lead the message with the stack in
one line, bottom to top, and the one action that lands it:

> Stack of 3: #101 data model → #102 API → #103 UI. Approve all three, then
> merge **#103**; it lands the whole stack, one merge commit per PR.

Then add:

- which PRs a later push reset, if any, so the maintainer knows which
  approvals to give again;
- that the merge box may ask to **Rebase stack** first if the trunk moved, and
  that it keeps approvals when nothing changed.

Merging the top PR needs every PR below it approved with checks green, so a
stack with one unapproved layer shows the maintainer a blocked merge box on
the top PR. Say which layer is waiting when one is.

## What this skill does not do

- It does not merge a stack or any PR in it, from any identity or through the
  API, and does not enable auto-merge or add a stack to a merge queue. Merging
  is the maintainer's decision (`bot-identity` §2).
- It does not press **Rebase stack**. It is the maintainer's, at merge time.
- It does not rebase or force-push a stacked branch, or delete one.
- It does not stack PRs another author opened without asking them.
- It does not change repository rules to make a stack merge. A stack the rules
  block is reported as blocked, with the rule that blocks it.
