---
name: manage-research-portfolio
description: Optional coordination across multiple research projects. Use for a shared registry, data catalog, project templates, cross-project handoffs, and portfolio dashboards. For work inside one study, follow its own project plan. 适用于多项目统筹和共享看板。
---

# Coordinate several research projects

Use this extension when the task concerns relationships between projects. Each project owns its own research question, plan, evidence, review decisions and release boundaries. A single project works independently.

## Locate the change

Read the relevant overview, registry row and latest cross-project handoff. Follow existing paths. In a new portfolio, separate these areas by a short prefix.

| Area | Responsibility |
| --- | --- |
| `<slug>-overview/` | Team navigation, guidance, dashboard, template description and any separately reviewed public copy |
| `<slug>-project/` | Project registry in `README.md`, a copyable `_PROJECT_TEMPLATE/` and independent project folders |
| `<slug>-data/` | Shared data inventory, source governance and access boundaries |
| `<slug>-ai/` | Cross-project decisions, dependencies and dated handoffs |

For work in one project, use its own root, `AGENTS.md` and `5-plan/` or their existing equivalents. Use `$iterate-research-project` when available. Keep review notes and email receipts project-local. A portfolio update cannot approve a study or send a notification on its behalf.

## Operate the registry

- Register an agreed project with its question, owner, priority, status, next step, blocker, evidence link and last sync. Link the authoritative project plan and progress. Leave unknowns open.
- Keep early ideas in a parking list with a reason to revisit. Preserve retired projects with the stop reason, last evidence, possible replacement and reactivation condition. Exclude both from active counts.
- For a new project, adapt the local template to its actual goal and review points. Keep the paper survey under the paper area. Check existing paths before copying anything. See [portfolio structure](references/portfolio-system.md).
- Record discrepancies with evidence, affected projects, ownership, risk and next check. Use `_CHALLENGE_REGISTER.md` when useful. Avoid turning a narrow repair into a workspace-wide migration.

## Share only the relevant change

1. Verify the source record. Routine work stays with the study.
2. When a shared field changes, update the registry and affected [dashboard](references/portfolio-board.md) if present. A Markdown registry is sufficient on its own.
3. If another project is affected, explain the dependency, its consequence and what the team needs to decide. Link to safe evidence. Keep raw logs, private records, recipients and credentials outside team summaries.
4. Follow [public sharing](references/public-sharing.md) for any authorized release. Updating an internal board is separate from publication. Preserve existing Git policies and stage only explicit safe paths for a requested commit.
