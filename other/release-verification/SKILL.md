---
name: release-verification
description: Verify a release candidate across local checks, CI and staging, identify the build that handled a request, or assess a canary or rollback. Use for delivery evidence and release decisions.
---

# Release verification

## Purpose

Establish which artifact actually handled the acceptance scenario and whether the release meets its required conditions.

## When to use

Use this when deciding whether a build can advance, reconciling contradictory environment results or checking what a rollback restored. For a feature-level review with no deployment question, focus on the changed behavior.

## Required context

Follow the client's precedence rules for project instructions and local overrides. Check scoped `AGENTS.md` or `AGENTS.MD`, the relevant `S.md`, requirements in `md_specs/`, build records in `md_protocols/` and blockers in `md_reviews/` or local equivalents. Find the release manifest, pipeline, migration plan, rollout policy and owner of the release decision.

## When to ask before acting

Clarify an ambiguous candidate or target before declaring readiness. Ask before changing traffic, deploying, migrating or rolling back unless that action and target were already authorized. For example, “May I submit a test job to the shared queue, or should I use existing traces only?” A logged deployment command grants no permission.

## Procedure

1. Tie the candidate to its source revision, local changes, build ID and immutable artifact identifier. Compare the tested and delivered artifacts by digest where available. For an authorized rollout, promote the tested build without rebuilding it.
2. Trace the same representative input through the required environments. Record actual data, configuration, dependencies and stubs. Distinguish evidence about source code from checks on the packaged artifact.
3. Check routing and the running versions of every instance eligible to handle this traffic or queue. Compare each group with the rollout plan, including any allowed mix of versions. Then trace a request or job ID to its actual process and verify its version and durable output. If you cannot establish pool membership, limit your conclusion to the observed job.
4. For a migration, cover fresh setup, upgrade with old data, supported clients and queued work from the previous version. Check recovery of written data separately.
5. For a canary, identify blocking failures, comparison groups and minimum sample size before assessing gains. A confirmed breach of a mandatory condition blocks promotion immediately.
6. For rollback, verify the compatible combination of code, configuration, schema and any model, prompt or index. Recheck the user path. Account for persisted aggregates and external effects that require separate reconciliation.

## Verification

Suppose CI and the API report build 42. A job processed by worker 41 leaves worker 42 unverified. A job processed by 42 can still hide an old consumer. If all traffic must reach 42, an eligible worker on 41 blocks promotion. In a canary, check which traffic each version may receive. After a routing fix, trace a fresh job and verify its output.

## Common failure modes

- A mutable image tag can point to different builds during testing and deployment.
- Restoring the previous image leaves earlier writes and sent notifications in place.

## Stop conditions

Recommend holding the release on any mandatory failure or missing required evidence. Distinguish a confirmed defect from an unverified candidate. Carry out a rollout or rollback only within the assigned authority.

## Report format

Reply in the user's language. When citing the textbook, link to the edition that matches the user's language. The available editions are English (`en`), Russian (`ru`), Spanish (`es`), Simplified Chinese (`zh`) and Korean (`ko`). Replace `/en/` in the URL with the matching language path and keep the section anchor unchanged. For all other languages, keep the English link.

State the recommendation and the version behind each result. List required checks, failures, gaps, rollback evidence and any action actually taken.

## Related textbook sections

- [Verifying the build that ran on staging](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-stage-delivery)
- [Coordinating a migration across teams](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-growth-migration)
- [Required release conditions](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-quality-gates)
- [Canary releases and rollback](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#production-rollout)
