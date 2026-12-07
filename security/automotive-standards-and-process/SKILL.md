---
name: automotive-standards-and-process
description: Map of automotive standards and process expectations relevant to a development tool - ISO 26262 tool confidence/qualification, ASPICE, ISO/SAE 21434, UNECE R155/R156, ISO 11898, ASAM - and what each implies for CANdb Studio. Use when planning the path to automotive-grade, writing quality/safety docs, or answering "what would an OEM or Tier-1 ask for?".
---

# Automotive standards and what they mean for us

CANdb Studio is a **software tool** used in development and test; it is not vehicle software. Its trust requirements come from tool-use contexts, not from ASIL allocation of the tool itself.

| Standard | Why it matters here | Practical consequence |
|----------|--------------------|-----------------------|
| **ISO 26262-8 clause 11** (software tool qualification) | Users may rely on our output (DBC edits, decode, logs) in safety-related work. Tool impact (TI) and tool error detection (TD) give a tool confidence level (TCL 1-3). | Provide: intended use statement, known-limitations list, validation test evidence, versioned releases, error-detection aids (validation warnings, round-trip checks). Aim: users can qualify us with "increased confidence from use" or validation. |
| **ASPICE (Automotive SPICE)** SWE.1-6, SUP.8/9/10, MAN.3 | Suppliers are assessed on traceability: requirements -> design -> code -> tests. | OpenSpec requirement/scenario ids <-> tests (comment `// spec: <capability>/<requirement>`), ADRs for design, reviews recorded in PRs, config management via git tags. |
| **ISO/SAE 21434** + **UNECE R155/R156** | Cybersecurity engineering and CSMS; supply chain of tools. | Threat model, SBOM, dependency policy, signed releases, vulnerability handling (SECURITY.md), no telemetry by default. |
| **ISO 11898-1/-2** | CAN / CAN FD protocol and physical layer. | Frame semantics per `can-protocol-fundamentals`. |
| **ISO 15765-2, 14229, SAE J1939** | Transport, diagnostics, heavy-duty. | See `automotive-protocols`. |
| **ASAM** (MDF4, XCP, A2L, ODS, OpenSCENARIO, etc.) | Interchange ecosystem. | Prefer open, documented formats; plan MF4 and A2L as import targets. |
| **Vector CANdb++ DBC** (de-facto) | Format ground truth for most OEMs. | Compatibility is a requirement; test against real CANdb++ output; document dialect deviations. |
| **MISRA / CERT guidance** | Coding standards in vehicle code; TS equivalents are style/safety lint. | Strict TS, no `any`, explicit error handling, ESLint rules as gates. |
| **Licences** (MIT, GPL, vendor SDK terms) | OEMs audit them. | Dependency licence review; vendor SDK redistribution terms recorded in ADRs. |

## Roadmap levers (hobby -> automotive-grade)
1. **Correctness evidence**: golden DBC corpus, round-trip + differential tests against reference tools, fuzzing of parsers, coverage thresholds in CI.
2. **Traceability**: OpenSpec requirements <-> tests <-> release notes; trace report script.
3. **Determinism & reproducibility**: pinned toolchain, reproducible builds, versioned file formats, recorded seeds.
4. **Tool qualification kit** (docs/quality/): intended use, TCL analysis, known issues, validation report per release.
5. **Security**: threat model, SBOM, signed `.vsix`, dependency policy, private vulnerability reporting.
6. **Interoperability**: ARXML/MF4/ASC import, DBC dialects, large-file performance targets.
7. **Process maturity**: protected `main`, mandatory reviews, CI gates, release checklist, semantic versioning with a deprecation policy.

Never claim compliance or certification. Say "designed to support" and list the evidence that exists.
