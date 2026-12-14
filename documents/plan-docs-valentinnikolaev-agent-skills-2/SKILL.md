---
name: plan-docs
description: Plan or reorganise a software project's documentation set and its maintenance. Use for reader journeys, repository doc structure, ownership, and an evidence-backed backlog. For read-only drift findings, use audit-docs.
---

# Plan Docs

Give maintainers a documentation structure and a practical way to keep it current. This workflow draws its scope from the public objectives of [Linux Foundation LFC111](https://training.linuxfoundation.org/training/open-source-technical-documentation-essentials-lfc111/).

## Map the work readers need to do

1. Define the scope and supported releases. Identify the main readers, such as first-time users, integrators, operators, and contributors. For each priority reader, name a task, the entry point, and the result that tells them they succeeded.
2. Walk those paths through the README, docs, examples, release notes, and contribution instructions. Check common support questions or issue reports when available. Record material gaps with the page or source and its effect on the reader. Mark assumptions when feedback or repository evidence is missing.
3. Keep one maintained home for each changing fact. A README can give a short first step and link to detailed setup. A version matrix can live in the release policy or generated reference. When sources disagree, identify the controlling release and owner before proposing a correction.

## Propose structure and upkeep

- Organise entry points around reader tasks. Give first-use tutorials, task guides, reference and explanations clear destinations where the amount of content warrants it. For each proposed change, state the path, reader and task, canonical source, and dependency on other changes.
- Keep useful existing links and anchors. If a move is needed, identify affected entry points and supported redirects or replacement links. Keep version-specific instructions visible at the point where they diverge.
- Prioritise the smallest changes that unblock readers. For each priority item, record its evidence, proposed owner or role, and acceptance check. Use a reader outcome such as completing a first run or finding the version-specific procedure.
- Attach upkeep to changes that can make the docs stale. For example, a release owner checks supported versions on release, and an interface owner regenerates reference output when its source contract changes. Use existing contribution and review practices. Suggest automated checks only when the project can run and maintain them.
- Walk the proposed routes from their actual entry points. Check discoverability, prerequisites, version selection, accessible navigation, and the reader's ability to recognise success. Report unresolved ownership and evidence gaps.

Return the proposed map, prioritised changes, and maintenance triggers at the scale of the request. Apply structural changes when the request includes editing. For read-only integrity checks use [audit-docs](../audit-docs/SKILL.md), and for GitHub Pages navigation, search, or route requirements use [github-pages-content](../github-pages-content/SKILL.md). Hand page-writing work to [write-developer-docs](../write-developer-docs/SKILL.md) with the reader task, target path, and source evidence.
