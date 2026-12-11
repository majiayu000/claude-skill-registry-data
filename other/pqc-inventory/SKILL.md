---
name: pqc-inventory
description: Inventory quantum-vulnerable cryptography in a codebase for post-quantum (PQC) migration. Finds RSA, ECDSA, ECDH, X25519, Ed25519 and finite-field DH usage, JWT RS256/ES256/EdDSA, committed private keys and certificates, legacy TLS settings and pinned TLS groups, and classical crypto libraries, then ranks what to fix first. Use when the user asks for a crypto inventory, a cryptographic bill of materials (CBOM), post-quantum or NIST IR 8547 readiness, "where do we use RSA", or "are we quantum safe".
---

# PQC inventory

Find the public-key cryptography in a repository that quantum computers, or new mathematical attacks, would break, and turn it into a prioritized migration list. Symmetric crypto (AES, ChaCha20) and hashes (SHA-2, SHA-3) are not the target: they stay safe with 256-bit keys.

## Run the scanner

The scanner is offline and read-only: it never writes files, never runs other programs, and never opens a network connection. Private-key contents are never printed, only their location.

```bash
node "${CLAUDE_PLUGIN_ROOT}/skills/pqc-inventory/scripts/scan.mjs" <repo-dir>
```

Options: `--json` for machine-readable output, `--max N` to show more than 25 hits per rule, `--exclude <substring>` (repeatable) to skip paths such as fixtures, `--include-docs` to also scan Markdown and text prose for algorithm names (off by default, because docs mention algorithms without using them).

Requires Node 18 or later. It skips `node_modules`, `.git`, build output, and virtual environments.

## Read the results

Findings come sorted by severity:

- **high**: fix first.
  - `key-exchange`: ECDH, X25519, finite-field DH, RSA encryption or key transport. These protect data that an attacker can record today and decrypt later, so they are the urgent half of the migration.
  - `key-material` private key: a private key is committed to the repo. Treat it as exposed, rotate it, and remove it from history. This is a security problem today, quantum or not.
  - `tls-config` legacy TLS: TLS 1.0 or 1.1 enabled. Post-quantum hybrids exist only in TLS 1.3.
- **medium**:
  - `signature`: key generation and signing with RSA, ECDSA, or EdDSA, and JWT algorithms built on them.
  - `tls-config` pinned groups: the code or server config sets key-exchange groups explicitly without `X25519MLKEM768`, so the hybrid can never be negotiated even after a library upgrade.
- **low**: SSH public keys, certificates in the tree, and classical crypto libraries in dependency manifests. Review, do not panic.
- **info**: `post-quantum`: ML-KEM, ML-DSA, SLH-DSA, or the hybrid group already in use. Report these as progress.

The scanner is a pattern matcher. Before reporting, open the high and medium hits and confirm each one: drop test fixtures, vendored examples, and commented-out code, and say which hits you dropped and why. Look for crypto that patterns cannot see: wrapper libraries, KMS or HSM calls, cloud load balancer settings, and certificates issued outside the repo.

## Report

Produce a short inventory the user can act on:

1. A summary line: counts by severity, and whether anything is already post-quantum.
2. A table of confirmed findings: file and line, what it is, why it matters, and the next step.
3. A prioritized plan: key exchange and TLS first, leaked keys immediately, then signatures by how long they must stay trusted (firmware and code signing before short-lived tokens).
4. For live endpoints the user owns (from TLS configs, deploy files, or the user), offer to run the `pqc-tls-check` skill. Ask before contacting any host the user did not name.

If the user wants a cryptographic bill of materials, render the JSON output (`--json`) as a CycloneDX-style list of algorithm, location, purpose, and quantum status. Say that it is derived from a heuristic scan.

For how to fix each finding, use the `pqc-migrate` skill.

## Context to give the user

NIST IR 8547 (final, October 2026) deprecates quantum-vulnerable public-key algorithms after 2030 and disallows them after 2035. In December 2026 the NSA urged national security systems to move immediately, and Anthropic and OpenAI moved their own migrations to the first half of 2027. Present this as context for priority, not as alarm: nothing in this inventory is broken today unless a private key was leaked.
