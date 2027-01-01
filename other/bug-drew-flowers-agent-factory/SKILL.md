---
name: bug
description: Turn something the owner saw go wrong into a ready GitHub issue, without the design gates of /shape, when it breaks behaviour the owner already approved. Reproduces it first, quotes the criterion or docs line it breaks and the purpose that line serves, writes criteria for the cases that purpose covers, and files it where it will be built. Use only when the owner asks to file or fix a bug, a regression or something that stopped working, or says yes to an offer to run it. A builder, a lander or a verifier never invokes it.
argument-hint: "[what you saw]"
---

# Bug

The owner approves what "done" means in `/shape`. A bug is behaviour that contradicts something they already approved: a criterion on a closed issue, or a line in a spec or an ADR. Because "done" is already agreed, a bug needs no design and no gates, only proof that it's real, a pointer to what it breaks, and the purpose behind what it breaks. Any other report is a design question, and belongs in `/shape`. Step 3 tells the two apart.

Report: $ARGUMENTS

## Workflow

1. **Read** `CLAUDE.md` and `.factory/config`. If there's no `.factory/config`, the factory isn't set up: say so, ask the owner whether to run `/onboard` to set it up, and wait for their answer. On a yes, invoke the `onboard` skill, and do nothing else until the owner merges its PR. Then start this step again. On a no, file no bug, and stop. Then read the docs index (`DOCS_DIR/README.md`, `docs/README.md` by default) on the trunk and on each open milestone branch. A milestone's docs reach the trunk only when the owner merges its PR. `gh api "repos/{owner}/{repo}/milestones?state=open" --jq '.[].number'` lists the open milestones. The branch of milestone M is `milestone-<M>`, and `git show origin/<branch>:<path>` reads a file there. A milestone for which `git ls-remote --heads origin milestone-<M>` prints nothing has no branch yet, and so no docs of its own.
2. **Reproduce it** by running the product as `CLAUDE.md` describes, in each of these places: the trunk (`bash ${CLAUDE_SKILL_DIR}/../work-issue/tools/trunk.sh` prints its name), the branch of each open milestone that step 1 read, and the head of each open PR that the report names. Record where it reproduces and where it doesn't. Capture the symptom as something a test could check: output, a log line, a file, a screenshot. When the report's steps show the symptom in none of these places, ask the owner for the steps and stop. Don't file a bug you haven't seen.
3. **Find what it breaks.** Search the criteria of the closed issues (`gh api --paginate "repos/{owner}/{repo}/issues?state=closed&per_page=100" --jq '.[] | select(.pull_request | not) | {number, title, body, milestone: .milestone.number}'`), and each spec and ADR on the trunk and on each branch that step 1 read, for the behaviour of the symptom, such as each command, option, file and output that the report names. A line covers the symptom when it names that behaviour and states a result that the symptom contradicts. Quote each line that covers the symptom, with its source. Then quote the purpose that the line serves, with its source:
   - A criterion of a closed issue serves the `## Goal` of that issue.
   - A line of a spec serves the spec's Core. A line of the Core serves itself.
   - A line of an ADR serves the Core of each spec that links to the ADR.

   Then:
   - **No line covers the symptom, or the line's source has no purpose as above:** it's a gap in the design, not a bug. Tell the owner, quote what comes closest, ask whether to take the report to `/shape`, and wait for their answer. On a yes, invoke the `shape` skill with the report, what comes closest and the reproduction. File no bug.
   - **The fault is in an open PR's work:** step 2 saw the symptom on the head of an open PR and in none of the other places, or the issue it breaks is still open. Read the newest verdict of that PR, the open issue's PR: `gh api --paginate "repos/{owner}/{repo}/issues/<PR>/comments?per_page=100" --jq '.[].body | split("\n")[] | select(startswith("factory-verdict:"))' | tail -n 1`.
     - **Its verdict is `pass`:** the PR merges without the fix, so file the bug now, as below. It depends on the PR's issue.
     - **Otherwise, or the issue has no PR:** the verifier judges the PR. Tell the owner, comment the reproduction on the PR's issue, the issue that the PR's body closes, and stop.
   - **An older acceptance test passes while the behaviour is wrong:** that test misreads its criterion. File the bug as below, and say so in the issue, because the fix may need the owner (`work-issue` can't change another issue's tests).

   **Look for an escape** in each issue whose criterion the bug breaks, before you file the bug, and ask the owner nothing for it. `gh api --paginate "repos/{owner}/{repo}/pulls?state=all&per_page=100" --jq '.[] | select(.head.ref | startswith("issue-<N>-")) | [.number, .state, .merged_at] | @tsv'` lists the PRs of the branches `issue-<N>-<slug>` of issue N. For a closed issue, read the first of them that merged, the one with the earliest merge time. For an issue with an open PR, read that PR. Take the PR's newest `factory-verdict:` line, with the command of the bullet on an open PR's work above. There is an escape when that verdict is `pass`, or when it is `human` and the PR is merged.
4. **File it.** Write the issue body in [`/shape`'s Issue format](../shape/SKILL.md#issue-format), with its sections filled in for a bug as below, and a `## Reproduction` section. Step 5 files it:

   ```markdown
   ## Goal
   Fix: <the symptom, in the owner's words>. It breaks #<N>: "<quoted criterion>" (or <spec or ADR path>: "<quoted line>"). That line serves #<N>: "<quoted Goal>" (or <spec path>: "<quoted Core>").

   ## Acceptance criteria
   - [ ] Example: given <the reproduction, with each input that the result depends on>, when <action>, then <what the quoted line requires>.
   - [ ] <the criteria for the class that the quoted line's words cover, other than the reproduction, as `criteria-fit-the-purpose` says, each in a form of [`/shape`'s Acceptance criteria](../shape/SKILL.md#acceptance-criteria), with what the quoted line requires as its result>.

   ## Out of scope
   Anything the quoted line doesn't require.

   ## Reproduction
   The exact steps or command, and what it showed.

   ## Escape
   Only for a bug with an escape: its lines, as the paragraph on escapes below this block says.

   ## Depends on
   #<the PR's issue>, when step 3 took the branch "Its verdict is `pass`", or none otherwise

   ## Risk
   Only for a `risk:high` bug: its lines, as the paragraph below this block says.
   ```

   Draft the criteria as the principle skill `criteria-fit-the-purpose` says, with the purpose that step 3 quoted as their purpose. The criteria of a bug also follow the principle skill `name-the-mistake`. They have no `Drawn:` line, because `/bug` has no gate at which the owner keeps or cuts it. Write them with the words of `## Terms` of the docs index that step 1 reads, from the branch that the bug's PR will target, as step 5 places the bug. Criteria follow [`/shape`'s Acceptance criteria](../shape/SKILL.md#acceptance-criteria). Invoke the `ste` skill on the body before filing, and leave the quoted lines, the copied `## Risk` lines, the `factory-escape:` lines and the owner's words as they are. Copy the broken issue's risk label. For a `risk:high` bug, also copy each line of the broken issue's `## Risk` section into the bug's `## Risk` section, as it is. When the broken line is in a spec or an ADR, or the broken issue has no risk label or no `## Risk` section, write what it doesn't give, the label or the `## Risk` lines, as [`/shape`'s Risk labels](../shape/SKILL.md#risk-labels) says.

   The section `## Escape` holds one line for each escape that step 3 found, in this form: `factory-escape: #<PR> <commit of the verdict> verdict=<pass|human> noted=<yes|no> breaks=#<issue>`. Each line starts at the start of a line of the body, outside a code block, with nothing after `breaks=#<issue>`. `<commit of the verdict>` is the whole commit id of 40 characters in the PR's newest `factory-verdict:` line, and `<issue>` is the issue whose criterion the bug breaks. `noted=yes` means that the verdict comment, the comment that holds that line, names the fault: in a finding, a note or any other line. A bug with no escape has no section `## Escape`, such as a bug that breaks only a line of a spec or an ADR, or a bug whose PR has no verdict.
5. **Place it.** File it where its fault is. Take the first of these whose condition holds:
   1. The bug's `## Depends on` section names an open PR's issue: file it in the milestone of that issue, or with no milestone when that issue has none.
   2. The broken issue's milestone is still open (being built or in review): file it in that milestone.
   3. Otherwise: file it with no milestone, so its PR targets the trunk.

   File it with `bash ${CLAUDE_SKILL_DIR}/../shape/tools/issue.sh new --type bug --milestone <milestone number> --risk <level> "<issue title>" < <file>`, or the same command without `--milestone` for no milestone.

   The command prints the issue's number.

   After you file a bug with no milestone, list each open issue that has the labels `type:bug` and `factory:ready` and no milestone:

   ```bash
   gh api --paginate "repos/{owner}/{repo}/issues?state=open&labels=type:bug,factory:ready&milestone=none&per_page=100" --jq '.[] | select(.pull_request | not) | {number, title, body}'
   ```

   With two bugs or more in the list, offer the owner to put them in one milestone, and wait for their answer. The offer lists each bug of the list, and asks which ones go in. It says that the fixes reach the trunk together, when the owner merges the milestone PR.

   - **A milestone of bugs** is an open milestone that has at least one issue, whose issues are all `type:bug`, and whose milestone PR isn't open. For each open milestone M, `gh api --paginate "repos/{owner}/{repo}/issues?milestone=<M>&state=all&per_page=100" --jq '.[] | select(.pull_request | not) | {number, labels: [.labels[].name]}'` lists its issues, and `gh api "repos/{owner}/{repo}/pulls?head={owner}:milestone-<M>&base=<trunk>&state=open" --jq '.[].number'` prints the number of its open milestone PR. `<trunk>` is the trunk of step 2. When there is a milestone of bugs, the offer names it, and you create no other.
   - **The wait:** for each branch of another milestone that waits for its merge, as [Milestone order](../run-milestone/SKILL.md#milestone-order) of `run-milestone` says, the offer says that this milestone waits for it.

   On a no, each bug keeps no milestone, and its PR targets the trunk. On a yes:

   1. With no milestone of bugs, create one: `bash ${CLAUDE_SKILL_DIR}/../shape/tools/milestone.sh new "Fixes for #<N>, #<K>" "<description>"`, with the number of each bug that the owner chose in the title, and the symptom of each of those bugs, one a line, in the description. It prints the milestone's number.
   2. Move each bug that the owner chose into the milestone: `bash ${CLAUDE_SKILL_DIR}/../shape/tools/issue.sh move <N> <milestone number>`.

   For a milestone of bugs and the roadmap, see [Milestone order](../run-milestone/SKILL.md#milestone-order) of `run-milestone`.
6. **Tell the owner** what you filed, the line it breaks and the purpose it serves, and how it'll be built. A bug in a milestone, where step 5 filed it or moved it, builds in the next `/loop /run-milestone <M>`, with the run of that milestone. A bug with no milestone, such as one that didn't move, builds with `/work-issue <N>` once each issue in its `Depends on` section is closed, because its fault reaches the trunk only then. With `Depends on: none`, that is now. A milestone already in review needs the loop run again, which updates its PR. When the bug can build now, ask the owner whether to start that build, and wait for their answer. On a yes, start a milestone's loop as [Starting a run](../run-milestone/SKILL.md#starting-a-run) says, or invoke the `work-issue` skill with `<N>` for a bug with no milestone.
