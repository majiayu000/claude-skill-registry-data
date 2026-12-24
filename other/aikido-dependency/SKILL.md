---
name: aikido-dependency
description: Triage an Aikido email about a vulnerable dependency in the repository. Use for any alert from hello@aikido.dev that names a package and a severity.
---

# Aikido dependency finding

The repository's own protocol is the runbook your instructions name. Read it first: the plan you
write follows it.

1. From the email take the package, the severity and the issue ID in its `app.aikido.dev/issues/`
   link. The email names no CVE and no version, so those come from the steps below.
2. Call `locked_copies` for the package. It lists every copy, checked against OSV.dev, with the
   floor that clears each one. No floor on a vulnerable copy means no release clears every advisory,
   so the plan says so instead of naming a version. No rows means `already_fixed` with the signal
   `package absent`.
3. Read the package's own advisories, whatever OSV listed: `list_repository_security_advisories` on
   its source repository (grpcio's is grpc/grpc), with `state` `published`, `sort` `published` and
   `direction` `desc`. OSV and GitHub's global list can both lack one the maintainer published. A
   copy inside an affected range is `vulnerable` even where `locked_copies` says not, with the GHSA
   ID on its line, and its floor is the version that clears both lists. When you could not read the
   whole list, say so in Confirmed Facts: no repository found, the call failed, or it returned 30,
   the most one call gives.
4. Look for earlier work: `search_pull_requests` for the issue ID and for the package, and
   `git_history` for the package. A merged fix makes it `already_fixed` only if every copy is clear
   in both lists. An open pull request for it makes it `duplicate`.
5. The floors differ per major line, and the fix covers each line the repository locks. Read
   `/evidence/locked-copies.json` when you need an OSV advisory's detail.
6. Decide. Copy the signals from `/policy/complexity.toml` that fit: `one manifest`, `several
   lockfiles`, `transitive copies`, `two majors`, `major jump`. One transitive copy in one lockfile
   is L1; `transitive copies` means more than one. `affected` lists every file the fix changes:
   manifests, lockfiles, floor test, research note, attestation, and any version cutoff that holds
   the fix back. The plan names the exact versions and has a step for each runbook section that
   changes or checks the repository; code opens the pull request.
