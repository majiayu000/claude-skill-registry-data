---
name: threat-modeling
description: Model the threats to an application or feature with STRIDE - data-flow diagram, assets, trust boundaries, abuse scenarios, prioritisation and verifiable controls. Use before a sensitive change or at the start of a security audit.
---

# Threat modelling (STRIDE)

## Goal
Identify what can go wrong before it happens, and link every threat to a testable control.

## Procedure
1. **Scope**: the whole application or a feature (login, payment, upload, geolocation, administration).
2. **Data-flow diagram** in Mermaid: external actors, processes, stores, flows, trust boundaries (browser ↔ API, API ↔ database, API ↔ provider).
3. **Assets**: accounts and sessions, personal data, payments, positions, secrets, availability, integrity of business data.
4. **STRIDE** on every flow that crosses a boundary:

| Category | Question | Examples |
|---|---|---|
| Spoofing | Can someone pretend to be someone else? | token theft, unsigned webhook |
| Tampering | Can data be modified? | price sent by the client, editable role |
| Repudiation | Can an action be denied? | payment without an audit log |
| Information disclosure | Can someone read what they should not? | IDOR, verbose errors, logs |
| Denial of service | Can the service be made unavailable? | no rate limit, costly queries |
| Elevation of privilege | Can someone gain more rights? | admin route without a server-side check |

5. **Business abuse scenarios**: fraud, quota bypass, enumeration, promotion abuse.
6. **Prioritisation**: likelihood × impact (high / medium / low), justified.
7. **Controls**: existing (evidence in the code) or recommended, and the test that verifies it.

## Threat register
| ID | Element | STRIDE | Scenario | Likelihood | Impact | Existing control | Recommended control | Test |
|---|---|---|---|---|---|---|---|---|
| T-01 | Orders API | I | B reads A's order through its id | high | high | none | filter by userId | cross-user 404 test |

## Example diagram
```mermaid
flowchart LR
  U[Mobile client] -- HTTPS + JWT --> API
  subgraph Server trust zone
    API --> DB[(PostgreSQL)]
    API --> Q[Task queue]
  end
  API -- signed webhook --> PSP[Payment provider]
```

## Rules
No exploitation. Active tests need explicit authorisation, scope, environment and window in the profile. Flag the areas not analysed.
