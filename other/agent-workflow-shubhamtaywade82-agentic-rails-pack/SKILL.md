---
name: agent-workflow
description: Use for any non-trivial change in this repository when an agent must discover applicable skills, manage context, select patterns, implement incrementally, test, review, simplify, and verify the result.
license: MIT
---

# Agent Workflow

## Purpose

Provide the repository-local execution contract for agent-assisted Ruby/Rails engineering. This skill adapts the external Agent Skills workflow to this repository's skill, pattern, evaluation, and validation system.

## Activate when

- starting a non-trivial task
- multiple repository skills may apply
- a design pattern or abstraction is being considered
- a cross-file change is planned
- an agent is reviewing or modifying another agent's work
- benchmark/evaluation infrastructure is changing
- configuring or selecting MCP servers used by a coding agent to inspect, test, query, or debug a Ruby/Rails project

## MCP tool-use preflight

When a task may use an external MCP server to inspect, test, query, execute, debug, or mutate a Ruby/Rails application, treat each tool invocation as a gated operation:

1. Identify the exact MCP client registration key and requested tool name. Do not infer safety from a server name, tool name, description, or MCP annotation.
2. Review the registration command/URL, arguments, working directory, environment inheritance, configured headers, and the server's trust/source before starting or contacting it.
3. Classify the exact `server_key.tool_name` in `mcp/permissions.yml`. Unknown tools, production, production access, and credential export are denied.
4. Select the narrowest profile (`inspect`, `test`, `debug`, `console`, `maintenance`, or the companion profiles `database_admin`, `browser_automation`, `version_control`, `external_context` — see `mcp/permissions.yml`) and the actual target environment. Never relabel production to bypass the production gate.
5. Run `bin/mcp-preflight` with `--probe` only after reviewing and explicitly accepting the registration's startup/network behavior. It performs protocol discovery and `tools/list`; it never calls the requested tool.
6. Interpret `allowed`, `approval_required`, `denied`, and `unavailable` distinctly. A healthy server with a missing tool is not available for the requested operation.
7. For `approval_required`, obtain specific user approval and rely on the MCP host to enforce it at the actual `tools/call` boundary. The local policy is advisory unless enforced by the host.
8. Use `--isolated` only when the operator has independently verified disposable process/database state, filesystem boundaries, credentials, and network egress. The flag is an attestation, not an isolation detector.

Do not retry a denied or unavailable operation using a broader profile, different environment label, or weaker transport controls. Load [the MCP governance reference](references/mcp-governance-and-preflight.md) for the command contract, report states, protocol support, and security limitations.

## Repository inspection

Before implementation, inspect:

- `skill-manifest.yml`
- relevant `skills/*/SKILL.md`
- relevant `patterns/*`
- `.ruby-version` / `.tool-versions`, `Gemfile.lock`, and `config/application.rb` (`load_defaults`)
- test runner (`test/` vs `spec/`, `.rspec`, Minitest vs RSpec)
- `.ai-kit/` presence (yield planning/spec lifecycle to `agentic-sdlc-kit` when present)
- tests, linters, security scanners (`rubocop`, `brakeman`, `bundler-audit`), and validators
- benchmark/evaluation contracts when evaluation infrastructure is involved

## Workflow

```text
discover
  -> inspect
  -> clarify assumptions/conflicts
  -> choose smallest design
  -> implement incrementally
  -> test
  -> review
  -> simplify
  -> verify
```

Do not skip discovery merely because the requested change appears obvious.

## Skill selection

Select the smallest set of skills that covers the task.

Always consider:

- `ruby-clean-code`
- `ruby-tdd-refactoring`
- `stack-minimality`

`stack-minimality` is a cross-cutting modifier, not the owner of the business or framework contract. The focused domain skill remains Primary.

Add focused skills for the actual behavior. For cross-layer Rails changes, include `rails-architecture` and the relevant Rails boundary skill.

Patterns are optional. Select a pattern only when repository evidence or task requirements justify it.

## Routing quality

- Treat activation triggers as signals, not automatic routing verdicts.
- Select a **Primary skill** that owns the dominant engineering boundary.
- Add **Secondary skills** for dependent constraints or additional execution boundaries.
- Do not choose a skill only because a trigger token appears.
- Inspect the repository and consult router/ROUTING.md before resolving overlapping ownership.
- Use router/ROUTING_CASES.yml as adversarial routing guidance for high-risk boundary overlaps. This is the repository's routing quality contract.
- Do not create a new skill merely because a task crosses two existing boundaries.

## Pattern-selection rule

Use this evidence order:

1. explicit task requirement
2. existing repository pattern
3. framework/runtime constraint
4. focused skill guidance
5. repository pattern catalog
6. generic design preference

If the direct implementation is simpler and satisfies the contract, prefer the direct implementation.

## Pre-activation fact gate

Before implementation, classify each task-critical fact as `observed`, `derived`, `inferred`, or `unknown`. Implementation is blocked while any task-critical fact is `inferred` or `unknown`. Load `references/fact-gate.md` for the classes, the manifest format, and the gate rule.

## Implementation loop

When the work is not yet decided or is larger than one session, plan first with the planning layer: `planning-interview` to settle decisions, `planning-spec` to write them up, `planning-tickets` to slice them, and `planning-wayfinder` for multi-session efforts, all through `planning-tracker`. Take one ticket per session.

When a spec, ticket, or agreed plan exists:

1. Agree the test seams (see `ruby-tdd-refactoring`), then work test-first in vertical slices at those seams.
2. Run the single test file after each slice using the detected runner (`agentic-rails-pack#commands.test_minitest` for Minitest or `agentic-rails-pack#commands.test` for RSpec) and run configured linters/security checks (`agentic-rails-pack#commands.lint`, `agentic-rails-pack#commands.security`, `agentic-rails-pack#commands.audit`) regularly.
3. Run the full suite once at the end, not after every slice.
4. Review the diff with `change-review` against the repository's standards and the originating spec before committing.

## Change discipline

- Keep each slice independently verifiable.
- Do not mix unrelated cleanup with feature work.
- Do not create generic Manager/Processor/Service abstractions without a concrete responsibility.
- Keep public interfaces explicit.
- Preserve compatibility unless intentionally changing it.

## Review

Review the implementation across:

- correctness
- readability/simplicity
- architecture
- security
- performance
- scope

Then ask whether every abstraction earns its complexity.

For a diff that is ready to hand off, run `change-review`: it reports repository standards and spec fidelity as two separate axes. Add `stack-minimality-review` when the question is only whether the change can be smaller.

## Reference example

A minimal task-routing decision that mirrors the workflow contract: classify, inspect, then select the smallest covering skill set.

```ruby
# Sketch of the routing decision an agent makes before editing files.
CANDIDATES = {
  "add password reset to a Rails controller" => %w[rails-authentication rails-security rails-test-engineering],
  "extract a service object from a controller" => %w[ruby-service-objects ruby-poro ruby-clean-code],
  "fix a flaky system test" => %w[rails-test-engineering ruby-tdd-refactoring]
}

def select_skills(task)
  CANDIDATES.fetch(task).then { |all| all.take(2) } # smallest covering set
end

task = "fix a flaky system test"
selected = select_skills(task)
raise "primary missing" unless selected.first == "rails-test-engineering"
puts "task: #{task}"
puts "selected: #{selected.join(', ')}"
```

## Agent review checklist

- [ ] applicable skills discovered
- [ ] repository inspected before implementation
- [ ] ambiguity resolved
- [ ] smallest justified pattern selected
- [ ] stack-minimality applied without weakening required guarantees
- [ ] test seams agreed before test-first work
- [ ] focused tests run
- [ ] diff reviewed on both standards and spec axes
- [ ] validators/CI-equivalent checks run
- [ ] final diff reviewed
- [ ] unrun checks disclosed

## Verification

Run:

1. focused tests
2. applicable repository validators
3. affected broader tests/CI-equivalent checks
4. final diff inspection

In a consuming Ruby/Rails project, `ruby bin/verify-change --base <base-ref> --strict` runs RuboCop, tests, Brakeman, bundler-audit, and `zeitwerk:check` as applicable and reports each check's status; report `overall.status`, and treat `incomplete` as not verified. See `docs/VERIFY_CHANGE.md`.

If a check cannot be run, state that instead of inferring success.

## References

Load only when needed; each reference is one level deep.

| Load when | Reference | Covers |
|---|---|---|
| a change depends on repository facts before implementation | [references/fact-gate.md](references/fact-gate.md) | Fact classes, manifest format, and the blocking rule |
| a run may change files outside the working tree, use credentials, run side-effecting commands, or spend a budget | [references/execution-control.md](references/execution-control.md) | Approval, credentials, checkpoints, undo, budgets, and provenance |
| configuring MCP developer tools for Ruby/Rails structure, tests, database inspection, console access, debugging, or gem management | [references/ruby-rails-mcp-tools.md](references/ruby-rails-mcp-tools.md) | Server selection, install scope, transports, setup, composition, permission boundaries, the companion ecosystem (rails-ai-context, coatepec, hitch-rails, Postgres MCP Pro, Playwright MCP, GitHub MCP, Sentry MCP, Context7, etc.), and the recommended agent-native stack |
| assigning tool capabilities, selecting permission profiles, or checking MCP server/tool availability before use | [references/mcp-governance-and-preflight.md](references/mcp-governance-and-preflight.md) | Fail-closed tool classification, profiles (inspect, test, debug, console, maintenance, database_admin, browser_automation, version_control, external_context), protocol discovery, health results, and consent boundaries |

## Source foundation

This repository-local workflow is based on the external Agent Skills methodology, adapted to the Ruby/Rails skill library and its existing validation/evaluation architecture. It is workflow guidance rather than source-book content.

The implementation loop (test-first at agreed seams, focused tests per slice, one full-suite run, review before commit) is adapted from the `implement` skill in https://github.com/mattpocock/skills (MIT License, Copyright (c) 2026 Matt Pocock).

### Rails AI Alignment & Official Primary Sources

For Ruby on Rails tasks, align workflow and token budget with [Rails and AI](https://rubyonrails.org/ai):

- **Convention Over Configuration:** Follow standard Rails directory and naming conventions (`app/*`, `config/routes.rb`) before introducing extra abstractions; run verification through the pack-owned commands (`agentic-rails-pack#commands`).
- **Token Efficiency:** Prefer concise, idiomatic Ruby/Rails and bounded code-intelligence queries over broad file dumps — e.g. `rfe_get_source` (rails-flow-explorer) or `ask-rails-harness-mcp`'s `schema_graph` / `read_model`, all catalogued in `references/ruby-rails-mcp-tools.md`.
- **Official Primary References:** Verify framework behavior against [Rails Guides](https://guides.rubyonrails.org/), [Rails API](https://api.rubyonrails.org/), and the official [Rails Reference Apps](https://rubyonrails.org/docs/reference-apps) (Campfire, Writebook, Fizzy).
