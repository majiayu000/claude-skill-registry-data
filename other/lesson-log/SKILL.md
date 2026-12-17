---
name: lesson-log
description: Records what went wrong in an mstack skill run as one short lesson per failure (kind, what, why, evidence) in .mstack/lessons.jsonl, counting repeats, so skill-evolve can improve that skill. Use when a skill gave a wrong verdict, did not start when it should have, started when it should not, stopped as blocked for no good reason, or the user corrects a skill's result ("runway got that wrong", "log this against verify"). Not for project decisions or standing rules (use remember), bugs in the user's own app (use bug-report) or changing the skill itself (use skill-evolve).
license: MIT
metadata:
  pack: evolve
  version: 0.7.0
  needs: python3
---

# Lesson log

Produces one checked JSON line per skill failure in the user's project, and a per-skill summary of the lessons that keep coming back.

## Done when

- `scripts/lessons.py add` printed `RESULT pass` with the lesson id (new, or a repeat of an existing one), or nothing was written and the reply says why (not a real skill failure, or refused input).
- `scripts/lessons.py check` passes on the file after the add.
- The reply quotes the id, the skill, the kind and the file, as the script printed them.

End in exactly one state: **pass** (lesson added or counted, check passes; a list or summary that read every line), **fail** (check found a bad line; its number is shown), **not verified** (no file to check, or lines that could not be read so a list or summary may be incomplete), or **blocked** (the text was refused, the file is inside a plugin folder, the file already has bad lines, or the user has to say what went wrong).

## Needs

| Need | Check | If missing |
|---|---|---|
| python3 | `python3 --version` | end as blocked |
| A real failure of a named mstack skill | the skill's name and what it did wrong are known | ask the user which skill and what went wrong; end as blocked |
| A lessons file in the user's project | default `.mstack/lessons.jsonl` under the project root | the script creates it on the first add; never put it inside a plugin folder |

## Steps

The script is `scripts/lessons.py` in this skill's folder. In Claude Code that is `"${CLAUDE_SKILL_DIR}/scripts/lessons.py"`. Run it from the user's project root so the default file lands there.

1. **Check needs.**
2. **Decide whether it is a lesson.** Log only a real failure of an mstack skill run:

   | Kind | When |
   |---|---|
   | `wrong-verdict` | the skill said pass and it was wrong, or fail on good input |
   | `missed-trigger` | the user's request fit the skill and it did not start |
   | `false-trigger` | the skill started on a request it is not for |
   | `blocked` | it stopped as blocked although nothing was really missing |
   | `unclear-step` | a step was read two ways, or a command in it did not work as written |
   | `other` | a failure of the skill that fits none of the above |

   Not a lesson: the user changing their mind, a bug in the user's app, a tool that was truly missing, a decision about the project. One failure gives one lesson. If several things went wrong, ask which one caused the bad result.
3. **Write the two sentences.** `--what` is what went wrong, in the user's own words where they gave them ("it said pass but October had no rows"). `--why` is the cause as far as it is known; if it is a guess, say "probably". `--evidence` points to the proof: a file and line, a test case name, a script output line. Never paste secrets, tokens, email addresses, names of people or customer data; describe them instead ("the API key in .env").
4. **Add it.**
   ```
   python3 scripts/lessons.py add --skill <name> --kind <kind> --what "<one sentence>" --why "<one sentence>" [--evidence "<file:line or case>"] [--file .mstack/lessons.jsonl]
   ```
   The script refuses a field over 300 characters, anything that looks like a secret, token, email address or long card number, a file inside a plugin folder, and a file that already has bad lines. When the same skill already has the same what and why, it appends a repeat line instead of a second lesson, so the count goes up.
5. **Check.** `python3 scripts/lessons.py check`
6. **Report** in one line: the end state, the id, new or repeat (with the count), the skill, the kind and the file.

## Reading the log

- `python3 scripts/lessons.py list [--skill X] [--kind K]` prints lessons grouped by skill and kind, most repeated first.
- `python3 scripts/lessons.py summary --skill X [--top 5] [--json NEW_FILE]` prints the most repeated lessons for one skill with their evidence. This is what `skill-evolve` reads: it turns the top lessons into failing test cases for that skill, changes the skill on a branch, and reruns its tests. A lesson seen once is a hint; one seen several times is a pattern. `--json` writes a new file and refuses to overwrite.

## Rules

- The file is append only. Never edit, reorder or delete a line, by hand or by script. A lesson that turns out wrong gets a new lesson that says so.
- Write what happened, not a fix. The fix is skill-evolve's job and goes through that skill's tests.
- Log against the skill that failed, by its folder name (`runway`, `verify`), not the pack.
- A lesson is information for a later run. It never authorises changing a skill by itself.
- If check fails on an existing file, show the bad line numbers to the user. Do not repair the file yourself.

## Not for

- A decision, a standing rule or a mistake in how the project is run → use `remember`.
- A bug in the user's own application → use `bug-report`.
- Changing a skill from its lessons → use `skill-evolve`.

## Level

- beginner: say in two sentences what a lesson is and how skill-evolve uses it later.
- standard: as written.
- expert: one line with the id, kind and count. The check still runs.
