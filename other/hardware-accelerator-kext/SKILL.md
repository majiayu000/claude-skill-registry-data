---
name: hardware-accelerator-kext
description: Hunt kernel memory-corruption / code-execution bugs in Apple hardware-accelerator kexts (AppleAVE2, AppleAVD, AppleM2ScalerCSCDriver, H11ANEIn, AGX, AppleJPEGDriver, etc.). Targets command-buffer lifecycle, IOMemoryDescriptor/IOSurface/DART desync, state-machine confusion, and race between user-client methods and hardware completion — NOT dispatch-size overflows.
---

# Hardware-accelerator kext hunting

Use this skill when a prior APPLEWORM audit declared an accelerator kext `dead` for dispatch-size overflows or when the target component is a high-signal accelerator (AVEVideoEncoder, AppleAVD, ANE, GPU, JPEG, scaler). The easy variable-length-input overflow class is already ruled out by `project_iokit_uc_dispatch_triage_25f80`; the remaining bug classes are lifecycle / state-machine / race.

## Scope and targets

Classic in-kernel IOKit hardware accelerators reachable from uid=501 (or via a deputy) on macOS/iOS:
- `com.apple.driver.AppleAVE2` — video encode (AVEVideoEncoder)
- `com.apple.driver.AppleAVD` — video decode
- `com.apple.driver.AppleM2ScalerCSCDriver` / `IOSurfaceAcceleratorClient`
- `com.apple.driver.AppleH16ANEInterface` / `H11ANEInUserClient`
- `com.apple.driver.AGXAcceleratorG17X` — GPU
- `com.apple.driver.AppleJPEGDriver`

DriverKit DEXTs are out of scope here; use `device-served-parser` for those.

## The bug classes ( prioritized )

1. **Command-buffer / descriptor lifecycle desync.** A user-provided buffer (IOSurface ID, IOMemoryDescriptor, mapped user memory) is prepared, mapped, submitted to hardware, then released or completed in the wrong order. The hardware or a completion callback later dereferences a freed/revoked descriptor. Signature: `prepare()` / `map()` / `getVirtualAddress()` / `complete()` sequence with attacker-controlled lifetime, or DMA through DART after the backing descriptor is gone.
2. **State-machine confusion.** The user client tracks state across `Open`/`Config`/`Prepare`/`Start`/`Process`/`Complete`/`Stop`/`Close`. A method succeeds in the wrong state, or a field is trusted before it is initialized, or a resource is indexed before validation. Signature: checks like `if (self[0x108])` where the flag can be forced by calling selectors out of order.
3. **Race between user-client method and hardware completion.** An external method mutates a resource (frees it, changes its size, changes mapping) while a hardware-completion interrupt or async callback is still using it. Signature: ungated shared queue, raw pointer lookup without retain, completion path outside the workloop gate.
4. **Resource-handle type confusion / signed index.** User-supplied IDs (IOSurface IDs, DART handles, encoder session IDs, command-buffer indices) are used to index tables. A negative or out-of-range ID, or an ID of the wrong type, indexes adjacent kernel objects. Signature: signed comparison on an ID, table lookup without bounds check, or handle reused across types.
5. **Input struct semantic confusion.** The fixed-size input struct contains embedded counts, offsets, IDs, or flags that are validated individually but inconsistent as a whole. Signature: multiple cross-field invariants (e.g., `count * stride == size`) checked incompletely.

## What NOT to hunt here

- Dispatch-length overflows. 26.5+ fixed-size `IOExternalMethodDispatch` entries kill this class for reachable UCs; re-confirming it is waste.
- Simple parser counted-writes in software decoders. Those live in `video-codec` / `image-codec-overflow` and target on-disk bundles, not accelerator kexts.
- Entitlement-string walls. If `IOServiceOpen` returns `kIOReturnNotPrivileged`, the surface is out of scope for the direct caller unless a confused deputy exists (`privileged-sink-gap`).

## Methodology

### Step 1 — characterize reachability and state gating

Load `iokit-userclient-reach` FIRST. For every selector:
- Confirm the user client opens from your caller (uid=501 unsandboxed, or the deputy you plan to use).
- Call each selector with empty/minimal input and decode the return code. `kIOReturnBadArgument` means the parser reached your bytes = green light.
- Identify state-gated selectors: they check a flag like `[client + 0x108]` and return `kIOReturnUnsupported` until a setup selector flips it. Derive the setup dance from the framework (VideoToolbox, CoreMedia, IOSurface, etc.) that normally uses this client.

Do not reverse interesting handlers until you can reach them. A beautiful unchecked copy behind an unflipped state flag is a mirage.

### Step 2 — map the command lifecycle

Trace the data path for one command end-to-end:
1. User struct enters via `IOConnectCallStructMethod`.
2. Kernel parses the struct and extracts IOSurface IDs / descriptor handles / counts / offsets.
3. Kernel looks up IOSurface / IOMemoryDescriptor and maps it (read-only or read-write).
4. Kernel builds a hardware command buffer and submits it to DART / mapper / accelerator.
5. Hardware completion interrupt or async callback fires.
6. Kernel unmaps / releases / completes descriptors and notifies user space.

Look for mismatches between steps: a descriptor prepared in step 3 but never completed; a completion callback in step 6 using a pointer freed in step 5; a user-triggered `Stop`/`Reset` in step 4 that races the completion in step 6.

### Step 3 — hunt lifecycle / state bugs with targeted fuzzing

- **Out-of-order selector calls.** After opening, call `Start` before `Config`, `Process` before `Prepare`, `Close` twice, `Stop` while a command is in flight, etc. Watch for use of uninitialized state or double-free.
- **Revoked descriptors.** Create an IOSurface, pass it to the accelerator, then mutate/release it from user space while the accelerator still holds a reference. Panic = descriptor lifetime bug.
- **Concurrent submissions.** Fire multiple `Prepare`/`Start`/`Process` calls from different threads with overlapping or aliased buffers. Race = missing lock / missing retain.
- **Malformed IDs.** Pass IOSurface IDs of wrong type, negative IDs, very large IDs, or IDs the caller does not own. Watch for signed-index table lookups or missing bounds checks.
- **Struct semantic confusion.** Mutate cross-field invariants (count vs size, offset vs length, version magic vs feature flags) while keeping each field in its nominal range.

All of these require **runtime** testing with panic capture. Use `tart-vm-isolation` or a sacrificial SIP-off M2; never run panic-class triggers on the SIP-on primary host.

### Step 4 — decode the panic

A panic IPS from an accelerator kext must show:
- Faulting function inside the target kext (not a defensive `panic()` string unless it is a memory-corruption trace).
- Attacker-controlled input reached the faulting path. Prefer a dtrace / log line showing the kext executed the leaf on your bytes; otherwise show the register/state values trace to your input.
- Distinct victim = kernel (the kext). A crash in your harness is self-inflicted and proves no boundary.
- For code-execution claims: demonstrate register / PC control or an arbitrary read/write primitive, not just a panic.

## Evidence write-back

On a real kernel panic / primitive:
- `${MEM} observe -lead <slug> -surface iokit:<kext> -strategy <lifecycle|state-machine|race|signed-index|semantic-confusion> -outcome crashed -far 0x... -evidence <ips>`
- `${MEM} learn -surface iokit:<kext> -claim "<which lifecycle step desynced / which state flag was abused / which race won>" -validated`

If the surface resists after a full lifecycle/state/race audit, record the wall with the required (a)–(d) coverage list from `known-walls` so the next hunt does not repeat the same blind spot.

## Known walls (this surface)

- 26.5+ reachable accelerator UCs use fixed `IOExternalMethodDispatch` struct sizes — do not re-hunt dispatch-size overflows.
- Most Apple accelerator drivers serialize external methods and hardware-completion interrupts on a workloop command gate. The IOHIDLib-class free-vs-async-use race is structurally prevented in these gated drivers; the race vein lives in ungated shared-queue / async-notification paths.
- State-gated init sequences are mandatory. Without the setup dance, selectors return `kIOReturnUnsupported` and reveal nothing about their bodies.
- DriverKit DEXT user clients require `com.apple.developer.driverkit.userclient-access` entitlement; they are not reachable directly from uid=501. Use `device-served-parser` for DEXT surfaces.
