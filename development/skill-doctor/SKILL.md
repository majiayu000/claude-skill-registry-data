---
name: skill-doctor
description: Diagnoses why Claude Code skills don't load or don't trigger, fixes them, and improves a skill by benchmarking it against similar published skills. Use when the user says a skill isn't working, isn't loading, isn't triggering or is being ignored, asks to check, lint, audit, validate, debug, improve or benchmark their skills or a SKILL.md, wants to know if a skill is safe to publish, or has just written or installed a skill. Scans personal, project and plugin skills for silent failures such as a misnamed SKILL.md, broken YAML frontmatter, typo'd keys, missing trigger phrases and overlapping skills, then rewrites weak descriptions.
---

# Skill Doctor

Find out why skills fail, explain it in plain words, and fix what can be fixed. Most skill failures are silent: Claude Code skips a broken skill or ignores a bad key without any error, so the user only sees "it never runs".

## 1. Run the checker

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/check_skills.py" --json
```

With no arguments it scans `~/.claude/skills/`, the nearest project `.claude/skills/` and installed plugins. If the user named a skill or a folder, pass that path instead (a single skill folder or a skills directory). If `python3` is not available, try `python`, and if neither exists, do the same checks by reading each SKILL.md yourself using the rules in [references/rules.md](references/rules.md).

The JSON has `summary`, `skills` (each with `path`, `name`, `description`, `scope`, `issues`), `overlaps` and `duplicate_names`. Issue levels: `error` = the skill will not load or will break; `warn` = it loads but probably won't trigger or a setting does nothing; `info` = style.

## 2. Report

Lead with the answer to what the user asked. If they asked about one skill, start with that skill's verdict. Then:

- Group by skill, errors first. For each problem give one line on what is wrong and one on how to fix it. Use the checker's wording; don't pad it.
- Mention skills that passed in one line at the end (names only).
- Explain `overlaps` as "these skills may compete for the same requests, so Claude can load the wrong one", and name the shared words.
- `duplicate_names`: only one skill per name is used. Say which paths collide.
- Skip `info` items unless the user asked for a full audit.

If everything passes but the user says a skill still doesn't trigger, the checker can't see the cause. Go to step 4.

## 3. Fix

Ask before changing files, unless the user already asked you to fix things. Then:

- **Mechanical fixes** (rename `skill.md` to `SKILL.md`, quote a value containing `: `, remove blank lines before `---`, `allowed_tools` → `allowed-tools`, move `version`/`author` under `metadata:`, fix `name` to lowercase-hyphen and match the folder): apply them directly and show a short before/after of the changed lines.
- **Do not edit skills under `~/.claude/plugins/`**. Plugin updates overwrite them; tell the user to report the issue to the plugin author instead, and offer a drafted issue text.
- `disable-model-invocation: true` and `paths:` are often intentional. Explain the effect and ask before removing them.
- Never delete a skill folder. If two skills duplicate each other, recommend which one to keep and let the user decide.

After fixing, run the checker again on the changed skills and confirm they pass.

## 4. Rewrite weak descriptions

The description is the only part Claude sees before deciding to load a skill, so a vague one means the skill never runs. Rewrite it when the checker flags it (no trigger, too short, filler opening, over the listing limit) or when the user says it doesn't trigger.

Read the skill's body first, so the description matches what the skill actually does. Then follow [references/description-guide.md](references/description-guide.md). In short:

1. First sentence: what it does, starting with a verb, naming the concrete objects (file types, tools, frameworks).
2. Second part: `Use when ...` with the phrases a user would actually type, including synonyms and file extensions.
3. Optional: when *not* to use it, if it overlaps with another installed skill.
4. Third person, no "I" or "you", under 1,024 characters, trigger phrase in the first ~300 characters.

Show the old and new description side by side with one line on why the new one triggers better. Only write it to the file after the user agrees.

To test a rewrite, suggest the user start a new Claude Code session (skills are read at startup) and send one of the trigger phrases without naming the skill.

## 5. Improve a skill against similar ones

When the user asks to improve, benchmark or upgrade a skill, or wants to publish one, first make sure it passes steps 1–3, then run:

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/improve_skill.py" PATH/TO/SKILL_FOLDER --peers 5
```

It is read-only. It returns `skill` (description length, where "Use when" starts, body size, sections, references, scripts), `safety` (the same pattern scan [SkillNest](https://skillnest.dev/safety/) runs every week, with file and line for each finding), `skillnest_listing` (if the skill is already listed) and `peers`: the most similar non-high-risk skills from the free [SkillNest API](https://skillnest.dev/api/), each with its stars, trigger description, scan result and page. If `note` says the API was unreachable, continue with the local results.

Then report, in this order:

1. **Safety before publishing.** List each `medium` or `high` finding with file:line and a concrete fix (pin and verify a download instead of piping it into a shell; make a hook opt-in and document it; drop telemetry or make it opt-out). Say which verdict the skill would get: `low`, `review` or `high`. `info` findings are fine; mention them only if the README doesn't explain them.
2. **What the strongest peers do differently.** Compare trigger descriptions side by side: which concrete objects, file types and user phrases they name that this skill doesn't, and whether their trigger phrase comes earlier. Compare structure only where it matters: a long SKILL.md body that should move details into `references/`, missing examples, or a script that would replace fragile step-by-step instructions. Name the peer for each point and link its page. Never copy a peer's text; write new wording that fits this skill.
3. **Proposed changes**, most impact first: a rewritten description (rules in step 4), then body or structure changes, then safety fixes. Show before and after, and apply only what the user approves.

### Prove the new description works (trigger eval loop)

A rewrite is a guess until it is measured. When the `claude` CLI is available, test the old and new description on the same prompts:

1. Write `evals.json` next to the skill (not inside it): 8 prompts that **should** load the skill, phrased the way real users type (casual, with typos, file names, no skill name), and 8 **near misses** that sound related but belong to another tool or to plain Claude. Each item: `{"prompt": "...", "should_trigger": true|false}`. Show the list to the user first; they know their users best.
2. Baseline (run it from a folder the user has trusted in Claude Code, such as their project; the test copies are made there and removed after): `python3 "${CLAUDE_SKILL_DIR}/scripts/trigger_eval.py" SKILL_FOLDER --evals evals.json`
3. Candidate: same command with `--description "NEW TEXT"`. The file is not changed.
4. Compare `recall` (share of should-trigger prompts that loaded the skill) and `false_trigger_rate`. Look at the prompts that failed, adjust the wording for those cases, and test again. Stop after 3 rounds or when recall is at least 0.9 with no false triggers.
5. Report a small table: description version, recall, false triggers, prompts still failing. Apply the best version only after the user agrees.

Tell the user before starting that each prompt runs one short headless Claude Code session on their account (16 prompts ≈ 16 short turns per round; `--runs 3` triples that but gives steadier numbers). Results vary between runs, so treat differences of one prompt as noise. If `claude` is not installed or not signed in, the script says so; skip this part and say the rewrite is unmeasured. If results come back as `rate_limited`, the account hit a usage or rate limit: suggest `--workers 1 --model sonnet` or trying later, and don't count those prompts.

Peers are a reference, not a target. Stars measure popularity, not quality, and a peer flagged `review` should not be copied on the flagged point. If no peer shares more than generic words, say the skill has no close match and judge it on the rules alone.

After changes, run `check_skills.py` and `improve_skill.py` again and show the new verdict. If the skill is public on GitHub and not yet listed, mention it can be submitted at https://skillnest.dev/submit/.

## Notes

- Skills are loaded when a session starts. After any fix, the user must restart Claude Code (or start a new session) to see the change.
- Valid skill locations: `~/.claude/skills/<name>/SKILL.md`, `<project>/.claude/skills/<name>/SKILL.md`, and a plugin's `skills/<name>/SKILL.md`. Anything nested deeper is not discovered.
- The scripts never modify the skill. `improve_skill.py` makes plain GET requests to skillnest.dev only (`--offline` skips them). `trigger_eval.py` copies the skill into a temporary folder for each test session and deletes it afterwards.
