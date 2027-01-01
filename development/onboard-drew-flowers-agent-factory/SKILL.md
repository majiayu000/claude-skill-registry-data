---
name: onboard
description: Bring a project to the state that the factory's skills expect, with its installed files, its check, its code standards, its terms and its domain model, and open one PR for the owner to merge. Run it again after an upgrade of the plugin. Use only when the owner asks for it or says yes to an offer to run it. A builder, a lander or a verifier never invokes it.
argument-hint: "[accepted: <parts>; declined: <parts>]"
---

# Onboard

A project gets the factory here, and keeps its files, terms and domain model up to date. The code and the specs of a project already hold most of its terms and rules, so you draft them and the owner corrects the draft.

Arguments: $ARGUMENTS

`DOCS_DIR`, `SPECS_DIR` and `ADRS_DIR` are settings in `.factory/config`, `docs`, `docs/specs` and `docs/adrs` by default. The **index** is `README.md` in `DOCS_DIR`. The templates are in `${CLAUDE_SKILL_DIR}/../shape/templates/`. Before you show the owner a draft, a list or a question, invoke the `ste` skill on it, because the owner decides from it.

## The parts

Look at each part in this order, and do each part that is missing:

| Part | Missing when |
|---|---|
| 1. [The install](#1-the-install) | `setup.sh` adds a file or a label, or `setup.sh --check` prints a line. |
| 2. [The check](#2-the-check) | `.factory/check.sh` runs no command of the project, or `setup.sh --check` prints `check FACTORY_ONLY_TESTS`. |
| 3. [The code standards](#3-the-code-standards) | `## Code standards` of the index is missing, empty or the template's text. |
| 4. [The terms and the domain model](#4-the-terms-and-the-domain-model) | The project has code, and `## Domain model` of the index is missing, empty or the template's text. |
| 5. [The breaks](#5-the-breaks) | You did part 4. |

The template's text of a section is what `docs-README.md` of the templates holds in that section. The project has code when it holds source, as [`review-design`](../review-design/SKILL.md) says what the source is. A project with no code gets parts 1 to 3 alone.

Each run does parts 1 and 2. How the run started decides which of parts 3 to 5 it does. A section of the index that has a line that is only `None` records that the owner declined its part, and no offer lists that part. To record a declined part, write that line in the section of the part, in place of the template's text. Add the section when the index has none, as `docs-README.md` of the templates gives it.

- **The owner asked for `/onboard`:** do each missing part. Also do a part whose section has a line that is only `None`, and remove that line.
- **The owner said yes to an offer that lists no part:** do each missing part.
- **The arguments name the accepted and the declined parts of an offer:** do each accepted part. Record each declined part. The names are `code standards`, for part 3, and `domain model`, for parts 4 and 5. Leave a part that the arguments don't name as it is.

## Start

1. Run `git ls-remote --heads origin`. When it fails, tell the owner what it printed, and stop. When it succeeds and prints nothing, origin has no branch, and a PR needs a base: ask the owner to push a first commit, and stop.
2. Run `bash ${CLAUDE_SKILL_DIR}/../work-issue/tools/trunk.sh`. It prints the trunk, `<trunk>` below: the branch the factory merges work into. Then run `git fetch origin`.
3. Find the branch of an earlier run. Take the first of these that exists:
   1. An open queue issue whose title starts with `Onboard:`. `bash ${CLAUDE_SKILL_DIR}/../shape/tools/queue.sh list` lists the queue issues, and `gh api "repos/{owner}/{repo}/issues/<N>" --jq .body` prints the body of one. The body names the branch, the parts and the draft. Continue from it: keep what the owner has approved and chosen, and start at the first thing that the body doesn't record as done. Do the parts that the body names, and the parts that this run adds.
   2. An open PR whose branch starts with `onboard-`: `gh api --paginate "repos/{owner}/{repo}/pulls?state=open&per_page=100" --jq '.[] | select(.head.ref | startswith("onboard-")) | .head.ref'`.

   With neither, the branch is new: `onboard-<the output of date -u +%Y%m%d%H%M%S>`.
4. Work on that branch in a folder outside the clone, `<repo>` below. Run `git worktree prune`, which forgets each worktree whose folder is gone. When `git worktree list` then shows the branch, `<repo>` is its folder. Otherwise run `git worktree add --no-track -B <branch> "$(mktemp -d)/onboard" <start>`, where `<start>` is `origin/<branch>` when origin has the branch, and `origin/<trunk>` when it doesn't. To push the branch, run `git -C <repo> push origin <branch>`. Each file of the project that this skill names, such as `.factory/config` and the docs, is the one in `<repo>`.

When the PR of the branch is already merged, commit nothing more: get the choice for each break that has none, then do items 4 and 5 of [The PR](#the-pr).

## 1. The install

1. Run `bash ${CLAUDE_SKILL_DIR}/../shape/tools/setup.sh <repo>`. It adds each missing label, and each missing file that `KEEP_FILES` in `.factory/config` doesn't list. It overwrites no file. When it warns that the hook is missing from `.claude/settings.json`, add the hook of `settings.json` of the templates to that file.
2. Run `bash ${CLAUDE_SKILL_DIR}/../shape/tools/setup.sh --check <repo>`. It changes nothing. It exits 0 when it prints no line, 1 when it prints one, and 2 on an error. On exit 2, tell the owner the reason that it printed, and stop. It prints these lines:
   - `differs <path>`: a file of the factory differs from its template in more than line endings. The template is the file with the same name in the templates folder, or in its `rules/` folder for a file in `.factory/rules/`. Show the owner each such file with its difference, `diff -u --strip-trailing-cr <repo>/<path> <template>`, and ask whether to replace it. Wait for the answer.
     - **On a yes,** run `bash ${CLAUDE_SKILL_DIR}/../shape/tools/setup.sh --replace <repo> <path>`. It prints `replaced <path>`. When it exits 2, tell the owner the reason, and stop.
     - **On a no,** add the path to `KEEP_FILES` in `.factory/config`, a list with white space between the paths, such as `KEEP_FILES='.factory/rules/comments.sh'`. Keep each path that it already lists.
   - `setting <NAME>`: the project's config lacks a setting that the template `config` names. Copy the lines of the template about that setting, its comment lines included, into `.factory/config`, as they are.
   - `missing <path>`: an installed file is missing. Run the command of item 1 again.
   - `check FACTORY_ONLY_TESTS`: `.factory/check.sh` doesn't name the setting `FACTORY_ONLY_TESTS`, which names the only tests that a run of the check runs. Do what [The check](#2-the-check) says at once, before you run the `--check` command again.

   Then run the `--check` command again. Do this until it exits 0.
3. When item 1 added `.factory/config`, set each setting in it to fit the project, such as `ACCEPTANCE_DIR` and `PROTECTED`.

## 2. The check

The check is the project's one verification command, and everything in the factory depends on it. When `.factory/check.sh` runs no command of the project, fill in the project's verification command: its build, its lint and its tests. Find them in the project's build files, its CI and its docs. When the project has no code, ask the owner which command will verify it, and wait for the answer.

Keep the loop that runs the rules, and write the results lines as the comments of the file say.

Make the check follow `FACTORY_ONLY_TESTS` when you fill in a new check, and when `setup.sh --check` prints `check FACTORY_ONLY_TESTS`. The comment about the setting in `check.sh` of the templates says what the check does with it.

Then run `bash <repo>/.factory/check.sh <repo>`. When it fails, show the owner what it printed, and fix what the owner says.

When the project's test tool can run single tests, also run the check with the setting set to one test, such as `test/a.test.sh`, by its path relative to `<repo>`: `results="$(mktemp)"; FACTORY_ONLY_TESTS=<test> FACTORY_RESULTS="$results" bash <repo>/.factory/check.sh <repo>; cat "$results"`. `cat` prints the results file: see that only that test has a line for a test.

When the project's test tool can't run single tests, the check runs every test, and you don't run it with one test. Write a comment in the check that names `FACTORY_ONLY_TESTS` and says that the tool can't run single tests.

Then commit each file that parts 1 and 2 added or changed, and push the branch.

## The draft

The draft of parts 3 to 5 is in the body of a queue issue, so that the owner can stop at any time, and a later session continues it. Before the first draft, when no issue of **Start** exists, create it:

```bash
bash ${CLAUDE_SKILL_DIR}/../shape/tools/queue.sh new --source owner "Onboard: <project>" <<'EOF'
<body>
EOF
```

It prints the issue's number. The body names the branch and the parts of this run, accepted and declined, and then holds the draft, the areas and their state, and each break with its choice. Replace the body with `bash ${CLAUDE_SKILL_DIR}/../shape/tools/queue.sh update <N>`, the body on standard input, after part 3, after each area of part 4, after the owner settles the words and the rules, and after the choices of part 5. End each body that you send with `update` with the line `factory-source: owner`.

## 3. The code standards

Draft four ADRs, one for each of these subjects:

- the layout of the source,
- what is data,
- comments,
- the size of a file.

Draft them from the project's language, its code, its specs and the owner's words. Mark each guess `(agent)`. Show the drafts to the owner, and wait until they approve them. Apply each answer as the principle skill `clarifications-keep-their-scope` says.

Then write each ADR in `ADRS_DIR`, from the template `adr.md`, numbered after the last one. Link each one in `## Code standards` of the index, in place of the template's text, and give each one a line in `## ADRs`. Commit, and push the branch.

## 4. The terms and the domain model

1. Read the specs and all the source.
2. List the areas of the product. An area is what one spec covers.
3. For one area, draft its terms and its domain model. A term is a line in the form that `## Terms` of `docs-README.md` of the templates gives. [The **Draft the domain model** bullet](../shape/SKILL.md#workflow) of step 4 of `shape` says what a domain model holds, and how it is written. Mark each guess in a term `(agent)`.
4. An area with no spec gets one, from the template `spec.md`. Draft its Core with the model, and the owner approves the Core with it.
5. Show the owner the draft of the area, and wait for their corrections. The owner corrects each breaking scene with its rule. Apply each one as `clarifications-keep-their-scope` says. Start the next area only after the owner has corrected this one.
6. After the last area, list each word that two areas use for different things, and each rule that has two keepers. The owner settles each one. Wait for their answers, and apply them to the draft.

Then write the docs. [The **Domain model** bullet](../shape/SKILL.md#workflow) of step 6 of `shape` says where each model goes. Each term goes in `## Terms` of the index, and each new spec gets a line in `## Specs`. Each spec uses the word of the term. Commit, and push the branch.

## 5. The breaks

List each place where the code breaks the corrected model, with the file, the line and the rule. The owner chooses one of these for each break, so wait for a choice for each one:

- **`/bug`:** it quotes a line that the owner approved, so it starts after the owner merges the PR.
- **The queue:** create a queue issue now, with the break in its body: `bash ${CLAUDE_SKILL_DIR}/../shape/tools/queue.sh new --source reading "<title>"`.
- **Drop:** file nothing.

## The PR

The verifier reads the docs too, so a doc of this PR can change what judges an issue that a builder has started.

1. List the open issues: `gh api --paginate "repos/{owner}/{repo}/issues?state=open&per_page=100" --jq '.[] | select(.pull_request | not) | {number, title, labels: [.labels[].name], body}'`. Take each one that has started, as [Changing existing issues](../shape/SKILL.md#changing-existing-issues) of `shape` says, and compare your docs with it. Tell the owner each conflict, and wait for the answer. A started issue changes only as [Changing existing issues](../shape/SKILL.md#changing-existing-issues) says.
2. Commit each file that `setup.sh` added and each file that you changed. Push the branch. Never push to the trunk.
3. When `git log origin/<trunk>..<branch>` prints no commit, the project has each part: tell the owner, and open no PR. Otherwise open one PR into the trunk, or, when the branch has an open PR, keep that one:

   ```bash
   gh api "repos/{owner}/{repo}/pulls" -f base=<trunk> -f head=<branch> -f title="Onboard the factory" -f body="<body>" --jq .number
   ```

   The body says what each part added, and lists each break that the owner gave to `/bug`.
4. Close the queue issue, when the PR is open and each break has a choice: `bash ${CLAUDE_SKILL_DIR}/../shape/tools/queue.sh close <N>`.
5. Give the owner the PR, and ask them to merge it. The owner merges it, and you don't. Wait until they say that they did, and check it: `gh api "repos/{owner}/{repo}/pulls/<PR>" --jq .merged` prints `true`. Then run `git switch <trunk> && git pull` in the clone, so that its files are those of the merged PR. Then invoke the `bug` skill for each break that the owner gave to `/bug`, with the file, the line and the rule.

A skill that invoked you goes on after this merge.
