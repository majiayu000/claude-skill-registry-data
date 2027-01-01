---
name: shape
description: Turn what the owner wants, from one change to a whole project or a brain dump of ideas, into an agreed design, an ordered roadmap of milestones, and GitHub issues sized by behaviour, with testable acceptance criteria and a risk label for the next milestone. Use only when the owner asks for a feature, a product idea, a project or a change to be designed, planned, broken down or added to the roadmap, asks to rework existing issues or milestones, or says yes to an offer to run it. A builder, a lander or a verifier never invokes it.
argument-hint: "[what you want]"
---

# Shape

The owner's approval lives here and at the milestone review. They approve what "done" means, the factory builds and proves each issue without them, and they look once at the finished milestone. So an issue's acceptance criteria matter more than any later review.

The factory can only prove what reached the criteria, and the likeliest failure is a design that passes every check and still isn't what the owner pictured. Your defaults are the cause: each one the owner lets through looks like a decision they made. So get their picture first, then make everything you invented visible.

Request: $ARGUMENTS

## Setup

`/shape` does the work of one design. The work that is about the whole project is the `onboard` skill's: the factory's files, the check and the first code standards, terms and domain model.

- **The repo has no `.factory/config`:** it has no factory. Ask the owner whether to run `/onboard`, and wait for their answer. On a yes, invoke the `onboard` skill, and do nothing else until the owner merges its PR. Then start the workflow from the trunk. On a no, end here.
- **The repo has a `.factory/config`:** run `bash ${CLAUDE_SKILL_DIR}/tools/setup.sh --check <repo>`, which changes nothing. When it prints a line, say in one line that `/onboard` can refresh the factory's files, ask nothing about it, and go on. When it exits 2, give the owner the reason that it printed in one line, and go on.

The trunk is the branch the factory merges work into. `bash ${CLAUDE_SKILL_DIR}/../work-issue/tools/trunk.sh` prints its name, `<trunk>` below.

## Workflow

The request can be anything from one small change to a whole project or a brain dump of ideas in no order. Sorting it is your job. Every design gets the purpose chain of step 3, from a one-line fix to a new product. A small change is a request that one issue builds, and whose chain has no link that you marked `(agent)`. The owner decides whether a request is a small change: at step 3, when the chain has no link that you marked `(agent)`, ask the owner whether the request is a small change that skips the design conversation, steps 4 and 5, and wait for their answer. A small change that the owner agreed to skips steps 4 and 5, but not the chain, and you list your assumptions at step 7. It shows a line of the domain model only when it adds or changes that line, below the playback of step 3.

1. **Read** the docs index, `docs/README.md`, and then only the specs and ADRs the request touches. Read the roadmap, `docs/roadmap.md`, when the request is about setting goals. `DOCS_DIR`, `SPECS_DIR` and `ADRS_DIR` in `.factory/config` move these, and the paths below mean wherever they point. Read them from the open milestone branch if there is one, because it holds the newest docs. When a spec that the request touches names a model, a TLA+ file of its paths and promises, read the model too. Also read `CLAUDE.md`, the code the request touches, open issues with their labels and milestones (`gh api --paginate "repos/{owner}/{repo}/issues?state=open&per_page=100" --jq '.[] | select(.pull_request | not) | {number, title, labels: [.labels[].name], milestone: .milestone.title}'`), GitHub milestones (`gh api "repos/{owner}/{repo}/milestones"`), and, if `CLAUDE.md` has a `## Lab` section, the lab's `LAB.md` and the journal of any topic the request names.

   When there is a design record, the file `design-findings.md` in `DOCS_DIR`, read it from the branch that you read the docs from. Before you use it, read each new comment that starts with `factory-design:` on a milestone PR, open or merged, and apply it, as [The owner's answers](../run-milestone/SKILL.md#the-owners-answers) of `run-milestone` says. Apply it to a copy of the record in a scratch folder outside the clone. Step 6 commits the change. Then read each finding of the record on code that the request touches, in that copy when you made one.

   **Queue the build of each accepted lesson,** before you list or choose queue issues. A lessons PR is a PR from a branch `retro-<M>`. A lesson of one that needs a build has a line `factory-lesson-build: <title>` in the PR's body. The first command prints `#<PR>: <title>` for each such line of each merged lessons PR. The second prints each `factory-lesson:` line of each issue, open or closed.

   ```bash
   gh api --paginate "repos/{owner}/{repo}/pulls?state=closed&per_page=100" --jq '.[] | select((.head.ref | test("^retro-[0-9]+$")) and .merged_at != null) | .number as $n | (.body // "") | split("\n")[] | sub("\r$"; "") | select(startswith("factory-lesson-build: ")) | "#\($n): \(sub("^factory-lesson-build: "; ""))"'
   gh api --paginate "repos/{owner}/{repo}/issues?state=all&per_page=100" --jq '.[] | select(.pull_request | not) | (.body // "") | split("\n")[] | sub("\r$"; "") | select(startswith("factory-lesson: "))'
   ```

   For each line `#<PR>: <title>` of the first command with no line `factory-lesson: #<PR>: <title>` in the second, create one queue issue:

   ```bash
   bash ${CLAUDE_SKILL_DIR}/tools/queue.sh new --source owner "<title>" <<'EOF'
   factory-lesson: #<PR>: <title>
   EOF
   ```

   Take no queue issue whose title starts with `Onboard:`: it holds a draft of `/onboard`.

   Work on the queue issues (`factory:needs-refinement`) that the request names. A queue issue's body is the idea, or a session's working design. Play back the design that the body holds, at step 3. If the request names none, list the queue with `bash ${CLAUDE_SKILL_DIR}/tools/queue.sh list` and take the queue issues that the request matches. Name them in step 3's playback, so the owner can veto the choice.

   `queue.sh list` prints the source of each queue issue. The source `run` marks a problem that an agent saw while it built or checked an issue, and `probe` marks a way round that an agent tried on purpose. Each time you choose or rank queue issues, such as when the owner asks what to plan next, rank the issues with the source `run` before all the others. Before you plan a milestone whose queue issues all have the source `probe`, ask the owner whether to plan it from them, and wait for their answer.

   A queue issue whose body's last line starts with `factory-counts: decisions milestone` quotes the owner's decisions in one milestone that name no principle. Each time you list the queue, read each such issue. Name the kind of each decision that these issues quote: the principle, the rule or the fix for tooling that would settle it. When a decision or the escalation that it answers names a fault in a tool, such as a script, CI or the environment, the fix for that tool is the decision's kind. A fault in a tool is a crash, an error or a wrong output of the tool itself. The kind of each other decision is a principle or a rule. Decisions from any milestones that one name settles are of one kind. In step 3's playback, list each kind, and below it quote each of its decisions with its URL. Below the quotes of a kind of fix for tooling, the playback proposes that fix to the owner, because a fault of a tool needs no pattern. Below the quotes of a kind of principle or rule with two decisions or more, it proposes that principle or rule to the owner. One decision is not a pattern, so for a kind of principle or rule with one decision, the playback says that the kind waits for a second decision, and proposes nothing for it. For each proposal, ask the owner whether to make it, and wait for their answer. Until they agree, write no doc, issue, skill, script or test for it. When they agree, it is an idea of the request, and step 2 sorts it.

   If the request affects `factory:ready` issues, remove that label now so no agent starts them, and note them in the queue issue. Until step 8, change GitHub only in these ways: that label, the queue issue, the queue issue of each accepted lesson's build, and step 6's milestone and branch.
2. **Sort the request** into separate ideas, and propose where each one goes:
   - Into a planned milestone: widen its scope in the roadmap.
   - Into a detailed milestone whose issues haven't started: edit or add issues.
   - Into a milestone being built or in review: new issues in it. A started issue changes only as [Changing existing issues](#changing-existing-issues) says.
   - Its own deliverable: a new roadmap milestone, placed in order.
   - A change to the plan: reorder, merge, split or cut milestones.
   - Not ready to place: a queue issue.

   Place ideas on the roadmap, and detail milestones, only when the owner's request is about setting goals: it asks what to build, in which order, or in which milestone. Otherwise an idea that isn't part of the request, and that step 1 doesn't propose, stays in the queue, and you don't ask about it.

   A lab topic marked `ready` arrives already designed: its handoff is the owner's agreed design, so play it back at step 3. Its invariants become criteria, and what it judges by feel becomes a human check. [Ready for shape](../lab/SKILL.md#ready-for-shape) of `lab` says what its reference material is to an issue.

   Propose each placement in step 3's playback. A placement that's a matter of intent is a question about the purpose, and step 3 asks it.
3. **Draw out the intent.** Build the purpose chain before you ask the owner anything. A request names details, and the purpose is the reason for them, so find the purpose first. Each link of the chain comes from the link above it:
   1. **Purpose:** what the thing tests, measures or changes for its user.
   2. **Core loop:** the cycle that the user goes through.
   3. **The quantity that matters:** the one or two measures that the purpose depends on.
   4. **Invariants:** rules that must always hold for the purpose to hold.
   5. **Parameters:** values derived from the invariants, each with its derivation. A parameter with no derivation is a question.
   6. **Features:** each one judged against the purpose. It serves the purpose, is adjacent to it, is neutral, or contradicts it. An adjacent feature is the owner's decision. A feature that serves no purpose is a candidate to cut.

   - **Research first.** Build the chain from the spec's Core, the ADRs, the code, closed issues and the history. Treat the owner's words as the source of truth for what they asked. Note the source of each link: a doc that you quote, a file that you name, or a guess that you mark `(agent)`.
   - **If the area's spec has no Core,** draft one from the code and the docs, mark it `(agent)`, and play it back with the chain. The owner approves it, and step 6 records it in the spec.
   - **Play the chain back** as a hypothesis, in two parts. First give the links that you marked `(agent)`, because they are the questions. Then give the links that name a doc or a file. In each part, give the links in the chain's order, from the purpose down. A small change's playback is one line: `This serves <a Core line>. It keeps <an invariant>.` When the change adds or changes a line of the domain model, show that line below the one-line playback, as the **Draft the domain model** bullet of step 4 says to show it. The owner corrects the line there. Show no other line of the model. Then ask the owner the question that the start of this section gives.
   - **Ask one question at a time,** from the highest link that isn't settled. Don't ask about a link until the link above it is settled. Decide each open detail that isn't about intent as the section "Principles" of `work-issue` says. That section also says what intent is. Mark each such decision `(agent)` in the playback. For each decision that a principle changed, write the `factory-principle:` line that the section gives a citation. Write it in the playback, on the line below the decision.
   - **Each question names its link,** and says why the intent, the repo and the principle skills don't settle it. It has the `factory-considered:` line that the section "Principles" of `work-issue` gives an escalation. It asks the owner to recognise, not to recall. It offers two versions to choose between, or one real scenario. Or it asks: "If this does everything here and misses the point, what was the point?"
   - **Weigh a more ambitious version** once the chain is settled, for every request, from a one-line fix to a new product. First state the request as scoped: what it asks for, and no more. Then judge, from the chain, which version serves the purpose best: the scoped one, or a more ambitious one, with a bigger outcome, the same outcome built deeper, or both. For a bug, a more ambitious version can be an analysis of the root cause that leads to a refactor. The aim is the version that serves the purpose best, not the biggest one. Give the owner your judgement in one of two forms:
     - **A more ambitious version serves the purpose better:** state it after the scoped version, and mark it `(agent)`. Name the link of the chain that it serves, and say how it serves that link better than the scoped version does. List the checks that it would need: the criteria that would prove it. Then ask the owner to choose one version, or something between, and wait for the answer. How ambitious the work is belongs to the owner, even when they leave the details to you, so don't choose for them. Design and record only the version that they choose.
     - **The scoped version serves the purpose best:** say so in one line. The line names the link of the chain that the scoped change serves in full. Offer no other version. The owner reads the line, and can ask for a more ambitious version.
   - **Apply each answer** as `clarifications-keep-their-scope` says. Take each example in the request or in an answer as `criteria-fit-the-purpose` says.
   - **Record each question** in the queue issue, under `## Questions`, with the link that it is about and the owner's answer.

   The queue issue's body holds the chain and, from step 4, the working design. Then a later session can continue from it, even a cloud session that starts from a fresh clone. The owner can also read it in the GitHub app. If the request named no queue issue, and the owner didn't agree at step 3 that it is a small change, create one. Give it no milestone and no `factory:ready` label, so no builder takes it:

   ```bash
   bash ${CLAUDE_SKILL_DIR}/tools/queue.sh new --source owner "Design: <topic>" <<'EOF'
   <design>
   EOF
   ```

   It prints the issue's number.

   Each time the chain or the design changes, replace the body. The body comes from standard input, so no file lands in the clone:

   ```bash
   bash ${CLAUDE_SKILL_DIR}/tools/queue.sh update <queue issue number> <<'EOF'
   <design>
   EOF
   ```

   Keep the queue issue's `factory-lesson:` line, when it has one, in each body that you send. End each body that you send with the issue's `factory-source:` line, the last line of its body.
4. **Design with the owner** whatever changes behaviour, from the chain down. Keep the working design in the queue issue's body, below the chain. An idea that step 2 places in a planned milestone, as a line of its scope, needs no design yet: list it as an assumption.
   - **Offer `/onboard`** before the design starts, when the project lacks a part. The index is the docs index that step 1 reads. [The parts](../onboard/SKILL.md#the-parts) of `onboard` says when a project lacks a part, and how a declined part is recorded. The parts:
     - **Code standards:** the request changes code, and the project lacks the code standards.
     - **The terms and the domain model:** the project lacks them.

     Make one offer, which lists each part that the project lacks, and wait for the answer. The owner accepts or declines each part. Record the answer in the queue issue's body, and offer a part once.
     - **The owner accepts a part:** invoke the `onboard` skill with `accepted: <parts>; declined: <parts>`, where a part is `code standards` or `domain model`. The design goes on after the owner merges the PR of `/onboard`. When a milestone branch is open, merge the trunk into it, as step 8 says, so that the design reads the docs that `/onboard` wrote.
     - **The owner declines every part:** the design goes on at once, and step 6 records each declined part.
   - **Propose the terms** with the design. A term is a word of the product and its meaning. Draft a line for each new or changed term, in the form that `## Terms` of `${CLAUDE_SKILL_DIR}/templates/docs-README.md` gives, and mark each guess `(agent)`. Keep the lines in the queue issue's body, with the working design. The owner approves them with the design, at gate 1. In a small change, draft the lines at step 7, list them with the assumptions, and the owner approves them at gate 2.
   - **Draft the domain model** of what the design changes, before the structure, when the design adds or changes a thing with states, or a rule that covers several things. Each other design gets no model. The model says what is true of the product, whatever the code does, and not how the code does it. It is in plain words, it names no pattern of code, and each guess in it is marked `(agent)`. Its form is that of `## Domain model` of `${CLAUDE_SKILL_DIR}/templates/spec.md`. For each main thing, it gives the states, what changes them and what the thing refuses. For each rule, it gives the keeper: the one thing that makes sure the rule holds. Beside the keeper, it gives the breaking scene: the smallest scene that would show the rule broken, as the principle skill `name-the-mistake` says. For example, a loan is open or closed, a return closes it, and it refuses a second return. The rule "A copy has one open loan at most" has the copy as its keeper. Its breaking scene is a loan of a copy that is already out. The owner corrects the scene with the rule. Show the owner each line of the model that the design adds or changes. Wait for the owner's corrections before you show a structure. Keep the model in the queue issue's body, with the working design. The owner approves it with the design, at gate 1.
   - **Play it back** as a short walkthrough, or as diagrams when the work has more than a couple of states, branches or actors. Mark everything you invented.
   - **Sort each open decision.** For intent, ask as step 3 says. Decide each other open decision as step 3 says, and list it as an assumption that the owner can veto. Before you ask the owner a question, look for its answer in the repo: the docs, the code, the config and the history.
   - **Step through it.** Trace real scenarios with the owner, failure paths included, stopping at each mark. Revise in place, and apply each answer as step 3 says, until no marks remain.
   - **Check the promises of several paths with a model.** The guide of the `lab` skill, `${CLAUDE_SKILL_DIR}/../lab/references/model-checks.md`, says what a model check, a path, an actor and a promise are, how to write and run a model, and how to sort and show a hit. A question about promises that several paths must keep gets a model check. When the design has a domain model, the model check takes its promises from the rules of the domain model, and its paths from the changes.
     - When the design adds a path, an actor or a promise to an area where several of them must hold together, and the area's spec names no model, ask the owner whether to run a model check, and wait for their answer. On a yes, run it in this conversation, as the guide says. The owner's yes takes the place of an experiment card.
     - When the design changes a spec that names a model, or changes after a model ran, change the model with the design, and run it again, without an offer.
     - Write and run the model in a scratch folder outside the clone, such as one from `mktemp -d`. Copy a model that a spec names into that folder before you change it. Step 6 puts the model beside its spec.
     - Sort each hit as the guide says, before you show it to the owner. A hit is confirmed when the sorting shows that it isn't a fault of the model. The owner settles each hit in the design. Record each confirmed hit, with what the owner decided, in the queue issue's body.
     - For each exit status of the runner, and a machine with no Java, see [Run it](../lab/references/model-checks.md#run-it) in the guide.
   - **For a question of feel, or of quantities over time,** first settle when it goes to `/lab`. A question whose answer decides the design goes at once. A question of the balance of the built product, such as an average or a share over many runs, waits until a person can use the slice from start to finish, as **Order the issues of a milestone** of step 7 says. Then it goes to `/lab`, and never to a locked test. To send a question to `/lab`, ask the owner whether to run `/lab <topic>` for it, and wait for their answer. When the owner chooses a lab, end the design there and invoke the `lab` skill with the topic. Its last step offers `/shape` with the topic's handoff. When the owner doesn't want a lab, the design's one issue is a small `risk:high` prototype, and the owner runs `/shape` again after trying it.
5. **Agree the design (gate 1).**
   - Ask: "Every criterion passes and you're still disappointed. Why?" Apply each answer as step 3 says. When an answer changes the design, return to step 4.
   - Check the design against `factory:in-progress` and `factory:review` issues, because `verify-pr` reads the docs too. Raise any conflict using [Changing existing issues](#changing-existing-issues).
   - Invoke the `ste` skill on the changes to the docs, roadmap, the lines of the domain model and the term lines of step 4 included, because a long design session leaves shorthand that only you can read. Then show them to the owner and wait for their agreement.
   - For a design that adds, removes or changes a main class, read the code that it touches, and show the structure as diagrams, as [Diagrams](#diagrams) says. Wait for the owner's agreement to the structure with the design.
6. **Record it** in the docs, and keep them short. Start each new file from the templates in `${CLAUDE_SKILL_DIR}/templates/`:
   - **Specs** (`docs/specs/<area>.md`): edit the spec of each area the design changes, or add one for an area that has no spec. Its **Intent** starts with a **Core**: one or two sentences, with the quantity that matters. It quotes nobody, because a quote isn't a distillation of what the owner meant. It says what must be true and what would feel wrong, in words the owner approved. Follow the principle skill `from-first-principles` in each spec that you change.
   - **Domain model:** the model goes in `## Domain model` of the area's spec, and `## Domain model` of the docs index links that spec, in place of the template's text. A thing has its model in one spec, and another spec links it. Add each of these two sections that is missing, as `${CLAUDE_SKILL_DIR}/templates/spec.md` and `${CLAUDE_SKILL_DIR}/templates/docs-README.md` give them.
   - **Models:** a model goes beside its spec, as `<area>.tla` and `<area>.cfg`, in the same commit as the spec, and a line in the spec's `## Behaviour` names it. In these two file names and in the module's name, write `_` for each character of `<area>` that the guide of step 4 doesn't allow in a model's name, such as `-`. Move the model of a lab topic there from the topic's folder. A small change that changes a spec with a model also changes the model and runs it, as step 4 says. Show each confirmed hit to the owner before the commit, and wait for them to settle it.
   - **ADRs** (`docs/adrs/NNNN-<slug>.md`): one for each decision, including decisions against things, with the options rejected. Number it after the last one. Don't edit a merged ADR except its status: a changed decision is a new ADR, and the old one's status becomes "Superseded by NNNN".
   - **Code standards:** each code standard is an ADR of the project, and `## Code standards` of the index links it. A design that changes a code standard changes its ADR: a new ADR supersedes the old one, and the section links the new one.
   - **Declined parts:** when the owner declined every part that the offer of step 4 listed, record each of these parts as declined, as [The parts](../onboard/SKILL.md#the-parts) of `onboard` says.
   - **Diagrams:** in the spec, only the diagrams of behaviour that [Diagrams](#diagrams) lists.
   - **The index** (`docs/README.md`): a line for each new spec or ADR.
   - **Terms:** record each term that the owner approved as its line in `## Terms` of the index. When the index has no such section, add it, as `${CLAUDE_SKILL_DIR}/templates/docs-README.md` gives it. When a term changes, the same commit changes each spec that uses the old word. In a small change, record the terms after the owner approves them at gate 2.
   - **The roadmap:** see [Roadmap](#roadmap).
   - **The design record:** when you applied an owner's answer at step 1, apply the same answers to the record of the branch that gets the docs, and commit the changed record with the docs. When that branch has no record, commit there the record that step 1 changed.

   Commit the docs to `milestone-<M>`, the branch of the milestone the design goes into. `<M>` is the GitHub milestone's number. A milestone that this design places or details may have no GitHub milestone yet. Then create it now, as step 8 says. If its branch doesn't exist yet, create it from the trunk: `git push origin origin/<trunk>:refs/heads/milestone-<M>`. If the design's issues won't be in a milestone, push the docs to a branch `docs-<queue issue number>` instead. Cut it from the trunk, and open a PR into the trunk for the owner. Never push to the trunk. The owner reviews the docs with the code in the milestone PR, and only that PR brings them to the trunk.

   If the design came from a lab topic, set its status to `handed off` in its journal and in `LAB.md`, and commit that in the lab, with the removal of a model that moved. Close the queue issue with `bash ${CLAUDE_SKILL_DIR}/tools/queue.sh close <queue issue number>`.
7. **Split into issues and agree the changeset (gate 2).**
   - **Detail the next milestone** when step 2 says to, and only if no issue is in its GitHub milestone yet and every milestone before it is merged to the trunk or open for review. Detail no further ahead: later milestones change as earlier ones are reviewed.
   - **Size each issue by behaviour.** An issue is one change that a user or a caller could notice, with as many criteria as it needs. It leaves the product working. A refactor is the exception to the first rule: it is an issue for a change that no user or caller notices. Never make an issue of a layer, such as the data model, the storage, the tests or the docs. Each layer goes into the issue whose behaviour needs it. Never split a behaviour to fit a number of lines. Every transition and branch in the design must map to a criterion or an out-of-scope line. So must each line of the domain model that the design adds or changes. If `PARALLEL` in `.factory/config` or `FACTORY_PARALLEL` in the environment is above 1, give each issue a `## Touches` section, as [Issue format](#issue-format) says, so independent issues can be built together.
   - **Build new logic once.** When two or more issues need the same new logic, one issue builds it, and the others depend on that issue. Builders that work at the same time can't see each other's code.
   - **Order the issues of a milestone.** They keep the order of their dependencies. Within that order, a person can use the slice from start to finish as early as possible. The slice is what the milestone delivers. A refactor for an open design finding and the issue that turns on a rule of the code standards keep the places that the bullets **Fix the open design findings first** and **Turn on the rules of the code standards** give them.
   - **A refactor** is an issue for a change of structure that changes no behaviour, when the owner asks for such a change. A refactor is also an issue for the fix of an open design finding, as the bullet **Fix the open design findings first** says. Each criterion of a refactor is a named change, such as "`src/parser.py` is split into a reader and a checker". [Issue format](#issue-format) says what its `## Locked tests` section names. Put the changes that touch files in `ACCEPTANCE_DIR` into as few issues as possible, because the owner merges the PR of each such issue.
   - **Fix the open design findings first.** For each open finding of the design record on code that the design changes, read the code. Take the record as step 1 left it, with the owner's answers applied. When the fault is still there, and no open refactor names the finding, put its fix in a refactor that comes first in the milestone. This prints each open refactor with its body, which names a finding by its number in the record:

     ```bash
     gh api --paginate "repos/{owner}/{repo}/issues?labels=factory:refactor&state=open&per_page=100" --jq '.[] | "#\(.number) \(.title)\n\(.body)"'
     ```

     The body of the new refactor gives the number of each finding that it fixes. The issues that change the same code depend on that refactor. The issue that turns on a rule of the code standards comes after such a refactor. The changeset names the finding of each such refactor, so that the owner can cut it. Plan no fix of a finding that is left on purpose, or of a finding on code that the design doesn't change.
   - **Turn on the rules of the code standards.** When a code standard gives a limit on the size of a file, or refuses comments, an issue turns on that rule in `.factory/config`: `file-size.sh` with `SOURCE_FILES` and `MAX_FILE_LINES`, or `comments.sh` with `SOURCE_FILES` and `COMMENT_LINE`. When the source breaks the standard, that issue is the one that makes the source keep to it. When the source already keeps to it, that issue is the first one, after each refactor for an open design finding. When `KEEP_FILES` in `.factory/config` lists the rule's file, the issue that turns on the rule first removes the file from that list. When the repo has no file for the rule in `.factory/rules/`, that issue then runs the `tools/setup.sh` of this skill, which adds it.
   - Give each issue a `## Docs` section that names the specs and ADRs it builds on. The workflows of [`work-issue`](../work-issue/SKILL.md#workflow) and of [`verify-pr`](../verify-pr/SKILL.md#workflow) say which docs the builder and the verifier read.
   - Give the label `factory:no-lock` to each issue whose design changes only Markdown files and files in `EVALS_DIR`, such as a change to a skill's text. [Acceptance criteria](#acceptance-criteria) says what its criteria are. Its builder makes no lock. An issue whose design also changes code or a script gets no such label. It keeps locked tests, except a refactor, which has no lock of its own.
   - Mark `factory:light` each issue with the label `factory:no-lock` whose change doesn't change what a reader of a skill does, such as a change of wording, a move of text or a fix of a typo. A change that adds or removes a rule, a step or a condition of a skill, changes what one of them asks the reader to do, or changes the order of the steps, changes what a reader does: such an issue gets no mark. The owner approves or removes each mark at gate 2, with the changeset. Write its criteria as [Acceptance criteria](#acceptance-criteria) says for a light issue.
   - **In a small change,** draft the term lines now, as the **Propose the terms** bullet of step 4 says.
   - **Draft each issue's goal** as `criteria-fit-the-purpose` says, and its criteria as [Acceptance criteria](#acceptance-criteria) says.
   - **Place each confirmed hit of a model check.** A confirmed hit of the design is a criterion of an issue. When the owner accepts the hit, it is an out-of-scope line. A confirmed hit in shipped code, outside the design, goes in a list in the changeset, where the owner chooses for each one: `/bug`, or a queue issue. Step 8 files it.
   - **Weigh each promise** in the draft criteria, as [Promises](#promises) says. The changeset gives each criterion the marks that that section gives it.
   - **Look for locked tests that the change breaks.** Read the tests in `ACCEPTANCE_DIR` on the branch that each issue will build on, and find any that expect a behaviour that the issue changes. A builder can't change a locked test. So name each one in the issue, under `## Locked tests`, and in the changeset, and tell the owner that they must change or retire it, in a PR into the trunk, before the issue starts. Offer to prepare that PR, but leave its merge to the owner, even after they approve the changeset: they check the list, and the PR goes round the gate. Don't change the test in the issue's work. A refactor is the exception, as [Issue format](#issue-format) says of its `## Locked tests` section.
   - **Check the draft criteria in a fresh context.** Write each issue of the draft changeset, with its goal, criteria, out-of-scope lines, `## Docs`, `## Locked tests` and `## Structure`, to a file in a scratch folder outside the clone, such as one from `mktemp -d`. In the same file, under a line `Model lines:`, list each line of the domain model that the design adds or changes. Then invoke the `check-criteria` skill with the file's path and the number of the milestone that step 6 placed the issues in. Issues that step 6 placed in no milestone take no number. It runs in a context of its own, so give it nothing of the design conversation. Wait for its report before you show the changeset. For each finding that it reports, write a fix: a changed or new criterion, an out-of-scope line, a `## Locked tests` entry, or a change to the docs at step 6. For each finding of the kind **Structure**, do what [Check criteria](../check-criteria/SKILL.md#check-criteria) of `check-criteria` says the caller does.
   - **Show the owner one changeset** when each bullet above is done: roadmap edits, the description of any milestone being detailed, and each issue as keep, edit, replace, close or new, with its criteria and their marks, its risk label, its `## Risk` lines, any `factory:no-lock` label, any `factory:light` mark, before and after criteria for each edit, and each confirmed hit in shipped code. For a milestone, give the issues in their order, and name the issue after which a person can use the slice. In a small change, list each term line with the assumptions. Show each finding of `check-criteria` with its fix, so that the owner settles each one. For a finding of the kind **Structure**, [Check criteria](../check-criteria/SKILL.md#check-criteria) of `check-criteria` says who settles it. When your fix of a finding of the kind **Structure** changes a diagram that the owner agreed to at gate 1, the changeset shows the new diagram, as [Diagrams](#diagrams) says. When a finding gives a measured value, show that value beside the criterion that it measures. Invoke the `ste` skill on it first, strict for the criteria: the owner approves these words, and a builder who saw none of this turns them into tests. Apply each answer of the owner as step 3 says. Change nothing until they agree.
8. **Apply it.**
   - Close each open GitHub milestone whose milestone PR merged, as step 1 of [Each run](../run-milestone/SKILL.md#each-run) of `run-milestone` finds it (`bash ${CLAUDE_SKILL_DIR}/tools/milestone.sh close <M>`).
   - For a milestone being detailed, create the GitHub milestone with the roadmap entry's exact title, unless step 6 already did. Don't create its branch here. Step 6 did if the docs needed it. Otherwise `run-milestone` cuts it from the trunk when building starts, so it's never stale.

     ```bash
     bash ${CLAUDE_SKILL_DIR}/tools/milestone.sh new "<title>" "<done when>"
     ```

     It prints the milestone's number.

   - If a milestone's branch already exists, merge the trunk into it so it's current: `git switch milestone-<M> && git pull && git merge origin/<trunk> && git push`.
   - Create the issues in the order that step 7 gives them, because `run-milestone` builds the lowest number first. Create them with `bash ${CLAUDE_SKILL_DIR}/tools/issue.sh new --milestone <M> --risk <low|high> "<issue title>" < <file>`, which prints the issue's number. Add `--no-lock` for an issue that step 7 gives the label `factory:no-lock`. Add `--light` for an issue that step 7 marks `factory:light`. Add `--refactor` for a refactor. Update with `bash ${CLAUDE_SKILL_DIR}/tools/issue.sh edit <N> --risk <low|high> < <file>`.
   - File each confirmed hit in shipped code as the owner chose at step 7: invoke the `bug` skill with the hit and its steps, or create a queue issue with `bash ${CLAUDE_SKILL_DIR}/tools/queue.sh new --source reading "<title>"`, with the hit and its steps in the body.
   - If a milestone is ready to build, ask the owner whether to start it now, and wait for their answer. On a yes, start it as [Starting a run](../run-milestone/SKILL.md#starting-a-run) says.

## Roadmap

`docs/roadmap.md` holds the milestones already placed, as an ordered list. [Milestone order](../run-milestone/SKILL.md#milestone-order) of `run-milestone` says when a milestone is built, and which milestones the list holds. The roadmap changes only on a milestone branch, through the milestone PR. Ideas not yet placed wait in the queue, as `factory:needs-refinement` issues, until the owner sets goals.

```markdown
## Roadmap
1. **Core flow**: done when a new user can sign up and create their first project.
   Scope: sign-up, email confirmation, one project type. Not: teams, billing.
2. **Progression**: done when ...
```

An entry is linked to its GitHub milestone by its exact title. Its status comes from GitHub, so don't write it here: planned (no GitHub milestone), detailed (milestone, no branch), building (branch), in review (open milestone PR), done (milestone closed).

## Changing existing issues

Change the design first, then compare it with the open issues. A milestone that hasn't been detailed is just roadmap text, so change it freely. An issue has started when one of these holds:

- It has the label `factory:in-progress` or `factory:review`.
- It has an open PR.
- Origin has a branch `issue-<N>-*`: `git ls-remote origin "refs/heads/issue-<N>-*"` prints a line.
- It has a lock tag: `git ls-remote origin "refs/tags/acceptance/<N>"` prints a line.

`factory:needs-human` alone doesn't tell you: the merge gate adds it to finished PRs too.

- **Not started:** edit it in place. Keeping the number keeps `Depends on` links working.
- **Not started, but split, merged or dropped:** create any replacements first, close it with `bash ${CLAUDE_SKILL_DIR}/tools/issue.sh replace <N> <M>`, and fix the issues that depend on it.
- **Started:** change nothing, and ask the owner. They can let it finish and add a follow-up issue, or abandon it: close the PR and the issue, and create a replacement. Reusing the number won't work, because the tests are locked to it. Editing the criteria won't either, because the verifier would judge the PR against criteria it wasn't built to.
- **Closed:** leave it. Any change is a new issue.

## Diagrams

A diagram shows behaviour or structure.

For behaviour, use one or two diagrams, one per concern:

- Modes or lifecycles: state diagram.
- Multi-step journeys: flowchart.
- Several parts interacting: sequence diagram.
- Screens and layout: ASCII wireframe.
- Stored data: entity diagram.

A diagram of structure shows how the code is organised:

- Group the main classes by folder. Each box holds a name and its one job. An arrow says which class uses which.
- Put the data files in the diagram, with the class that reads each one.
- Each keeper of a rule of the domain model that the design adds or changes is a main class. The diagram gives its job in plain words.
- For a change to an existing structure, draw one diagram before and one after.
- A diagram has at most 12 boxes. A larger design gets an overview, and one diagram for each part.
- The structure follows the principle skills `solid-design` and `domain-patterns`. The names and the jobs follow the principle skills `solid-design` and `names-say-the-job`. The structure, the names and the jobs also follow the project's code standards: each ADR that `## Code standards` of the docs index links.
- The structure follows the principle skill `model-the-domain` too. It names the one class that works out each fact that two or more parts need, and what the source already has for that fact.

A diagram that the owner sees names no pattern.

Sketch in ASCII during the conversation, because a terminal shows Mermaid as source. Use Mermaid in the queue issue, the specs and the files of a lab. Mark gaps and inventions with `?`. A transition with no event or a state with no way out is a question for the owner. When the session has a tool that publishes a private page that the owner can comment on, offer the owner such a page for the design. In a lab, offer it for a dense matrix or a contact sheet. The queue issue holds the design too, and the files of a lab stay its record, so the work goes on when the owner declines the page.

## Issue format

```markdown
## Goal
One or two sentences: what changes for the user, and why.

## Acceptance criteria
- [ ] <a criterion, in a form that [Acceptance criteria](#acceptance-criteria) gives>.

## Out of scope
What this issue doesn't do.

## Depends on
#12, or "none".

## Docs
The specs and ADRs this issue builds on, by path, such as `docs/specs/<area>.md` and `docs/adrs/NNNN-<slug>.md`.

## Structure
The issue's part of the agreed structure, as **Structure** below this format says.

## Touches
The paths or globs that this issue changes. Step 7 says which issues have this section.

## Locked tests
Only when a locked test expects a behaviour that this issue changes: each test's path, and what the owner must change or retire in it before the issue starts. In a refactor: the path, in backticks, of each file in `ACCEPTANCE_DIR` that the change touches, such as each locked test that the fix of a design finding changes, and what the builder changes in it. The refactor's own PR changes each test that this section names, and the owner merges that PR, so the owner changes nothing before the issue starts.

## Risk
Only for a `risk:high` issue: the lines that [Risk labels](#risk-labels) asks for.
```

**Structure** is the section of an issue that adds or changes a main class. It holds the issue's part of the structure that the owner agreed at gate 1: each main class that the issue adds or changes, its folder, its job and the data that it reads. It names the pattern of each class that has one, as the principle skill `domain-patterns` names it. It also names each fact that the issue's classes work out and that another part needs, and the existing code that the issue reuses.

**Touches** names each path or glob that the design changes for the issue, and each shared file that every change of this kind edits, such as a project file, a route table or a registry. Where the issue's `## Structure` puts a new file, **Touches** names its folder. `run-milestone` reads it to choose which issues it builds together. A wrong guess costs a rebuild, not a bad merge.

## Acceptance criteria

An agent will turn each criterion into a test without seeing how the code gets written. So each one must be observable from outside and pass or fail without opinion. Draft each one as `criteria-fit-the-purpose` says. Each criterion uses the words of `## Terms` of the docs index, the term lines that the design proposes included.

- Good: "Example: given the sign-up form with an empty email and a valid password, when the user submits it, then an error shows beside the email field and no account is created."
- Too vague: "The form handles bad input properly."
- Too implementation-specific: "`SignupForm.Submit()` calls `EmailValidator.Check()`."

The criterion of a rule of the domain model uses the rule's breaking scene. The criteria follow the principle skill `name-the-mistake`.

Include failure and boundary cases. A criterion that no test can check, such as one that depends on taste or feel, is a human check (below).

A criterion about prose, such as what a skill's text makes an agent ask, run or refuse, names the file and the change in it, or is a human check. A test that finds a phrase in the prose proves only that the phrase is there, so no criterion about prose asks whether a file contains a word or a phrase. A text test pins only an interface: text that a tool reads, such as a line prefix or a label name.

A criterion about a rule names the one place that states the rule, such as a section of a spec or of a skill. For each other place that needs the rule, a criterion asks for a link to that place.

A criterion of an issue marked `factory:light` names a file and the change in it, such as "`skills/<skill>/SKILL.md`: the typo in step 2 is fixed, and no other line changes." The verifier reads the diff for that change. The owner reads each change of a skill's text at the milestone review.

- **Human check:** "Human check: the owner <does something> and sees <result>." The verifier can't pass it, and lists it for the owner. An issue with a human check is `risk:high`, as [Risk labels](#risk-labels) says.

A criterion doesn't pin a behaviour that its issue's Out of scope gives to a later issue of the milestone. A locked test checks each criterion for the rest of its issue, so a criterion that pins such a behaviour makes the later issue change a locked assertion. Word the criterion so that it holds before and after that later issue, or give the behaviour to this issue.

A verifier can't prove a criterion that must hold for every possible input, such as every shell command or every file name. So each criterion names the inputs it covers: a list, or a class with its edges, such as "names with spaces, quotes or a leading dash". Then the builder doesn't guess, and the verifier doesn't probe forever. **A class becomes a property** of [`criteria-fit-the-purpose`](../criteria-fit-the-purpose/SKILL.md#rule) says which criterion an invariant of the purpose chain gets. Out of scope names the inputs that no criterion covers.

A criterion of a refactor names a change to the structure. A criterion of an issue with locked tests states an example, a property, a budget or a comparison:

- **Example:** "Example: given <state, with each input that the result depends on>, when <action>, then <result>." The criterion starts with `Example:`. Name each input that the result depends on: read the code and the specs, and list each input that they show the result depends on. Give the value of each input as step 3 gives a parameter, with its derivation. Leave out no input that the result depends on.
- **Property:** "Property: for every <input> in <class>, <rule> holds. Its edges: <edges>. Its states: <states>." Edges are values such as the empty input, the smallest and the largest value, and the largest input. A state is a condition that the rule depends on, such as an order that has two discounts. The criterion has a line `Drawn:` only when no chosen scene can show the mistake: "Drawn: <number> inputs, seed <number>, that reach <states>. No chosen scene does the job, because <why>." The changeset shows the line to the owner, who keeps it or cuts it. An invariant of a lab topic follows the same rule.
- **Budget:** "Budget: <measure> on <fixture> is at most <number>. Measured: <runs> runs of the check, medians from <lowest> to <highest>." The lock holds the fixture and the measurement with the tests. The number is a parameter, and its measurement is its derivation. Read the branch that the issue builds on for the code that the measure runs on, such as the script that it times:
  - **The branch has the code:** set the number as the principle skill `explain-the-number` says, on that code. The criterion gives the runs, the lowest and the highest median, and the number.
  - **The branch doesn't have the code yet:** the number has no derivation, so it is a question for the owner. Ask the owner for the number, as step 3 of this skill says a question asks, and draft no number of your own. The criterion gives the owner's number, and `Measured: none yet, the owner's number.`
- **Differential:** "The output equals <reference> on <corpus>." The test runs both and compares them.

## Promises

The principle skill `effort-in-proportion-to-evidence` says which criteria to draft, and what upkeep, evidence and a big promise are. Weigh each criterion of the draft by it:

- **Mark each criterion with upkeep.** In the changeset, give it two lines below it: `Upkeep: <what each later run pays to keep it>`, and `Evidence: <its evidence, with the issue, the run or the owner's words that show it, or none>`.
- **Research each big promise whose CI job, platform or service the owner's words don't name,** and ask the owner about it, before you show the changeset. Look for the evidence of its fault: in the issues, the CI runs, the docs and the history. Look for a way to keep the intent with less upkeep. Then ask the owner a question about the promise, as step 3 says a question asks, and wait for their answer. The question names what each later run pays to keep the promise, and what the research found. Put the promise in the changeset only in the form that the owner chose in their answer.

## Risk labels

In a milestone, every passing PR merges into the milestone branch, and `risk:high` work is flagged for the owner at the milestone review. The exception is the PR of a refactor that changes a file in `ACCEPTANCE_DIR`: the owner merges it. Outside one, the label decides whether a PR may merge into the trunk without the owner.

- **`risk:low`**: a mistake is cheap and quick to undo, and tests can fully prove the result.
- **`risk:high`**: anything else. That includes architecture, stored data formats, security, money, public interfaces, and anything judged by feel or taste, such as a human check.

When unsure, choose `risk:high`.

Give each `risk:high` issue a `## Risk` section, with one line for each specific thing that makes it high risk. A line names the thing by its name. For a public interface, that is the name of each call that the issue adds or changes. When you chose `risk:high` because you are unsure, add a line that names what you are unsure about. The gate quotes each line in a flag, which tells the owner what to review.
