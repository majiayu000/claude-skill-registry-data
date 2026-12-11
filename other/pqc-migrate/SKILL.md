---
name: pqc-migrate
description: Plan and apply a post-quantum cryptography (PQC) migration step by step. Enables hybrid X25519MLKEM768 TLS key exchange on nginx, Caddy, Node, Go, Python and Java, moves SSH to ML-KEM key exchange, and plans JWT, code-signing and certificate migration to ML-DSA with crypto-agility. Use after a pqc-inventory or pqc-tls-check, or when the user asks how to migrate to ML-KEM or ML-DSA, enable post-quantum TLS, or meet the NIST 2030 deadline.
---

# PQC migrate

Turn inventory findings into concrete changes, in the right order, and verify each one.

## Ground rules

- Ask before changing any file, config, or server. Show the exact diff or command first.
- Check versions before recommending a change: `openssl version`, `nginx -V`, `node -p process.versions.openssl`, `go version`, `java -version`, `ssh -V`. The right fix depends on them, and version support changes quickly, so confirm against the project's own release notes when unsure.
- Prefer hybrids (classical plus post-quantum) during the transition: a connection stays safe unless both halves are broken.
- Verify every TLS change with the `pqc-tls-check` skill, and every code change with the project's tests.

## Order of work

1. **Leaked private keys** from the inventory: rotate and purge now. Not a quantum issue, an urgent one.
2. **Legacy TLS**: disable TLS 1.0 and 1.1. Hybrids need TLS 1.3.
3. **TLS key exchange**: enable `X25519MLKEM768`. This is usually a library upgrade plus, sometimes, removing a pinned group list. See `references/stacks.md` for each stack.
4. **SSH**: confirm the hybrid key exchange is negotiated (OpenSSH 9.0+ defaults to a post-quantum hybrid). See `references/stacks.md`.
5. **Application key exchange and RSA encryption**: replace with ML-KEM through a library that implements FIPS 203, keeping a classical hybrid where the protocol allows.
6. **Signatures**: plan, do not rush. Make algorithms configurable (crypto-agility), shorten JWT lifetimes, and inventory what must stay trusted longest (firmware, code signing, roots of trust). Public CAs do not yet issue post-quantum certificates, so keep RSA or ECDSA certificates and track them.

## For each change

1. Name the finding it addresses (file and line, or host).
2. Show the proposed change and why.
3. After the user approves and it is applied, verify: rerun the inventory for code, or `pqc-tls-check` for an endpoint.
4. Record what remains classical and why, so the user has an honest status, not a green checkmark.

## References

- `references/stacks.md`: per-stack instructions for TLS, SSH, JWT, and libraries.

## What not to claim

Never describe the result as "quantum safe" after TLS alone: signatures, certificates, and stored keys are separate steps. Do not invent version numbers or flags: if unsure whether a version supports ML-KEM, say so and point to the release notes.
