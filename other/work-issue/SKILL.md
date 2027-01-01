---
name: work-issue
description: Build one shaped GitHub issue through to a verified pull request, writing and locking acceptance tests before any implementation, or, for an issue that changes only prose or a refactor, making the changes that its criteria name. Use when the owner asks to work on, pick up or build an issue or the next item in the backlog, or when run-milestone hands over an issue.
argument-hint: "[issue-number]"
---

# Work issue

Take one issue to a PR that has to prove itself. Issue: $ARGUMENTS. If that's empty, take the oldest open `factory:ready` issue whose dependencies are closed. If there isn't one, say so and stop.

Stay inside the issue. Anything else you notice goes in a note in the PR body, not the diff (see [Problems you notice](#problems-you-notice)).

## Workflow

1. **Start.** Read the issue, `CLAUDE.md`, and the specs and ADRs that the issue's `## Docs` section names. If it has no `## Docs` section, read the docs index, and each doc whose entry in the index names a thing that the issue changes, such as a script, a skill, a label or a setting. For every issue, read `## Terms` of the docs index, `README.md` in `DOCS_DIR` (see `.factory/config`), when the index has that section. The code and the tests use its words for the things that it defines. Read the project's `REVIEW.md` too, if it has one: the verifier judges the PR by it. The base branch is `milestone-<M>` if the issue belongs to milestone M (`gh api "repos/{owner}/{repo}/issues/<N>" --jq .milestone.number`), otherwise the trunk, which `bash ${CLAUDE_SKILL_DIR}/tools/trunk.sh` prints. If your brief holds an escalation and the owner's decision on it, first read [A decision that narrows a criterion](#a-decision-that-narrows-a-criterion): it says what to do when the decision makes a criterion of the issue false in some states. The decision answers the escalation: do what it says, within the issue, as `clarifications-keep-their-scope` says. If an `issue-<N>-...` branch already exists on origin, an earlier run started this issue: check it out and carry on from the first step whose result isn't on the branch, the issue or its PR, such as the lock tag or the PR. Otherwise:

   ```bash
   git fetch origin
   git switch -c issue-<N>-<short-slug> origin/<base>
   gh api "repos/{owner}/{repo}/issues/<N>/labels" -f 'labels[]=factory:in-progress'
   gh api -X DELETE "repos/{owner}/{repo}/issues/<N>/labels/factory:ready"
   ```

   Before you write a test or code, run the probes "Conflicting criteria", "Criteria against specs" and "Run the example" of `check-criteria` on the criteria of your issue. When a finding is one that no change within the issue fixes, such as a criterion that contradicts a spec, an ADR or another criterion, go to step 7 at once, and build nothing. Fix each other finding within the issue, as the issue's criteria allow. In [a refactor of the fix round](#a-refactor), a criterion that contradicts a spec, an ADR or another criterion doesn't send you to step 7. Leave out its design finding, as that section says, and give in its `factory-left-out:` line what the criterion contradicts, and where.

   An issue labelled `factory:no-lock` changes only prose, and has no locked tests: steps 2 to 4 don't apply. Follow [An issue with no lock](#an-issue-with-no-lock) instead.

   When the issue is [a refactor](#a-refactor), follow that section.
2. **Write the acceptance tests** in `ACCEPTANCE_DIR` (see `.factory/config`), at least one per criterion, working only from the issue. Test what the criterion says, as the `test-behavior-not-implementation` skill says. Follow the principle skill `name-the-mistake` for each test that you write, locked or not. The scene of each new test keeps to **Prove the scene** of [that skill's rule](../name-the-mistake/SKILL.md#rule). When a criterion names a class of input, such as "non-numeric", "invalid" or "missing", list the hostile members of that class and cover each one. Find them in the criterion, the docs that the issue names, and the rules in the project's `REVIEW.md`. Cover each hostile input that those rules list. Then add the members that follow from the language and from the source of the value. Text from a command line has edges that a value from a parser doesn't, and the reverse. Text that your code reads as raw bytes from a command line, a file, the environment or a network can hold bytes that aren't valid UTF-8, control characters such as NUL, newline, tab and escape, and a value that is empty or very long: cover these, in any language. A value that a parser has already decoded reaches the code as a typed object, such as a number, a string or a list, so those byte-level cases can't reach it. For such a value, cover the edges of the types the parser can return instead, and add no byte-level case: not even a string with a NUL or a newline, because the project's own rules for that value decide which strings matter. A case that can't reach the code proves nothing, and it hides the cases that can. A rule of the project's `REVIEW.md` that bans a test wins over this general list of hostile members, the byte-level cases included: a banned case gets no test. The verifier finds the edges in the same way, and each one it finds costs a round.

   When a criterion names a group of things, such as "another actor", "each kind of thing" or "an action's cost", give each member of the group a case of its own. For a group with no fixed list of members, give two members with different values a case each. A test that checks one member passes when the code treats every member as that one.

   - **A property criterion** ("for every <input> in <class>, <rule> holds") needs a test with a chosen scene for each edge and each state that the criterion names. With a line `Drawn:`, the test also generates inputs from the class, as many as the line gives, seeded with the line's seed. It checks the rule on each one, and asserts that the inputs reached each state that the line names. A criterion with a seed and no `Drawn:` line has the older form: the test also draws, with that seed, the inputs that `name-the-mistake` gives that form. Never seed a generator from the time or the process. Then each run checks the same inputs, and a failure repeats.
   - **A budget criterion** ("<measure> on <fixture> is at most <number>") needs its fixture, its measurement and each helper that they use in `ACCEPTANCE_DIR`, where the lock holds them with the test. A file in `ACCEPTANCE_DIR` that `ACCEPTANCE_TESTS` in `.factory/config` matches is a test, and needs a passing result. So make the fixture in the test itself, or in a file in `ACCEPTANCE_DIR` that `ACCEPTANCE_TESTS` doesn't match.

   Run each new test alone, with the project's own test command, and read why it fails. Fix each failure other than an assertion of a new test before you lock the tests: after the lock, a fix to a test costs an amendment of the lock, as [Wrong tests](#wrong-tests) says. A test that already passes proves nothing.

   Then check each new test against the project's rules for tests: the rules in its `REVIEW.md` that ban a kind of test, such as a probe or a duplicate of another test. For a rule against a duplicate, also search the locked tests in `ACCEPTANCE_DIR` for a test that checks what the new test checks. Before you lock the tests, change each new test that breaks a rule so that it keeps to the rule. For a duplicate, remove from the new test each check that another test already makes, and remove the new test when no check is left in it. The verifier judges each new test by the same rules.

   For a `type:bug` issue, the tests must reproduce the reported symptom, using only what already exists on the base branch: no new functions, types or files the fix will add. The verifier runs them against the base branch, and a test that passes there, or doesn't build there, hasn't reproduced the bug.
3. **Lock them:** `bash ${CLAUDE_SKILL_DIR}/tools/lock-tests.sh`. It locks the tests with the lock tag `acceptance/<N>`, which the factory-lock workflow creates. `lock-tests.sh` runs the check with the tests of the lock, and refuses while anything else fails, such as a linter. When the script refuses, it prints the refusal and exits 1. When the refusal names a fix and says to run `lock-tests.sh` again, make that fix and run it again. Each other refusal stops the work: go to step 7. If it warns that no tag came in time, run it again. If that run warns too, go to step 7. From here the issue's criteria can't change, so a locked test changes only by an amendment that item 1 of step 7 allows. When the code and a locked test disagree, and the test does what its criterion says, change the code.
4. **Implement** what the criteria require, with the design that you would want to maintain. Before you write code, read each ADR that `## Code standards` of the docs index links. Follow the issue's `## Structure`. Both hold for a refactor too. **The verifier fails a PR that adds a second copy of logic: the source has the first copy already, or the PR adds both.** Before you write code that works something out, search the source for code that already does, and use what you find. Step 7 of [`verify-pr`](../verify-pr/SKILL.md#workflow) says what a second copy is. When the code shows that another structure is better, build that one, within the criteria, and write a `factory-note:` line that says what differs and why (see [Problems you notice](#problems-you-notice)). The domain model is `## Domain model` of a spec. When the code shows that a line of the model is wrong, go to step 7, as for each line of a spec. When the code shows a thing that the model lacks, and no line of the model is wrong, write a `factory-note:` line that names the thing. For the code that you add or change, follow the principle skills `from-first-principles`, `solid-design`, `names-say-the-job`, `model-the-domain` and `domain-patterns`, in a refactor too. When the issue names a class, or its criteria give examples of one, build the class. Write one rule that covers each member, used in each place that takes a member of the class, such as each command that takes the value, and no branch for each example. The locked tests check the examples, but the user asked for the class. A later change also extends one rule more easily than a list of cases. The class is part of the issue. Build nothing that the issue and its class don't need. Outside `ACCEPTANCE_DIR`, add a lower-level test for each member of the class that the locked tests don't check. Each test that you write here follows `name-the-mistake`, [**Prove the scene**](../name-the-mistake/SKILL.md#rule) included. Commit as you go. When the code is done, and before step 5, read your own diff once against each ADR that `## Code standards` of the docs index links, and fix each place in your diff that breaks one. Do this in a refactor too. When the section links no ADR, read nothing for this. For a standard that you can't keep within the issue, write one line in the PR body: `factory-note: code standard: <file>:<line>: "<quoted words of the standard>" (<path of the ADR>): <why it can't keep it>`.
5. **Rebase, then run the whole check.** Rebase the branch first, so that it's current: `git fetch origin`, then `git rebase origin/<base>`. Then run `.factory/check.sh .`. After a failure, fix it, run the failed tests alone until they pass, and then run the whole check again. Go on only when the whole check passes.
6. **Open and verify.** Before you push a fix for a fail verdict, a CI failure or a refusal of the gate, do step 5 again. Push, then open the PR:

   ```bash
   gh api "repos/{owner}/{repo}/pulls" -f base=<base> -f head=issue-<N>-<short-slug> -f title="<title>" -f body="Closes #<N>" --jq .number
   gh api "repos/{owner}/{repo}/issues/<N>/labels" -f 'labels[]=factory:review'
   gh api -X DELETE "repos/{owner}/{repo}/issues/<N>/labels/factory:in-progress"
   ```

   Keep the body to that line plus any notes for the owner, the `factory-principle:` lines from [Principles](#principles), the `factory-choice:` lines from step 7, the `factory-left-out:` lines from [A refactor](#a-refactor), the `factory-note:` lines that [Problems you notice](#problems-you-notice) gives, and the `factory-reuse:` line. A PR that adds logic, which is code of the source that works something out, has one line `factory-reuse: <what you reused, with its file>`, or `factory-reuse: the search found nothing`. It reports the search that step 4 asks for. A PR that adds no logic has no such line. Write no plan and no account of how you built it, so the verifier judges the result alone.

   Then wait for CI: `bash ${CLAUDE_SKILL_DIR}/tools/ci-wait.sh <PR>`.
   - **Exit 0:** CI passed, or there is none. Go on.
   - **Exit 1:** a run failed. When the failure names something that only the owner can change, as item 1 of step 7 says, go to step 7. Otherwise fix the CI failure and push, then wait again, before you ask for a verdict. A verdict on a head that CI failed wastes a round.
   - **A run that GitHub cancelled before it started,** such as for lack of a runner, isn't a failure of the work. Re-run it once with `gh api -X POST "repos/{owner}/{repo}/actions/runs/<run id>/rerun-failed-jobs"` and wait again. The run id is the number after `/actions/runs/` in the run's `details_url`. If it's cancelled again, go to step 7.
   - **Exit 2:** CI is still running after `FACTORY_CI_WAIT` seconds. Run `ci-wait.sh` again.

   If `run-milestone` asked you only to build, stop here and report the PR number and its branch to `run-milestone`. Otherwise invoke the `verify-pr` skill with the PR number.

   A `human` verdict goes to the gate, as a pass does: the gate sends the PR to the owner, or flags it in a milestone.

   **On a pass or a `human` verdict**, run `bash ${CLAUDE_SKILL_DIR}/tools/land.sh <PR>` straight away, and report its last line. Its last line says what to do next:
   - `LAND: MERGED`: report the merge.
   - `LAND: CI STILL RUNNING`: run `land.sh` again.
   - `LAND: CI FAILED`: act on the run as the CI list above says, then run `land.sh` again. After a push, verify again.
   - `LAND: BEHIND`: run `git fetch origin`, rebase the branch on `origin/<base>` and push it with `git push --force-with-lease`, then run `land.sh` again. This rebase needs no run of step 5, because the gate runs the whole check. If the rebase conflicts, abort it and go to step 7.
   - `LAND: NEEDS VERDICT`: the PR has no verdict that counts, such as after a push. Invoke the `verify-pr` skill with the PR number, then run `land.sh` again.
   - `LAND: NEEDS OWNER`: report the gate's reasons. The owner decides.
   - `LAND: REFUSED`: read the reasons above it. Fix each reason that a change within the issue fixes. For each other reason, go to step 7.

   Between a verdict and `land.sh`, push only where an item of the list above says to: a new commit changes the verified patch, and the verdict no longer counts. Sort each non-blocking finding as `findings-are-about-the-diff` says. Put each of the PR's non-blocking findings in the PR body as a `factory-note:` line, as [Problems you notice](#problems-you-notice) says. [`findings-are-about-the-diff`](../findings-are-about-the-diff/SKILL.md) says what the builder writes for an old second copy. Write no `factory-note:` line for an unrequested rule, which is a `factory-unrequested-rule:` line of the verdict, because the gate takes it to the owner.

   **On a fail**, sort each finding as `findings-are-about-the-diff` says. For each of the PR's findings that came in an earlier round too, or that your fix for it didn't resolve, first invoke the `attack-the-premise` skill, and do what it says, before you change anything for that finding or go to step 7 for it. Then fix each of the PR's findings. When you disagree with a finding of the cause `copy`, write the line `factory-note: copy: <both places>: <a change of a rule that would reach only one of them>` in the PR body, in place of a fix. The next verifier judges the line. Push, wait for CI as above, and verify again. When such lines are your whole answer to the verdict, there is nothing to push: verify again. Repeat this until the verdict is a pass or `human`, or until a condition below sends you to step 7. Go to step 7 when:
   - a finding comes back after you attacked its premise,
   - the fix needs a behaviour that a criterion's words don't give, as step 7 says, or
   - four rounds have failed, whatever the reason.

7. **Decide.** Each step of this skill that stops the work sends you here. A fix comes here too when it needs a behaviour that a criterion's words don't give, such as a case that the criterion doesn't address.

   1. List each option that is in your power and that the gate could accept. You change no locked test yourself, except in two cases. The first is an amendment of this issue's own lock: the fix of a wrong test that [Wrong tests](#wrong-tests) allows, or the amendment for a choice that item 3 allows. The second is the change to a named test of a refactor that [A refactor](#a-refactor) allows. A way round a failing check or a step of this skill is never an option, such as a change that stops a check or a CI job from running. Each of these hides a failure. An error or a failure that names something that only the owner can change, such as a program that isn't installed, a secret that isn't set in the repo's settings or a missing CI runner, doesn't clear with a run or a change to the branch: only the owner can act. When a tool's error names neither such a thing nor a fault in the work, such as an answer that the tool couldn't read, running the tool again is the option that is best on all three tests.
   2. Judge each option by three tests:
      1. It best serves the issue's Goal.
      2. It is the easiest to maintain.
      3. It is the most consistent with the existing patterns, with no special case.
   3. Take an option without the owner when all of these hold:
      - It is the best on all three tests, and the options don't differ in intent.
      - It contradicts no line of the specs and the ADRs.
      - It contradicts no criterion of another open issue of the milestone. It also changes nothing that such a criterion names, such as a line prefix, a label, a command or a file.
      - It needs no new behaviour in another issue, and no change to a locked assertion of another issue, open or closed.

      For the second and the third, read each line of the specs, the ADRs and the bodies of the milestone's other open issues that names a thing that the option changes, such as a script, a value, a label or a line prefix. For the fourth, search the tests as **Needs** below says. `gh api --paginate "repos/{owner}/{repo}/issues?milestone=<M>&state=open"` lists the milestone's open issues.

      When the option gives the issue's own criterion a behaviour that the criterion's words don't give, amend the lock for that case, as [Wrong tests](#wrong-tests) says of a choice. For an issue with no lock, the `factory-choice:` line below names the case.

      For each option that you take, write a line in the PR body: `factory-choice: <what stopped the work>: <the option taken>: <why it is the best on the three tests>`. The line also names the other options. [Choices](../verify-pr/SKILL.md#choices) of `verify-pr` says how the verifier judges the line. Then carry on from the step that sent you here.
   4. Escalate in each other case:
      - The options differ in intent.
      - No option is the best on all three tests.
      - An option contradicts a line of a spec or an ADR. The escalation lists that option with each line that it contradicts.
      - An option contradicts or changes what a criterion of another open issue of the milestone names. The escalation lists that option with that criterion.
      - An option has something for **Needs** to name, as the paragraph on **Needs** of [this step](#workflow) says. The escalation writes **Needs** under that option.
      - Only the owner can act, as item 1 says. The escalation asks the owner to do that work.
      - Item 1 leaves no option.

      An option that goes to the owner gets no `factory-choice:` line.

   To escalate, post a comment on the issue that starts with `factory-escalation:`, add `factory:needs-human`, and stop. The rest of the comment's first line states the question that the owner decides. The line after it is `Recommended: <option>`, followed by one sentence in everyday words on what the owner would notice if they chose that option. The comment explains each term of the domain in everyday words where the term first appears. When the question is about how the real world works, look up the answer in a source before you post, and name in the comment the source and the option that it supports. The pick doesn't change who decides: the owner chooses, and may choose another option. Below these lines, the comment says what happened and lists the options, each with the criteria of the issue that it makes false, as the next paragraph says. It has a `factory-considered:` line, as [Principles](#principles) says. Invoke the `ste` skill on the comment first, because the owner decides from it with no session to ask. The owner answers with a later comment that starts with `factory-decision:`, and `run-milestone` then gives the escalation and the decision to a fresh builder.

   A criterion of the issue is false under an option when, in a state that the criterion covers, the option's rule gives a result other than the criterion's result. Before an option goes to the owner, find each such criterion: run the probes "Conflicting criteria" and "Criteria against specs" of the `check-criteria` skill on the issue's own criteria, with the option's rule as one more line of the specs that the issue names. Under each option in the escalation, write the list of the criteria of the issue that are false under the option. For each listed criterion, sort it and write its narrowed words as [A decision that narrows a criterion](#a-decision-that-narrows-a-criterion) says, with the option's rule as the decision's rule. Write the narrowed words under the option. The issue keeps its words until the owner chooses the option, and that choice approves the narrowed words.

   An empty list is the line "No criterion of this issue is false under this option." The list goes with each other line that item 4 gives the option, such as each line of a spec or an ADR that the option contradicts.

   **Needs**, which item 4 writes under an option, names each new behaviour in another issue that the option needs, each locked assertion of another issue that pins a value that the option changes, and each locked test of this issue's own criterion that checks a state in which that criterion is false under the option, by its path and its line. To find the locked assertions of another issue, search the tests in `ACCEPTANCE_DIR` for each value that the option changes, as the tests pin it now, such as with `grep -rn '<value>' <ACCEPTANCE_DIR>`, and read each line that the search prints. When the owner chooses an option with **Needs**, `run-milestone` prepares that work for the owner's approval, before a builder gets the decision.

## A decision outside the issue

The owner can also decide in a conversation with you, or by a PR that the owner merges to unblock the work. Such a decision isn't on the issue yet. Record it on the issue before you act on it, so that each decision of the owner is on an issue:

1. Post an escalation in each of these cases:
   - The issue has no comment that starts with `factory-escalation:`.
   - A comment that starts with `factory-decision:` comes after the issue's newest escalation.
   - The issue's newest escalation doesn't state the question that the owner's decision answers.

   The escalation is a comment that starts with `factory-escalation:`, with the parts that step 7 of the [Workflow](#workflow) gives it. Leave the issue's labels as they are, because the owner has decided. When the issue's newest escalation states that question and has no decision after it, post no escalation. Item 2 then answers that escalation.
2. Post a comment that starts with `factory-decision:` and quotes the owner's words. When the owner decided by a PR that the owner merged, the comment links that PR.

Then act on the decision as **Start**, step 1 of the [Workflow](#workflow), says for the owner's decision on an escalation.

## Principles

A principle skill is a skill whose description starts with `Principle:`: one of the plugin's, or one in the project's `.claude/skills/`. It settles a decision that the criteria and the docs leave open, and it triggers in the situation that its description names.

- **Precedence.** First the criteria, the locked tests and the rules that the check runs. Then the owner's `factory-decision:` on the issue, which changes the words of a criterion only as [A decision that narrows a criterion](#a-decision-that-narrows-a-criterion) says. Then the specs and the ADRs, then the steps of this skill and `REVIEW.md`. Then the principle skills, and last your own taste. A principle never changes what a criterion means. Step 7 says when its three tests settle a behaviour that a criterion's words don't give.
- **Decide by them.** When a step sends you to step 7, step 7 decides, and the principles help you judge the options by its three tests. When a principle skill settles a choice that the criteria and the docs leave open, and no case of item 4 of step 7 holds for it, make that choice, and don't ask the owner. Ask the owner only in the cases that step 7 escalates.
- **Cite only a changed choice.** When a principle changed a choice, write a line of its own in the PR body: `factory-principle: <name>: <the choice it changed, and the option it rejected>`. When more than one principle changed the same choice, cite only the narrowest of them. Write no `factory-principle:` line for a principle that changed no choice.
- **Escalate with them.** An escalation has a line `factory-considered: <names>: <why none of them settles the question>`. `<names>` is the name of each principle skill that you considered, with a comma between two names. It names at least one. `<why none of them settles the question>` says why item 4 of step 7 sends the question to the owner. It says each of these that holds:
  - When no option is the best on all three tests, it says which test no option wins.
  - When the options differ in intent, it says how they differ.
  - When another case of item 4 holds, it names that case.

## An issue with no lock

An issue labelled `factory:no-lock` changes only prose, such as a skill's text. [Acceptance criteria](../shape/SKILL.md#acceptance-criteria) of `shape` says what its criteria are. It has no locked tests.

1. **Change the prose.** Make each change that a criterion names. Rewrite in place each step and each line whose behaviour the change touches, so that it states what the criteria say, as the principle skill `from-first-principles` says. Before you change a skill's text, read the whole file that holds it, so that the new lines agree with the rest of it. Make no lock: don't run `lock-tests.sh`, and write nothing in `ACCEPTANCE_DIR`. Change only Markdown files and files in `EVALS_DIR`, a setting in `.factory/config`, `evals` by default. If a criterion needs a change to any other file, the issue needs locked tests: go to step 7.

Then go on from step 5.

## A refactor

A refactor is an issue labelled `factory:refactor` with no lock tag on origin (`git ls-remote origin "refs/tags/acceptance/<N>" "refs/tags/acceptance/<N>.*"` prints nothing). An issue with that label and a lock tag follows the rules of the lock. The criteria of a refactor are named changes, and the diff is the evidence for each. A named test is a path in backticks in the `## Locked tests` section of the issue's body. A refactor of the fix round is a refactor whose body has a line that starts with `factory-design-review:`. Its criteria fix design findings, which its `## Findings` section numbers.

- Make each change that a criterion names.
- Make no lock: don't run `lock-tests.sh`. Steps 2 and 3 of the [Workflow](#workflow) don't apply, and step 4 does.
- Change no behaviour. The locked tests of other issues prove that nothing broke.
- Change no file in `ACCEPTANCE_DIR` except a named test. In a named test, change only names, types and setup, and no value that an assertion expects.
- You can change the lower-level tests of the project, outside `ACCEPTANCE_DIR`. Each test that you write follows `name-the-mistake`, [**Prove the scene**](../name-the-mistake/SKILL.md#rule) included.
- When a change needs more than the lines above allow, such as another file in `ACCEPTANCE_DIR` or another expected value, go to step 7. In a refactor of the fix round, leave out the design finding that the change fixes instead: remove each part of that fix from the diff, and write one line in the PR body for each such finding:

  ```
  factory-left-out: <number>: <the limit that the fix breaks, and where>
  ```

  `<number>` is the number that the issue's `## Findings` section gives the finding.
- When you leave out every design finding of a refactor of the fix round, open no PR, and go to step 7.

Then go on from step 4.

## Skill text

When you change a skill's text, follow the standards for editing skills in `${CLAUDE_SKILL_DIR}/../audit/standards.md`.

## Wrong tests

A test is wrong when it doesn't do what its criterion says: it doesn't build, leaks, is flaky, has broken setup, or misreads the criterion. A test that does what its criterion says isn't wrong, when the code fails it, and when its criterion contradicts another criterion: that contradiction goes to step 7. Fix a wrong test without asking:

1. `bash ${CLAUDE_SKILL_DIR}/tools/lock-tests.sh --amend "<what's wrong>"` unlocks the tests.
2. Fix the fault that makes the test wrong, and change no other assertion. Then run `lock-tests.sh` again to relock. The verifier checks every amendment against the criteria.
3. Write a `factory-note:` line in the PR body (see [Problems you notice](#problems-you-notice)) that names the mistake, and a check that would catch such a mistake before the lock, such as a compiler setting, an analyzer rule or a step in `.factory/check.sh`.

When `lock-tests.sh --amend` refuses, go to step 7, because repeated fixes to tests are a warning sign.

A lock has one other amendment, for a choice that item 3 of step 7 of the [Workflow](#workflow) allows. Make it with items 1 and 2 above, with the choice as the reason: add assertions for the case that the `factory-choice:` line gives the criterion, and remove or weaken none.

## Requests during the work

An issue is atomic: its criteria don't change once work starts, except by the narrowing that [A decision that narrows a criterion](#a-decision-that-narrows-a-criterion) gives. When the owner asks for something mid-way:

- **It fits the criteria:** do it. Don't ask permission for the task you were given.
- **It changes what the criteria say:** don't change the tests, and don't ask. Finish the issue as specified, and write the request as a `factory-note:` line in the PR body (see [Problems you notice](#problems-you-notice)). The owner decides at the milestone review whether it becomes an issue.
- **The criteria themselves are wrong or contradict each other:** go to step 7.

## A decision that narrows a criterion

Step 7 of the [Workflow](#workflow) uses the two cases below for each option of an escalation, before any decision. There, take from each case only the sort of the criterion, its narrowed words and its **Needs**: write no line in the PR body, and build nothing. Everywhere else, this section applies only when the issue has a comment that starts with `factory-decision:`, and the rule of that decision makes a criterion of the issue false in some states. A request of the owner during the work is no decision: it becomes a `factory-note:` line, as Requests during the work says. With no `factory-decision:` on the issue, write no `factory-criterion-narrowed:` line.

For each such criterion, read each of its locked tests, and sort the criterion by them:

- **No locked test of the criterion checks a state in which it is false.** Narrow the criterion's words to the decision's rule. The new words state the rule as their limit, still cover each state that the criterion's locked tests check, and give no other result for those states. Write a line of its own in the PR body: `factory-criterion-narrowed: <old words> -> <new words>: <the decision>`. Post no escalation. Then build to the new words. An issue with no lock has no locked tests, so each such criterion is narrowed.
- **A locked test of the criterion checks a state in which it is false.** Write no `factory-criterion-narrowed:` line. Escalate as step 7 says, with the option's **Needs** naming that locked test.

Never widen a criterion: a wider criterion stays the owner's decision.

## Problems you notice

Write each problem that you notice outside the issue's criteria as one line of the PR body, without asking the owner:

```
factory-note: <the problem>: <what you saw, and where>
```

A structure that differs from the issue's `## Structure`, as step 4 of the [Workflow](#workflow) allows, gets such a line too: it says what differs and why. A code standard that you can't keep gets the line that step 4 gives.

File no issue for it, and don't fix it in this issue. [The notes pass](../run-milestone/SKILL.md#the-notes-pass) of `run-milestone` says which of these lines are notes, and what the milestone PR does with them. [`findings-are-about-the-diff`](../findings-are-about-the-diff/SKILL.md) says where an old second copy goes.

## Commits

Each commit builds. Use the message style already in the repo's history. A commit message says what the commit changes and why, and names each fault that the commit fixes.
