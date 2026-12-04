---
name: kpbot-4plus1-architecture
description: Analyze and document software architecture with Kruchten's 4+1 view model. Use for architecture reports, codebase explanations, migration or optimization plans, and impact or effort estimates that need logical, process, development, physical, and scenario views kept consistent. Do not substitute this for a C4-only diagram or a deployment-only review.
---

# 4+1 Architecture Analysis

Name the standalone Markdown report after the software or repository being analyzed, e.g. `pypto-serving.md`, and use the product's name in its title. For a report spanning multiple repositories, use the system that owns the representative user-facing use case. Reserve `README.md` for a directory overview. When renaming a report, update incoming links and verify relative links and diagrams from its new path.

Organize the report around an observable goal of an external actor. After the title, brief scope and clickable table of contents, use this numbered order: **1. Use cases and scenarios (+1), 2. Logical view, 3. Process view, 4. Development view, 5. Physical view**. Number subsections hierarchically (1.1, 1.2, etc.) and link them from nested contents entries. Use stable anchors when the target renderer changes slugs for numbers, punctuation or translated headings.

See how one scenario runs through all five views in the [worked example report](references/example-report.md).

## Evidence and scope

- State the analyzed version, commit or date, platforms, and excluded areas.
- Label important statements as **fact**, **inference**, **estimate**, or **open question**.
- Prefer source code, release notes, official docs, build files, and tests over secondary descriptions.
- Treat scenarios as the consistency check: every important scenario should traverse components shown in the other four views.
- Separate public API, internal interface, and implementation kernel. Count them independently when estimating change.

### Handling deployment evidence

Collect only fields needed to explain the selected scenario. Read specific configuration keys and process columns. Avoid full environment dumps, credential stores, raw request bodies and command lines that may contain secrets. For launch and client examples, preserve option names, units and relevant limits. Use placeholders such as `<token>` for passwords, API keys, authorization headers and cookies, and synthetic payloads for user data.

Use consistent aliases across commands, tables and diagrams. For example, use `https://service-a.example.invalid` for the endpoint and `worker-1` for its worker throughout the report. Alias internal addresses, hostnames, customer paths, serial numbers, UUIDs and observed PID/PPID/TID values while preserving parent-child and network relationships. Cite deployment configuration by key or schema and include real identifying values only when needed and authorized for the named recipients.

Keep necessary raw observations in access-restricted temporary storage for the agreed retention period, then remove them. Before sharing, check the recipients and permitted fields, including error messages, trace links, diagram sources and attachments. Deliver the redacted report and reproducer.

## When evidence or tools are unavailable

- If you cannot read the repository, cite a versioned interface contract, release document or supplied source excerpt for the parts it covers. Retain all five view headings. Mark unsupported component names, paths and runtime behavior as open questions, and identify the evidence needed to answer each one.
- If `lscpu` is unavailable on the target Linux node, use readable target data such as `/proc/cpuinfo` and `/sys/devices/system/cpu/online`. Record the collection date and whether the values were visible inside a container or on the host. Mark hidden topology, unavailable quotas and unmeasured utilization as unknown. If you lack node access, cite any deployment configuration as intended placement and leave actual hardware unverified.
- If a diagram fails to render, keep its source and provide a plain-text diagram showing the same labeled relationships. For use cases, draw the system boundary with external actors outside and their goals inside. Preview the fallback in the delivery format and record which rendering failed.

## The five views in report order

### 1. Use cases and scenarios (+1)

Open with a UML use-case diagram. Put external actors outside the named system boundary and their observable goals in ovals inside it. Join each actor to its goals. Draw `«include»` or `«extend»` only when that relationship exists. Choose a representation that renders in the delivery format, such as a rendered PlantUML diagram or a vector drawing using UML notation.

Give each representative case a stable ID and each section a clear reference to the case it explains. Start with a normal case. Add a boundary, cancellation or fallback case when it changes the architecture under study. For each case record:

| Item | Evidence to capture |
| --- | --- |
| Actor, goal and trigger | Who invokes the system, through which interface, and what observable result counts as success. |
| Input and parameters | Concrete invocation or payload, data format or schema, effective options and applicable length, shape, count or size with units. Identify the source of significant defaults. |
| Service setup, when applicable | Give the operator’s launch command or equivalent effective configuration, including the served model or artifact, address, device placement, capacity and length limits where relevant. Pair it with a client invocation a reader can reproduce. |
| Output and termination | Actual or expected payload and format, observed length or count with units, and completion or error condition. Distinguish configured limits from measured values. |
| Evidence | Link the dated observation, request or trace ID, pinned test, or interface contract. Label fixtures, expected results, inferences and unobserved fields explicitly. |

Use these cases to decide what belongs in the other four views. Include a diagram in each view and select its type to answer that view's question.

### 2. Logical view — what the system does

Use a component, domain-class or state diagram to show user-visible capabilities, domain abstractions, ownership and dependencies. Identify extension points and invariants. For algorithm libraries, map index families, training/search/add flows, distance metrics, and persistence boundaries.

### 3. Process view — how it runs

Use a sequence, activity or swimlane diagram to trace runtime flows across processes, threads or workers. Name messages, synchronization, batch and failure boundaries. Mark hot paths, latency-sensitive paths, throughput paths and control-plane work.

### 4. Development view — how the code is organized

Use a package, module dependency or build graph. Map real directories, build targets, generated code, language bindings and tests. Label the dependency or artifact represented by each edge. For optimization work, identify dispatch layers, scalar references, architecture-specific kernels, registration points, and test/benchmark owners.

### 5. Physical view — where it runs

For deployed software, accompany the topology with a dated hardware inventory for the target node. Cover CPU model and cores, host memory, storage backing the workload, network interfaces and link speeds, and NPU/GPU models, counts and per-device memory where applicable. Identify which resources serve the use case. Distinguish host totals, container-visible resources and enforced limits. Record the source and mark hardware hidden by virtualization as unverified.

Map each service and replica to its deployment unit (bare metal, VM or container), CPU/memory allocation and accelerators. Within each unit show the process tree, principal thread roles, IPC and device ownership. Distinguish OS processes, threads, event-loop tasks and device-side execution. Separate source-derived roles from observed PID/PPID/TID identities and note unresolved mappings.

For Linux deployments, obtain `lscpu` on the node running the workload and capture the model, online logical CPUs, sockets, cores per socket, threads per core and NUMA layout. Report the target process's allowed CPU list separately from its cgroup CPU quota and period. Use both quota and period to express the local CPU-time budget in core equivalents.

For runtime CPU attribution, report the workload and phase, sample duration, node-wide utilization, service process-tree total, and leading processes and threads over the same window. State whether 100% represents one CPU, the whole node or a quota. Thread CPU is included in its process total. A point-in-time listing of lifetime-average process CPU cannot establish steady-state utilization or the busiest thread during a request.

Use a deployment or hardware topology diagram. Place processes, artifacts and data on the nodes or devices that host them. Show relevant CPUs/accelerators, instruction-set baselines, NUMA and memory hierarchy, storage, and feature detection. Distinguish compile-time specialization from runtime dispatch and portable fallback.

Close the physical view with a numbered, linked subsection explaining the host CPU's responsibilities in a representative use case from section 1. Trace the actor's input to its observable result. For each relevant phase, name the responsible process or thread, the work performed, and what crosses a device or service boundary. For CPU-only systems, identify the computation the CPU performs directly. Cite the code or configuration behind those assignments and use workload-matched measurements for claims about CPU cost or bottlenecks.

## Interface and effort inventory

For each proposed change, inventory:

1. Public interfaces whose observable contract changes.
2. Internal dispatch or abstraction interfaces that route the work.
3. Compute kernels that need new or modified implementations.
4. Build/configuration surfaces.
5. Correctness tests and benchmarks.

Do not call every function an "interface." Count a family once when signatures and implementation strategy are shared; list variants beneath it. Report both family count and concrete entry-point count when ambiguity matters.

Estimate effort as a range using person-days. State assumptions for target ISA, supported data types, tail handling, alignment, numerical tolerance, dispatch, test hardware, and benchmark coverage. Split work into analysis/design, implementation, integration/dispatch, correctness, performance validation, and documentation. Identify the critical path and the largest uncertainty.

## SIMD kernel characterization

For every kernel family, record:

- mathematical operation and output;
- data types and accumulation precision;
- access pattern, reuse, alignment, and arithmetic intensity;
- vectorizability, reduction or horizontal-operation cost, branch/tail behavior;
- expected bottleneck: compute, load/store bandwidth, latency, gather/scatter, shuffle, or conversion;
- relevant Arm ISA levels and instructions, with a portable fallback;
- numerical and correctness risks;
- benchmark dimensions and success metric.

Prefer structural optimizations before instruction substitutions: batch work, improve layout, fuse passes, reuse norms/tables, reduce conversions, and avoid gathers. For Arm, distinguish NEON/AdvSIMD, SVE, SVE2, dot-product, FP16/BF16, and I8MM capabilities instead of assuming all Arm machines support them.

## Deliverable check

Before finishing, verify:

- the clickable contents reaches every numbered section in order, starting with the use cases;
- the use-case diagram renders with actors, system boundary, goals and associations, and each other view has a legible diagram appropriate to its question;
- for each selected scenario, the same actor, input, parameters, format, size or length, output and evidence can be followed through responsibilities, runtime actions, code and physical placement; unavailable measurements remain labeled;
- the closing CPU summary names the owners of the work and identifies which costs have been measured;
- diagrams have legends and name real modules or interfaces;
- version-sensitive facts have citations;
- counts have an explicit counting rule;
- effort ranges are traceable to the inventory;
- recommendations include fallback, validation, and rollout criteria.
