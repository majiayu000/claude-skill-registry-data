---
name: audit
description: >-
  Has a different AI model check the work this session just did, verifies each finding against
  the real files, fixes the confirmed ones and reports. Use for /audit, "audit", "audit low",
  "audit medium", "audit high", "audit the work", "audit today's work", "audit anything not
  audited", "audit codex", "audit claude", "audit gemini". From Claude Code the auditor is Codex;
  from Codex it is Claude; Gemini runs when named or when the usual auditor has run out. Do NOT
  use for a one-shot adversarial pass on a claim or plan (that is redteam) or for reviewing
  someone else's pull request.
---

# audit

The model that did the work shares its own blind spots, so this skill hands the work to a
model from another family, with the same scope, brief and follow-through every time. Findings
are claims, not fixes: the auditor reads without context and can be wrong, which is why every
finding is checked (step 7) before anything is changed (step 8).

**Effort** = the word after "audit" (low, medium, high, xhigh); none = low. Anything else after
it is a scope note ("audit low the parser change").

**Which auditor:**

| You are running in | Default auditor | Read first |
|---|---|---|
| Claude Code | Codex CLI (`codex exec`) | nothing more |
| Codex | Claude CLI (`claude -p`) | [codex-caller.md](codex-caller.md) |
| Antigravity | Codex CLI | nothing more |

- "audit gemini", or "audit" plus a Gemini family that `agy models` lists, from any caller: read
  [gemini.md](gemini.md) first.
- "audit claude" from Claude Code, or "audit codex" from Codex, asks for the same family:
  read [same-family.md](same-family.md) first.
- Only one of these tools installed: every audit is same-family.
- A cloud session usually has no other CLI: say so and run the same-family audit. A named Gemini
  audit stops there with one line saying why.

Copy this checklist into your reply and tick it as you go:

- [ ] 1. **Auditor and effort** settled from the table above. Use the CLI's configured default
  model; pin one only when the user names it (Codex: `-c model="<id>"`; Claude: `--model <id>`;
  Gemini always takes an id, see its file).
- [ ] 2. **Scope**, first match wins:
  - this session already ran an audit -> only what changed since that report's `Files through:`
    commit, fix commits included, report files excluded, plus whatever its `## Coverage` section
    says was not reached. None of that and no new chat claims
    -> say "nothing new since the last audit" and stop;
  - only a complete report counts there: skip any with a line starting `PARTIAL`, because a
    cut-off auditor never read the rest;
  - this session changed files or made commits -> exactly those;
  - otherwise -> today's commits in this repo (`git log --since=midnight`);
  - nothing in scope -> say so in one line and stop.
- [ ] 2b. **Freeze it.** In a git repo, commit in-scope work first and audit a commit range, read
  at its end commit (`git show <head>:<path>`, `git diff <range>`), since work goes on while the
  auditor runs. Not a repo: the files are read live, and the brief and report say so.
  - The scope says what the audit is about and where the auditor starts, never what it may read,
    run or report.
  - Codex or Google auditor: make it a copy to run things in, one per repo:
    `git -C <repo> worktree add --detach "<temp folder>/audit-copy-<topic>-<YYYYMMDD-HHMM>" <end commit>`.
    Not a repo, or the command fails: an empty folder at that path, which the auditor fills.
    A Claude auditor gets the copy at step 7, when its report lists commands to run.
- [ ] 2c. **Chat claims.** List everything this session told the user that they may act on: counts,
  measurements, causes, verdicts, "done" or "works" claims, facts about outside tools. Latest
  version of each, however many, each with its evidence. Leave out progress narration. The user's
  own messages go in the brief, never in this list. Claims but no file work is a claims-only audit.
- [ ] 3. **Brief.** The auditor sees none of this session, so the brief gives it everything this
  session knows about the work, and no limit the user did not set.
  - Fill [brief-template.md](brief-template.md): every `<...>` line replaced, the headings and every
    other line as they are. It holds the report format and header too.
  - The user's messages go in word for word, with their dates and what each was answering, read
    from the transcript and never from memory. Name the transcript itself
    (Claude Code: `~/.claude/projects/`; Codex: `~/.codex/sessions/`; Antigravity:
    `~/.gemini/antigravity-cli/brain/<chat id>/.system_generated/logs/transcript.jsonl`).
  - Name every source: the commit range or files, the spec or notes, the project's rules, the
    inputs the work was built from, the copy from step 2b, and what you did not check.
  - "Wrong" also covers any part of the ask that was dropped without the user saying so.
  - Nothing goes in about how much to read, how long to take, or what to leave unrun or unreported,
    unless the user said it for this audit: then it is their dated quote under `Limits the user set`.
  - Check it: `python -I <this skill's folder>/brief_check.py "<brief>"` must exit 0. On exit 1 fix
    the brief, never the check.
- [ ] 4. **Paths.**
  - The auditor works in its own new folder, `<project>/outputs/audits/run-<topic>-<YYYYMMDD-HHMM>/`,
    holding `brief.md`, `chat-claims.md` and its `report.md`, so it cannot touch older reports.
  - When it ends, move the report to `<project>/outputs/audits/<topic>-<auditor>-<YYYY-MM-DD>.md` and
    the claims beside it as `...-claims.md`. Name taken: add `-2`, `-3`; never overwrite a report.
  - Remove the run folder with `rmdir` and its path written out: it refuses a folder that still
    holds files. If it refuses, move the whole run folder to a temp folder and say so at the finish.
- [ ] 5. **Launch** in the background, with a time limit:

  ```bash
  timeout -k 10s 2400 bash -c 'python -I "<this skill folder>/brief_check.py" "<run folder>/brief.md" && cat "<run folder>/brief.md" | codex exec --skip-git-repo-check -s workspace-write -C "<run folder>" <--add-dir "<copy>", once per copy> -c model_reasoning_effort="<effort>" -o "<temp folder>/<topic>-last-message.md" -'
  ```

  - A brief the check refuses starts no model.
  - `workspace-write` lets it read the project and write only in the run folder and its copy.
    A claims-only audit has no copy, so it takes no `--add-dir`.
  - macOS has no `timeout`: use `gtimeout` from coreutils, or your runtime's own time limit.
  - Windows over SSH, where Codex's sandbox does not work: see `tools/codex-native/` in this toolbox.
  - A usage or rate limit error, or Codex not installed -> the stand-in order in
    [same-family.md](same-family.md) "When it runs". Never retry the refused call. Any other launch error
    stops the audit; give the user the error itself.
  - Complete = exit 0 **and** the `AUDIT COMPLETE` last line. Otherwise put
    `PARTIAL -- run ended early (<reason>)` under the header and say "partial" at the finish. No
    report at all: use the saved last message, else the header and that line alone. Zero findings
    in a partial report never means clean.
- [ ] 6. **Keep working** while it runs; no polling loop. If the watch on it is lost, look for the
  report and for a live process before relaunching, and relaunch only in a new run folder.
- [ ] 7. **Check** every finding against the current file: confirmed, rejected (with the line that
  disproves it) or unclear, findings marked `outside it` included. Reproduce things in the copy, never
  in the project folder. Whatever the report's `## Coverage` section says was not reached counts as
  unaudited: the next audit in this session starts there.
- [ ] 8. **Fix** every confirmed finding, in the audited work or outside it, with a test that
  reproduces it where the project has tests.
  - Asking for the audit already asked for the fixes. Actions the project gates (a release, a public
    push, a deletion) keep their own gate.
  - Never fix an unconfirmed finding.
  - A wrong chat claim is fixed by giving the user the wrong and right versions side by side, and
    correcting any file it was copied into.
  - Fixes over 30 changed lines, or touching something no finding named -> one more audit, on the
    fix commits only. Its findings are fixed and reported; there is no third round.
  - Once the fixes are in, or there was nothing to fix, remove this audit's own copies, never another
    worktree: `git -C <repo> worktree remove --force "<copy>"`. A plain-folder copy stays in the temp
    folder.
  - An unclear chat claim is checked here first; still unclear, the finish says so.
- [ ] 9. **Finish** in a few lines: fixed, rejected and left-open counts, chat claims corrected, upheld or unclear, what the
  auditor did not get to (never "audited" or "clean" for that part), the report path. Put anything
  left open or not reached in the project's CHECKPOINT.md or issue tracker in the same turn.
- [ ] 10. **Say why it was missed.** For each confirmed finding in the audited work, name the check that
  would have caught it and why this session did not run it. "It was subtle" is not a cause. A cause
  that keeps coming back belongs in the project's rules (`/prevent` or `/log`, if installed).
- [ ] 11. If the project keeps a CHECKPOINT.md, run the `checkpoint` skill last.
