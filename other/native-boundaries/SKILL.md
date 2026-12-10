---
name: native-boundaries
description: "Investigate native C/C++/Rust/mobile, FFI, binary, or protocol behavior using evidence about ownership, ABI, runtime, and device boundaries; use only for authorized artifacts."
license: MIT
---

# Native, mobile, and protocol boundaries

Use `node tools/scopeway.mjs route` for the owning native module and its engineering/security rules. Establish authorized artifacts, source/build identity, architecture, calling convention, loader, runtime, thread, and lifetime. Static findings, decompilation, and hypotheses are distinct from observed execution.

Trace producer, binary/wire representation, consumer, validation, ownership, cancellation, concurrency, and cleanup. Never invent an offset, layout, ABI signature, packet ID, or tool result. Preserve C++ resource ownership and exception paths, Rust/FFI invariants, and mobile lifecycle boundaries in their actual supported language/runtime versions.

Use available local tools and narrow evidence; tool setup, devices, private uploads, and external mutations need their own authority. A browser fixture cannot establish physical input, GPU, native render, or device behavior. Do not bring unrelated bootstrap, exploit, or self-updating modules into the workflow.

Build affected targets and reproduce the original trigger plus relevant malformed, shutdown, retry, or recovery behavior. Keep uncertain device/live checks explicit in the same task record, using `node tools/scopeway.mjs resume` across interruptions. Prefer readable working code; preserve notices/directives and explain only non-obvious constraints.
