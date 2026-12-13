---
name: legal-forensics
description: "Sovereign legal capability and evidentiary forensics: FRE 902 digital certification, accusation-to-proof pipeline, Civil RICO and Section 1983 claims modeling, 28-line legal paper generation, and deposition perjury pincers."
---

# Legal Forensics & Sovereign Litigation Capability (`legal_sdk`)

This skill empowers AI agents to execute industrial-grade legal engineering, forensic evidence certification, and litigation document synthesis using the `legal_sdk` Python library.

## When to Use
- Validating legal claims, preserving operator accusations, and enforcing the 12 fidelity invariants.
- Hashing and generating Federal Rule of Evidence 902(13)/(14) self-authenticating digital records manifests with 28 U.S.C. § 1746 penalty-of-perjury certificates.
- Building bidirectional evidence crosswalks (Exhibit ➔ Motion / Motion ➔ Exhibit) and converting missing proof into Rule 34 Requests for Production (RFPs).
- Constructing second-by-second chronological timelines, identifying prior inconsistent statements, and calculating temporal/physical impossibility traps.
- Modeling statutory causes of action: Civil RICO (18 U.S.C. § 1962), Civil Rights (42 U.S.C. § 1983 & Monell), CFAA (18 U.S.C. § 1030), and Fraud upon the Court (FRCP 60(d)(3)).
- Challenging judicial malfeasance and bias: Mandatory Disqualification and Recusal (28 U.S.C. §§ 144, 455), Void Order Vacatur ab initio (FRCP 60(b)(4)), Judicial Immunity Piercing (*Stump*, *Mireles*, *Forrester*, FCIA 1996, *Dennis v. Sparks*), and Writs of Mandamus (28 U.S.C. § 1651; *Bauman* factors).
- Auditing court docket integrity and ex parte tampering: detecting sequence omissions, unserved orders, timing inversions, and court reporter transcript alterations.
- Enforcing the Legal Assertion Doctrine: eliminating cowardly hedges, purging self-undermining qualifiers, and generating assertive, unhedged operative allegations that name actors without apology.
- Designing deposition cross-examination crucible sequences and inescapable perjury pincers (`ADMISSION` vs `PERJURY_DENIAL`).
- Formatting and paginating official 28-line numbered legal pleading paper.
- Calculating statutory treble damages, prejudgment interest, and adverse party exposure allocations.

## Core Python API

```python
from legal_sdk import (
    AccusationToProofPipeline,
    FRE902Engine,
    EvidenceMatrixCrosswalk,
    CivilRICOClaim,
    Section1983Claim,
    JudicialDisqualificationClaim,
    VoidOrderClaim,
    JudicialImmunityPiercingClaim,
    WritOfMandamusPetition,
    CourtRecordAuditor,
    LegalAssertionEngine,
    PleadingAssembler,
    DamagesCalculator,
    PerjuryPincerEngine,
    HolographicMeshDatabase,
)
```

## CLI Shortcuts (`apex-legal`)
- `apex-legal fre902 [files...] --case <id>`: Hash and certify ESI files.
- `apex-legal judicial recusal --judge <name> --grounds <reasons...>`: Generate 28 U.S.C. §§ 144, 455 disqualification affidavit.
- `apex-legal judicial void-order --judge <name> --docket-no <no> --grounds <reasons...>`: Generate Rule 60(b)(4) mandatory vacatur motion.
- `apex-legal judicial immunity --relief <type> --co-conspirators <names...>`: Analyze Stump/Mireles/FCIA 1996/Dennis v. Sparks immunity defeat.
- `apex-legal judicial mandamus --judge <name> --relief <order> --grounds <bauman_factors...>`: Formulate 28 U.S.C. § 1651 Writ of Mandamus.
- `apex-legal assertion-audit (--file <path> | --text "<content>") [--purged]`: Audit text against Legal Assertion Doctrine and purge cowardly hedges.
- `apex-legal docket-audit <docket_json_file>`: Detect sequence gaps, ex parte collusion, unserved orders, and timing inversions.
- `apex-legal bates --pages <n> --prefix <pre>`: Allocate sequential Bates ranges.
- `apex-legal damages --economic <amount> --treble --interest`: Compute damages & exposure.
- `apex-legal pleading --case <id> --title <title>`: Generate 28-line numbered pleading layout.
- `apex-legal info`: View system capability report.

## Portable Self-Contained Execution (Zero-Install)

The full zero-dependency `legal_sdk` engine is bundled directly inside `scripts/legal_sdk/`. On any transferred host without a global `apex-legal` install, execute directly via Python 3:

```bash
python3 scripts/apex_legal_cli.py info
python3 scripts/apex_legal_cli.py fre902 evidence.pdf --case FEDERAL-CIVIL-ACTION --json
python3 scripts/apex_legal_cli.py assertion-audit --text "Defendant committed wire fraud." --json
python3 scripts/apex_legal_cli.py citations filing.md --json
python3 scripts/apex_legal_cli.py damages --economic 100000 --treble --json
python3 scripts/apex_legal_cli.py bates --pages 25 --prefix PLTF
```
