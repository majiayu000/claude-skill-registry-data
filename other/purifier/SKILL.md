---
disable-model-invocation: true
name: purifier
description: >-
  Find loaded, dated or vague wording in any repository and recommend the most
  neutral wording that still shows what the code does: docs, file names and
  identifiers. Use when the user asks to purify, neutralize or clean up the
  wording or naming of a repo.
---

# Purifier

Make a repository say what it does in the most neutral words, so a new reader
does not take it for something it is not. Works on any language or domain.

| File | Read it when |
|---|---|
| [LINGO.md](LINGO.md) | looking for terms and candidates |
| [EXAMPLES.md](EXAMPLES.md) | a name is hard, or a request was stopped |
| [RENAMING.md](RENAMING.md) | checking what a rename would touch, or applying one |

## Rules

1. **Tone beats accuracy.** Among the names that pass rule 2, pick the most
   neutral, even if it says less than the current one.
2. **Wording, not disguise.** The name itself still shows a sensitive effect:
   deleting, giving access, recording people, intercepting, turning off a
   protection, reporting something false, or deciding against a person. A comment
   adds the details; it does not replace the effect. Never claim something the
   code does not do.
3. **Beat the current name or keep it.** A suggestion is more neutral than the
   current name, or as neutral and clearer. Never louder.
4. **A name says what the thing does.** Read the code first. Swapping one vague
   word for another is not progress.
5. **Meaning stays.** Scope, permission, safety, legal and license text say the
   same thing afterwards.
6. **Keep what you do not own.** Third-party and standard library names, vendored
   code, quoted errors and logs.
7. **Keep what others depend on** unless the user approves the migration: public
   API names, database columns, stored values, config keys, environment
   variables, CLI commands.
8. **Report a defect, do not rename it.** A backdoor or undisclosed recording
   needs a fix, not a calmer name.
9. **The user decides the words.** Recommend, then wait.

## Finding a neutral name

Do this for every name you want to change.

1. **Write one line from the code**, not from the name: what it changes, how much,
   whether it can be undone, why callers use it. Note any effect from rule 2.
2. **Mark each word** of the current name: fine, loaded, vague or wrong. Change
   only the words that are not fine.
3. **Write at least five candidates**, one from each angle:
   - a calmer verb
   - the platform's or field's own term
   - the result, instead of the action
   - what the caller wants done
   - the current name without its loaded or redundant word
4. **Read each at the call site**, without its comment. Drop it if a stranger
   would guess wrong, if it hides an effect from rule 2, or if the name is taken.
5. **Compare tone.** The loudest word sets the level. Lowest level wins; then the
   clearer name; then the shorter one. On a full tie, keep the current name.

   | Level | Words |
   |---|---|
   | 0 routine | apply, update, load, use, record, nouns |
   | 1 plain change | set, add, remove, delete, stop, skip, send, disable |
   | 2 power | grant, force, override, inject, bypass, all, full |
   | 3 dramatic or hostile | kill, nuke, hijack, steal, poison, spoof |

6. **Write the comment** for what the name leaves out: how much, which ones, what
   is not undone.

### Worked example

`grant_loaded_permissions(fn)` gives a function that was loaded every permission
flag. "grant" is loaded (level 2). "loaded" is wrong: it reads as if the
permissions were loaded.

| Candidate | Level | Result |
|---|---|---|
| `set_all_permissions_on_function` | 2 | out: no calmer than the current name |
| `prepare_function` | 0 | out: hides that permissions change |
| `set_function_permissions` | 1 | runner-up |
| `assign_permissions` | 1 | longer than the pick, no clearer |
| `apply_permissions` | 0 | **pick** |

Comment: "Sets every permission flag on the loaded function."

## Processing a repo

1. **Read.** Start at the agent guide or README and follow its links. Docs before
   code. Note what the project is, who reads it and its own domain words.
2. **Find terms.** Search for the words in [LINGO.md](LINGO.md), then read the
   file and function names yourself; a word list misses most of them. Include
   hidden files:

   ```sh
   git grep -i -c -E 'whitelist|sanity|hack|nuke|hijack|bypass|force'
   git ls-files | grep -i -E 'utils|helpers|misc|manager|final'
   ```

   Start with loaded and misleading words. Take on vague names only when asked,
   or list the ten most confusing.
3. **Recommend, then stop.** Use the method above and show docs terms and code
   names together:

   | Now | What it does | Suggested | Tone | Runner-up, why it lost | Files | Could break |
   |---|---|---|---|---|---|---|
   | `nuke_stale_rows` | deletes rows older than 90 days | `delete_stale_rows` | 3 to 1 | `clean_stale_rows`: hides the deletion | 4 | a cron job calls it |

   Also list what you would keep and why. Get the last two columns from a dry run
   of the script in [RENAMING.md](RENAMING.md). Never add `--apply` by default.
4. **Write the guide.** Once the user has chosen, put only this repo's terms in
   `docs/LINGO.md` and link it from the agent guide. Check entries that are
   already there against rules 1 and 2.
5. **Rewrite the docs** by meaning, sentence by sentence. Commands, paths and
   quoted values still match the code. If a name in code has not changed, keep it
   in backticks: "the allowlist (`ip_whitelist` in config)".
6. **Rename code** only when the user asks for it, following
   [RENAMING.md](RENAMING.md). Labels, messages and translations are their own
   step; ask first.
7. **Report:** what changed, what was kept and why, tests against the baseline,
   and what the user has to do (rebuild, migrate, restart). Commit only when
   asked.

Done when every loaded name found has a suggestion or a reason to stay, one thing
has one name, and each effect from rule 2 is visible in its name.
