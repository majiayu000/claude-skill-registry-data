---
name: chains-ad
description: "AD decision chains: Kerberos, delegation, ADCS, DCSync paths"
mcps: autopen, browser, context1337, pentest mcp
---

# chains-ad · AD-domain-penetration question-chain (L4 source index)

## When to use

- Just got a shell on a domain-joined host: fix the first collection round (ad-recon)
- Holding domain credentials: choose Kerberoast/AS-REP/delegation/ADCS routes (ad-kerberos, ad-constrained-delegation, ad-adcs)
- Harvest the local machine/credential stores (mimikatz/SAM/tickets) or password-spray (ad-cred-harvest, ad-password-spray)
- Torn between "straight to the DC" and "lateral credential harvesting first" (ad-direct-vs-lateral)
- Facing a Zerologon-style no-auth bug: assess applicability and risk (ad-noauth-cve)
- Endgame: DCSync/flags (ad-dcsync-flag); on constrained links, tune the operation tempo (ad-tunnel-friendly)

## Iron rules

- Intranet recon starts with zero-traffic local introspection (whoami/ipconfig/netstat/arp); answer the four questions — domain name, where the DC is, the segments, any domain credentials — before active scanning (refs/ad-recon.md)
- Prefer "querying the domain" over "scanning the network": net view /domain, SRV records to locate the DC — the domain is a ready-made asset inventory (refs/ad-recon.md)
- Before Kerberoasting, filter SPNs offline (drop machine accounts/krbtgt, prefer service accounts); blind roasting hands the SOC a complete attack picture (refs/ad-kerberos.md)
- Verify three preconditions before putting credentials to work: clock skew ≤5 min, kinit works, LDAP SPN read works (refs/ad-kerberos.md)
- Offline cracking isn't the only monetization: if roasting is blocked, pivot to AS-REP/delegation chains/ADCS/password spraying (refs/ad-kerberos.md)

## refs/ file list

- `refs/ad-adcs.md` — ADCS ESC certificate-attack routing
- `refs/ad-constrained-delegation.md` — delegation abuse: constrained/unconstrained/RBCD to domain admin
- `refs/ad-cred-harvest.md` — credential harvesting: mimikatz/SAM/tickets
- `refs/ad-dcsync-flag.md` — DCSync and the flag endgame
- `refs/ad-direct-vs-lateral.md` — direct-to-DC vs lateral credential harvesting
- `refs/ad-kerberos.md` — Kerberos attacks: Kerberoast/AS-REP/delegation
- `refs/ad-noauth-cve.md` — applicability and risk of Zerologon/no-auth CVEs
- `refs/ad-password-spray.md` — weak passwords/spraying/reuse tempo
- `refs/ad-recon.md` — intranet mapping and host triage ordering
- `refs/ad-tunnel-friendly.md` — operation tempo and round-trip cost on constrained links

## Usage

Use this index to locate the file and the scenario section (`### scenario line`), then Read that file; when answering/deciding, follow the criteria and pivot rules inside. Workers have no Glob/Grep — Read the exact relative paths above directly.
