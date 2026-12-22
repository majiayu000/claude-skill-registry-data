---
name: skill-evaluations
description: >
  Evaluate skills through isolated, reproducible comparisons using Claude Code, Codex or OpenCode. Discover evaluation cases, compare behavior with and without a skill, and return verified results, metrics and reports. Use for skill development, regression evaluation, cross-model comparisons and portable evaluation packages.
---

# Skill Evaluations

![Skill Evaluations](https://raw.githubusercontent.com/codebeltnet/agentic/main/assets/skills/skill-evaluations/hero.jpg)

Before running any `dnx` command in this skill, read [references/sdk-launcher.md](references/sdk-launcher.md) and apply it.

Own the batch through reporting. Never start evaluations inside a worker or grader. Respect explicit opt-outs and the workspace's invocation policy. An explicit evaluation request authorizes that batch. Use the first applicable route.

| Trigger | Authorization | Actions in order |
| --- | --- | --- |
| skip | any | stop |
| portable | any | select resolve prepare export |
| direct | any | select resolve reuse run verify report |
| automatic | granted | select resolve reuse run verify report |
| automatic | required | select resolve reuse approve run verify report |

Use `dnx Codebelt.Agentic.Cli --yes -- skill-evaluations` followed by the subcommand below. The host agent and execution CLI are independent. Use an existing authenticated CLI and .NET 10+ SDK. The packaged benchmark and viewer require Python 3. Never install, sign in, copy credentials, edit settings or switch providers on failure.

- **stop** ends the batch before preparation or model use. Preserve unrelated requested checks.
- **select** honors explicit names, directories, case IDs and definitions. Use `discover` for local and installed skills, or `discover --changed` from a Git root for staged, unstaged and untracked changes. Add `--base-ref <revision>` for branch changes when the base is known. Resolve duplicate names by path. Prefer maintained cases in `evals/evals.json`, `evals.json` or a supplied file. Explain a focused selection covering distinct decisions and failure modes. For full evaluation include every case.
- **resolve** defaults to the packaged Claude Code reference profile. Use `models --runner claude|codex|opencode` for model-free discovery. Preserve explicit `--runner`, `--model` and `--reasoning-effort`. Claude requires a full ID. Let the tool resolve omitted Codex settings. For OpenCode obtain the exact provider/model selector from the user if missing. Compare multiple requested profiles in separate iterations with identical cases and inputs. Never mix profiles within a pair.
- **reuse** only previously verified results when candidate bytes including tools, inputs, fixtures, assertions and complete profiles match. Run model-free `verify --previous <iteration>` with the same selection arguments as `run` to check the frozen ledger, finalization and unchanged reports. When uncertain or asked for fresh evidence, run anew.
- **approve** asks once if policy requires consent for an automatic batch. Include targets, case IDs, paired arm count, grading sessions and profiles. Wait for authorization. Refusal ends the batch. Never ask again per case, arm or grader.
- **run** invokes `run --skill <directory-or-name>` per target and profile. Repeat `--eval <id>` to select cases, omit for all. Include resolved overrides and `--definitions <file>` where applicable. Use the default temporary workspace. Monitor progress and heartbeats through completion. The tool prepares, preflights, dispatches bounded independent workers, freezes, bridges, grades in fresh CLI sessions and finalizes. Never execute an arm or grade in your own conversation.
- **prepare** uses `prepare` with the same arguments for model-free portable generation only.
- **export** returns the absolute `RUN-THIS.prompt.md` path and marks the package unexecuted. If explicitly requested, delegate the package through a fresh native context with only that path and batch authorization. Follow the enclosed protocol without exposing the grading key to workers.
- **verify** requires successful finalization, runner-produced evidence, identical profiles and fixtures, a candidate-free baseline and immutable execution freeze before grading. Observe an existing launch instead of duplicating it. An interrupted execution without a valid freeze requires a fresh iteration.
- **report** gives the actual profile, paired per-case results, aggregate metrics, limitations and verified links to `report.html`, `skill-creator-report.html`, `benchmark.json` and `benchmark.md`. On failure report incomplete with the concrete blocker and affected cases. Never claim preparation or partial evidence as success.

## Designing cases

When cases are missing, read the candidate and derive concrete prompts and assertions from its intended behavior. If the behavior is unknown, ask for that missing detail. Do not request approval again. Include a normal use and a boundary or regression case. Use observable, independently gradeable expectations. Keep prompts neutral and withhold the desired answer. Adapt existing consumer formats in a temporary file outside the skill, preserving IDs and assertions. Freeze it before dispatch. Explain that neither execution worker sees the definitions file, expected outputs or assertions. Only fresh grading sessions receive that key after the execution freeze is verified. Never change grading criteria after observing outputs.

```json
{"evals":[{"id":1,"prompt":"Format a high priority label.","expected_output":"HIGH","expectations":["Returns only HIGH"]}]}
```

Optional `files` entries are skill-relative paths under `evals/files/`. Keep definitions outside the candidate or under `evals/`. Avoid permanent files unless requested.
