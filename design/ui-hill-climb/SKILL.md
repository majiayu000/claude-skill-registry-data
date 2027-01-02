---
name: ui-hill-climb
description: Make the UI of an existing web app better, round after round. The user picks the direction from two or three on a real screen, reviewers who do not know which version is new compare screenshots, and a round counts only when it wins by more than their measured noise. Use only when asked for by name. Long and costly. Not for one small fix, or for pixels that must not change.
disable-model-invocation: true
license: MIT
---

# UI hill climbing

The agent that writes a design is a bad judge of it: it sees what it meant. Here others look at the
pixels, and each question goes to who can answer it:

- **The user chooses the direction**, or tells you to, and says when it is good.
- **The council** (`references/council.md`) says whether a round is better than the best one so far.
  It does not choose the direction.
- **Scripts** say whether something broke.

The scripts are in `scripts/` beside this file. Call them by absolute path from the root of the
target repository. Each one has `--help`.

## 1. Ask once, before any work

One message, with what the repository does not answer:

- Who uses the product, and the three to five things they do most.
- How to run it with realistic data. The screens of an empty database are not the product.
- What must stay: a brand, a design system, a written design target.
- How many council rounds. Propose 4. Each one is two calls to each reviewer for every 8 pairs.
- **Which models may see the screenshots, and whether the before/after page may be published.**
  They show the product's data. Without a yes, use only the models of this host and leave the page
  on the disk.

## 2. Fix the baseline

1. Work in a git worktree on a branch of its own. Run the app's tests and keep the list of what
   passes. Keep `ui-hill-climb/rounds/` and `ui-hill-climb/references/` out of git.
2. Write `ui-hill-climb/screens.json` (the format is in `scripts/capture.mjs`) with 8 to 20 screens:
   the overview, a table at its real size, a detail page, a form with errors, settings, an empty
   state, a loading or error state, the densest view, and the main ones on a phone. From here on
   screens are only added.
3. Capture round 00 **twice**, with the app unchanged, the second time into `rounds/00-again`:

   ```
   node <skill>/scripts/capture.mjs --base-url http://localhost:3000 \
     --screens ui-hill-climb/screens.json --out ui-hill-climb/rounds/00 --axe
   ```

   ```
   for f in ui-hill-climb/rounds/00/*.png; do cmp "$f" "ui-hill-climb/rounds/00-again/${f##*/}"; done
   ```

   An image that differs has something in it that moves. Fix that (`time` in `screens.json`, seeded
   data, a `waitFor`) and capture again. Until then a comparison measures the clock.
4. Save screenshots of 3 to 5 excellent products **of the same kind** in `ui-hill-climb/references/`.
   Take patterns from them, never a whole layout or a brand.
5. Write `ui-hill-climb/context.md`, one paragraph for the reviewers: the product, its people, what
   they do most, what has to stay. Leave out the direction and what you changed: they say which
   version is new.

## 3. The user picks the direction

Skip this step when the user has already approved one, such as a design or a prototype.

Take one real screen, the one that people use most. Build two or three directions that really differ
in the app itself, with its data and its components. Capture each with `--only <screen>`, and make a
page for each with `compare.mjs --only <screen>`. Show the pages with one line on what each direction
gains and costs, and say which one you would pick. **Then stop until the user chooses**, unless
they told you to choose: then pick, write down why, and go on to the first slice, which they see
before it spreads. Reviewers do not vote here.

Write the choice in `ui-hill-climb/DIRECTION.md` as rules that a reader can apply: type, color roles,
spacing, widths, density, navigation, states, both themes.

## 4. The first slice

Apply it to three screens, a dense one, a form and an overview, in tokens and shared components and
not page by page. Run the checks and a council as in step 5, with `--only` and those screens in every
script. A council needs six pairs at least. Show the user the page. The other screens
wait for their yes, unless they left the direction to you: then a council that prefers the new
screens is enough to go on. If they or the council say no, change the direction and not the details.

## 5. The rounds

The baseline of a round is the best version so far: round 00 until another one wins.

1. Take the findings that two reviewers share, and the ones you can check yourself. Fix what is
   broken first, then structure, then what repeats, then details.
2. Run the app's tests. A failure ends the round here.
3. Capture into a new folder and open every image that changed.
4. Look for new defects. Exit 1 has one: fix it before you call anybody.

   ```
   node <skill>/scripts/defects.mjs --baseline ui-hill-climb/rounds/00 --candidate ui-hill-climb/rounds/03
   ```

5. Run the council (`references/council.md`). `council.mjs verdict` gives the result:
   - **Won**, exit 0: commit. This is the best version now. Send the user the new page and go on
     without waiting.
   - **Not won**, exit 1: try once more with what the findings name, or go back to the best version.

**Stop climbing** when the verdict prints `STOP` (two rounds in a row did not win), when the rounds
agreed in step 1 are spent, or when the user says that it is good. After a `STOP`, tell the user what
the council still finds and offer another direction. Do not go on polishing.

## 6. Accept

All four, on the version you deliver:

1. It won a council **against round 00**. If its last one was against a later round, run another
   with the next round number and the same capture.
2. `defects.mjs` finds nothing new against round 00.
3. Every test that passed in step 2 passes, and every control, state and keyboard path of the screens
   still works. Nothing real was replaced by a mock.
4. The user has seen the before/after page and says yes.

A score is not on the list: a model gives the same picture another number the next time.

**What may not change:** business logic, APIs, the data shown, routes, keyboard access, and
information that only this product has. Looking like any other dashboard is a loss.

## 7. Deliver

A draft pull request that you do not merge. At the top of its body, the before/after page:

```
node <skill>/scripts/compare.mjs --before ui-hill-climb/rounds/00 --after ui-hill-climb/rounds/07 \
  --out ui-hill-climb/rounds/page --ledger ui-hill-climb/ledger.jsonl --round 7 --title "Runs, before and after"
```

It opens from the disk and can be published as a folder. Publish it only with the yes of step 1, and
update the same page after later rounds. If the base branch moved, capture both again and judge those.

Then the direction in a few lines, the verdict as printed, the reviewers and their models (say it if
they are all of one family), what the checks and tests gave, and what is still wrong.
