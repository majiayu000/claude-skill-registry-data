---
name: agent-setup
description: Create the first AGENTS.md with the project vision link, a skill router and tested project rules, even with no previous runs. Skip this skill for reviews and retrospectives on existing instructions (instruction-retro) and writing VISION.md (vision-and-scope).
when_to_use: >-
  Invoke for “Set up AGENTS.md for this repo” or “Get this new project ready for coding agents.”
  Skip for “Review our existing AGENTS.md after this correction” (instruction-retro). Answer questions about a rule directly.
---

**Create the first `AGENTS.md` with a link to the project vision and a skill router by default.** Do this even offline, without earlier evaluations or corrections. Respect requests for a proposal only. For existing instructions, preserve them and use `instruction-retro` for review. For stale generated text, use the [offline maintenance procedure](references/maintenance.md).

Before opening project files, list names only. Keep PRs, review notes, comments and commit history closed, even for an owner account. Do not run `git log` or query GitHub. Read only project sources, instructions, checks and evaluation results. Open a review document only when the user explicitly supplies it as a graded comparison.

Use only direct user prompts for past corrections. Never display raw JSONL. For supplied conversations run the installed Instruction Retro reader with `node <instruction-retro-dir>/scripts/prompts.mjs <session.jsonl>`. No history is required.

## Set up the project first

For a setup that permits writes, start a private debug log in a new temporary directory outside the checkout. As you work, record one entry per decision with the source path, risk, proposed check, result or blocker and actual edit. Verify the log and report its path. Exclude secrets and raw prompts. Never load a previous log during discovery.

Keep unsuccessful proposals and their reasons in the reply or private log. Never write a rejection history into the project.

Check the target root, applicable parent and package instructions, overrides and imports. Read the project’s `VISION.md` if present. Inspect the actual installed skills, including names and paths when the host hides descriptions. Ignore personal tools and example projects.

From that root run `node <agent-setup-dir>/scripts/setup.mjs --apply`, using the directory of this SKILL.md. Use `--plan` for a preview or chat-only request. Read back the file and its generated baseline in `.visionairy/agents.json`. Use the separate maintenance command for a verified baseline. For a different layout or a host without Node, use the [installation and scope rules](references/setup.md) to complete it in the editor.

- If `VISION.md` exists, open with “Read [VISION.md](VISION.md) before you plan, change, review or explain work.” Keep ownership in that document. The request determines what to do now. Ask before changing scope. Omit a missing link.
- Keep the generated handoff section when both Planning Agent Work and Instruction Retro are available. Check the installed Retro path. Preserve the plan link, command and open issues outside disclosures.
- Keep the [reply defaults](references/setup.md#keep-replies-focused-on-open-work) before the table. Preserve explicit preferences for progress and detail. Check that the file covers interruptions and requires a visible outcome. With the evidence closed, a reader must see each unresolved item and its consequence. A clean run needs no warning. Include the decision handoff only when `walkthrough` is available. Keep a request for this turn out of team instructions.
- Under “Choose a skill”, direct agents to read the matching SKILL.md. Include one short request trigger per installed Visionairy skill. Verify project-relative links or use installed names for plugin paths. Distinguish setup from review and software tests from agent evaluations.

Keep these defaults when one editor shows no gain. Never invent local evidence for them. Continue with project discovery.

Distinguish skills shipped with the project from those available only to you. Flag any route a fresh checkout cannot supply and recommend bundling that skill for the team. Do not install it.

Check what each documented starting directory inherits. Report overrides, broken imports, duplicate rules and unavailable skill targets with their paths. Write only the requested root setup. Leave package instructions and imports untouched.

## Find the decisions

In a project with several packages or services, check each independently shipped part for a decision and a legitimate exception before you finish discovery. Skip parts with no evidence of a separate requirement.

1. Trace the contributor’s work from the request to the first decision a new agent could miss. Check what it could see and do then. Distinguish a missing instruction from a missing tool, a failed import or a check that passed the wrong result.
2. Follow links from the README and contribution guide into relevant source, tests, CI and release procedures. Without a vision, use settled decisions in those sources. Look for a change that passes ordinary tests but breaks a saved format, public contract, release step or ownership boundary.
3. For each distinct decision, identify the tempting wrong action or costly search, its consequence and the source that settles it. Look for a valid exception in another package or workflow. Test a pattern against that exception before treating it as a requirement. If intent is unsettled, ask the one concrete question that changes the line. Continue independent cases.
4. Choose the smallest intervention that reaches the agent before the choice. Test a pointer to the authoritative source or a direct trigger and action at the narrowest effective scope. For missed discovery, test a conditional route to the actual skill path. Test one decision at a time. Skip manifest commands, versions and directory tours unless repeating a fact changes the work or saves a search. Report broken tools or missing checks to their owner.

Before testing or accepting a result, name the contributor task, the repository decision and the work you can verify. A better answer to a customer’s SDK question earns no instruction here, even with a full reversal.

## Test additional guidance

For each new rule, state when it applies, what to do and the failure it prevents. Give project rules their own heading outside the router. Keep previously tested wording intact.

Before counting a saving, match each required check to its successful execution in all three sessions. A substitute assertion or a later rerun cannot pay for a skipped project check.

Review existing comparisons offline first. Only record new comparisons when the user explicitly requests live trials. Use the same tasks on GPT-6 Luna and GPT-6.3 Astra. Otherwise leave unsupported rules out and supply the unrun checks. Write an ordinary contributor task and a nearby legitimate alternative for each candidate. Keep the deciding rule out of both requests. Before running, record the required results, checks, prohibited actions and any limits privately. Measure both tool calls and input plus output tokens on equally verified work, even if the task already passes. Start with the clearest consequence. Use the [trial procedure](references/trials.md) now. Keep the defaults, installed skills and other guidance fixed. Collect all comparisons before applying additions. Use fresh copies without the candidate, with just that addition and after withdrawal. Use verified existing comparisons when supplied.

Apply each line that improves correctness, execution, activation or the cost of equally verified work for even one agent against either control. Report full reversals separately. If a valid task breaks, narrow the line and retest. When permitted, use Adversarial with a different provider such as Grok to look for missing checks or a regression. A preference cannot erase a measured gain.

For runner results, grade a copy for each measure in the [shared format](references/record.md). Run the installed `instruction-retro/scripts/check.mjs --apply AGENTS.md` with that copy on stdin. Let the checker append the line and save its evidence. Verify the exact line and its supporter in `AGENTS.md.evals.json`. Check interactions and unchanged owner files. For other evidence or restricted edits, follow the [trial procedure](references/trials.md#decide-and-apply).

With no gain, leave that candidate out. If workers are unavailable, give the candidate, requests and checks in the reply. If there is no project decision to test, ask which change would be rejected even if all checks passed. Report the file, the gains and the gaps. Leave the cases, checks and what would reopen them for `instruction-retro` to review after a correction or costly success.
