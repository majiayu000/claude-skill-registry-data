---
name: versions-review
description: "Only for the spin-stack organization's repositories. Says what every versions.yaml pins behind its upstream and what two repositories pin differently, asks one question about one table, and applies the accepted bumps, one pull request for each repository. Use there for: are there updates, what is behind, bump the pins; hay actualizaciones, qué está atrasado. Not for another project's dependencies."
license: MIT
---

# versions.yaml review

Each spin-stack repository pins what it takes from outside in `versions.yaml`, which go-tools'
`versions` command reads. Scheduled workflows already propose the bumps that CI can prove. This
skill does what they cannot: every repository at once, two that disagree, the decisions, and the
checks CI does not run.

**First, the place.** Run `git remote get-url origin`. If it is not a `github.com/spin-stack`
repository, and no checkout beside it is one, say in one sentence that this skill serves only that
organization's repositories, and stop.

## 1. Check every repository

`scripts/check_all.sh`, beside this file:

```bash
<this folder>/scripts/check_all.sh [ROOT]     # ROOT: the folder with the checkouts side by side
```

It finds every repository of the organization that has a `versions.yaml`, and the ones in ROOT that
live elsewhere, and reads each file from GitHub at the default branch. A checkout that is old or on
another branch changes nothing. It takes about half a minute and prints a block for each repository:

| It prints | What to do |
|---|---|
| `NOT READ`, or a row `not read:` | Report it with its message. It may be behind: never "up to date", never a guess at the newest. |
| `OLDER` | The newest is before the pin. A finding, not a bump: see step 3. |
| a row ``moved by `<command>` `` | Only that command moves the entry: propose it with the command, and run that in step 4. The rows of website's `task sources:bump` are an update of the documentation: list them, and leave them out of the proposal (the website-docs-sync skill, in that repository, does that work). |
| a row `follows ...` | The command cannot compute it. The note says which version it takes. |
| `open:` | A pull request already moves it. Link it in the row, and do not open a second one. |
| `go.mod:` | See "go-tools as a library" below. |

Exit 0 is nothing behind, 1 something behind, 2 something not read. Start the report with its last
line, the count. For any other row, read the
[reference](https://spin-stack.github.io/go-tools/versions/reference/): the format grows.

## 2. Read the notes

For each row, read the entry in the `file:` that the block names, which is the file that was
checked: its `track` and its `note`. The note says what to run after a bump and, for some entries,
which version to take.

## 3. Propose one table

One row for each entry and repository, grouped by entry, so that the same input in two repositories
is one group:

```
## <entry>  <upstream>
| repository | pinned | proposed | class | check after |
Why: <only for a decision, a disagreement or a finding>
```

- **The note decides the version.** Where it says how one is chosen, propose that one, even when the
  check prints another. Where it says nothing, propose the newest the check prints.
- **Nothing goes backwards.** For an `OLDER` entry, keep the pin and say why, unless its note leads to
  a version that is not before the pin. A bump moves the entries `with` it too, so one part going
  back is enough to stop the row.
- **Leave nothing out for being small.** A digest is a row. The user strikes rows, not you.
- **Two repositories that disagree are a finding.** Propose one version for both, the highest among
  the pins and the newests, unless a note says why they differ. A repository whose own check says
  nothing is behind still gets its row.
- **A decision is a row with an answer**: a series that ended, an `archive` moved by hand, a stable
  release against a candidate. Name the version, the reason and the step that settles it.
- **Class**: `digest`, `patch`, `minor`, `major`, `date` or `decision`. Before you propose a major or
  a decision, read its release notes and say what was removed or made stricter for us.
- **An entry tracked `with` another of the same file** is not a row of its own: name it in its
  leader's.
- **A pin of another spin-stack repository's release** waits for that release. State the order.
- **Check after** is the note's instruction, cut short. With none, the repository's gate.

End with the count and one question: which rows to leave out. Do not ask by row, repository or class.
Apply nothing before the answer.

## 4. Apply the accepted rows

One repository after another, in the order of dependence:

1. **Work in a new worktree of the default branch as it is now**, with one writer in it. The user's
   checkout may be another session's:
   `git fetch origin && git worktree add ${XDG_CACHE_HOME:-$HOME/.cache}/versions-review/<repository> -b versions/<yyyymmdd> origin/<default branch>`.
   Clone the repository if there is no checkout.
2. **Read the command's own help before the first bump**, and trust it over this file: `versions help`,
   with the binary that `check_all.sh` names on its first line. Today it is
   `versions bump <name> <version>`, and through the repository's Taskfile
   `task bump NAME=<name> TO=<version>` (`task --summary bump`).
3. **Name the accepted version, and read the pin back.** With no version, a bump takes the newest of
   that moment. An argument the task does not know, `VERSION=` for one, is ignored without an error
   and pins the newest too. After each bump, `versions version <name>` must print the accepted
   version, and `git diff versions.yaml` must show the new pin and no version going back.
4. A refused bump is reported with its message. Do not retry with a guess, and do not pass `-back` or
   `-by`: they overrule the refusal.
5. Do what the note asks, before the gate, and commit what it changes in the same commit: generated
   code, a lock file, a renamed config. One commit for each entry, `versions: <name> <version>`.
   What needs hardware or hours runs in that repository's CI: say so in the pull request.
6. Run the gate, push, and open one pull request, never a push to the default branch. Its body lists
   the rows, each with its check and where that ran.
7. Watch it to the end, `gh pr checks <number> -R <repository> --watch`, and fix what the bump broke.
   Say it is ready only when every check has passed. **The user merges**, unless they told you to.
   Remove the worktree once it is merged.

Nothing here cuts a release.

## go-tools as a library

The commands and the common tasks are go-tools' latest release in every repository at its next run,
so a change to them needs no rollout. `go.mod` matters only where the code imports go-tools, and
Dependabot moves it: the `open:` line shows its pull request. When a repository needs the change
sooner, propose `go get github.com/spin-stack/go-tools@latest`, `go mod tidy` and the gate, as a
pull request of its own.

Two more rows to offer when you see them: a `follows` that the file could compute, as `with`; and a
repository whose rows stay behind with no scheduled refresh, as the
[versions page](https://spin-stack.github.io/go-tools/versions/#a-refresh-on-a-schedule) sets one up.

## Report

For each repository: the pull request and the state of its checks, what moved, and which checks ran
where. Then every row that could not be applied, with the command's message, and what was not read.
