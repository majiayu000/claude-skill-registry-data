---
name: chains-app
description: "App reversing chains: unpack, Frida, protocol crypto, mini-programs"
mcps: autopen, pentest mcp, context1337
---

# chains-app · App-client question-chain (L4 source index)

## When to use

- An unfamiliar APK/IPA in hand: fix static recon order and the entry point (app-apk-recon, app-frida)
- Suspect packing: identify the packer/vendor and choose an unpacking route (app-unpack)
- Need to hook crypto/checksum logic: pick the hook layer (Java vs native) (app-frida, app-proto-crypto)
- C/S architecture with un-capturable traffic or unreadable protocol (app-cs-capture, app-proto-crypto)
- Hunting client-side local storage/hardcoded keys (app-local-secrets)
- The target is a mini-program/H5/mobile API surface (app-miniapp)

## Iron rules

- Build the map with static recon first (Manifest, language stack, signature .so files under lib) and only then decide what to hook; don't start with frida-trace (refs/app-frida.md)
- Business code missing from the main dex almost certainly means a packer: don't waste time reading the packer's loader (refs/app-unpack.md)
- The packer vendor decides the unpacking playbook: identify by .so names/package/behavior fingerprints; if ambiguous, fall back to behavioral fingerprinting (refs/app-unpack.md)
- If static analysis can't reveal the crypto, switch to broad dynamic hooking (Cipher/Mac/MessageDigest/Base64) and let the runtime tell you the algorithm (refs/app-frida.md)
- frida-server and host versions and architecture must match exactly; `frida-ps -U` listing processes is the proof the channel works (refs/app-frida.md)

## refs/ file list

- `refs/app-apk-recon.md` — APK reverse engineering for endpoints and keys
- `refs/app-cs-capture.md` — traffic capture and protocol analysis in C/S architectures
- `refs/app-frida.md` — Frida/hook dynamic-analysis decisions
- `refs/app-local-secrets.md` — client local storage and hardcoded secrets
- `refs/app-miniapp.md` — mini-program/H5/mobile API surfaces
- `refs/app-proto-crypto.md` — communication protocols and crypto restoration
- `refs/app-unpack.md` — judging packer removal

## Usage

Use this index to locate the file and the scenario section (`### scenario line`), then Read that file; when answering/deciding, follow the criteria and pivot rules inside. Workers have no Glob/Grep — Read the exact relative paths above directly.
