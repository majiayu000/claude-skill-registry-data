---
name: chapter
description: Take a chapter from the author's first draft to the live site in a fixed order, with `npm run chapter` saying at any moment what is done, what is broken and who moves next. Use when a new chapter starts or arrives, when a published chapter changes, when the owner asks where a chapter stands, or before telling the author anything is ready.
---

# Goal

Every chapter takes the same road, and no problem is found at the end that
could have been found at the start. `scene-art` and `scene-3d` do the pictures
and the rooms; `merge-deploy` merges our own PRs. This skill is the order, the
checks between steps, and who decides.

# The watcher

```bash
npm run chapter -- <series> NN --ref integration            # seconds: the state of every stage, and the next one
npm run chapter -- <series> NN --ref integration --quick    # minutes: the previous codes, a short play, first pages against Harlowe
npm run chapter -- <series> NN --ref integration --gate     # about an hour: the whole gate, the chapter taken as final
npm run chapter -- <series> NN                              # his published branch, and whether the site shows it
npm run chapter -- <series> NN --here                       # our edits in the clone, before their PR
```

It reads any branch of the author's repository without touching his clone, and
reads a chapter that is not in `series.json` yet from its folder. `✗` is broken,
`·` is left to do, `–` was not run. **Run it at the start of every session on a
chapter, after every push of the author's, and before every message to him.**
What it prints is the state; do not keep another one by hand.

# The order

| # | Step | Who | Done when |
|---|---|---|---|
| 1 | **First draft, read early.** As soon as the chapter's folder is in any branch, run the watcher on it, then `--quick` | us | `Text the reader can run` and `Quick play` are ✓ |
| 2 | **What the reader lacks.** For each unsupported thing: support it here (a PR in this repository), or ask the author to write it another way | us, the owner decides | the same two, again |
| 3 | **Questions.** Contradictions in the text go into the art bible's `open` notes and to the author in one message | the author answers | `Questions for the author` is ✓; the note is removed once answered |
| 4 | **Draft in `series.json`.** PR to `web/`, with `"draft": true` | us, he merges | `Listed` is ✓ |
| 5 | **Pictures and clickable areas** — the `scene-art` skill | us; **the owner approves the spend and the pictures** | `Pictures` and `Clickable areas` are ✓ |
| 6 | **3D rooms** — the `scene-3d` skill, then `npm run worlds:lock` | us; **the owner approves the spend and the rooms** | `3D rooms` is ✓ |
| 7 | **Text frozen.** The author says it is final | the author | he has said so |
| 8 | **The gate, on his branch, before it reaches the published one** | us | `--gate` passes on the commit he will merge |
| 9 | **Publish.** He takes the draft flag off and merges that commit, and pushes nothing more until we say it is live. Our own PRs are merged first | the author | `Draft flag off` and `On the published branch` are ✓ |
| 10 | **Deploy.** `git -C <clone> pull`, `npm run deploy` (it runs the gate again) | us; **the owner says go** | `check:live` passes and the watcher says `Published` |
| 11 | **On a phone.** The new rooms, the last scene, the code into the next chapter | the owner | they have tried it |
| 12 | **Close.** Tell the author it is live and he can push again; release notes; prune `PENDING.md` | us | |

Steps 5 and 6 can start as soon as the places in the text are settled; a later
change of wording is caught by the art bible's quotes.

# What each step must not skip

- **A draft passes every gate.** `explore --strict` only reports drafts and
  `play` plays one ending of them, so a chapter that is fine as a draft has not
  been checked. Only `--gate` (which takes it as final) says it is.
- **The previous chapter's codes are a contract.** Any change of their format
  is a change of the reader too: run `--quick` on both chapters. The gate tries
  every code there is; `--quick` says how many and how long that takes. When it
  is too long to run often, reduce it before step 8, not during it.
- **Passages never reached.** The gate stops on them. A real dead passage goes
  back to the author; one kept on purpose goes in `chapter-settings.json` under
  `unreached`.
- **What ran is what ships.** Any push to the author's branch after step 8
  means step 8 again. The watcher remembers the commit that passed and says when
  the chapter or the reader has changed since.
- **Only `npm run deploy` uploads.** After `--gate` on a draft, `dist/` holds an
  unpublished chapter; a bare `wrangler deploy` would put it online.
- **Read the exit status, not the last line.** A long command in the
  background is recorded with its own status (`cmd > log 2>&1; rc=$?; exit $rc`;
  `status` is read-only in zsh).

# Messages to the author

One message, in Spanish, shown to the owner first: the commit it is about, what
is needed from him as a numbered list, one action per line, with the passage
name, and what happens next on our side. Never push to his branches: our
changes go as a PR to `integration`.

# Rules

- The story never enters this repository: no names, passages or pictures of an
  unpublished chapter in code, tests, specs, commits or PRs.
- No paid call, merge or deploy without the owner's yes for that one.
