---
name: save-queue
description: Model-check Duragon's note save queue (`Saves` in crates/app/src/state/saves.rs) with a TLA+ model run by everystate. Use before and after changing saves.rs, the editor's save path (commit_save, retire, flush, flush_sync in crates/app/src/editor/view.rs), the holds in Session::restore_revision or Session::leave_and_delete, window close in boot.rs, or Db::save_note_raw; or when asked whether typed words can be lost or overwritten by an older save.
---

# Save queue model check

Typed words reach SQLite through one queue per note, `Saves`. Several things race on it: the editor's debounced saves, the background DB write, the retry after a failed write, holds that need the note to themselves (restoring a draft, deleting), `forget` after a delete, and window close. Tests try a few of these orders. The model in `model/SaveQueue.tla` tries every order of them for one note, at the bounds below.

## The promises

Each is a rule in the model. The harm is what the user would see if it broke.

| Rule | Promise | Harm if broken |
|---|---|---|
| `NeverOlderWords` | Newer words in SQLite are never overwritten by older ones, and a deleted note stays deleted. | Recent writing silently disappears, or a deleted note comes back. |
| `HoldSeesEveryWord` | When a restore or delete starts its work, every word the queue accepted is already in SQLite. | Words typed just before a delete miss the copy in the trash. |
| `NothingWritesDuringHold` | While a hold has the note, no save of it is waiting or on its way. | A save lands on top of the restored draft. |
| `FlushTellsTruth` | `Saves::flushed` reports "landed" only when the words it waited for are in SQLite. | A restore or delete goes ahead thinking the words are safe when they are not. |
| `CloseStoresWords` | Window close stores the words that were waiting or still in the editor. | Closing the window loses the last words. |
| `AtRestEverythingStored` | Once nothing is waiting, retrying, writing or holding, SQLite has every accepted word. | Words are lost with no retry left to save them. |

## When this skill applies

Run the check when a change touches any file in the coverage table, or adds code that writes a note's `doc` or calls `Saves`. To see what changed since the model was last confirmed:

```sh
git diff --stat f0043bd -- crates/app/src/state/saves.rs crates/app/src/editor/view.rs crates/app/src/state/session.rs crates/app/src/boot.rs crates/core/src/db/notes.rs
```

### Coverage (sync commit `f0043bd`, 2026-12-17)

The model was confirmed to describe this code at commit `f0043bd`, the fix from PR #10. Each action in the model is one indivisible step in the code: one `Saves` method or one `this.update` closure on the UI thread, or the one background write in `Saves::kick`, which runs under the `write_gate` lock.

| Model action | Code |
|---|---|
| `Commit`, `PutVals` | `EditorView::commit_save` → `Saves::put_node` → `put_pending` (refuses while `refusing`) |
| `EditorFlush`, `Flushed` | `EditorView::flush` → `Saves::flushed` |
| `Kick` | `Saves::kick`: takes `pending`, reads the `write_gate` generation, spawns the write |
| `DbWrite` | The `Services::query` closure in `kick`: skips when the generation moved, else `Db::save_note_raw` (fails with "note not found" for a deleted note) |
| `Landed`, `Overtaken` | `Saves::landed`: ignores a slot not in flight; Ok, skipped, or a failure whose `write_gate` generation close moved past → kick; Err with newer words → kick; Err → put the failed copy back, tell waiters false, arm the retry |
| `RetryFire` | The retry task in `landed`, after `RETRY_MS` |
| `StartHold`, `Drain`, `FlushAnswered` | `Saves::hold`, `Saves::drain` (sets `refusing` in the same turn it finds nothing waiting) |
| `Work`, `Show` | `Db::restore_revision` then `s.show(note)` in `Session::restore_revision`; `trash.delete` in `Session::leave_and_delete` |
| `Release`, `Forget` | `Saves::release`; `Saves::forget` in `Session::delete_note` after the hold |
| `Leave`, `Reopen` | `Session::leave` → `EditorView::retire`; `Session::open` (wait_hold, flushed, then load) |
| `Close` | `boot.rs` `on_window_should_close` → `EditorView::flush_sync` → `Saves::store_all_now_node` |

Move the sync commit forward, here and in the `git diff` line above, only after you confirm the model describes the code at the new commit.

## Run it

```sh
S=.claude/skills/save-queue/scripts
$S/check.sh              # the code as it is
$S/check.sh mutations    # every deliberate break must be caught
```

The checker is everystate 0.4.13, a TLA+ model checker with TLC's language and exit codes. It needs no Java. `check.sh` runs it through `npx -y everystate@0.4.13`; the first run downloads it. Each run takes about a second. `scripts/trace.mjs` prints the verdict and, for a failure, the shortest trace with only the variables that change at each step.

Exit codes: 0 nothing found, 12 an invariant broke, 13 a property broke, 150 or 151 the spec or config does not parse. `check.sh mutations` exits 1 if a break goes uncaught.

Read every result with the `/statechart` skill. It turns each broken rule into its shortest path in plain words, and when the check passes it draws how the queue moves between states.

### Bounds and assumptions

- One note. Notes do not share a slot, so the queue's races are within one note; `write_gate` is per note.
- `MaxV = 4` versions (edits plus restored drafts), `MaxFails = 1` failed write, `MaxHolds = 2` holds queued at once. Raising them to `MaxV = 6`, `MaxFails = 2` (169,887 states) takes under a second and finds nothing.
- Words are versions: each edit and each restored draft gets a larger number, so "older words" means a smaller number.
- After window close the model lets every already-started step keep running. That is what happens on macOS, where GPUI's default `QuitMode::Explicit` keeps the app alive after its window closes. On Linux the process quits when the window closes.
- `EditorFlush` may run as a separate step after `Commit`. In the code they run in one call, so the model allows more orders than the code, never fewer.

### Not covered

- Writes to the same note from outside `Saves`: AI threads, links, revisions written by core, imports.
- `undo_delete`, the trash dialog, and switching between two notes (a second slot).
- The debounce timer itself. The model lets the editor commit at any time, which covers any debounce delay.
- A write already out when the window closes: `store_all_now` does not wait for it, by design ("A write already out is not waited for."). The model checks what was waiting or in the editor.
- Liveness ("the words are eventually stored"): the rules are safety rules. `AtRestEverythingStored` covers the resting state.

## Findings

### Close, then the retry of a failed older write overwrote what close stored (fixed in PR #10, `f0043bd`)

This model found it on `CloseStoresWords`, and from the same cause on `AtRestEverythingStored`, `FlushTellsTruth` and `HoldSeesEveryWord`:

1. The writer types "typed first". `commit_save` → `put` → `kick` spawns a write with `write_gate` generation 0.
2. The writer types "typed last".
3. The background write of "typed first" fails (the database is busy, or the disk is full).
4. The window closes. `store_all_now` writes "typed last" straight to SQLite and bumps the generation to 1.
5. `landed` handled the failure from step 3: nothing newer was pending, so it put "typed first" back as pending and armed the retry.
6. Three seconds later the retry fired. `kick` read the generation then, 1, so the gate let the write through.
7. "typed first" overwrote "typed last" in SQLite.

Harm: on macOS, where closing the window does not quit the app, the last words before closing were replaced by older ones after one failed write. Commit `099c185` (2026-12-13, "close-flush race") added `write_gate` for writes in flight and left this path out.

The fix passes each write's generation to `landed`, which drops a failed copy whose generation was overtaken (`Overtaken` in the model). The break `noOvertakenCheck` removes that check again and must fail on `CloseStoresWords`. Regression test: `lifecycle_races::a_failed_write_retried_after_close_cannot_overwrite_what_close_stored`.

## When the check fails

1. Read the trace (`/statechart`, or `trace.mjs`'s output) as steps in the code: each action name maps to the coverage table.
2. Replay each step against the current code. If one cannot happen there, the model is wrong: fix the model and say what was wrong. If every step can happen, it is a bug in the code. Report it in those steps with the harm in one sentence, and name the commit that introduced it.
3. Never weaken a rule or remove an action to get a pass. `check.sh` passes on the code at the sync commit, so any failure is new.

## When you change the covered code

1. Update the model from the code before you rerun: keep one indivisible step in the code as one action, add a branch or a new path to the guarded state as a new action, and keep the code pointers in the comments and the coverage table true.
2. Change a rule only when the promise changed on purpose, with evidence (the doc comment, a test, the commit message). Write the old wording, the new wording and the evidence in your report.
3. Rerun `check.sh` and `check.sh mutations`. A pass on new code should still fail on a break of the new code: remove the new check or reorder the new step and confirm a rule breaks. `Mutation` in the model holds the standing breaks; each `model/SaveQueue.<mutation>.cfg` names the one rule its break must break, and passes with `Mutation = "none"`.
4. Move the sync commit forward.

For bringing the model back in line after changes that skipped this skill, use `/maintain-formal-verification-skill`.
