---
name: chains-recon
description: "Recon chains: asset surface, leaks, JS endpoints, when enough"
---

# chains-recon · Information-gathering question-chain (L4 source index)

## When to use

- Only a URL/IP in hand: fix recon priority and order (recon-asset-surface, recon-fingerprint)
- A pile of scan results and you are torn between scanning more and stopping to verify by hand (recon-when-enough)
- Hunting leak surfaces: backups/.git/.env/swagger/JS keys (recon-leak-hunting, recon-js-endpoints)
- Mining hidden parameters and unauthenticated endpoints (recon-param-mining)
- Technical surface exhausted: pivot to OSINT/the human attack surface (recon-osint)

## Iron rules

- The stop criterion is not "are there unscanned ports left" but "does what we already hold contain a lead that forms an attack hypothesis"; scan returns diminish sharply after the first round (refs/recon-when-enough.md)
- Scan the deterministic "exposed = critical" targets first (.git/.svn/.env/common backups/swagger) before broad directory brute force (refs/recon-leak-hunting.md)
- Switch dictionaries by stack (Java → WEB-INF, PHP → .php~, Node → .env/source maps); don't run one dictionary against everything (refs/recon-leak-hunting.md)
- Order manual verification by minimal cost: verify the one-request confirm/falsify hypotheses first; kill dead ends within minutes (refs/recon-when-enough.md)
- On a leak hit, snapshot the breadth first and then dig the highest-yield one; don't fall into the first hole (refs/recon-leak-hunting.md)

## refs/ file list

- `refs/recon-asset-surface.md` — external asset mapping and attack-surface determination
- `refs/recon-fingerprint.md` — choosing among and ordering subdomain/port/service fingerprints
- `refs/recon-js-endpoints.md` — extracting endpoint paths and secrets from JS/frontends
- `refs/recon-leak-hunting.md` — leak hunting: backups/.git/.env/swagger/JS keys
- `refs/recon-osint.md` — OSINT and the human attack surface
- `refs/recon-param-mining.md` — hidden parameters and unauthenticated endpoints
- `refs/recon-when-enough.md` — judging "is the info enough, when to act"

## Usage

Use this index to locate the file and the scenario section (`### scenario line`), then Read that file; when answering/deciding, follow the criteria and pivot rules inside. Workers have no Glob/Grep — Read the exact relative paths above directly.
