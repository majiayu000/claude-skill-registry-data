---
name: fuzzing
disable-model-invocation: true
description: >-
  Sets up coverage-guided fuzzing for code the user owns or is authorized to
  test: harnesses for libFuzzer, AFL++, cargo-fuzz, Atheris and Jazzer, seed
  corpus and dictionaries, sanitizers, crash triage and CI integration. Use
  when adding a fuzz target for a parser or decoder, when a fuzzer stops
  finding coverage, when triaging fuzzer crashes, or when wiring fuzzing
  into continuous integration.
---

# Fuzzing

Feed a parser millions of mutated inputs under sanitizers and let coverage
feedback steer the mutations toward new code. A good harness, a small seed
corpus and a regression loop find memory-safety and robustness bugs that unit
tests do not reach.

**Authorization gate.** Fuzz only code the user owns or is authorized to test,
as a local build on the user's own machine or CI. Before starting, ask for (1)
the written scope: repository ownership, the open source licence of a local
copy, or the bug bounty policy that names the target, (2) the rules that apply
(for a bounty, its testing rules), and (3) the named contact who receives
security-relevant crashes. If any is missing, stop and ask. Never point a
fuzzer at a network service someone else operates: against a remote system it
is indistinguishable from an attack and can take the service down.

## When to use

- Adding fuzz targets for parsers, decoders, deserializers, protocol handlers or any function that takes untrusted bytes.
- Choosing an engine and sanitizer set for C, C++, Rust, Python, Java or Go code.
- A fuzzer has plateaued and coverage is not growing.
- Triaging and deduplicating fuzzer crashes, and turning them into regression tests.
- Running fuzzing in CI on pull requests and on a schedule.

## When not to use

- The target is a remote service or software the user has no right to test: stop.
- Checking logical properties with generated structured values: use `property-based-testing`.
- Deciding whether a crash is exploitable or finding its root cause: use `vulnerability-research`.
- Load or stress testing a running system: use `load-testing`.
- Fault injection in production-like environments: use `chaos-engineering`.
- Reporting a security bug found by fuzzing: use `coordinated-disclosure`.

## Workflow

1. **Pass the authorization gate.** Record the basis for testing, the rules and the security contact in `fuzz/README.md`.

   **Check:** The target is a local build of code the user may test. If not, stop.

2. **Pick targets.** List functions that consume untrusted input and rank by exposure and complexity: file and network parsers first, then decoders, then anything with hand-written length arithmetic. One harness per input format.

   **Check:** Each chosen target has a single entry function that accepts bytes and returns without side effects outside the process.

3. **Choose the engine** from the table below. Prefer the in-process engine native to the language. Write C and C++ harnesses as `LLVMFuzzerTestOneInput` so the same file builds for both libFuzzer and AFL++.

   **Check:** The engine, compiler and sanitizer set are written down per target.

4. **Write the harness** from [harness examples](references/harnesses.md). It must be deterministic, fast, free of global state carried between inputs, and must treat only documented errors as normal. Use a structured-input helper (`FuzzedDataProvider`, `arbitrary`) when the function takes more than one argument.

   **Check:** Running the harness on one seed repeatedly gives the same coverage, and it reaches at least hundreds of executions per second.

5. **Build with sanitizers.** Instrument the library as well as the harness.

   ```bash
   # libFuzzer: library with fuzzer-no-link, harness with fuzzer
   clang++ -g -O1 -fno-omit-frame-pointer -fsanitize=fuzzer-no-link,address,undefined \
     -fno-sanitize-recover=undefined -c src/parser.cc -o build/parser.o
   clang++ -g -O1 -fsanitize=fuzzer,address,undefined -fno-sanitize-recover=undefined \
     fuzz/parse_fuzzer.cc build/parser.o -o parse_fuzzer
   # AFL++: same harness, AFL++ compiler wrapper for all code
   AFL_USE_ASAN=1 afl-clang-fast++ -g -O1 -fsanitize=fuzzer fuzz/parse_fuzzer.cc src/parser.cc -o parse_afl
   ```

   **Check:** A deliberately planted out-of-bounds read in a scratch copy makes the fuzzer stop with a sanitizer report within seconds.

6. **Seed the corpus and dictionary.** Collect small valid samples from tests and documentation (under a few kilobytes each) into `fuzz/seeds/<target>/`. Add a dictionary of format keywords and magic values. Minimize before the first long run.

   ```bash
   ./parse_fuzzer -merge=1 fuzz/corpus/parse fuzz/seeds/parse
   ```

   **Check:** The corpus contains no confidential or customer files, and every seed runs clean.

7. **Run and watch coverage.**

   ```bash
   ./parse_fuzzer fuzz/corpus/parse -dict=fuzz/parse.dict -max_len=4096 -max_total_time=600
   afl-fuzz -i fuzz/seeds/parse -o findings -x fuzz/parse.dict -- ./parse_afl
   cargo +nightly fuzz run parse -- -max_total_time=600
   python fuzz/fuzz_parse.py fuzz/corpus/parse -max_total_time=600
   go test -fuzz=FuzzParse -fuzztime=60s ./parser
   ```

   Watch the coverage counters and executions per second. When coverage stops growing, use the plateau table instead of running longer.

   **Check:** A coverage report shows the harness reaches the parsing logic, not only the first validation branch.

8. **Triage every crash.** Reproduce, minimize, classify from the sanitizer report, and deduplicate by root cause. Hand security-relevant ones to `vulnerability-research`.

   ```bash
   ./parse_fuzzer crash-HASH                                 # reproduce
   ./parse_fuzzer -minimize_crash=1 -runs=100000 crash-HASH  # shrink
   cargo +nightly fuzz tmin parse fuzz/artifacts/parse/crash-HASH
   afl-tmin -i findings/default/crashes/ID -o crash.min -- ./parse_afl
   ```

   **Check:** Each unique bug has a minimized reproducer, a symbolized stack and an owner.

9. **Turn crashes into regressions.** After the fix, add the minimized input to `fuzz/regressions/<target>/` and replay the corpus in the normal test run.

   ```bash
   ./parse_fuzzer fuzz/regressions/parse fuzz/corpus/parse -runs=0
   ```

   **Check:** The replay fails on the unfixed commit and passes on the fixed one.

10. **Wire into CI** using the CI table. Keep crash artifacts private until triaged; on a public repository, run long campaigns where artifacts are not world-readable (OSS-Fuzz for eligible open source projects, ClusterFuzzLite with private storage, or a private runner).

    **Check:** A pull request that reintroduces a fixed bug fails the regression replay.

## Reference

### Engine by language

| Language | Engine | Harness entry | Notes |
| :--- | :--- | :--- | :--- |
| C, C++ | libFuzzer (clang) | `LLVMFuzzerTestOneInput` | In-process, simplest to start |
| C, C++, binaries | AFL++ | Same harness with `-fsanitize=fuzzer`, or persistent mode | Strong mutators, CMPLOG, parallel instances with `-M` and `-S` |
| Rust | cargo-fuzz (libFuzzer) | `fuzz_target!` | Needs a nightly toolchain; `--sanitizer` selects the sanitizer |
| Python | Atheris | `TestOneInput` | Finds uncaught exceptions; native extensions can be built with sanitizers |
| Java, Kotlin | Jazzer | `fuzzerTestOneInput` or JUnit `@FuzzTest` | Built-in detectors for injection-style bugs |
| Go | Native `go test -fuzz` | `FuzzXxx(f *testing.F)` | Failing inputs are saved under `testdata/fuzz` |

Confirm current flags with each tool's `-help=1`, `-h` or README before relying on them.

### Sanitizers

| Sanitizer | Flag | Finds | Constraints |
| :--- | :--- | :--- | :--- |
| AddressSanitizer | `-fsanitize=address` | Out-of-bounds access, use after free, double free, leaks | Default choice; roughly 2x slowdown |
| UndefinedBehaviorSanitizer | `-fsanitize=undefined` | Signed overflow, invalid shifts, misalignment | Add `-fno-sanitize-recover=undefined` so findings abort |
| MemorySanitizer | `-fsanitize=memory` | Reads of uninitialized memory | Every linked library must be instrumented; separate build; not combinable with ASan |
| ThreadSanitizer | `-fsanitize=thread` | Data races | Separate build; only for concurrent targets |

### Harness rules

| Rule | Reason |
| :--- | :--- |
| Same input, same behaviour: no clocks, random numbers or thread timing | Coverage feedback and reproduction depend on determinism |
| Reset or avoid global state between inputs | Otherwise crashes depend on input order and do not reproduce |
| Never call `exit`; free what you allocate | In-process engines treat exit as a crash and leaks as findings |
| No disk or network I/O, no logging | Speed; side effects outside the process are out of bounds |
| Catch only the documented error type | Swallowing all exceptions hides the bugs you are looking for |

### When coverage plateaus

| Symptom in the coverage report | Fix |
| :--- | :--- |
| Stops at a checksum or signature check | Skip the check in fuzz builds behind `FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION`, or compute it in the harness |
| Stops at magic values or keyword comparisons | Add a dictionary; libFuzzer `-use_value_profile=1`; AFL++ CMPLOG |
| Deep states of a structured format never reached | Add seeds for those features; use structure-aware input (`FuzzedDataProvider`, `arbitrary`, protobuf-based mutation) |
| One harness covers several formats | Split into one harness per format |
| Low executions per second | Remove I/O and setup from the loop; use persistent or in-process mode |

### CI layout

| Job | Trigger | Budget | Purpose |
| :--- | :--- | :--- | :--- |
| Regression replay | Every pull request | Seconds | Corpus and regressions run with `-runs=0` |
| Short fuzz | Every pull request | 2 to 5 minutes per target | Catch shallow bugs in changed code |
| Batch fuzz | Nightly | 30 minutes or more per target | Depth; corpus persisted between runs |
| Prune and coverage | Weekly | Minutes | `-merge=1` the corpus; report unreached code |

Persist the corpus in a cache or bucket, not in the main repository history, unless it is small. See `ci-cd-github-actions` for pipeline syntax.

## Anti-patterns

| Don't | Do instead | Why |
| :--- | :--- | :--- |
| Fuzz a remote or third-party service | Local builds of code you may test | It is an attack on someone else's availability |
| Fuzz without sanitizers | ASan plus UBSan at minimum | Most memory bugs do not crash on their own |
| Catch every exception in the harness | Catch only documented errors | Real bugs get swallowed |
| Publish crash artifacts from a public CI run | Keep artifacts private until triaged | A crash file can be an unpatched vulnerability |

## Verification checklist

- [ ] The basis for testing, the rules and the security contact are recorded; all targets are local builds.
- [ ] Each harness is deterministic, side-effect free and catches only documented errors.
- [ ] Builds use ASan and UBSan (or the language's equivalent), and a planted bug is detected.
- [ ] A seed corpus and dictionary exist, with no confidential data.
- [ ] A coverage report confirms the harness reaches the parsing logic.
- [ ] Every crash was reproduced, minimized, deduplicated and assigned.
- [ ] Fixed crashes are in the regression corpus and replayed in CI.
- [ ] CI runs replay and short fuzzing on pull requests and a longer batch on a schedule.
- [ ] Security-relevant crashes are private and routed to disclosure.

## Related

- Knowledge: `vulnerability-research`, `coordinated-disclosure`, `property-based-testing`, `c-systems-programming`, `cpp-testing`, `rust-testing`, `golang-testing`, `python-testing`, `memory-leaks`, `ci-cd-github-actions`, `sandbox-isolation`.
- Workflows: `/root-cause`, `/security-scan`.
- Agents: `test-engineer` (harness and regression tests), `security-guard`.
