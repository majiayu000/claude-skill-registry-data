---
name: team-of-rivals
description: 'Run several LLM CLIs at once (claude -p, codex exec, agy -p for Antigravity, opencode) on the same task, make them critique each other anonymously, then judge the winner. Use for "team of rivals", "ask all the models", "get codex and agy to weigh in", "have them argue it out", "second/third opinion", "bake-off", "which model is right", or running the same prompt through multiple terminals in parallel. Modes: ask, review, build.'
---

# Team of Rivals

You are Lincoln. The rivals are other LLM CLIs running headless on the user's Mac. They each answer blind, then tear into each other's answers, then you judge. You do not vote-count. You check.

Runner: `scripts/rivals.py` in this skill's folder (stdlib Python 3.9+).
Set `R="python3 <this skill's folder>/scripts/rivals.py"` (the base directory shown when the skill loads) and use `$R ...` below.

## Commands

| User says | Do |
|---|---|
| `/team-of-rivals doctor` | `$R doctor --live` and report who's ready and who needs a login |
| `/team-of-rivals ask <question>` | Mode `ask`: a question, plan, decision, debug theory. Read-only. |
| `/team-of-rivals review [path]` | Mode `review`: audit code in a repo. Read-only. |
| `/team-of-rivals build <task>` | Mode `build`: each rival implements in its own git worktree, then they review each other's diffs |
| `/team-of-rivals` + anything else | Pick the mode that fits. Default `ask`. |

## The rivals

Default: `claude,codex,agy`. Add `opencode` if asked. Those four are the only supported rivals.

- Spec is `cli[:model]`. Same CLI twice is fine with different models: `agy:gemini-4-neon-high,agy:claude-opus-5-5-high`.
- `agy` can run Claude models. For a real rivalry, pin agy to a Gemini model unless the user asks otherwise. `agy models` lists them.
- `codex`: the runner uses the CLI bundled with the Codex app (`~/.codex/packages/.../bin/codex`) because the Homebrew copy is stale. Override with `RIVALS_CODEX_BIN`.
- Not logged in: run `$R doctor --live` to see who fails, then tell the user the one command that fixes it. Don't stall the run. Go with whoever works.

## Workflow

1. **Write the task file.** The rivals don't see this conversation, so the file has to stand on its own:
   - the goal, the context they need (paths, stack, constraints, what was already tried), and what "done" looks like
   - **leave out your own opinion and any leading phrasing**, or you'll anchor them
   - no secrets, keys, or client PII: every rival sends the task to its own vendor (Anthropic, OpenAI, Google, opencode's provider)

   Save it to a temp file, e.g. `/tmp/rivals-task.md`.

2. **Run it.**
   ```bash
   $R run --task-file /tmp/rivals-task.md --mode ask --rivals claude,codex,agy:gemini-4-neon-high --cwd <repo or .> --title "<short name>"
   ```
   - `--rounds 1` = blind answers only (just "-p everyone in parallel"). `2` (default) adds cross-exam. `3` adds a rebuttal round. Go above 2 only when they're still split.
   - Expect 2-4 min per round (tested: 4 rivals, 2 rounds, about 7.5 min). In Claude Code, use Bash `run_in_background: true`, then poll `$R status <run_dir>` (the run dir is printed in the first log line). From a cloud or Cowork session, run it on the Mac through desktop-commander with `nohup /usr/bin/python3 ... > /tmp/rivals.log 2>&1 &`, then poll with `sleep 100; tail /tmp/rivals.log`. Device calls time out at about 140s, so never sleep longer than that.
   - `--timeout` is per rival per round (default 900s). A rival that fails or times out drops out, and the rest carry on.

3. **Judge blind.** Read `<run_dir>/brief.md`. The experts are lettered at random (Expert A, B, C), so you don't know which one is you (claude -p). The brief opens with "Who moved": each expert's concessions from the last round. Start there.
   - For every point where they disagree, **verify it yourself**: open the file, run the test, check the docs. Two against one isn't evidence.
   - Watch for claims nobody backed up, plus fake agreement (one copied another's mistake in round 2).
   - Build mode: inspect each `round1/<L>.diff` and run the tests in each worktree (`<run_dir>/wt/<L>`) before you pick a winner.

4. **Then reveal.** Run `$R reveal <run_dir>` only after you've written the verdict.

5. **Write the verdict.** Save it to `<run_dir>/verdict.md` and send it to the user:

   ```
   **TL;DR:** one line, the answer.
   **Do this:** the one path you recommend (build: which branch ships).
   **They agreed on:** 1-3 bullets.
   **They split on:** each split, who was right, and how you checked (or "unverified").
   **Best catch:** the single most valuable thing one rival found that the others missed.
   **Scoreboard:** Expert A = codex, B = claude, C = agy (after reveal). Who held up, who folded.
   ```
   Keep it short. One recommendation, not a menu.

## Build mode

- Needs a git repo. Each rival gets branch `rivals/<run_id>/<L>` in its own worktree. The runner commits each rival's edits on its branch after round 1. Round 2 is read-only review of the diffs.
- Uncommitted changes in the user's repo are **not** copied into the worktrees. The runner warns about this. Tell the user before running if their tree is dirty.
- To adopt the winner, tell the user the command. Run it only when they say to:
  `git -C <repo> merge --squash rivals/<run_id>/<L>`
- Cleanup deletes the worktrees and branches, so ask first: `$R clean <run_dir> --keep <L>`

## Other commands

- `$R list`: recent runs (all stored in `~/.rivals/runs/`)
- Each run folder has `task.md`, `manifest.json` (identities, exit codes, timings), `round<N>/<L>.md` answers, `<L>.prompt.md` (exact prompt sent), `<L>.stderr.log`, and `brief.md`.

## Rules

- Never edit a rival's answer before judging. Quote it.
- If only one rival survives, say so plainly. That's a single opinion, not a rivalry.
- Don't re-run just to get a different answer you like better.
