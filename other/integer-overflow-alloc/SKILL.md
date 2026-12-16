---
name: integer-overflow-alloc
description: >
  Hunt size/length/count arithmetic that TRUNCATES (32-bit mul/add wrap) or UNDERFLOWS (unsigned
  subtract below zero) before an allocation or copy, so the buffer is sized from the wrapped value
  but written from the real one → heap OOB. The generalization of the EXR CompressedInterleave4
  dimprod bug (width*height*bpc*4 truncated to 32-bit → undersized alloc → interleave writes past it)
  and the corecrypto cche deserialize nmoduli underflow (attacker count → wild ctx pointer). Find the
  wrapping expression, trace the multiplicands/operands to attacker-controlled fields, confirm the
  product is the alloc/copy size and the loop writes the untruncated count.
---

# integer-overflow-alloc

## 1. Invariant

**A size is computed as `a*b*c` or `n-m` in a narrower or unsigned type, the result wraps/underflows, the allocation uses the wrapped (small) value, and a copy/loop uses the real (large) value → write past the end.** The bug is the WIDTH/SIGNEDNESS of the size math, not the copy.

Memory-safety class: §9 caller trace + §9d (FAR must be non-zero in mapped memory; a wrap that yields an impossibly-large alloc that simply FAILS → NULL → FAR=0 is DoS, not a write — see §9d allocation-failure trap) + §9b malloc_size (the OOB must be real, not slack).

## 2. WHERE it recurs — deriving candidates

- **32-bit truncating multiply**: any `(uint32_t)(w * h)`, `count * elemSize`, `rows * stride` where the operands are attacker-derived dimensions/counts and the product can exceed 2^32 while each factor looks "reasonable". Disasm tell: `mul w?,w?,w?` (32-bit) feeding an alloc, vs `umulh`/`umull` + overflow check on the FIXED version. The 26.5 EXR fix added exactly `umull+umulh` cross-check; the bug is the version/sibling that still uses `mul w`.
- **unsigned underflow**: `len - header`, `count - 1`, `remaining - consumed` where the subtrahend can exceed the minuend → huge unsigned → used as a size/index. corecrypto `ccpolyzp_po2cyc_ctx_chain.h` nmoduli underflow is this shape.
- **addition wrap**: `offset + length` overflowing a 32/64-bit accumulator so a bounds check `if (offset+length > end)` passes falsely. MP4/codec accumulators (memory: MP4AudioStream::GeneratePackets 32-bit accumulator).
- **sign-extension / narrowing**: a negative signed length reinterpreted as a large unsigned size; `int` count from a file stored into `size_t`.
- **source-derived count**: the multiplicand is not a container field but *how many times a construct appears in attacker-authored source or program text* — opcode instances per function body, statements per script, functions per Wasm module, elements per literal. The attacker scales it by emitting more text, so "the field is only 16 bits" reasoning does not apply. Surfaces: JSC bytecode emission (`UnlinkedMetadataTable`, `UnlinkedCodeBlockGenerator`, `InstructionStream`, Wasm `FunctionIPIntMetadataGenerator`), where sizing runs *before* the `size > INT32_MAX` guard in `BytecodeGenerator::generate`. This is the CVE-2026-64784 class (`JSC::UnlinkedMetadataTable::finalize()`, trusted field `numberOfEntries`, triggered by `new Function('a', 'a();'.repeat(44739242))`) — a shape outside the codec/dimension-product proposal space above.
  - Disasm tell (reusable across WTF): a `WTF::Vector` instantiated with `UnsafeVectorOverflow` (mangled `NS_20UnsafeVectorOverflowE`) skips the capacity-overflow trap that `CrashOnOverflow` (`NS_15CrashOnOverflowE`) applies. In JavaScriptCore on 26A5425a the split is 117 vs 2618, so the `UnsafeVectorOverflow` minority is a cheap, high-signal candidate filter.

Derive by: for each parser/decoder, find every allocation (`malloc/calloc/realloc/IOMalloc/operator new/resize/CFDataSetLength`) and walk its size argument backward. Flag any size that is a product/sum/difference of fields read from the file/wire. Compare against a sibling codec/version that guards the same math (umull, `if (a && n > MAX/a)`, `__builtin_mul_overflow`).

## 3. Caller trace (mandatory, §9)

Decompile 2+ frames up. KILL the lead if any caller: clamps a factor (`cmp` + `csel`/`b.hs` to error), validates against a spec maximum (bit-field caps the factor — e.g. FLAC sampleRate=20 bits caps the product below 2^32, which is why FLACAudioStream triple-mul is DEAD), or the wrapped size makes the alloc FAIL (huge request → NULL → FAR=0 DoS, not a write). Quote the absence-of-guard disasm in the report.

## 4. VERIFY (Gate-0)

Build the file/input with the exact field values that wrap the product just past 2^32 (or underflow). Force the real work (full decode/copy, not a deferred/thumbnail path). Inspect the crash IPS:
- FAR non-zero AND in a mapped heap chunk (MTE-tagged neighbor on M-series, or genuine OOB pre-MTE) = controlled write candidate.
- FAR=0 or alloc returned NULL (check: did `resize`/`malloc` get an impossibly-large request and fail?) = NULL-deref DoS = NEG. Re-classify per §9d before claiming a write primitive.
- Cross-ref the stored "what" register against input bytes (attacker-derived value, not constant/zero).
Record `observe -outcome crashed [-novel]`; `-converted` only if you steer FAR into a groomed mapped target (a steerable-but-wilderness FAR is still DoS — do not over-claim).

## 5. Impact / walls

- Real undersized-alloc + controlled OOB write into mapped heap: **Tier-A/S**. Steerable-into-wilderness only / clean alloc-failure DoS: NEG.
- WALL: bit-field-encoded fields that CAP the product below the wrap threshold (FLAC). WALL: the "11 GB resize fails → NULL → write at FAR=0" trap (USDZ BuildAdjacency). WALL: malloc rounds the undersized request up to a size class so the 1-byte OOB lands in slack (run malloc_size).
