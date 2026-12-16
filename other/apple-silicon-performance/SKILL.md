---
name: apple-silicon-performance
description: Profile and optimise Apple Silicon workloads across CPU SIMD, Accelerate, Metal and unified memory.
---

1. Record chip, OS, toolchain, build mode and whether the process runs natively. Establish a correct optimised CPU baseline on representative input sizes.
2. Use available Instruments traces or counters to separate compute, allocation, bandwidth, synchronisation and submission costs. Check vectorisation and memory layout before rewriting kernels.
3. Compare relevant SIMD, Accelerate and Metal paths. Include buffer preparation, dispatch and completion in end-to-end timing. Measure kernel time separately. Check reuse, batching and CPU/GPU contention even with shared memory.
4. Test odd lengths, alignment, precision drift and fallback behaviour. Report the size where acceleration pays off, sustained throughput under thermal load and peak memory. Label hardware hypotheses unverified when target measurements are unavailable.
