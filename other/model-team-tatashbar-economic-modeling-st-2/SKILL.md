---
name: model-team
description: "Chooses which AI models do which work (a stronger model or higher effort for hard tasks, a cheaper one for searching), and runs a worker and a supervisor from different models or providers, in one session or two."
argument-hint: "[show|use <profile>|supervise <task>|ideas <problem>|panel <task>|chain <task>]"
user-invocable: true
allowed-tools: Read, Glob, Grep, Write, Edit, Bash, AskUserQuestion, Task
---

# /model-team — Several AI Models in One Studio

**Category:** Onboarding · **Primary agent:** `project-planning-specialist`

Chooses which AI models do which work (a stronger model or higher effort for hard tasks, a cheaper one for searching), and runs a worker and a supervisor from different models or providers, in one session or two.

Arguments: `$ARGUMENTS`

## Purpose
Use the right model for each kind of work instead of one model for everything, and let a second model check the first. Three arrangements, which can be combined:
1. **Groups in one session.** Agents are grouped as hard, standard and light (`docs/models/routing.json`). A profile gives each group a model and an effort level, for example Fable at high effort for proofs and validation, Fable at medium for most work, Opus for literature and priority searches.
2. **Worker and supervisor in one session.** The session's model does the work; a model from another provider (an OpenAI model, another Claude model, or any OpenAI-compatible service) proposes ideas before the work and reviews it after, through `python tools/models.py ask`.
3. **Worker and supervisor in two sessions.** Two coding agents open the same studio folder, for example Claude Code as the worker and Codex as the supervisor, and exchange drafts and reviews through files in `production/model-team/handoff/`.

**Use it when** a project mixes hard and routine work, cost matters, or an independent check by a different model is wanted.

**Do not use it when** one model is enough: the default profile `single` lets every agent use the session's model.

## Before you start
1. **Check required inputs.** For each input below record `FOUND` or `ABSENT` (never 'assumed'):
   - The arrangement the user wants (groups, worker and supervisor in one session, or two sessions)
   - For a partner model: the provider, the model name and the API key in an environment variable (`OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, or the variable named in the role). Never ask for the key itself, and never write it in a file.
   - The data policy: may this work be sent to the partner's provider?
2. **Check confidentiality.** Sending work to a partner model sends it to an outside service. Follow `.claude/docs/confidentiality-and-ai-use.md`. `tools/models.py ask` refuses restricted, internal and raw data and secret files, and sends nothing until `external_models_allowed: true` is set in the untracked `studio-config.local.yaml`; only the user sets it.
3. **Collaboration.** Follow `.claude/docs/collaboration-protocol.md`: present the options and their cost, and get approval before changing settings.

## Agents
- `project-planning-specialist` — primary agent; recommends the arrangement and the profile
- `independent-verifier` — Checks the supervisor's points that claim an error
- `model-validation-specialist` — Decides disputed points on model validity

## Key design decisions (present options, let the user choose)
| Decision | Typical options | What it changes |
|---|---|---|
| Profile | single; mixed (Fable high, Fable medium, Opus); economy (Opus high, Sonnet, Haiku); worker-supervisor | Cost, speed and depth of each group |
| Partner role (the user chooses, per partner model) | supervisor (reviews and gives a verdict); ideation (proposes approaches); reviewer (referee report); worker (does the task; this session reviews it) | When the second model comes in, and who checks whom |
| Partner models | one or several: an OpenAI model; another Claude model; OpenRouter, Gemini, DeepSeek, Mistral, xAI, Groq, Together; a local model (Ollama, LM Studio) | Independence of the check, cost and data policy |
| How several partners work together | panel (the same request to all at once, replies side by side); chain (one after another, each reading the earlier replies) | Breadth of the check against cost |
| Review rounds | 1; up to 3; until ACCEPT | Cost against quality |
| Sessions | one session; two sessions on the same folder | Whether the user sees and steers each model directly |

## Workflow
1. **Show the current setup.** `python tools/models.py show` and `python tools/models.py profiles`.
2. **Choose a profile.** `python tools/models.py use <profile>` writes the model and effort into each agent file and saves the choice in `studio-config.local.yaml`. Tell the user to start a new session so the agents are loaded again. To change a single agent, move it between groups in `docs/models/routing.json` and run `python tools/models.py apply`.
3. **Set the partner** (if wanted). The user adds the role under `models:` in `studio-config.local.yaml`, for example `roles: {"supervisor": {"provider": "openai", "model": "<model name>", "effort": "high"}}`, sets the API key in the environment, and, when the data policy allows, `external_models_allowed: true`. Check with `python tools/models.py ask --role supervisor --prompt "Reply OK" --dry-run`.
4. **Ideas (optional).** `python tools/models.py ask --role ideation --prompt-file <brief> [--file ...]`. Present the partner's approaches next to your own, and let the user choose.
5. **Work.** The worker (this session and its agents) does the task as usual.
6. **Supervision.** `python tools/models.py ask --role supervisor --prompt-file <brief> --file <draft> ...`. The reply is saved in `production/model-team/`. For each numbered point: fix it, or explain why it is wrong, with evidence (run the check; bring in `independent-verifier` for claimed errors). Never accept a point only because the supervisor made it, and never dismiss one without a reason. Repeat until `VERDICT: ACCEPT` or the agreed number of rounds; then show the user the points, what was done about each, and the points still open.
7. **Several partners together** (optional). Name the partners under `partners:` in `studio-config.local.yaml`, each with a provider, a model and the role the user chooses (`python tools/models.py partners` shows them and whether each key is set; `python tools/models.py test` checks each connection). `python tools/models.py panel --to <names, a role, or all> --prompt-file <brief> --file <draft>` asks them all at once; `python tools/models.py chain --steps <worker>,<supervisor>,<reviewer> --prompt-file <brief>` runs them in order, each reading the earlier replies. Read the side-by-side file in `production/model-team/`, show the user where the partners agree and disagree, and answer every point as in step 6; a majority of verdicts is not proof.
8. **Two sessions** (instead of steps 4 and 6). The worker writes `production/model-team/handoff/<task>-draft-<n>.md` and a request `<task>-request-<n>.md` (what to check). The user opens the supervisor session (for example Codex) in the same folder and asks it to review the request and write `<task>-review-<n>.md`, starting with `VERDICT: ACCEPT` or `VERDICT: REVISE`. The worker reads the review and continues as in step 6.

## Checkpoints with the user
- Before changing the profile: the cost and speed of each group
- Before the first request to a partner model: what will be sent, and to which provider
- After each review round: the points, the answers, and whether to go on

## Common pitfalls
- Running every agent at the highest effort: hard tasks gain, routine tasks only cost more
- Treating the supervisor's verdict as proof: a second model can be wrong too; check claimed errors
- Sending restricted or internal data to a partner's provider
- Changing the profile and expecting the running session to see it: agents are loaded when a session starts
- Partner model names change: use the name exactly as the provider lists it, and run `python tools/models.py test` after a change
- Sending every request to every partner: a panel multiplies the cost; use the strong and expensive models for review, cheaper ones for drafts and ideas

## Output
`production/model-team/` (partner replies, one file each, with the model, effort and the fingerprints of the files sent) and, for two sessions, `production/model-team/handoff/`.

## Gate / verdict
- The profile in use matches the agent files (`python tools/models.py check`)
- Every supervisor point is answered: fixed, or rejected with evidence
- Nothing restricted or internal was sent to an outside service

## Suggested next steps
- `/settings`
- `/validate-model`
- `/code-review`
