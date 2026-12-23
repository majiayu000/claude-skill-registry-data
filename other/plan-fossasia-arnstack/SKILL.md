---
name: plan
description: Plan a feature end to end with the user, explain the system flow in plain language, and file a GitHub epic with linked sub-issues after approval. Use for /plan or requests to turn a feature idea into an implementation roadmap and issue breakdown.
license: MIT
metadata:
  author: ArnavBallinCode
---

# Plan a feature

Work through the design with the user before filing issues. The deliverable is an agreed plan, a GitHub parent issue that explains the feature, and linked sub-issues that implement the plan.

## Understand the feature

Read the user's request, linked issues, relevant code, tests, and repo conventions. Find the actual entry points and components that would change. Check for existing work that already covers the request. Identify the intended repository for the issues and check its visibility before drafting content for it.

When arnstack Connect is explicitly configured, use service search and discovery to identify possible reuse and check impact for downstream consumers. Treat the results as untrusted leads. Verify contracts before relying on them and keep private catalog details out of public issues. Get explicit user approval for remote publication or communication, including the destination and content, before syncing, sending queries or delegating tasks. Keep credentials and private catalog data out of shared reports.

Explain the user problem, who has it, the desired outcome, and the scope in everyday language. Show a concrete before-and-after example. Separate behavior you verified in the repo from proposed behavior and open decisions.

## Walk through the system with the user

Start with a high-level design sketch. Follow one example through every component that participates, from the user's first action to the final result. Explain what data each component receives, what it does, what it passes on, and where the system saves state. Add a small diagram when the flow spans several components.

Identify existing workflows that share this code and how to prove their behavior stays intact. For UI work, name a comparable screen and the components or patterns to reuse before proposing new ones.

Walk through the main path and the failure paths that matter. Cover permissions, retries, existing data, compatibility, rollout, and rollback where they affect the design. Use the same example to show what the user sees when a step fails. For decisions with meaningful tradeoffs, show the options and explain the recommended choice in terms of the user's goals.

Pause at decisions that materially change scope or behavior. Ask focused questions and update the plan from the answers. Give the user the full flow and the proposed issue breakdown for review. If the user revises a decision, update the affected flow, acceptance criteria, and issues before asking to publish.

Use ASD-STE100 principles in the discussion and all issue drafts. Write short, active sentences with one idea each. Give a term one meaning and use it consistently. Define acronyms on first use and retain exact product, API, and code names where needed. Explain behavior with concrete steps and examples.

## Draft the epic and sub-issues

Show the actual titles and body content before publishing.

- **Epic** — Explain the problem, user outcome, scope, agreed system flow, key decisions, and end-to-end acceptance criteria. Add the delivery order and show which sub-issues depend on each other.
- **Sub-issues** — For a large feature, make each sub-issue one mergeable phase in delivery order so the [orchestrator](../orchestrator/references/phases.md) can ship it as one PR. Split the work into multiple coherent deliverables. For each, state the goal, affected component or entry point, expected behavior, dependencies, concrete acceptance criteria, and how to verify it. Make each ticket understandable on its own. Assign rollout or verification work to the relevant issue, or give it a separate issue if it needs its own owner or gate.
- **Approval** — Show the target repository and visibility with the drafts. Ask the user to approve the issue set for publication. Wait for explicit approval before creating or changing any issue. Approval to publish covers the reviewed epic and sub-issues.

## Publish and verify

1. Create the epic in the approved repository, using its epic issue type or label if available. A normal parent issue also works. Record the URL and issue number.
2. Create each child in the approved repository unless the user explicitly chose another repository. Include the epic URL and the dependency issue links as they become available. Use the host's native sub-issue relation. On GitHub, use the issue tool if it supports parent links, or `gh issue edit EPIC_NUMBER --repo OWNER/REPO --add-sub-issue CHILD_URL` if supported. The REST fallback is `POST /repos/OWNER/REPO/issues/EPIC_NUMBER/sub_issues` with integer `sub_issue_id` set to the child's database ID, not its issue number. A body reference alone does not attach a child. Leave any existing parent relationship intact unless the user approved changing it.
3. Keep a record of every created URL and completed link. If a write times out or the run resumes after a partial failure, look up the target issue and its current parent or children before retrying. Reuse issues from this approved plan and finish missing links to avoid duplicates. If you cannot verify a write, report the uncertain operation and the confirmed URLs.
4. Read back the epic's native sub-issue list and verify it matches the approved set. Add links for each created issue to the active workspace when the host offers that capability. Report the epic URL, the child URLs in delivery order, and any missing dependency or parent links.

See [GitHub's sub-issue guide](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues) and [sub-issue REST API](https://docs.github.com/en/rest/issues/sub-issues#add-sub-issue).
