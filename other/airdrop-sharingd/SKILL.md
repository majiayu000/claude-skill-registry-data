---
name: airdrop-sharingd
description: Component dossier for AirDrop / sharingd receive parsing. The hard-won reachability nugget that saves hours — the incoming-transfer parser is SDAirDropConnection, NOT SDAirDropHandler. Seed for an AirDrop receive-path hunt; pre-accept metadata is the 0-click sliver, accepted file content (1-click) decodes via ImageIO. Expand from the source memories.
---

# AirDrop / sharingd — receive-path dossier (seed)

**The time-saving nugget (start here):** the incoming AirDrop transfer is parsed by **`SDAirDropConnection`** (the HTTPS receive/connection object in `sharingd`), **NOT `SDAirDropHandler`** — chasing the Handler is a known misdirection that burns hours. Begin the audit at `SDAirDropConnection`'s request/stream parse.

**Delivery boundary (what's 0-click vs 1-click):**
- **Pre-accept (0-click sliver):** the sender's discovery/`/Ask` request — sender record, and the **`/Ask` FileIcon thumbnail** — is parsed and rendered BEFORE the user taps Accept. That's the genuine 0-click reach. ⚠ Per `image-codec-overflow`, the `/Ask` FileIcon is **JPEG2000-locked** (decoded with a JP2 hint + `FailForDataNotMatchingHint`), so it is NOT a generic ImageIO reach — only the JP2 codec path is 0-click-reachable here.
- **Post-accept (1-click):** the transferred file body. Received images/files then decode via **ImageIO** → the whole `image-codec-overflow` class applies to AirDrop-delivered media, but gated behind one user Accept (Tier impact accordingly).

**Receive-stream body parse = audited NEG (25F80, do NOT re-grind):** `SDAirDropConnection` uses NO attacker-declared length/count as a copy size or index anywhere on the receive path — the body read (`handleReadStreamEvent` @`0x10015df54`) reads into a fixed 32768-byte buffer with `CFReadStreamRead` capped at constant `0x8000`, forwarding only the actual bytes-read to `appendBytes:length:`. Type-safe and bound-checked. Don't re-hunt the HTTPS body stream.

**What to target (the residual, NOT the body stream):** the **pre-accept** `/Ask` record decode and the JP2 FileIcon path (0-click, but the FileIcon is JPEG2000-locked per above). The accepted-file ImageIO path is the same bugs as `image-codec-overflow` but 1-click. The body stream itself is NEG — start at the `/Ask` binary-plist dictionary handling or the JP2 codec.

**Known walls (25F84 — burned, do not re-run):**
- **JP2 FileIcon legacy reader is FEATURE-GATED.** `CreateReader_JP2 @0x18d65c924` does `cbz w21, 0x18d65c9bc` where `w21 = os_feature_enabled_impl('Image...')` — the legacy JPEG2000 FileIcon reader is behind an `os_feature` flag. If that flag is off by default (confirm the feature state on the target BEFORE spending), the legacy JP2 path is DEAD CODE and the "JP2 FileIcon" residual is unreachable. Do not treat the JP2 residual as the live lead until the feature is confirmed enabled.
- **Proximity/companion lanes are hardware-gated headless.** On the M2 (runtime-host, 25F84) the Bluetooth controller is nil and there is no USB/paired companion, so the AWDL/AirDrop/Continuity proximity cluster (`yield_awdl_...conversion-lane`) is NOT workable without a physical peer — needs hardware-synthesis or a real device, not a code wall.
- **Contacts NSXPC probe invalidates** (`sharingd-nsxpc-airdrop-contacts-surface`, 61 attempts): an entitlement-free CLI probe ends in NSXPC invalidation — an entitlement/reach wall, not a memory bug.

**Live residual (26A434 parser target, not a proven bug):** the pre-accept `/Ask` binary-plist dictionary (sender record, `Files` array, and FileIcon JP2 data) decoded by `SDAirDropConnection` via `CFPropertyListCreateWithData`. This parse occurs before user Accept and does not depend on the gated JP2 decoder. The 26A434 `sharingd` strings name property-list decode failure, an invalid dictionary, and invalid `Files` items; use those anchors for disasm analysis before asserting a memory-safety primitive. The cited scout did not reach a receiver (`TARGET_TRIGGER_SENT=0`).

**Also audit sharingd as a quarantine APPLIER, not only as a parser.** `sharingd` imports `_qtn_file_apply_to_path`, `_qtn_file_init_with_path`, `_qtn_file_alloc`, `_NSURLQuarantinePropertiesKey` and `URLResourceValues.quarantineProperties` (27.0/26A5421a): every accepted AirDrop file is a delivery-boundary write that must carry `com.apple.quarantine`. CVE-2024-54564 (macOS 14.6, AirDrop) is exactly the applier failure branch on this daemon. Run the applier audit in `gatekeeper-complete-bypass` §2b — enumerate the apply call sites and check every early return between the existing-state read and the apply — with the same-run control-file xattr oracle. This is a distinct class from the memory-safety residual above; a hardened parser says nothing about the policy-state applier.

**Re-diff trigger:** re-audit `sharingd` / `Sharing.framework` / `SDAirDropConnection` on each build bump.

Source memories (expand this dossier from them): `project_airdrop_imageio_chain`, `project_sharingd_xpc_transferobserver`, `project_airdrop_metadata_imageio`.

<!-- @inventory AirDrop receive (pre-accept)|sharingd|SDAirDropConnection /Ask + JP2 FileIcon|binary-plist/jp2|memory-safety-codec|disasm-diff|AirDrop /Ask request before user Accept|body stream NEG (fixed 32768 buf); 26A434 residual=pre-accept /Ask binary-plist dictionary via CFPropertyListCreateWithData (JP2 FileIcon feature-gated @0x18d65c924 os_feature_enabled -- confirm feature before pursuing); proximity lanes hardware-gated. dossier:airdrop-sharingd -->
