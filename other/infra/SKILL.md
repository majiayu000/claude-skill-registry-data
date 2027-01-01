---
name: infra
description: Infrastructure automation with Terraform/Terragrunt. Dispatches to DevOps specialist
  agents for cloud-specific analysis.
when_to_use: 'Use for Terraform, OpenTofu or Terragrunt work: planning a change, reading a
  plan critically, validating, or documenting modules.'
argument-hint: --init | --plan | --apply | --destroy | --validate | --docs [--module <path>] [--all] [--environment <name>]
model: inherit
effort: medium
allowed-tools:
- Read(**/*)
- Glob(**/*)
- mcp__context7__*
- Grep(**/*)
- Edit(**/*)
- Bash(terraform fmt:*)
- Bash(terraform validate:*)
- Bash(terraform init:*)
- Bash(terraform plan:*)
- Bash(terraform version:*)
- Bash(tofu fmt:*)
- Bash(tofu validate:*)
- Bash(tofu init:*)
- Bash(tofu plan:*)
- Bash(tofu version:*)
- Bash(terragrunt dag graph:*)
- Bash(tflint:*)
- Bash(tfsec:*)
- Bash(trivy config:*)
- Bash(checkov:*)
- Bash(terraform-docs:*)
- Bash(op item list:*)
- Bash(bash "${CLAUDE_PLUGIN_ROOT}"/skills/infra/scripts/plan-summary.sh:*)
- Bash(git status:*)
- Bash(git diff:*)
- Bash(git check-ignore:*)
- Task(*)
- AskUserQuestion(*)
---

# /infra - Infrastructure Automation (Terraform, OpenTofu, Terragrunt)

Use `mcp__context7__resolve-library-id` and `mcp__context7__query-docs` for provider documentation, cloud API references and HashiCorp tools.

Steps: peek at the state, validate, plan, apply, document. The commands use `<tool>`: the detected binary, `terraform` or `tofu`, and `terragrunt run --` inside a Terragrunt unit. The `terragrunt run` commands, `--all` included, go through the user's permission mode.

## Arguments

| Pattern | Action |
|---------|--------|
| `--init` | Initialize providers and modules |
| `--plan` | Generate and review the execution plan |
| `--apply` | Apply the saved plan (never without one) |
| `--destroy` | Destroy infrastructure, always with confirmation |
| `--validate` | Format check, validate, tflint, security scan; corrects nothing |
| `--docs` | Generate documentation with terraform-docs |
| `--help` | Print this table |
| `--module <path>` | Target one module |
| `--all` | Every unit (Terragrunt `run --all`) |
| `--environment <name>` | Environment of `.infra.yml`; one with `require_approval` is always confirmed |
| `--auto-approve` | Skip the apply question; never for destroy |
| `--dry-run` | Show the commands without running them |

## Plan summary

The one way to read a plan file, from the directory the plan was made in. The `plan` command prints values too: its output goes to a private file (`terraform.md`, Plan, step 3), never to the conversation.

```bash
bash "${CLAUDE_PLUGIN_ROOT}"/skills/infra/scripts/plan-summary.sh <planfile> --tool <terraform|tofu|terragrunt> [--dir <directory of the plan>]
```

One line per change (resources, imports, moves, outputs, provider actions, and `drift`: what already changed outside the configuration), then totals: names and actions, never a value. Exit 0 no change, 2 changes, drift alone included, 3 at least one planned delete or replace, of an output too (a deletion seen as drift exits 2), 1 error: the plan failed or cannot be read, never "no change".

## Report

End with one list: tool, module, backend, counts of create, update, replace and delete, replacements, sensitive changes, scan results, next command.

## Module Reference

| Step | Read |
|------|------|
| Detection, init, plan, apply, docs | `terraform.md` |
| Terragrunt `--all` | `references/terragrunt.md` |
| Reading a plan | `references/plan-review.md` |
| Destroy | `references/destroy.md` |
| Secrets | `references/secrets.md` |
| Specialist dispatch | `agents.md` |
| Validation suite and safety guards | `validate.md` |

## Routing

`--help`: print the table above and stop. `--dry-run`: print the commands of the chosen steps, run none that plans, applies or writes, and stop.

1. Detection: `terraform.md`.
2. Dispatch: read `agents.md`, one message, one Agent call per row that applies, read-only. The main thread runs plan and apply itself.
3. `--validate`: `validate.md`. `--plan`, `--apply`, `--init`, `--docs`: `terraform.md`. `--destroy`: `references/destroy.md`.

## Writing in the repository

If the main thread may not write in this repository (kodflow-hooks refuses with [motif:root], or the session context says that code in a repository goes to a subagent, in whatever language), do not retry. Hand the exact text, the file names and the commands to the running subagent of the epic, or dispatch one (model sonnet, effort medium) with its own worktree. The text goes in the pull request of the change it explains; only a text with no change under way gets its own. Otherwise write directly, on a branch.
