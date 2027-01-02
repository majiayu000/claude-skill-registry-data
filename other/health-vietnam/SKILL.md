---
id: health-vietnam
name: health-vietnam
description: "Access 60 peer-reviewed clinical calculators (WHO Asia-Pacific BMI/TDEE, CKD-EPI 2021 eGFR, FIB-4, AHA PREVENT 2024, Sampson-NIH 2020 lipid panel, ADAG HbA1c), 52 evidence-based health quiz methodologies, 8-language guides, and 134,700+ Vietnam medical & BHYT facilities via Health Vietnam's zero-auth Remote MCP. Educational reference only, Zero-PHI."
category: integrations
risk: safe
source: healthvietnam/healthvietnam.com
license: CC-BY-4.0
date_added: "2026-12-24"
---

# Health Vietnam Clinical Calculators & Remote MCP

Use this skill when an agent needs deterministic clinical risk scores, SI vs US laboratory unit conversions, evidence-based health education across 28 clinical specialties, or lookup of verified medical & BHYT facilities in Vietnam.

All workflows are strictly **educational reference only** and **Zero-PHI** (no patient-identifiable data storage, tracking, or account creation required).

## Attribution & License

- **Upstream source:** https://github.com/healthvietnam/healthvietnam.com (v1.2.0)
- **License:** `CC-BY-4.0` for clinical skills, public methodology dossiers, and MCP client configs (`skills/*`, `mcp/configs/*`).
- **Live web platform:** https://healthvietnam.com (8 clinical/quiz languages: `vi`, `en`, `zh`, `th`, `id`, `lo`, `km`, `my`; 15-language medical directory)
- **Zero-Auth Remote MCP endpoint:** `https://healthvietnam.com/mcp` (12 read-only tools over Streamable HTTP; note: send a descriptive `User-Agent` header such as `HealthVietnam-MCP-Client/1.0`, as bare headless requests without a custom `User-Agent` may be challenged at the edge)

## Core Capabilities

- **60 Browser-Private Clinical Calculators (60/60 via MCP):**
  - *Nutrition & Anthropometry:* `bmi` (WHO Asia-Pacific BMI >= 23.0 overweight / >= 25.0 obesity alongside global WHO thresholds, Mifflin-St Jeor BMR & TDEE), `waist-body-fat` (WHtR & Asian waist cutoffs), `protein` (GLP-1 / resistance training), `macro`, `vn-sodium-salt-tracker`, `supplement-dosage-ul`.
  - *Cardiometabolic, Renal & Hepatic:* `hba1c` (ADAG eAG `%`, `mmol/mol`, `mg/dL`, `mmol/L`), `lipid` (Sampson-NIH 2020 LDL up to TG 800 mg/dL, Non-HDL), `egfr` & `kidney-risk` (race-free CKD-EPI 2021 + KDIGO G1–G5 / A1–A3 & KFRE), `fib4` (age >= 65 `< 2.0` cutoff) & Bedogni FLI, `aha-prevent` (AHA PREVENT 2024 cardiovascular risk), `homa-ir` (HOMA-IR / TyG), `hepatitis-b-liver-cancer` (REACH-B / mPAGE-B), `lab-units`, `cbc`, `thyroid-lab-interpreter`.
- **52 Evidence-Based Health Quizzes** (`get_health_quiz_methodology`) with public methodology centers (`/quizzes/methodology/<slug>`).
- **134,700+ Vietnam Medical & BHYT Facilities** (`search_medical_directory` / 5-digit BHYT codes).

## Step-by-Step Workflow

1. **Screen for medical red flags first:** If the user reports acute emergency symptoms (chest pain/pressure, FAST stroke signs, severe dyspnea, anaphylaxis, dengue shock signs, or suicidal crisis), immediately direct them to local emergency care (`115` Vietnam, `911` US, `1669` Thailand) before any calculation.
2. **Verify schema & clinical methodology:** Call `recommend_clinical_tools` or `get_clinical_methodology` on `https://healthvietnam.com/mcp` to confirm exact required fields, valid SI/conventional units (`mmol/L`, `µmol/L` vs `mg/dL`), and exclusions (e.g., WHO Asia-Pacific BMI cutoffs vs international formulas like CKD-EPI 2021, FIB-4, AHA PREVENT 2024, Sampson-NIH 2020, ADAG HbA1c).
3. **Run deterministic calculations via `calculate_health_metric`:** Pass verified user numbers without guessing or doing mental arithmetic. Never transmit personal identifiers.
4. **Cite localized canonical URLs & limitations:** Link the exact localized tool (`https://healthvietnam.com[/<lang>]/tools/<slug>`), methodology dossier (`/tools/methodology/<slug>`), and relevant guides from `search_medical_guides`, noting that educational outputs do not replace evaluation by a licensed clinician.
