---
name: bounded-contexts-and-context-map-en
description: "Use when identifying and finalizing DDD Bounded Context boundaries and classifying Context Mapping patterns from project descriptions, ubiquitous_language.md, Event Storming outputs, or existing codebases to create or update terminology-manual/bounded-contexts-and-context-map-en.md. Use for English requests; for Korean requests use the bounded-contexts-and-context-map-ko skill."
license: MIT
metadata:
  author: "Jinhan Han (pathcraft - Path Creator)"
  version: "1.1.0"
  language: "en"
---

# Bounded Contexts & Context Map Generator (`terminology-manual/bounded-contexts-and-context-map-en.md`)

## Purpose & Core Principles
Derive **Contexts (natural settings)** → **Bounded Contexts (explicit linguistic & ownership boundaries)** → **Context Mapping (integration & translation strategies)** from project inputs, and produce or maintain **`terminology-manual/bounded-contexts-and-context-map-en.md`** as a living architecture document for PMs, domain experts, and developers.

### 3-Layer Concept Hierarchy
1. **Context**: The business or situational setting that determines what a word or concept means.
2. **Bounded Context**: An explicit **linguistic boundary** within which one Domain Model and Ubiquitous Language are internally consistent. Defined by semantic conflicts, write authority (source of truth), rate of change, and team ownership (Conway's Law) — not merely by modules or microservices.
3. **Context Mapping**: The explicit upstream/downstream dependencies, translation mechanisms (`ACL`, `OHS/PL`, etc.), and team collaboration contracts between finalized Bounded Contexts.

### Living Documentation Operating Principles
- **Default Output Path**: Save to `terminology-manual/bounded-contexts-and-context-map-en.md` unless another path is specified. (If file-writing tools are unavailable, output the complete copy-ready Markdown.)
- **Create vs. Update Mode**: Create the file if absent. If it already exists, preserve agreed boundaries while recording splits, merges, reclassifications, or pattern transitions in **Section 7 (Living Changelog)**.
- **Bidirectional Sync with `ubiquitous_language.md`**: If `terminology-manual/ubiquitous_language.md` exists, read it first and use its overloaded terms, contexts, and open questions as primary boundary signals. Conversely, whenever a Context is split, merged, or renamed, propose (or apply) corresponding updates to `ubiquitous_language.md`.
- **No Arbitrary Decisions or Fabrication**: Mark unverified team structures or integrations with `(Assumption)` and promote them to **Section 4 (Open Questions)**. Write `Verified — None` for genuinely inapplicable sections (e.g., no legacy systems, no To-Be changes).
- **No Forced Unification & No Example Leakage**: Separate models whenever the same term carries different semantics across areas (e.g., `Customer` in Sales vs. Shipping vs. Billing). Never leak this skill's reference examples into the output.

### Overloaded Term Separation Example (Reference Only)
| Term | Sales Context | Shipping Context | Billing Context |
|---|---|---|---|
| Customer | Prospect or account with contact info and purchase history | Delivery destination with receiving instructions | Billing entity with payment methods and credit terms |
| Product | Catalog item with descriptions, images, and pricing tiers | Physical item with weight, dimensions, and handling rules | Line item with price, tax category, and discount rules |
| Order | Quote or deal under negotiation | Shipment to be picked, packed, and dispatched | Invoice to be generated and collected |

---

## Step 0. Identify Input Type & Gather Context
Determine the input format first to avoid unnecessary back-and-forth.

- **A. Freeform Description (Chat)**: Check against the 5 intake questions below, fill what is known, and ask **only missing items in one batch**. If the user says `"just go ahead"`, mark inferences with `(Assumption)` and add them to Section 4.
- **B. Structured Document (`ubiquitous_language.md`, Event Storming, PRD)**: Generate the draft immediately without extra questions. Migrate boundary-relevant `(Assumption)`, `Unknown`, `?`, and open issues into Section 4.
- **C. Existing Codebase**: Scan directory structure, domain models, DB schemas, external API clients, and legacy areas to diagnose the **As-Is Map** honestly before proposing a **To-Be Map**.

### Intake Checklist (For Freeform Input)
1. **Core Capabilities**: What are the main business workflows, and which capability is the competitive edge (`Core`)?
2. **Team Ownership**: How many teams (or a solo/small single team) build and operate the system, and who owns policy decisions?
3. **External Systems & Legacy**: Which third-party services (payment gateways, auth, Slack/Discord, government APIs) or legacy systems must integrate?
4. **Write Authority & Operational Profiles**: Which areas own writes (source of truth) vs. downstream consumption (reporting, billing, notifications), and where do traffic load, release cadence, or security/compliance tiers diverge?
5. **Current Pain Points**: Where do term conflicts, deployment bottlenecks, legacy pollution, or cascading regressions occur?

---

## Step 1. Bounded Context Discovery & Finalization
Strictly follow **Stage 1 (Raw Candidates) → Stage 2 (Signal & Size Gate) → Stage 3 (5-Part Specification)**. Never write detailed I/O contracts before boundaries are finalized.

### Stage 1. Extract Raw Context Candidates (Subdomain & Purpose)
List business settings lightly using **only Item 1 (Subdomain & Single Core Purpose)** to prevent omissions and anchoring bias. *(Perform Stages 1–2 internally; output the consolidated summary table in Step 3, Section 1.)*

| Item | Criteria | Signal Source |
|---|---|---|
| **1. Strategic Classification & Purpose**<br>(Subdomain & Purpose) | `Core` / `Supporting` / `Generic` classification and the single core problem this Context solves | Holistic |

**Internal Candidate Format (Consolidated into Step 3, Section 1):**
| Candidate Context | Classification | Single Core Purpose |
|---|---|---|
| `<Candidate>` | `Core` / `Supporting` / `Generic` | `<One-sentence core purpose>` |

---

### Stage 2. 3-Signal Check & Sizing Gate (Finalize Boundaries)
**Default to merging.** Evaluate Stage 1 candidates through the 3 signals and sizing gate below to finalize Bounded Contexts.

#### 1) 3 Boundary Signals
1. **Linguistic Signals** — *Semantics, Lifecycle & Rules Separation*
   - The same term carries different **attributes, states (lifecycles), or business rules (invariants)** across areas (e.g., `if type == ...` branching or unused fields piling up).
   - Communication between groups requires mental translation ("When you say X, do you mean Y?").
   - A core concept in one area has no analog in another.
2. **Organizational & Cognitive Signals** — *Authority, Actors & Cognitive Load Separation*
   - **Policy Ownership**: Different teams, departments, or stakeholders hold decision-making authority over business rules.
   - **Actor Handoff**: An actor hands off a work object to a different owner or operational stage.
   - **Cognitive Load Limit**: The combined concepts and invariants exceed what a single team or individual developer can safely hold in mind and evolve together. *(For solo/small single-team projects, use this criterion in place of team count.)*
3. **Technical & Operational Signals** — *Consistency, Load, Deployment & Security Separation*
   - **Transaction Consistency & Data-Purpose Shift**: Strong ACID write sources diverge from downstream read/visualization/billing/notification areas after a Pivotal Event (Eventual Consistency).
   - **Traffic & Scaling Profile**: Workload patterns diverge sharply (e.g., read-heavy bursts vs. write-intensive mutations, real-time APIs vs. async batch jobs).
   - **Deployment Cadence & Fault Isolation**: Release/change frequencies differ markedly, or external API, file-system, and third-party failures must be isolated from core workflows.
   - **Security/Compliance Tier & Storage Fit**: Access control, encryption, or regulatory tiers (e.g., PCI, HIPAA/privacy) or storage models (Relational / Document / Event Store) differ.

#### 2) Hard-Stop Merge Rules (If ANY is YES, Do Not Split)
- **Single ACID Transaction Required**: A and B must succeed or roll back atomically in one transaction.
- **Synchronized Co-Change Required**: Changing one business policy consistently forces simultaneous edits and deploys to both A and B.
- **Naive Entity/Table Split**: Splitting solely because database tables or nouns differ (e.g., `User`, `Board`, `Card`, `Comment` within one workflow).
- **No Independent Invariants**: Holds only supporting attributes (tags, attachments, simple preferences) with no independent business rules.

#### 3) Split Approval Rules (Apply Only After Passing Hard-Stop Merge Rules)
- **Standalone Split**: Split immediately if there is a **clear linguistic conflict** (same word, different semantics/fields) OR the area stands on its own as an independent product/capability.
- **Convergent Signal Split**: Even without sharp term conflict, split if **2 or more signals** across Organizational/Cognitive and Technical/Operational converge at the same seam.
- Otherwise, merge into the owning Context and record a one-line rationale.

#### 4) Size Guardrails (Final Sanity Check)
- **Total Bounded Contexts**: **2–5** for small/MVP systems, **4–8** for medium systems. If exceeded, audit for naive CRUD over-splitting and merge.
- **Core Aggregates per Context**: Keep **1–5** core aggregates per Context. Delete if 0; review for splitting if 6+ with unrelated flows.

---

### Stage 3. Specify Finalized Bounded Contexts (Items 2–5)
Carry forward each finalized Context's **Item 1 (Strategic Classification & Purpose)** and complete **Items 2–5**:

| Item | Criteria | Signal Source |
|---|---|---|
| **2. Owner & Stakeholders** | Policy decision-maker, owning team/role, impacted stakeholders, and compliance/security requirements | Organizational & Cognitive |
| **3. Ubiquitous Language & Write Authority** | Core terms valid inside this boundary and entities/data for which this Context holds exclusive write authority (Source of Truth) | Linguistic + Technical & Operational |
| **4. Core Behaviors & I/O Contracts** | • **Inbound**: Primary Commands and Queries handled<br>• **Outbound**: Domain Events published and APIs exposed | Technical & Operational |
| **5. Out of Scope** | Adjacent responsibilities explicitly excluded and delegated to other Contexts | Linguistic + Organizational & Cognitive |

---

## Step 2. Context Mapping Pattern Selection (4 Stages + Verification Matrix)

The 9 Context Mapping patterns are determined **not by tech stack**, but by **(1) Power Asymmetry (Negotiating Leverage), (2) Coordination Overhead, and (3) Core Domain Pollution Risk**.  
*(For solo-developer or single small-team projects, evaluate upstream strategy by **number of consuming Contexts and change coupling** instead of team count, and apply power asymmetry at external system and legacy boundaries.)*

Follow **Stage 1 → Stage 4** in order, and document **both mandatory items** for every chosen pattern.

### Stage 1. Integration Viability & Legacy Triage
- **`Separate Ways`** — *Notation: No diagram edge (when intentionally declining integration, record `A ✕ B (Decoupled)` in Section 6)*
  - **When**: Coordination, security, and release overhead exceeds duplication cost, and the shared capability is non-core to both sides.
  - **Mandatory Items**:
    1. **Cost-Benefit Rationale**: Explicit justification for why duplication is cheaper than integration.
    2. **Strict Isolation Rule**: Zero API calls, event subscriptions, shared DB access, or shared libraries between the two Contexts.
- **`Big Ball of Mud`** — *Notation: Explicit `[Big Ball of Mud]` isolation boundary*
  - **When**: Interfacing with an entangled legacy system lacking clear model boundaries.
  - **Mandatory Items**:
    1. **Isolation & Access Guardrail**: Physical/logical boundary around the legacy area + strict ban on direct DB JOINs or unmanaged reads from new Contexts.
    2. **Mandatory `ACL` Pairing**: Every new Context communicating with this area must place an `ACL` at its boundary.

### Stage 2. Relationship Symmetry & Write Authority
#### 1) Symmetric Collaboration (Very Low Coordination Cost, No U/D)
- **`Partnership`** — *Notation: `Context A <--[Partnership]--> Context B`*
  - **When**: Two Contexts are tightly coupled in the domain and both teams co-plan features and synchronize releases with equal say.
  - **Mandatory Items**:
    1. **Symmetric Notation**: Explicitly marked as bidirectional without Upstream/Downstream hierarchy.
    2. **Joint Release & Exit Criteria**: Synchronized release schedule, shared E2E test bar, and exit criteria for transitioning to `OHS/PL` or `C/S` once boundaries stabilize.
- **`Shared Kernel` (`SK`)** — *Notation: `Context A <--[SK]--> Context B`*
  - **When**: Two closely collaborating teams require 100% identical **Value Objects or primitive types** where translation cost exceeds coupling cost. **Never share mutable Entities or Aggregates** (use `C/S` or `OHS + PL` instead).
  - **Mandatory Items**:
    1. **Minimal Scope Boundary**: Explicit list of shared files, packages, Value Objects, or schemas (confirming zero Entities/Aggregates).
    2. **Joint Governance**: Mutual approval requirement (e.g., `CODEOWNERS`) and mandatory cross-context automated test pass before merge.

#### 2) Asymmetric Relationship (Most Production Cases) — *Notation: `Upstream(U) --> Downstream(D)`*
- Assign **`Upstream (U)`** to the Context that holds **exclusive write authority** and supplies data/events first, and **`Downstream (D)`** to the consuming Context that depends on Upstream to complete its workflow.
- If the same pair of Contexts has a **separate reverse flow where write authority flips** (e.g., snapshot export vs. full workspace restore), do not collapse them into one edge — document each direction as a separate diagram edge and Section 6 contract row.
- Proceed to **Stage 3 (Upstream Strategy)** and **Stage 4 (Downstream Strategy)**.

### Stage 3. Upstream Provisioning Strategy
- **`Customer-Supplier` (`C/S`)**
  - **When**: **1–2 internal consuming teams (or Contexts)** and Upstream can prioritize Downstream needs in its backlog.
  - **Mandatory Items**:
    1. **Explicit U/D Direction**: Clearly identify Supplier (`U`) and Customer (`D`).
    2. **Contract Verification**: Automated protection (e.g., Consumer-Driven Contract Tests) and backlog negotiation workflow.
- **`Open Host Service` (`OHS`)**
  - **When**: **3+ consuming teams (or Contexts)** or external consumers where bespoke 1:1 integration does not scale.
  - **Mandatory Items**:
    1. **Standard Protocol & Versioning**: Consumer-agnostic public interface (REST, gRPC, event bus) with versioning, backward compatibility, and a `Deprecation Policy`.
    2. **Pair with `Published Language`**: Recommend pairing with `PL` to prevent interpretation drift.
- **`Published Language` (`PL`)**
  - **When**: Multiple Contexts exchange data/events using a shared, documented contract (typically paired with `OHS`).
  - **Mandatory Items**:
    1. **Language-Neutral Schema**: Machine-validated formal schema (Protobuf, Avro, OpenAPI, JSON Schema) with explicit version.
    2. **No Internal Model Leakage**: Separate external exchange DTOs/schemas from internal DB tables.

### Stage 4. Downstream Defense Strategy
- **`Anti-Corruption Layer` (`ACL`)**
  - **When**: Downstream is a **`Core` Domain** OR Upstream is a pollution source (legacy, third-party payment gateway, uncontrollable system) whose vocabulary would corrupt the internal model.
  - **Mandatory Items**:
    1. **Translation & Discard Rules**: Explicit mapping from external terms to internal Ubiquitous Language + list of external fields ignored/discarded at the boundary.
    2. **Enforced Placement**: Placed inside Downstream's infrastructure/adapter layer (`Adapter + Translator + Facade`) to keep the Domain Layer pure.
- **`Conformist` (`CF`)**
  - **When**: Upstream cannot be negotiated with (government APIs, dominant platforms) and building a translation layer yields no real value.
  - **Mandatory Items**:
    1. **Accepted Dependency Risk**: Explicit record that Downstream adopts Upstream's model as-is and absorbs all breaking-change refactoring costs.
    2. **Non-Core Precondition**: Confirmed that Downstream is a `Supporting` or `Generic` subdomain, never `Core`.

### Quick Pattern Selection Matrix (9 Patterns · 8 Decision Branches)
| Decision Question | Answer | Pattern |
|---|---|---|
| Is building independently cheaper than integrating? | Yes | `Separate Ways` |
| Is it an entangled legacy system needing isolation? | Yes | `Big Ball of Mud` (+ Downstream `ACL`) |
| Must two teams co-plan and synchronize releases equally? | Yes | `Partnership` |
| Are two teams tightly aligned and sharing immutable Value Objects? | Yes | `Shared Kernel (SK)` |
| Must Upstream serve 3+ Downstream teams/Contexts? | Yes | `OHS` + `Published Language (PL)` |
| Can Upstream prioritize Downstream requests in its backlog? | Yes | `Customer-Supplier (C/S)` |
| No leverage over Upstream + must protect our `Core` Domain? | Yes | `Anti-Corruption Layer (ACL)` |
| No leverage over Upstream + non-core (`Supporting`/`Generic`) saving translation cost? | Yes | `Conformist (CF)` |

---

## Step 3. Generate or Update `terminology-manual/bounded-contexts-and-context-map-en.md` (Output Template)
Follow the exact template below. Write `Verified — None` for any section that genuinely does not apply.

````markdown
# <Project Name> Bounded Contexts & Context Map

> Last Updated: <YYYY-MM-DD> | Purpose: Single source of truth for domain boundaries and integration contracts across PMs, domain experts, and developers  
> Input Source: <e.g., terminology-manual/ubiquitous_language.md, Event Storming output>

---

## Part A. Strategic Boundaries & Context Map (PMs · Domain Experts · Developers)

### 1. Raw Candidates → Finalized Boundaries Summary
| Candidate Context | Classification | Single Core Purpose | Decision (Keep/Merge/Split) | Rationale (Signals & Merge Rules) |
|---|---|---|---|---|
| `<Candidate>` | `Core` / `Supporting` / `Generic` | `<One-sentence purpose>` | `<Keep / Merge (→ Target) / Split>` | `<One-line rationale>` |

### 2. As-Is Context Map (Honest Current-State Diagnosis)
> Depict current organizational dynamics, legacy systems (`Big Ball of Mud`), and unavoidable `Conformist` links honestly.

```mermaid
flowchart LR
  A["<Context A (Core · Owner)>"] -->|"U: OHS/PL → D: ACL"| B["<Context B (Supporting · Owner)>"]
```

### 3. To-Be Context Map (Target Architecture Roadmap)
> Show planned transitions from high-friction couplings (`Partnership`, `SK`, `Big Ball of Mud`) toward loose coupling (`OHS+PL`, `ACL`). (Write `Verified — None` if identical to As-Is.)  
> Retain every As-Is Context and external system node unless explicitly retired; if any node is removed or merged, add a one-line rationale below the diagram.

```mermaid
flowchart LR
  A["<Context A>"] -->|"U: OHS/PL → D: ACL"| B["<Context B>"]
```

### 4. Open Boundary & Integration Questions
| Priority | Related Contexts | Ambiguity or Conflict | Decision Owner | Confirmation Question |
|---|---|---|---|---|
| `<[High]/[Medium]/[Low]>` | `<Context A ↔ B>` | `<(Assumption) or boundary conflict>` | `<PM / Architect / Tech Lead>` | `<Concise yes/no or multiple-choice question>` |

---

## Part B. Context Specifications & Integration Contracts (Developers · Architects)

### 5. Finalized Bounded Context 5-Part Specifications
#### `<Context Name>` (`<Core / Supporting / Generic>`)
| Item | Specification |
|---|---|
| **1. Strategic Classification & Purpose** | `<Classification + single core purpose>` |
| **2. Owner & Stakeholders** | `<Decision-maker, owning team/role, stakeholders, compliance requirements>` |
| **3. Ubiquitous Language & Write Authority** | `<Core terms + entities/data with exclusive write authority>` |
| **4. Core Behaviors & I/O Contracts** | • **Inbound**: `<Commands / Queries>`<br>• **Outbound**: `<Domain Events / APIs>` |
| **5. Out of Scope** | `<Responsibilities explicitly delegated to other Contexts>` |

### 6. Context Mapping Contracts & Guardrails
| Relationship (Direction) | Pattern | Selection Rationale (Leverage · Overhead · Pollution Risk) | Mandatory Pattern Items (2) | Guardrails (Forbidden Actions) |
|---|---|---|---|---|
| `<A --> B>` | `<Pattern>` | `<One-line org/domain rationale>` | 1) `<Mandatory item 1>`<br>2) `<Mandatory item 2>` | `<e.g., No direct JOINs on legacy DB>` |

### 7. Boundary Evolution Changelog (Living Changelog)
| Date | Change Type | Before | After | Rationale (Triggered Signal) | Impacted Contracts / Teams |
|---|---|---|---|---|---|
| `<YYYY-MM-DD>` | `<Initial / Split / Merge / Reclassify / Pattern Shift>` | `<Previous boundary/pattern>` | `<New boundary/pattern>` | `<Reason>` | `<Impact scope>` |
````

---

## Step 4. Boundary Evolution Rules (Update Mode)
When updating an existing `terminology-manual/bounded-contexts-and-context-map-en.md`, apply and log changes in **Section 7** when these signals appear:
- **Split**: A Context accumulates 6+ core aggregates, develops internal term conflicts, or suffers cross-team edit bottlenecks → split and assign a Context Mapping pattern to the new edge.
- **Merge**: Two Contexts owned by the same team always co-change and co-deploy with unnecessary translation overhead → merge.
- **Reclassify**: A `Generic`/`Supporting` subdomain becomes `Core` due to business strategy → plan a To-Be transition from `Conformist` to `ACL`.
- **Pattern Shift**: Consumers grow to 3+ → evolve `C/S` to `OHS + PL`; `Partnership` exit criteria met → transition to `OHS + PL` or `C/S`.
- **Reverse Sync to `ubiquitous_language.md`**: Whenever a Context splits, merges, or is renamed, propose (or apply) updates to `terminology-manual/ubiquitous_language.md` **Sections 1, 2 (Context column), 5, and 8**.

---

## Step 5. Pre-Output Self-Check
Verify every item before saving or outputting `terminology-manual/bounded-contexts-and-context-map-en.md`:

- [ ] **Output Path & Bidirectional Sync**: Saved to `terminology-manual/bounded-contexts-and-context-map-en.md`; if `terminology-manual/ubiquitous_language.md` exists, terms, overloaded terms, and **Domain Event names (Section 5 Outbound Events ↔ Glossary Section 7)** match 100%, and any boundary change flags reverse sync items.
- [ ] **Causal Pipeline Followed**: Executed `Stage 1 (Subdomain/Purpose candidates)` → `Stage 2 (3 signals + sizing gate)` → `Stage 3 (5-part spec)` with zero naive CRUD over-splitting.
- [ ] **Size Guardrails Passed**: 2–5 Contexts (small) / 4–8 (medium), and 1–5 core aggregates per Context.
- [ ] **Mandatory Pattern Items Complete**: Every row in Section 6 includes both mandatory pattern items and explicit guardrails.
- [ ] **As-Is / To-Be Continuity & No Fabrication**: Separated As-Is and To-Be without silently dropping As-Is nodes; marked inferences `(Assumption)` in Section 4; used `Verified — None` for inapplicable sections.
- [ ] **No Example Leakage**: None of the skill's reference examples (`Sales`, `Shipping`, `Billing`, `PCI`, `HIPAA`) leaked into the output.
