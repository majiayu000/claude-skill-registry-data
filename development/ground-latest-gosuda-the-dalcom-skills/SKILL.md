---
name: ground-latest
description: 'Use when starting or scaffolding a codebase or service, migrating, refactoring, or picking a language, framework, or dependency, or when the user asks for the latest version, an LTS version, or the modern way. Not for remote or irreversible changes.'
---

# Ground latest

Pin current stable or LTS versions across every language, runtime, framework, dependency, tool, and standard in a change with today's primary release, support-window, and exact-version advisory evidence. Local reversible edits only; zero recall-based pins.

## Procedure

1. Enumerate every stack, dependency, tool, and normative standard the change or its technical claims/examples touch, plus existing repo floors and exact pins (if no subject is named, ask one question and stop).
2. Query live primary sources today: (a) official release channel/changelog/registry + current API docs (never code against recalled APIs), (b) `https://endoflife.date/api/v1/products/<product>/` + vendor support records, and (c) project security advisories / GHSA / OSV / NVD at exact-version scope.
3. Select versions: floors are minimum bounds, not freezes—prefer latest stable LTS >= floor (else latest stable >= floor) unless project channel policy or a verified incompatibility overrides, documenting every kept or raised pin. Drop pre-release/deprecated packages for maintained stable replacements (or mark dropped-without-replacement); move archived projects with an endorsed successor to the successor while judging quiet/archived projects with no successor on exact-version advisories + adoption. Never pin a version hit by an unresolved critical advisory (upgrade to patched version or mark `blocked` with advisory ID and range).
4. Embed the dated grounding table (pinned version, stable/LTS, release date, EOS date, release/support/advisory URLs, pin/floor disposition, maintenance context, consulted API changes, dropped items, and blocked/unconfirmed sources) directly into the plan, ADR, or PR artifact.
