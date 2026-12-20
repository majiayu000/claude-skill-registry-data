---
name: mnc-supply-chain
description: 'Secure dependencies and builds: lockfiles, vulnerability audit, SBOM with Syft, scanning with Grype, pinned actions and base images, and license checks. Use when adding dependencies, before a release, or when vetting a tool.'
---

# Supply chain

> Department: **Security** · Phase: `secure` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Every dependency is locked (lockfile committed) and comes from the official registry.
2. Audit: `osv-scanner scan -r .` (or the ecosystem's audit command).
3. SBOM per release: `syft . -o spdx-json > sbom.spdx.json`; scan it: `grype sbom:sbom.spdx.json`.
4. Pin CI actions by commit SHA and container base images by digest.
5. Licenses: list them and flag any that conflict with the project's license.
6. New dependency? Ask: is it maintained, how many transitive dependencies does it add, can 20 lines of our own code replace it?
7. Record results in `.mnc/evidence/security.md`.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event security secure "supply chain checked"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
