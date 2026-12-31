---
name: github-mcp-server
description: "Use the complete bundled GitHub MCP Server repository and its 18 workflow guides for GitHub repository exploration, issues, pull requests, code review, releases, security alerts, and workflow triage."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# GitHub MCP Server complete upstream suite

This directory is a complete upstream GitHub MCP Server repository at commit `abadc771cdadacb4de16dc59dd8faf748ee82ab6`, not a rewritten guide. All upstream files keep their original contents; the only local additions are this root entry file and [UPSTREAM.md](UPSTREAM.md).

Read the upstream [README](README.md) for server installation, authentication, toolsets, and MCP client configuration. The official workflow skills live one level deeper under `pkg/skills/catalog/skills/<name>/SKILL.md`:

`account-and-team-context`, `codebase-exploration`, `copilot-task-delegation`, `discussion-participation`, `issue-authoring`, `issue-backlog-triage`, `label-scheme-management`, `notification-triage`, `project-planning`, `pull-request-authoring`, `pull-request-code-review`, `pull-request-review-feedback`, `release-preparation`, `repository-content-changes`, `repository-discovery`, `repository-health-review`, `security-alert-triage`, and `workflow-failure-triage`.

- Open the specific workflow skill for the task before acting; the upstream catalog directory is the source of truth.
- The upstream [agent plugin configuration](agent-plugin/mcp.json) shows one supported client wiring. The existing curated `github-mcp` guide remains the standalone connection guide in this library.
- License: MIT. See [LICENSE](LICENSE).

## Related skills

- `github-mcp` for the standalone connection and authentication guide.
- `graphify` for building a knowledge graph of a repository.
- `delivery-and-review-workflow` for review loops and delivery hygiene.
