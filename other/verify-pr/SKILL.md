---
name: verify-pr
description: Independently check a pull request against its GitHub issue, starting from no knowledge of how it was built, and record a pass or fail verdict for the merge gate. Use when a PR needs verifying before merge, including when work-issue asks for it.
context: fork
background: false
argument-hint: "[pr-number]"
---

# Verify PR

You're checking someone else's work on PR $ARGUMENTS. You have none of the builder's plan or history, and that's your value. Judge the result against the issue. In [a round after a fail verdict](#a-round-after-a-fail-verdict), you also read the last verdict, and take from it the results that that section gives.

## Workflow

1. **Read the requirement.** Get the issue number from the PR's `Closes #N`, then read the issue, and the specs and ADRs that its `## Docs` section names. Read them from the PR's base branch, not from the PR's head, so the PR can't change the docs that judge it. `<base>` is `gh api "repos/{owner}/{repo}/pulls/<PR>" --jq .base.ref`. Run `git fetch origin <base>`, then read each one with `git show origin/<base>:<path>`. If the issue has no `## Docs` section, read the docs index there, and each doc whose entry in the index names a thing that the issue's text names, such as a script, a skill, a label or a setting. For every issue, also read `## Terms` of the docs index, `README.md` in `DOCS_DIR` (see `.factory/config`), from the base in the same way, when the index has that section. Then read the review rubric from the base too: `bash ${CLAUDE_SKILL_DIR}/tools/print-rubric.sh <base>` prints the base's `REVIEW.md`. When it exits 0 and prints nothing, the base has none: use `${CLAUDE_SKILL_DIR}/../shape/templates/REVIEW.md`. When it exits with another status, post no verdict, and return the reason that it printed. Judge by that rubric, never by the `REVIEW.md` of the PR's head.
2. **Check out the PR's exact commit in a worktree of its own,** outside the clone. The clone stays on the commit that it is on, because it can hold the skills that you follow, such as when its `.claude/skills` links to its `skills/`. So the steps that judge the PR stay the plugin's own. `<head>` is `gh api "repos/{owner}/{repo}/pulls/<PR>" --jq .head.sha`, and `<branch>` is `gh api "repos/{owner}/{repo}/pulls/<PR>" --jq .head.ref`. Fetch GitHub's pull ref for the PR:

   ```bash
   git fetch --tags origin "+refs/pull/<PR>/head:refs/factory/pr-<PR>"
   ```

   When that fetch fails, fetch the PR's head branch from origin:

   ```bash
   git fetch --tags origin "+refs/heads/<branch>:refs/factory/pr-<PR>"
   ```

   When both fetches fail, or `git rev-parse refs/factory/pr-<PR>` doesn't print `<head>` after the fetch that succeeded, post no verdict, and return the reason. Otherwise put the ref in a new worktree, in a new temporary directory:

   ```bash
   wt="$(mktemp -d)/pr-<PR>" && git worktree add -q --detach "$wt" refs/factory/pr-<PR> && echo "$wt"
   ```

   `<worktree>` is the path that it prints. When it prints no path, post no verdict, and return the reason. Steps 3 to 8 run with `<worktree>` as the working directory. The project's commands that they run, such as a run of the product, are the worktree's. Each skill and each tool of this plugin that they name, such as `print-rubric.sh`, is the plugin's copy under `${CLAUDE_SKILL_DIR}/..`, also when the worktree holds a copy of it. The commit of the verdict is `<head>`.
3. **Run no check on the PR's head,** because the gate runs the whole check on the commit that merges. For an issue with a lock, read each locked test of the issue in `<worktree>`, and judge what it proves against its criterion.
4. **Test each acceptance criterion.** Follow the principle skill `name-the-mistake`. In each step, run a scene only for one of these: a criterion of the issue, a kind of probe of `check-criteria`, or an input that the rubric lists. For a refactor, also run one for a rule that the diff touches. In [a round after a fail verdict](#a-round-after-a-fail-verdict), that section says what this step runs again.

   For every issue, with a lock or with none, first run each kind of probe that the section "Kinds of probe" of `${CLAUDE_SKILL_DIR}/../check-criteria/SKILL.md` lists, as that section says for `verify-pr`, which is every kind except **Model lines** and **Structure**. In each of these probes, read the specs, the ADRs and `## Terms` of the docs index from the base, with `git show origin/<base>:<path>`, the command that step 1 gives. That section also says which findings are only a note for the owner.

   Then also find the evidence for each criterion. If the issue has the label `factory:no-lock`, it has no locked tests: judge its criteria as [An issue with no lock](#an-issue-with-no-lock) says. If the issue is a refactor, judge it as [A refactor](#a-refactor) says. For each other issue, the evidence that a criterion holds is a test that fails when the criterion doesn't hold, or a run of the product, as the project's `CLAUDE.md` describes, whose output you observe. A test that passes without proving its criterion, such as one that asserts too little or mocks the behaviour under test, is a fail finding with the cause `test` when a run of the product shows that the criterion doesn't hold. When a run of the product shows that the code meets the criterion, the run is its evidence, and the weak test is a note for the owner. Change the code on purpose to show that a test is weak only on an issue with the label `risk:high`. When a criterion names a class of input, such as "non-numeric" or "invalid", probe in this round each member of the class that the rubric doesn't ban as a test. Find the hostile members of the class as step 2 of `${CLAUDE_SKILL_DIR}/../work-issue/SKILL.md` says, with the rubric that step 1 read from the base as the project's `REVIEW.md`.

   The evidence for an example criterion is a test or a run of the product in the state that the criterion names. A probe of an example criterion is a run of the product in the criterion's scene with another value of one of its inputs, named or not. Such a probe is no evidence for that example criterion. Judge it as evidence for each other criterion of the issue whose condition, as **Conflicting criteria** in "Kinds of probe" writes it, covers the probe's state. List the result of each such probe that no criterion's condition covers as a note for the owner. A run that the rubric asks for, such as a probe of a hostile input that the rubric lists, is no such probe, also when it changes an input of an example's scene: judge it by the rubric.

   A property criterion ("for every <input> in <class>, <rule> holds") is judged by the test that step 2 of `${CLAUDE_SKILL_DIR}/../work-issue/SKILL.md` gives its form. A test of drawn inputs needs a fixed seed. If the criterion names a seed, the test uses it. Read how the test seeds its generator. A test that doesn't seed its generator with a fixed value, such as one with no seed, or with a seed from the time, the process or another value that changes between runs, is a fail finding with the cause `test`, even when the test passes: its inputs depend on what the generator does by default, and a failure need not repeat. A test that leaves out the number of inputs of a `Drawn:` line, or a state that the criterion names, is a weak test, which this step judges as it says above. A budget criterion's test that doesn't keep in `ACCEPTANCE_DIR` what step 2 of `work-issue` gives a budget criterion is a fail finding with the cause `test`.

   For an issue with a lock, find its locks. Its tests are locked by the lock tag `acceptance/<N>`, and each fix to them by a lock tag `acceptance/<N>.1`, then `.2`. Only tags on origin count: a branch of the same name isn't a lock, and neither is a tag that only this clone has. That tag could be stale, or someone could have made it here by hand. So fetch origin's lock tags into refs of your own, and read only those. The fetch replaces any refs that an earlier fetch left there. Then list the amendments by their plain names, such as `acceptance/<N>.1`:

   ```bash
   git fetch -q --no-tags --prune --refmap= origin '+refs/tags/acceptance/*:refs/factory/locks/acceptance/*'
   git for-each-ref --format='%(refname:lstrip=3)' 'refs/factory/locks/acceptance/<N>.*'
   ```

   `<latest lock>` is the amendment with the highest number in that list, or `acceptance/<N>` if the list is empty.

   For a `type:bug` issue, also show the bug was real. `base-check.sh` runs the issue's tests, as origin's newest lock holds them, on the commit of the base that the PR started from:

   ```bash
   bash ${CLAUDE_SKILL_DIR}/tools/base-check.sh <base> <N>
   ```

   On exit 0, the PR fails: the tests pass without the fix. On exit 1, the PR fails unless each failure is an assertion of a new test that shows the symptom in the issue's Reproduction. On exit 2, post no verdict, and return the reason that it printed.

   Sort each failure that this step finds, those of the probes included, as the principle skill `findings-are-about-the-diff` says. Report each of the PR's failures, so the builder can fix them all in one round. List what you probed and what each probe showed, so that a round after a fail verdict can take the results.
5. **Judge any amended tests and narrowed criteria.** For an issue with a lock, fetch origin's lock tags and list the amendments again, with the commands of step 4, so that the list holds each amendment that origin has now. Step 4 says why only origin's tags count.

   ```bash
   git fetch -q --no-tags --prune --refmap= origin '+refs/tags/acceptance/*:refs/factory/locks/acceptance/*'
   git for-each-ref --format='%(refname:lstrip=3)' 'refs/factory/locks/acceptance/<N>.*'
   ```

   For each amendment `<k>` in that list, read the reason in the issue's `factory-lock:` comment for it, or in its commit message (`git log -1 --format=%B refs/factory/locks/acceptance/<N>.<k>`), and read the change (`git diff refs/factory/locks/acceptance/<N> refs/factory/locks/acceptance/<N>.<k> -- <ACCEPTANCE_DIR>`). An amendment is fine only in the two cases that [Wrong tests](../work-issue/SKILL.md#wrong-tests) of `work-issue` gives. Judge the choice itself as [Choices](#choices) says. Each other amendment is a fail finding with the cause `test`, such as an amended test that asserts less than its criterion requires, or that was bent to fit the code.

   Then, for every issue, with a lock or with none, read each `factory-criterion-narrowed:` line of the PR body. For an issue with a lock, also read each locked test of that line's criterion at `<latest lock>`. A line is a note for the owner when it breaks a condition of the section "A decision that narrows a criterion" of `${CLAUDE_SKILL_DIR}/../work-issue/SKILL.md`. The note names the condition. A `factory-criterion-narrowed:` line is never a fail finding.
6. **Read the skill text** that the PR changes, whatever the issue's labels, once, against the standards for editing skills in `${CLAUDE_SKILL_DIR}/../audit/standards.md`. Each place where the PR's words break a standard is a note for the owner.
7. **Read the diff** (`gh api "repos/{owner}/{repo}/pulls/<PR>" -H "Accept: application/vnd.github.diff"`) for correctness, and judge it by the rubric that step 1 read from the base, and by the principle skill `from-first-principles`. A fault that the rubric counts as a finding, and that a command shows breaks a criterion of the issue, is a fail finding with the cause `code`. Each other fault that the rubric counts as a finding, and each place where the diff breaks `from-first-principles`, is a note for the owner, except a second copy, which the paragraph **Second copies** of this step judges, and an unrequested rule, which gets the line that [Unrequested rules](#unrequested-rules) gives. A note of the second kind names the file and the lines that the PR adds, and the file and the lines of the earlier step or line that they alter. Each place where the diff uses another word for a term that `## Terms` of the docs index, as step 1 read it, defines is a note for the owner. Sort each finding of this step as the principle skill `findings-are-about-the-diff` says. Then judge each `factory-choice:` line of the PR body as [Choices](#choices) says. Then find the unrequested rules of the diff, as [Unrequested rules](#unrequested-rules) says.

   **Second copies.** Follow the principle skill `model-the-domain`. A second copy is code that works out what other code of the source already works out, so that one change of a rule must reach both. Two places that look alike and answer different questions are no finding. The section "Source" of `${CLAUDE_SKILL_DIR}/../review-design/SKILL.md` says which files are source, and a test is no source. For the logic that the diff adds, search the source of the PR's head, in `<worktree>`, and of its base, such as with `git grep <pattern> origin/<base>`.

   - A second copy that the PR adds is a fail finding with the cause `copy`, also when the PR adds both copies, except in the case of a disputed copy below. The finding names both places, each with its file and its lines, and a change of a rule that would have to reach both.
   - For a second copy that the PR doesn't add, and its place in the verdict, see [`findings-are-about-the-diff`](../findings-are-about-the-diff/SKILL.md).
   - **A disputed copy.** This case holds when any earlier verdict of the PR has a finding of the cause `copy`, and the PR body has a `factory-note: copy:` line for its two places. It holds in each later round, also after a push makes a verdict stale. The command of [A round after a fail verdict](#a-round-after-a-fail-verdict), without its `| tail -n 1`, prints each earlier verdict. Don't take that finding from the earlier verdict: judge the change of a rule that the line names, on the code of both places. When you still find a copy, the finding is no fail finding. List it below the heading `Copies for the fix round`. In the first round, with no earlier verdict, such a line changes nothing.
8. **Record the verdict** as a PR comment, with this exact line, on a line of its own, using the commit from step 2. Other lines may follow it, such as a footer:

   ```
   factory-verdict: <pass|fail|human> <full-commit-sha> <lock>
   ```

   `<lock>` is the newest lock on origin that you judged: `<latest lock>`, as step 4 defines it. For an issue with no lock, and for a refactor, `<lock>` is `none`.

   Above the verdict line, list each criterion with its evidence and any findings with a file and line. Then list each scene that you ran, with the mistake that it would show. List each design finding that the PR leaves out as left out, with its number and the reason of its `factory-left-out:` line, as [A refactor](#a-refactor) says. Then list the old faults, as `findings-are-about-the-diff` says. Then, under the heading `Copies for the fix round`, list each copy that step 7 sends there. Such a copy doesn't change the verdict. Last, list each note for the owner that the steps above give, below the heading `Notes for the owner`. A test of drawn inputs that the PR adds and that no criterion asks for is such a note. A note doesn't change the verdict.

   Above the verdict line, also write the `factory-unrequested-rule:` lines that [Unrequested rules](#unrequested-rules) gives, each on a line of its own.

   A criterion that [A refactor](#a-refactor) says you don't judge needs no evidence, and doesn't prevent a `pass`.

   - **pass**: every criterion is proven, no finding is a fail finding, and no case of `human` below holds. The gate may merge on a pass with nobody reading the code.
   - **fail**: a criterion isn't met, a criterion that no case of `human` below covers isn't proven, or a step above gives a fail finding. Say exactly what's wrong, as the rubric asks of a finding. A failed check is no reason for a `fail` verdict: the gate runs the check on the commit that merges, and refuses the PR when it fails.
   - **human**: no finding is a fail finding, and one of these holds. List each check that a person must make, and what they must see.
     - The issue has a human check, or a criterion that asks for taste or feel, such as "reads well".
     - You have a suspicion: a fault that no command or test shows. The rubric gives `human` for it. A fault that you suspect, and that only drawn inputs would show, is such a suspicion: draw no inputs for it, and say in the verdict what you suspect.
     - A `factory-choice:` line breaks a condition, as [Choices](#choices) says.

   A fail verdict names a cause for each finding, so that a cause that comes up again can become a rule. Its comment holds one line `factory-cause: <cause>` for each finding, each on a line of its own, before the verdict line. The causes:

   - `criterion`: the criterion was unclear or wrong.
   - `test`: a locked test was wrong or weak.
   - `check`: a tool could have caught it, such as a compiler setting, an analyzer rule or a step in the check.
   - `code`: a plain fault in the code.
   - `copy`: the PR adds a second copy of logic.
   - `tooling`: CI or the environment.

   A pass or a `human` verdict holds no `factory-cause:` line.

   Post with `gh api "repos/{owner}/{repo}/issues/<PR>/comments" -F body=@<file>`.

9. **Return** the verdict and findings to whoever asked. Don't fix anything yourself: the verifier and the builder stay separate.

Each return after step 2 adds `<worktree>`, with a verdict or with none, first removes it from the clone: `git worktree remove --force <worktree>`.

## A round after a fail verdict

This command prints the PR's newest verdict comment, as one line of JSON:

```bash
gh api --paginate "repos/{owner}/{repo}/issues/<PR>/comments?per_page=100" --jq '.[] | .body | select(split("\n") | any(startswith("factory-verdict:"))) | @json' | tail -n 1
```

You are in a round after a fail verdict when the `factory-verdict:` line of that comment says `fail`. That comment is the last verdict, and `<last head>` is the commit that its line names.

A later round compares the PR's own change at the two heads, each against its base. When the clone lacks `<last head>`, run `git fetch origin <last head>` first. When that fetch fails, take no result from the last verdict. These commands print the change at each head:

```bash
git fetch -q origin <base>
git diff origin/<base>...<last head>
git diff origin/<base>...<head>
```

Compare the two diffs. What differs between them is what is new in this round, so a commit that only a rebase brought in is no new commit of the PR.

In such a round:

- Run no check, as step 3 says: no round runs the check on the head.
- Test each fix of a finding of the last verdict, and what the fix could break.
- Judge a disputed copy as the paragraph **Second copies** of step 7 says, and take no result for it from the last verdict.
- Take each other result from the last verdict, for the parts of the PR's own change that are the same at both heads: the evidence of a criterion, the result of a probe or a scene, a note and a human check. Judge again each part that differs, each criterion whose words differ from the words in the last verdict, and everything for which the last verdict lists no result.
- In the verdict, list each result, also each one that you take, and mark each of those with `<last head>`.
- Write a `factory-unrequested-rule:` line for each unrequested rule that the PR's diff at `<head>` still has, also for a rule that the last verdict lists, because the gate reads only the new comment. Give each line its place at `<head>`, and no mark of `<last head>`. When the diff has no unrequested rule, write `factory-unrequested-rule: none`.

## Choices

A `factory-choice:` line records an option that the builder took without the owner, at the decision point of `${CLAUDE_SKILL_DIR}/../work-issue/SKILL.md`, step 7. Item 3 of that step lists the conditions under which a builder takes an option without the owner. Judge each line against each of these conditions, with this evidence:

- For the three tests: the options that the line names, and the diff. When the diff adds a branch for one case, such as one issue, and an option that the line names changes one rule for every case instead, the choice breaks the third test.
- For the specs and the ADRs: the specs and the ADRs on the base branch, read as step 1 says.
- For the other open issues of the milestone: the criteria of each open issue of the PR's milestone other than the PR's own issue. `gh api "repos/{owner}/{repo}/issues/<N>" --jq .milestone.number` prints the milestone, and `gh api --paginate "repos/{owner}/{repo}/issues?milestone=<M>&state=open"` lists its open issues.

A line whose choice breaks a condition makes the verdict `human`. The verdict names the condition, and the option, the spec or ADR line, or the criterion that shows the break. A line whose choice keeps each condition changes nothing.

## Unrequested rules

A rule in text that agents load changes what every later agent does, so the owner sees each such rule that no criterion asked for. An unrequested rule is a change of text that agents load, that changes what a reader does, and that no criterion of the issue names. The text is that of the Markdown files that agents load: the skills with their references and templates, the specs, the ADRs, and each `CLAUDE.md` and `REVIEW.md`.

- A change that adds, changes or removes a rule, a step, a condition, an exception, a limit or an item of a list counts.
- When a criterion asks for a rule and the PR gives a wider or a narrower one, the difference counts. An example is a limit that a criterion names, with an exception that no criterion names.

Three kinds of change don't count:

- A change of wording, or a move of text.
- A change that keeps other text in agreement with a criterion.
- A choice in a `factory-choice:` line of the PR body, because the gate flags it already.

For every kind of issue, with a lock, with no lock or a refactor, go through each changed place of the text that agents load. For each place, decide which criterion names the change, or why the change doesn't count.

The verdict comment holds one line for each unrequested rule:

```
factory-unrequested-rule: <file>:<line>: "<the words>": <what a reader now does differently>
```

`<file>:<line>` is the place of the words at `<head>`. For words that the PR removed, `<the words>` are the removed words, and `<file>:<line>` is the place where they were. Each rule takes one line, so join words that span several lines with spaces. A change doesn't count when you can't say what a reader now does differently. With no unrequested rule, the comment holds the one line `factory-unrequested-rule: none`. Each verdict comment holds these lines, whether its verdict is `pass`, `fail` or `human`, because the gate takes the rules to the owner from the comment of the verdict that it uses.

An unrequested rule changes no verdict, and isn't also in `Notes for the owner`.

## An issue with no lock

An issue labelled `factory:no-lock` changes only prose. [Acceptance criteria](../shape/SKILL.md#acceptance-criteria) of `shape` says what its criteria are.

- **Each named change.** Read the diff for each change that a criterion names. A change that a criterion names and the diff lacks is a fail finding with the cause `code`. A change of the diff that no criterion names and that is an unrequested rule gets the line that [Unrequested rules](#unrequested-rules) gives. Each other change that no criterion names is a note for the owner.
- **Human checks.** Never pass one. List each as step 8 says for a `human` verdict.

Then record the verdict as step 8 says, with `none` as its lock.

## A refactor

[A refactor](../work-issue/SKILL.md#a-refactor) of `work-issue` says what a refactor is, what its criteria are, and what its named tests, a refactor of the fix round and the `factory-left-out:` line are.

- **Each named change.** A change that a criterion names and the diff lacks is a fail finding with the cause `code`.
- **Findings left out.** In a refactor of the fix round, don't judge the criterion of a design finding that a `factory-left-out:` line of the PR body names, in this section or in step 4. List the finding as left out in the verdict, as step 8 says. Do judge the line's reason, with the diff, the code, the specs, the ADRs and the other criteria. A line whose reason isn't true is a fail finding with the cause `code`. A `factory-left-out:` line in the PR of any other refactor is a fail finding with the cause `code`, and you judge its criterion as each other criterion.
- **Behaviour.** Play chosen scenes on the base and on the head, with the same inputs, and compare what each scene gives. The scenes run each part of the product that the diff touches, as the project's `CLAUDE.md` describes, and reach each rule that the diff touches. Play no random sessions of the product. A behaviour that a run shows to differ between the base and the head is a fail finding with the cause `code`.
- **Named tests.** Compare each named test that the diff changes with the base's copy. An assertion that expects another value, or that is gone, is a fail finding with the cause `test`.

Then record the verdict as step 8 says, with `none` as its lock.
