---
name: help
description: Answer questions about empstack itself and which skill fits a job.
---

# empstack help

Read the file you route to before you quote it, and trust it when it disagrees with this map. Answer in the user's words, give the one command to type, and stop.

## How it runs

- A session-start note tells the agent which file to open: **grill** for a plan, a playbook for an unconfirmed bug, slow code or a refactor, **principle-attack-the-premise** for a fix that failed twice, and `empstack:empstack` for work across sessions, a PR or shipping, a long unattended run or other large work. Small, clear work opens none. `/empstack:empstack <task>` starts it by hand.
- That skill names the task's stage and its playbook: **Wayfind** (Wayfinder) when the work is too big for one session and the way is unclear, **Decide** (Prototype, Investigation, or `grill`) when what to build is still open, **Decompose** (Decomposition) when settled work is to be split into tickets, **Build** for a change to make, and **Ship** for a change to land. Each playbook ends by naming the next. The Playbooks section of [`empstack`](../empstack/SKILL.md) lists every playbook, each at `../empstack/playbooks/<title in kebab case>.md`; [`build.md`](../empstack/references/build.md) lists the principles and when each applies, each at `../principle-<title>/SKILL.md`.
- empstack has no planning mode. Asking for a plan runs [`grill`](../grill/SKILL.md); Decomposition then splits the settled work into tickets and publishes them without building them.
- The model's skill listing, the only skills the Skill tool takes, shows `empstack:empstack`, plus `help` and `diagram` for questions outside a task, `prompt-overlay` for the person's own find-and-replace rules over the system prompt and tool descriptions, and `adaptive-autocompact` for a size the person asks for in words. The entry skill reads the rest from `skills/<name>/SKILL.md` when a step needs them, and offers the ones that are a task of their own, such as `create-verification-skill` or `correct`.
- These start only when the user types them: `setup`, `language` (a hook also offers it when replies come back in English), the `te-*` commands, `recall`, `sharpen`, `no-prose` and `secret-masking`, which hides the files and values the person names from Claude.
- Before a task's first subagent the agent states its delegation plan in one sentence and spawns. With `subagent approval: on`, in a session that opened the `empstack` skill, the first spawn of each request opens a dialog: run as planned, move every spawn to Sonnet or Haiku, or refuse.

## Setup

1. `/plugin marketplace add jueyi6/empstack`, then `/plugin install empstack@empstack`.
2. `/empstack:setup` checks for Node 22.18+ and, for TokenEconomizer, Python 3.10+. It offers to install the stable Python when Python is missing, older than 3.10 or past end of life, then writes the switchboard with every switch at `auto`. Python applies to new sessions, the switchboard from the next spawn.
3. Optional, per repo: `/empstack:setup-tracker` records where issues and domain docs live. The Wayfinder and Decomposition playbooks need it and run it themselves when it is missing.

## Switches

The switchboard, `~/.claude/empstack/switches.md`, holds the delegation settings and one switch per place where empstack starts subagents. A switch is `auto` (the AI that starts the subagent picks model and effort per call), `inherit` (the agent type's default model), or a pin such as `bug-fix: sonnet high`.

- Every setting, value and line, explained for a new user: [`/empstack:setup`](../setup/SKILL.md), under its "Ask" headings, "Write the switchboard" and "Offer the autocompact tour".
- How the agent applies them (the `Switch:` line, pins, `inherit`, nested subagents): [`subagents.md`](../empstack/references/subagents.md).
- `mcp idle` and `mcp idle keep`, which stop the Claude desktop app's local MCP servers when idle: [`mcp-proxy/README.md`](../../mcp-proxy/README.md).

Change the file by hand, rerun `/empstack:setup`, or change a row in the empstack sidebar's Switches block: press a value to set it; press a model, effort or size to open its lists, whose `type a value…` takes any other.

To cut cost, set `mode: solo` to start subagents only when asked, or pin a switch to a cheaper value, such as `swarm workers: sonnet high`.

## Pick a skill

The default answer is `/empstack:empstack`. Name another skill only when the user wants more or less than the playbook gives.

| The user wants to | Skill |
|---|---|
| Do any non-trivial task with rigor | [`/empstack:empstack`](../empstack/SKILL.md) |
| Get a prompt rewritten deeper, not bigger, before sending it. It returns only the prompt | [`/empstack:sharpen`](../sharpen/SKILL.md) |
| Learn the expert words for what they're building, borrowed ones included, and get their description rewritten with them | [`/empstack:reframe`](../reframe/SKILL.md) |
| Know how code works now, or where new code should live | [`/empstack:how`](../how/SKILL.md) |
| Know why code is shaped this way, or where a number came from | [`/empstack:why`](../why/SKILL.md) |
| Understand a change or subsystem, explained plainly | [`/empstack:teach`](../teach/SKILL.md) |
| Draw a flow, structure or plan as a color picture | [`/empstack:diagram`](../diagram/SKILL.md) |
| Keep a file, password or key out of Claude's sight | [`/empstack:secret-masking`](../secret-masking/SKILL.md) `<what to hide>` |
| Catch up on their own recent work on a topic | [`/empstack:recall`](../recall/SKILL.md) |
| Prove a change safe for readers no test covers: stored data, another process or language, a library's behavior, timing | [`/empstack:blast-radius`](../blast-radius/SKILL.md) |
| Settle types and module shape before code that crosses a function boundary | [`/empstack:architect`](../architect/SKILL.md) |
| Get several attempts at one brief, merged into the best one | [`/empstack:arena`](../arena/SKILL.md) |
| Have several reviewers try to break a diff | [`/empstack:interrogate`](../interrogate/SKILL.md) |
| Apply TypeScript rules to `.ts` or `.tsx` work | [`/empstack:typescript-best-practices`](../typescript-best-practices/SKILL.md) |
| Strip comments before review, using a reviewer that didn't write them | [`/empstack:no-comments`](../no-comments/SKILL.md) |
| Clean AI tells out of prose | [`/empstack:unslop`](../unslop/SKILL.md) |
| Write docs, an RFC, a README, a PR description, a commit message, or prose agents read to a standard | [`/empstack:technical-writing`](../technical-writing/SKILL.md) |
| Give agents a scripted way to drive the app and prove behavior | [`/empstack:create-verification-skill`](../create-verification-skill/SKILL.md) |
| Bring a verification skill and its feature map back in line with the app | [`/empstack:maintain-verification-skill`](../maintain-verification-skill/SKILL.md) |
| Formally verify a race, invariant, or other property that tests rarely reach | [`/empstack:create-formal-verification-skill`](../create-formal-verification-skill/SKILL.md) |
| Bring a formal verification back in line after its code changed, and learn whether a failure is drift or a bug | [`/empstack:maintain-formal-verification-skill`](../maintain-formal-verification-skill/SKILL.md) |
| Show a TLA+ model or a Lean 4 proof as Mermaid charts, with the shortest path to each rule break or unproven gap | [`/empstack:statechart`](../statechart/SKILL.md) |
| Vet a performance number before reporting or acting on it | [`/empstack:benchmark-checklist`](../benchmark-checklist/SKILL.md) |
| Run a large or cross-cutting change, or one to review after stepping away | [`/empstack:figure-it-out`](../figure-it-out/SKILL.md) |
| Keep a decision log during a run, and review it afterward | [`/empstack:show-me-your-work`](../show-me-your-work/SKILL.md) |
| Turn their own working habits into a short every-session rules file and a personal mode skill | [`/empstack:automate-me`](../automate-me/SKILL.md) |
| Turn what a finished task taught into skill edits | [`/empstack:reflect`](../reflect/SKILL.md) |
| Stop agents from repeating the same mistakes in this repo | [`/empstack:correct`](../correct/SKILL.md) |
| Audit agent-facing docs, rules and skills: turn enforceable rules into checks and prune the rest | [`/empstack:no-prose`](../no-prose/SKILL.md) |
| Decide what to build by being interviewed, one round of questions at a time | The Decide stage: [`/empstack:grill`](../grill/SKILL.md) |
| Plan work too big for one session as a map of decision tickets, resolved one per session | The Wayfind stage: the [Wayfinder](../empstack/playbooks/wayfinder.md) playbook |
| Split agreed work into tickets with blocking edges, with a spec first when someone else builds it | The Decompose stage: the [Decomposition](../empstack/playbooks/decomposition.md) playbook |
| Make their own subagent type and give it a model switch and an autocompact size | The Build stage: the [Authoring a skill or agent](../empstack/playbooks/authoring-a-skill-or-agent.md) playbook |
| Tell empstack where this repo's issues and domain docs live | [`/empstack:setup-tracker`](../setup-tracker/SKILL.md) |
| Keep a glossary and ADRs | [`/empstack:domain-modeling`](../domain-modeling/SKILL.md) |
| Research outside sources into a cited file | [`/empstack:research`](../research/SKILL.md) |
| See or pin the model each subagent runs on, choose how much gets delegated, or check Python and Node | [`/empstack:setup`](../setup/SKILL.md) |
| Have replies that come out in English instead of their language sent back to be rewritten, or turn that off | [`/empstack:language`](../language/SKILL.md) |
| See what TokenEconomizer learned and did in this repo | [`/empstack:te-status`](../te-status/SKILL.md) |
| Turn a TokenEconomizer mechanism on or off, or tune it | [`/empstack:te-config`](../te-config/SKILL.md) |
| See the tools left out of this repo, or give one back | [`/empstack:te-toolprune`](../te-toolprune/SKILL.md) |
| See or forget the repo facts injected at session start | [`/empstack:te-microskills`](../te-microskills/SKILL.md) |
| List or merge the repos TokenEconomizer keeps state for | [`/empstack:te-repos`](../te-repos/SKILL.md) |

A skill folder next to this one that the table lacks: route by its frontmatter description.

Close calls:

- `/empstack:how` explains what the code does, `/empstack:why` the reasons. `/empstack:teach` runs one or both and explains the result plainly.
- `/empstack:arena` gives every worker the same brief and merges the best parts. For parallel workers over slices of a job, ask in words: their rules are under Parallel workers in [`subagents.md`](../empstack/references/subagents.md).
- `/empstack:interrogate` reviews the diff. `/empstack:blast-radius` proves the change safe for readers outside the diff that no test covers.
- `/empstack:recall` rebuilds context across recent sessions, or resumes one prior chat. Claude Code's `/recap` sums up only this session, in one line.
- The Wayfinder playbook finds the way when the work is too big and unclear for one session and ends in decisions. `/empstack:figure-it-out` executes a large change whose way is known. The Decomposition playbook splits it into tickets.
- `/empstack:correct` starts from mistakes agents keep making and encodes fixes. `/empstack:no-prose` audits a whole repo's docs, rules and skills top-down, and on request deletes prose that fails blinded ablation. **technical-writing** holds the same sorting for the prose a task writes.

## More

- [Prompting](references/prompting.md): how to word a request.
- [Recipes](references/recipes.md): common jobs end to end.

## When something looks wrong

| Symptom | Cause and fix |
|---|---|
| The agent did not open empstack | The task needed none of the procedures the session-start note lists, or the plugin is disabled. Type `/empstack:empstack <task>` to use it anyway. Check `/plugin`. |
| A skill name is "not found" by the agent | Expected for a skill outside the listing (How it runs). The agent reads `skills/<name>/SKILL.md` instead. |
| A pinned model had no effect | The brief had no `Switch:` line or named another switch, so `default` applied. A pin reaches spawns after the change, not running ones. |
| A model line in `~/.claude/rules/` had no effect | That old models file is retired; only the switchboard is read. Run `/empstack:setup` to move over. |
| A dialog asked before the agent spawned agents | That is `subagent approval: on`. It asks once per request; set `subagent approval: off` to stop it. |
| A subagent said it may not start agents | That is `nested subagents`. By default only an autopilot PR owner may. |
| A desktop app MCP server answers its first call slowly | That is `mcp idle`: the server had stopped after its idle time and starts again on the call. Add it to `mcp idle keep`, or raise the time. |
| The empstack sidebar shows a value in red with "(unreadable)" | That switchboard line does not read; the value after the arrow is the one in effect. Fix the line. |
