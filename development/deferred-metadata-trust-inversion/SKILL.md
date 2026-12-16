---
name: deferred-metadata-trust-inversion
description: >
  Use when an offset, start/stuff pair, fixup, or length backpatch that authorizes a LATER write is
  validated before a transform (header strip or push, decapsulation, re-framing, copy between buffer
  pools, headroom change) and applied after it. Check and use are separated by pipeline stages, not a
  thread race, so race-toctou does not cover it. Grounded in the Linux virtio checksum fix 6785011f8b16.
phase: hypothesis-generation, hypothesis-validation
win_class: deferred-metadata-trust-inversion
trusted_fields: offset, length, index
chains_with: xnu-source-audit, info-leak-aslr, apple-verify-memsafety
gate_artifacts: panic IPS with the deferred writer on the faulting thread, network-egress capture with LEAK_ORACLE_VALID=1
default_oracle: shipping-binary disassembly of the validator and every consumer, then a distinct-sender runtime artifact
negative_policy_traps: assert-only guard, writer confined to sender-owned bytes, code Apple does not ship
---

# deferred-metadata-trust-inversion

## 1. Invariant

A field that authorizes a deferred write is validated in one coordinate frame and applied in another. Between the two, a transform moves the base (a header is stripped or pushed, a packet is re-framed or copied into a pool with different headroom), and earlier stages have already trusted the bytes the write lands on (a header length, a type, a bound). The audit question: after every transform, can a deferred writer still target bytes whose meaning was already trusted, and is each offset checked against the same base it is used with?

## 2. Derive-don't-hardcode — where it recurs

1. Enumerate deferred writers: checksum completion (start/stuff or start/offset pairs), segmentation offload, relocation and fixup application, length or CRC backpatching, lazy decompression fill, deferred copy-out. Find validators by their error strings and consumers by the field names.
2. For each writer, find the metadata producer and its validator. Record the base every comparison uses: frame start, network-header start, buffer start including headroom, or data start.
3. Enumerate the transforms between validation and use: header strip or push, decapsulation, re-framing, copy between pools, headroom adjustment, fragmentation or reassembly.
4. The tell is two consumers of the same field using different bases (one subtracts headroom, its sibling does not), or a validator that compares an offset against a length measured in a different frame.
5. A bound enforced only by an assertion that compiles out of RELEASE builds (`ASSERT` versus `VERIFY`) is not a guard. Check the macro definition for the shipping configuration.
6. Prefer source-available components first (load `xnu-source-audit` for the kernel), then confirm on the shipping binary. For closed binaries, disassemble the validator and every consumer of the same metadata field.
7. When a fix adds a guard at N completion sites, every other completion site of the same metadata is a variant candidate.

## 3. Gated-vs-ungated differential

The safe path re-validates the offset against the post-transform base, or rebases it consistently at the transform. The vulnerable path validates only against the pre-transform base, or validates in one frame while a sibling consumer uses another. Record both paths with addresses; the asymmetry is the bug.

## 4. Trigger surface / reach

Who supplies the metadata decides the boundary: a VM guest's virtual device headers crossing into the host, a user-space networking channel, tunnel or bridge member interfaces, packet-injection APIs that accept offload metadata, file formats with fixup or relocation tables. Prove the sender can open the path: entitlement and policy gates on the channel or device, and the interface or pool configuration that routes into the vulnerable consumer. A static call-graph reference is not reach.

## 5. Gate-0 Verify (mandatory)

Run triggers only on a sacrificial SIP-on VM or test device on the shipping build, never on the operator workstation. Accept one of:
- a panic or crash IPS from the shipping kernel or the privileged consumer, with the deferred writer (or the consumer that trusted the rewritten field) on the faulting thread, triggered by input from a distinct lower-privileged sender;
- a capture of bytes the sender could not supply, passing the leak oracle in `info-leak-aslr` §3a (`LEAK_ORACLE_VALID=1`), recorded with the typed `-exfil-sink` (kernel-emitted packets are `network-egress`);
- a wire capture or privileged readback showing a trusted header field changed after the trust decision, from a distinct sender, with a control run in which the change does not occur.

A source or disassembly match alone is a HOLD.

## 6. Known walls

- Post-transform re-validation, or consistent rebasing at every transform: KILLED-FP `-disproof-class input-validated-before-use`. Cite the guard address on the oldest supported build, because the guard may be the patch.
- The deferred write lands only inside bytes the sender itself owns, with no later trusted consumer: no boundary (`-disproof-class not-apple-boundary` or `same-process-self-boundary`).
- The code path exists only in software Apple does not ship: out of scope; use it as a variant spec, not as evidence.
- Published source lags shipping; a guard present in the shipping binary but absent from source is `-disproof-class stale-provenance`, not a live bug.
- An assert-only bound is NOT a wall (see §2.5).

## 7. The appleworm-mem loop

- Coverage: `appleworm-mem observe -class deferred-metadata-trust-inversion -method <disasm-diff|static-audit|runtime-trace> -surface <component> -location '<binary:function or xnu:path:function>' -build <shipping build> -outcome <outcome>`.
- Disproved: `appleworm-mem observe -outcome killed-fp -disproof-class <typed class> -location '<binary:function>' -build <build> -note '<guard and address>'`.
- A wall record for any surface that carries deferred writers lists this class under (b) until it has been attempted there.

## Evidence anchor

- Linux upstream fix `6785011f8b16` ("ipv4: validate checksum_start before completing checksum"): `__virtio_net_hdr_to_skb()` validated `csum_start` against an offset measured from the frame start; after the link-layer header was stripped, `ip_do_fragment()` completed the checksum before reading the IPv4 header length, so the deferred write changed the header length that fragmentation then trusted, and host bytes left in the emitted fragments. The fix added a guard at each of five completion sites. Not Apple code: a variant spec only.
