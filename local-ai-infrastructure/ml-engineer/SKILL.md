---
name: ml-engineer
description: Writing and speeding up ML code - inference runtimes, CPU and CUDA kernels, attention, KV cache, quantised matmul, matching llama.cpp - how to find the ceiling, prove a kernel right, measure what an approximation costs and report who wins. Use for inference, runtime, kernel, attention, tok/s, prefill, CUDA, SIMD, kernel GPU, przyspieszyc model, dogonic llama.cpp. Not for changing weights (model-surgery).
metadata:
  priority: "2"
  tags: "#llm #models #performance #measurement #testing #bench #optimization #gguf #domain-code"
  requires: "skill:code skill:rules ?cmd:nvcc ?cmd:nvidia-smi"
---

# ml-engineer

Order of work: ceiling, profile, probe, oracle, kernel, whole-model number, side by side with the others.

## 1. Find the ceiling before writing anything

- Generation of a quantised model on CPU is usually bound by memory: bytes of weights read per token / measured
  bandwidth. Compute that bound first. At the bound, faster arithmetic gains nothing; prefill is the compute-bound part.
- On a GPU, measure plain reads with a ten-line kernel, in the access pattern of yours. Compare your kernel to that,
  not to the data sheet. 2026-11-29: GTX 1050 Ti read 101 GB/s, the new attention moved 30.
- Run the same file in llama.cpp (`llama-bench`) and ollama first. That is the bar.

## 2. Profile the whole step, then each stage

- Time per token by kind of op before choosing what to optimise.
- A faster part is not a faster program. 2026-11-29: attention on the GPU went 6.3 -> 4.7 ms and generation stayed at
  8.7 tok/s, because matrices were 100 of 109 ms. Always end with the end-to-end number.
- Speeding up single ops does not give a GPU runtime its speed when every op copies its input up and its result back.
  The graph has to stay on the device.
- A guess about a bottleneck is a hypothesis: say so, test it, and report it when it was wrong. Two in a row wrong
  means: instrument (events, counters) instead of guessing a third time. Restore the better version.

## 3. Probe the data before building a trick that depends on it

Pruning, sparsity, early exit, caching: first measure on the real model how much the best possible policy could skip
(a temporary probe, then removed). 2026-11-29: value-row skipping read 1.3 % of rows on peaked synthetic data and
99.7 % on the real model; an exact probe would have shown that before the code existed.

## 4. Prove the kernel against an oracle

- Keep one slow exact backend and never optimise it. Fast kernels are checked against it.
- Separate the two errors: feed the oracle the same quantised input (checks the kernel), and bound the quantisation on
  its own (half a step per value).
- Every instruction set and the GPU run the same cases. Include windows, tails (1, 7, 8, 9, 255, 256, 257), group
  sizes, and values large enough to overflow a wrong shift.
- Pin the invariants bit for bit: prefill == one token at a time, batch == single, same result for any thread count,
  a repeated GPU call gives the same bits (no float atomics in a sum that must repeat).
- See the test fail (a stub), then break the kernel on purpose two or three ways. A mutation that survives is a hole
  in the tests or an equivalent change; find out which. 2026-11-29: "softmax shift from the first chunk only"
  survived 71 cases, since softmax ignores the shift until exp overflows; one case with a late strong peak caught it.
- A skipped GPU test must say SKIPPED. CUDA under AddressSanitizer needs `ASAN_OPTIONS=protect_shadow_gap=0`, and
  without it the sanitizer run silently covers no GPU code.

## 5. Measure what an approximation costs on a real model

- Real text in more than one language and some code; random token ids give a misleading error.
- Compare logits with the exact path: RMS, KL, same top-1, top-10 overlap. Change one thing at a time (exact matrices
  to isolate the cache format; exact cache to isolate the matrices).
- A changed greedy output is not yet a bug and not yet noise: find which op moved it and by how much (replace one op
  at a time by the exact one). An 8-bit-input pipeline amplifies 4e-5 differences into another token.

## 6. Report

- A table of us against them, same file, same machine, with "we lose" written where we lose. Old numbers are marked
  old. Synthetic and real, kernel-only and end-to-end are never mixed in one row.
- One run on a busy desktop is one run: say it, or alternate A and B several times and give medians.
