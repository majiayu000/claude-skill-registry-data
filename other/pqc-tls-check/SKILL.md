---
name: pqc-tls-check
description: Test whether HTTPS and TLS endpoints use post-quantum key exchange. Checks each host for the hybrid X25519MLKEM768 group (ML-KEM), TLS 1.3, legacy TLS 1.0/1.1, and certificate key type and expiry, with a clear verdict per host. Use when the user asks "is my site quantum safe", "does my server support ML-KEM or post-quantum TLS", wants to check X25519MLKEM768, or wants to verify a PQC TLS upgrade worked.
---

# PQC TLS check

Check live endpoints for post-quantum key exchange. The check opens TLS handshakes only: it sends no HTTP request and no data, and uses Node's built-in `tls` module.

## Which hosts

Check only hosts the user named, or hosts you found in their own configuration and the user confirmed. Never scan ranges or hosts the user does not control or did not ask about.

## Run

```bash
node "${CLAUDE_PLUGIN_ROOT}/skills/pqc-tls-check/scripts/tls-check.mjs" example.com api.example.com:8443 https://example.org/path
```

Options: `--json` for machine-readable output, `--timeout ms` (default 8000).

Post-quantum probing needs Node built with OpenSSL 3.5 or later (Node 24 and later). On an older Node the script reports `UNKNOWN_PQ` and prints the equivalent `openssl s_client` command; with OpenSSL 3.5+ installed, you can run that command instead:

```bash
echo | openssl s_client -connect example.com:443 -groups X25519MLKEM768 2>&1 | grep -E "Negotiated TLS1.3 group|alert"
```

## How it decides

For each host it makes up to three handshakes:

1. A normal TLS 1.2+ handshake: protocol, cipher, default group, certificate.
2. A TLS 1.3 handshake that offers only `X25519MLKEM768`. If the server accepts it, it supports the post-quantum hybrid. This probe is what makes the verdict reliable.
3. A TLS 1.0/1.1 handshake, to see whether legacy versions are still accepted.

Verdicts:

- `PQ_READY`: the server accepts X25519MLKEM768. Key exchange is protected against record-now-decrypt-later.
- `CLASSICAL_ONLY`: TLS works but the hybrid is refused. Usually the server's TLS library is older than OpenSSL 3.5 or Go 1.24, or its group list is pinned. Point the user to the `pqc-migrate` skill.
- `LEGACY_ONLY`: only TLS 1.0/1.1 completes. Upgrade before anything else.
- `UNKNOWN_PQ`: this Node cannot test it; use the openssl command above.
- `UNREACHABLE` or `INVALID`: no handshake, or not a valid host.

Warnings are reported separately: legacy TLS still accepted, TLS 1.3 not negotiated, untrusted certificate. A site can be `PQ_READY` and still accept TLS 1.1; say both.

## Report

Give one line per host with the verdict, then the warnings, then the next step. Note that certificates are still RSA or ECDSA everywhere today: post-quantum certificates are not yet issued by public CAs, so a classical certificate is expected and is a later migration step, not a failure.

Behind a CDN or load balancer, the result describes the edge, not the origin server. Say so when the host looks fronted (for example, the user's DNS or deploy config points it at a CDN), and offer to check the origin if the user can reach it.
