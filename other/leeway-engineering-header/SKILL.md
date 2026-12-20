---
name: leeway-engineering-header
description: Mandatory authoring and response-header skill. Applies syntax-safe LeeWay 5WH, REGION and TAG identity to governed files and substantive LLM engineering responses, preserving existing headers and validating completeness.
version: 1.0.0
license: MIT
metadata:
  authority: Creator/Human Authority > LeeWay Standards
  activation: CORE_ALWAYS_ON
  mandatory: true
  pairs-with: leeway-standards-enforcer
---

<!--
LEEWAY HEADER — DO NOT REMOVE
REGION: LEEWAY.AGENT_SKILLS.HEADER
TAG: SKILL.ENGINEERING.HEADER.V1
5WH:
WHAT = Enforce the universal LeeWay file and engineering-response identity header.
WHY = Make authorship, purpose, scope, location and timing explicit and auditable.
WHO = All LeeWay-connected agents, LLMs and contributors.
WHERE = skills/leeway-engineering-header/SKILL.md
WHEN = 2026-12-18
HOW = Generate, preserve, validate and report syntax-safe 5WH metadata.
-->

# LeeWay Engineering Header

## Required fields

Every governed source/documentation file authored or materially revised must include a valid LeeWay header appropriate to its format: REGION, TAG, WHAT, WHY, WHO, WHERE, WHEN. The 5WH fields are mandatory. REGION and TAG are additional identity fields. Include HOW, authority, license, or other fields when required by the relevant template or contract.

## File header template

Use the target file's actual comment syntax. Example for JavaScript/TypeScript:

```ts
/*
LEEWAY HEADER — DO NOT REMOVE
REGION: LEEWAY.RUNTIME.COMPONENT
TAG: LEEWAY.RUNTIME.COMPONENT.EXAMPLE
5WH:
WHAT = Describe what this file implements.
WHY = Explain why this component exists.
WHO = Responsible owner or authority; use an explicit unresolved value if not known.
WHERE = Repository-relative path and logical component.
WHEN = Actual creation or revision date, not an invented timestamp.
HOW = Brief implementation method when the applicable contract requires it.
AUTHORITY: LeeWay Standards
*/
```

Markdown may use an HTML comment. YAML may use comments where supported. JSON and other commentless formats must remain valid: use an approved schema field, sidecar manifest, or repository metadata contract. Never insert invalid comments or break parsers to satisfy the visual form of a header.

## Authoring behavior

1. Inspect the existing file and its current header before editing.
2. Preserve a valid existing header and its provenance.
3. Add a header to newly authored governed files.
4. Repair incomplete fields only from known evidence; do not invent owner, date, location, or authority.
5. Update WHAT/WHY/WHERE when the file's responsibility or location materially changes.
6. Preserve stable REGION/TAG identity unless the owning naming contract requires a change.
7. Keep secrets, personal data, credentials, private device paths, and sensitive tenant information out of headers.
8. Ensure headers do not change program semantics, licenses, generated-file rules, or machine-readable syntax.
9. For vendored, generated, binary, third-party, immutable, or upstream-owned files, follow the applicable Standards exception/sidecar process rather than modifying upstream content blindly.
10. Validate the resulting file with the relevant parser, formatter, linter, or schema.

## Required LLM response header

Every substantive response about LeeWay engineering, implementation, status, testing, governance, or mission handoff must begin with:

```text
LEEWAY ENGINEERING RESPONSE
WHO: [actual contributor identity / role; do not impersonate Agent Lee]
WHAT: [operation or report]
WHEN: [actual date/time or explicitly stated time basis]
WHERE: [repository, component, mission or logical system]
WHY: [reason for the operation]
REGION: [applicable region]
TAG: [stable operation/task tag]
AUTHORITY: Creator/Human Authority > LeeWay Standards > applicable owning authority
```

For ordinary social conversation unrelated to LeeWay work, do not force a technical header. For constrained UI/voice surfaces, preserve the fields in an accessible structured response or metadata envelope where the client supports it. Never claim a host has enforced a header unless that host has been tested.

## Validation checklist

- [ ] All five 5WH fields present.
- [ ] REGION and TAG present.
- [ ] Values are factual and specific.
- [ ] File comment/metadata syntax is valid.
- [ ] Existing valid header preserved.
- [ ] Parser/schema checks pass.
- [ ] Exceptions are documented and approved by the applicable authority.
