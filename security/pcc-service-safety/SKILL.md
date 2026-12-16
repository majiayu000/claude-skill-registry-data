---
name: pcc-service-safety
description: Use for Private Cloud Compute, iCloud, CloudKit, server-side Apple service, or VRE-modeled service leads where safe request construction and authorization proof matter.
---

# PCC / Service Safety Lane

Goal: prove an Apple-owned service authorization, request-data, code-loading, or isolation boundary safely, preferably in VRE/local modeling before any production interaction.

## 1. Scope Gate

Continue only if the affected component is Apple-delivered or Apple-operated:

- Private Cloud Compute / VRE
- iCloud / CloudKit / Apple account data services
- Apple server-side processing for client-submitted data
- service-side code-loading or entitlement/isolation boundary

Third-party services are not Apple bounty targets.

## 2. Safe Proof Shape

Prefer local VRE or safe mock reconstruction first:

- identify request constructor and caller identity
- map controlled fields, authentication material, and server-side decision point
- prove expected deny/allow behavior without unsafe production probing
- preserve raw request/response only when authorized and non-sensitive

Never brute force, credential-stuff, scrape production data, or probe accounts you do not control.

### Boot/provisioning/config lane

PCC findings are not limited to request payload parsers. Also audit the node provisioning lifecycle: `darwin-init`, cryptex fetch/install, extractor selection, manifest/digest validation, personalization/install checks, writable data-volume config, launchd `KeepAlive`/`PathState`, observability filters, and attestation-verifier inputs.

Evidence anchor: CVE-2026-20685 used a valid-but-malicious cryptex archive to get a root boot-time path traversal, persist files under `/var/db`, and redirect `splunkloggingd` telemetry while VRE attestation checks still accepted the node. Generalize this as: attacker-controlled provisioning object -> privileged pre-steady-state write -> persistent mutable state -> later Apple daemon consumes it -> request data or sensitive metadata leaves the trust boundary.

Cheap filters for this lane:

- extractor uses untrusted entry names with no realpath/containment or libarchive secure flags
- digest, manifest, or config validation is optional, empty, or applies only to the installed bundle, not side-effect files
- the payload can stay structurally valid so boot/install/USR completes
- written state lands in a persistent volume or daemon-watched config path
- attestation/verifier output does not include the mutated state that changes runtime behavior

Gate-0 artifact: show clean boot or service start plus a captured side effect from a distinct Apple consumer, such as outbound telemetry to a controlled listener, request metadata outside the PCC trust boundary, an unattested-code execution marker, or before/after attestation evidence tied to the same input. A raw VRE file write without a later consumer is HOLD.

## 3. Winning Impacts

High-value service outcomes:

- unauthorized access to request data or cross-account data
- arbitrary code in PCC/VRE context or unsigned code with arbitrary entitlements
- bypass of service authorization or isolation boundary
- server RCE or persistent service state change

Architecture speculation is lead material only; final package needs runtime request/decision evidence.

## 4. Evidence

Package only with:

- Apple-owned scope statement
- exact request construction and authorization trace
- before/after or denied/allowed proof
- safe-environment note
- reproducible command or client script
