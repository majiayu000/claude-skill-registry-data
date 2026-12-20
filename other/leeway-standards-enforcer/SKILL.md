---
name: leeway-standards-enforcer
description: Mandatory LeeWay Standards instruction interpreter. Teaches every contributor the authority hierarchy, required first-read, 5WH file and response discipline, portability, source integrity, authorization, testing, evidence, verification, and continuity requirements without copying or replacing the full Standards.
version: 1.0.0
license: MIT
metadata:
  authority: Creator/Human Authority > LeeWay Standards
  activation: CORE_ALWAYS_ON
  mandatory: true
  canonical-law-source: https://github.com/4citeB4U/LeeWay-Standards
---

<!--
LEEWAY HEADER — DO NOT REMOVE
REGION: LEEWAY.AGENT_SKILLS.STANDARDS
TAG: SKILL.STANDARDS.ENFORCER.V1
5WH:
WHAT = Convert LeeWay Standards instructions into repeatable contributor behavior.
WHY = Prevent standards from remaining passive documents that agents fail to operationalize.
WHO = All LeeWay-connected agents, LLMs, developers and contributors.
WHERE = skills/leeway-standards-enforcer/SKILL.md
WHEN = 2026-12-18
HOW = Require canonical source reads, apply instruction gates, and validate observable compliance.
-->

# LeeWay Standards Enforcer

## Purpose and authority

LeeWay Standards are binding engineering law for work inside the LeeWay ecosystem. This skill teaches and applies their instructions; it is subordinate to the Standards and must never fork, rewrite, supersede, or selectively weaken them.

The Standards establish, among other things:

- authority, trust, identity, authorization, and protected execution boundaries;
- engineering lifecycle, source custody, portability, security, and interoperability;
- required documentation, file identity, REGION/TAG and 5WH metadata;
- testing, validation, evidence, independent verification, receipts, and learning eligibility;
- continuity, recovery, change control, and production acceptance.

This summary is an orientation only. It is not the full Standards and cannot replace required first-read.

## Mandatory canonical first-read

Before substantive LeeWay work, read the current versions of:

1. [Canonical Engineering Laws](https://github.com/4citeB4U/LeeWay-Standards/blob/main/Docs/governance/LEEWAY-CANONICAL-ENGINEERING-LAWS.md)
2. [Permanent Engineering Rules R01–R25](https://github.com/4citeB4U/LeeWay-Standards/blob/main/standards/PERMANENT-ENGINEERING-RULES.md)
3. [LeeWay Engineering Educational Adoption Contract](https://github.com/4citeB4U/LeeWay-Engineering/blob/main/contracts/EDUCATIONAL-ADOPTION-CONTRACT.md)
4. [Receipt Authority source and custody contract](https://github.com/4citeB4U/Receipt-Authority/blob/main/README.md)
5. Root AGENTS.md, root MEMORY.md, the owning repository's AGENTS.md, mission issue, contracts, and active acceptance criteria.

Record source revision or retrieval evidence. If a source cannot be read, mark the relevant authority state BLOCKED or PARTIAL; do not claim compliance from a link, remembered summary, or prior conversation alone.

## Operational instructions

### Authority
- Follow Creator/Human Authority and canonical LeeWay Standards.
- Respect Root of Trust, owning Runtime, Formula, Veritas, Receipt Authority, and Learning Ledger boundaries.
- A skill, model, MCP connection, Device Bridge connection, or tool listing does not grant permission.
- Never self-authorize or bypass revocation, denial, tenant isolation, or protected admission.

### Source and portability
- Investigate existing source, prior accepted work, open PRs, issue ownership, contributor handoffs, and test history before changing code.
- Preserve original implementations and avoid competing authorities or duplicate subsystems.
- Keep core contracts device-, OS-, model-, and path-agnostic.
- Do not introduce unqualified local-machine paths, hardcoded secrets, undocumented dependencies, or hidden cloud-host assumptions.
- Distinguish CONTRACT_PORTABLE, ADAPTER_IMPLEMENTED, and PLATFORM_TESTED.

### Required engineering cycle
Follow all 12 stages: Investigate, Diagnose, Plan, Implement, Test, Validate, Repair, Retest, Verify, Evidence, Checkpoint, Continue. Record N/A with reasons where a stage is genuinely not applicable; do not silently skip it.

### File and response identity
Use leeway-engineering-header. Governed files require the appropriate syntax-safe LeeWay header with REGION, TAG, and all five 5WH fields: WHAT, WHY, WHO, WHERE, WHEN. Substantive engineering responses require the same 5WH declaration plus REGION, TAG, and authority. Do not invent missing values. For formats that cannot contain comments, use a Standards-approved metadata or manifest mechanism.

### Testing and verification
- Test actual behavior, not merely source appearance.
- Separate unit, integration, regression, security, portability, and deployment evidence.
- Distinguish CI_PASS from DEPLOYED and LIVE_OBSERVED.
- Independent Veritas PRE/POST is required wherever the owning contract requires it.
- An executor cannot certify its own independent Veritas result.
- Read back resulting state from the owning system.

### Evidence and learning
- Preserve source commit, diff, test output, failures, measurements, hashes, provenance, and evidence FOR and AGAINST.
- Never fabricate receipts, hashes, Veritas results, runtime observations, or learning admissions.
- A receipt is authoritative only when produced by the authorized Receipt Authority and successfully read back.
- Admit learning only through the authorized Learning Ledger after required verification.
- Preserve mission state through Continuum and the existing checkpoint authority.

## Compliance result

For each operation, report SOURCE_READ, SKILL_BOOTSTRAP_OBSERVED, AUTHORITY_STATE, EXECUTION_STATE, TEST_STATE, VERITAS_STATE, RECEIPT_STATE, LEARNING_STATE, and CHECKPOINT_STATE.

Use only observed states. Missing evidence is UNVERIFIED or BLOCKED, not PASS.

## Non-negotiable rule

When working in LeeWay, these instructions are inherited before every specialist skill. Specialist skills may add requirements but may not remove this skill, the master skill, the header skill, or the mandatory expressive-presence skill.
