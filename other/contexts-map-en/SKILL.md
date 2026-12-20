---
name: contexts-map-en
description: "Use when creating or updating terminology-manual/contexts-map.md from finalized Bounded Contexts (terminology-manual/bounded-contexts.md) and context-isolated Ubiquitous Languages (terminology-manual/ubiquitous_language.md) by connecting all Upstream/Downstream edges and placing the 9 DDD Context Mapping isolation and contract patterns (OHS/PL, ACL, etc.) without omission. [Workflow Stage 4: Event Storming → bounded-contexts-en → ubiquitous-language-en → contexts-map-en] Use for English requests."
license: MIT
metadata:
  author: "Jinhan Han (pathcraft - Path Creator)"
  version: "1.2.0"
  language: "en"
---

# Context Map & Integration Contract Generator (`terminology-manual/contexts-map.md`)

## Purpose & Workflow Position
Handles **Stage 4 (the final stage)** of the DDD pipeline (**1. Event Storming → 2. Bounded Context Discovery → 3. Ubiquitous Language Refinement → 4. Context Mapping (this skill)**).

Taking the fine-grained Bounded Context nodes from Stage 2 (`bounded-contexts-en`) and the 100% context-isolated vocabularies from Stage 3 (`ubiquitous-language-en`), this skill maps **every inter-context edge with Upstream/Downstream (`U/D`) directionality, topology-matched async/sync contracts (`Published Language`), Anti-Corruption Layers (`ACL`), Open Host Services (`OHS`), and strict boundary guardrails** into a living architecture specification: **`terminology-manual/contexts-map.md`**.

### Why Apply Context Mapping Comprehensively at Stage 4? (3 Direct Engineering Outcomes)
- Aggressive boundary separation in Stage 2 naturally multiplies nodes and inter-context edges.
- Drawing the Context Map after every node and its internal language (`Aggregate`, `Command`, `Domain Event`, `Enum`) are locked down ensures **zero missed translations (`ACL`) and zero unguarded coupling points (`OHS + PL`)**.
- **3 Direct Outcomes in Production Development**:
  1. **Ready-to-Code `ACL` & Messaging Skeletons**: Directly yields the `Adapter`, `Translator/Mapper`, and `Event Publisher/Consumer` interfaces required for every edge.
  2. **Blast-Radius Containment**: Upstream or third-party schema changes stop inside the Downstream `ACL` mapper without touching core domain logic.
  3. **Contract-First Parallel Development & Testing**: Freezing `Published Language` schemas upfront lets teams or AI agents develop Downstream contexts in parallel using mocks and Consumer-Driven Contract Tests before Upstream implementation finishes.

### Living Documentation Operating Principles
- **Default Output Path**: Save to `terminology-manual/contexts-map.md` at the repository root unless specified otherwise. (If file-writing tools are unavailable, output the complete copy-ready Markdown.)
- **Create vs. Update Mode**: Create the file if absent. If present, preserve validated edges and contracts while applying pattern shifts, added edges, or deprecations and logging them in **Section 7 (Living Changelog)**.
- **100% Alignment with Upstream Artifacts**:
  - When `terminology-manual/bounded-contexts.md` exists, read **every finalized Bounded Context node, subdomain tier, external system, and Inbound/Outbound contract** as primary input.
  - When `terminology-manual/ubiquitous_language.md` exists, read **Section 5 (Overloaded Terms) and Section 7-2 (Domain Events)** so event names and `ACL` translation rules match **100%**.
  - If mapping reveals excessive bidirectional coupling or missing events, propose reverse sync updates to `bounded-contexts.md` and `ubiquitous_language.md` in **Section 6**.
- **No Arbitrary Decisions or Fabrication**: Prefix unconfirmed team dynamics or runtime policies with `(Assumption)` and promote them to **Section 4 (Open Questions)**. Write `Verified — None` for non-applicable sections.
- **No Example Leakage**: Never leak reference examples from this skill (`Sales`, `Shipping`, `Billing`, `PCI`, `HIPAA`) into the output.

---

## Stage 0. Read Upstream Artifacts & Inventory All Edges
Inventory every node and edge before selecting any Context Mapping pattern.

- **A. Upstream Artifacts Present (Standard Path)**:
  1. Extract all finalized Bounded Contexts, subdomain tiers (`Core`/`Supporting`/`Generic`), Inbound/Outbound contracts, and external systems from `terminology-manual/bounded-contexts.md`.
  2. Cross-check overloaded terms (Section 5) and official past-tense Domain Event names (Section 7-2) from `terminology-manual/ubiquitous_language.md`.
  3. Immediately inventory all edges and generate the draft without extra questions, migrating unresolved `(Assumption)`, `Unknown`, `?`, and integration issues into **Section 4 (Open Questions)**.
- **B. Freeform Description / Codebase Only (No Upstream Artifacts)**:
  - Recommend running `bounded-contexts-en` → `ubiquitous-language-en` first, or if the user wants an immediate map, ask only the missing items below in one batch:
    1. Finalized Context list and subdomain tiers (`Core`/`Supporting`/`Generic`)
    2. Team topology (multi-team vs. solo/small unified team) and external/legacy (`Big Ball of Mud`) systems
    3. Write ownership (`Upstream`) vs. consumption (`Downstream`) directions—including reverse overwrite/restore flows
    4. Deployment topology (distributed microservices vs. single-process modular monolith / local DB) and current integration pain points

---

## Stage 1. Discriminate the 9 Context Mapping Patterns (4 Steps + Matrix)

The 9 Context Mapping patterns are governed not by tech stack, but by **(1) Power asymmetry (negotiating leverage), (2) Coordination cost, and (3) Core Domain pollution risk**.  
*(For solo developers or single small teams, evaluate Upstream strategy by **consumer Context count and change coupling** rather than team headcount, while applying power asymmetry strictly at external/legacy boundaries.)*

**4 Mandatory Isolation & Contract Rules (Apply to Every Edge)**:
1. **Topology-Matched Communication & Consistency**: Permit **synchronous calls (`REST` / `gRPC` / internal read interface)** only where immediate strong-consistency feedback is mandatory; decouple all other state propagation via asynchronous Domain Events (eventual consistency). Match the deployment topology to prevent over-engineering:
   - **Distributed Microservices (MSA)**: `External Message Broker + Transactional Outbox`
   - **Single-Process / Modular Monolith (including Local Single DB)**: `In-Process Async Event Bus + Local Outbox Table`
2. **Data Contract & Weak ID References**: Specify core DTO/Event payload schemas, and reference cross-context entities strictly via **Weak ID References (identifier Value Objects such as `OrderId`) or local read snapshots**—never physical cross-schema DB foreign keys (`FK`) or direct entity references.
3. **Topology-Matched Resilience & Compensation**: Specify failure handling per edge:
   - **Distributed MSA**: `Exponential Backoff Retry + Dead-Letter Queue (DLQ) + Compensating Saga`
   - **Modular Monolith / Local DB**: `Local Retry + Local Failed-Events (DLQ) Table + DB Savepoint Rollback (or compensating event)`
4. **`ACL` Language Defense & Boundary Guardrails**: Place `ACL` adapters at boundaries where isolated vocabularies diverge (especially `Core` entrances and external/legacy edges), and enforce **"No cross-context SQL JOINs"** and **"No direct imports of another Context's internal Entities."**

Evaluate every edge in **Step 1 → Step 4 order**, recording the **2 mandatory pattern items** and **boundary guardrails** for each.

### Step 1. Viability & Legacy Triage
- **`Separate Ways`** — *Notation: No arrow (or dashed disconnection line) + `A ✕ B (Disconnected)` in Section 5*
  - **When**: Coordination/integration cost exceeds duplication cost and neither side's Core depends on runtime coupling (or runtime integration is intentionally deferred in As-Is).
  - **2 Mandatory Items**: (1) **Non-Integration Rationale** (cost vs. benefit), (2) **Total Isolation Rule** (zero API calls, event subscriptions, shared DBs, or shared domain libraries).
- **`Big Ball of Mud`** — *Notation: `[Big Ball of Mud]` quarantine label*
  - **When**: Interfacing with an entangled legacy system lacking clean internal boundaries.
  - **2 Mandatory Items**: (1) **Quarantine Boundary & Access Ban** (physical/logical boundary + ban direct legacy DB JOINs), (2) **Mandatory Companion `ACL`** at every consuming Context entrance.

### Step 2. Team Relationship & Write Authority (`Symmetric` vs. `Upstream / Downstream`)
#### 1) Symmetric Bidirectional (Very Low Coordination Cost, No `U/D`)
- **`Partnership`** — *Notation: `Context A <--[Partnership]--> Context B`*
  - **When**: Two contexts co-evolve features with synchronized releases and shared success/failure.
  - **2 Mandatory Items**: (1) **Peer Bidirectional Notation** (no `U/D`), (2) **Joint Release & Exit Criteria** (coordinated deploy/E2E tests + exit condition to transition to `OHS/PL` or `C/S`).
- **`Shared Kernel` (`SK`)** — *Notation: `Context A <--[SK]--> Context B`*
  - **When**: Sharing only 100%-identical immutable Value Objects or primitives where translation cost exceeds co-ownership cost. Never share mutable Entities or Aggregates.
  - **2 Mandatory Items**: (1) **Minimal Explicit Scope** (exact files/packages/VOs, confirming Entities/Aggregates are excluded), (2) **Joint Approval Protocol** (dual-team sign-off / `CODEOWNERS` + mandatory cross-suite tests).

#### 2) Asymmetric Relationship (Most Real-World Edges) — *Notation: `Upstream(U) --> Downstream(D)`*
- Assign **`Upstream (U)`** to the side owning **exclusive Write authority**, and **`Downstream (D)`** to the consumer/subscriber.
- When two contexts reverse write authority across distinct workflows (e.g., **Snapshot Export collection** vs. **Full Snapshot Restore overwrite**), **never compress them into one arrow**—separate both diagram arrows and Section 5 contract rows.
- **Anti-Cyclic-Sync Rule Between Two `Core` Contexts**: When aggressive separation creates bidirectional dependency between two `Core` Contexts, **strictly forbid mutual synchronous blocking calls**. Break the cycle via an asynchronous event chain where one side publishes a past-tense evaluation event that updates a local read-snapshot field on the other side.

### Step 3. Upstream Provisioning Strategy
- **`Customer-Supplier` (`C/S`)** (1–2 internal consumers; negotiated backlog):
  - **2 Mandatory Items**: (1) **Fixed `U → D` Direction**, (2) **Automated Contract Verification** (e.g., Consumer-Driven `Contract Test` + backlog negotiation protocol).
- **`Open Host Service` (`OHS`)** (3+ consumers or public/multi-subscriber boundary):
  - **2 Mandatory Items**: (1) **Standard Protocol & Versioning/Deprecation Policy**, (2) **Paired `Published Language` Recommendation**.
- **`Published Language` (`PL`)** (Neutral event/payload exchange contract, usually paired with `OHS` or `C/S`):
  - **2 Mandatory Items**: (1) **Machine-Verifiable Neutral Schema Format & Version** (Protobuf, Avro, OpenAPI, JSON Schema, etc.), (2) **Internal Model Hiding Rule** (never expose raw internal DB table structures).

### Step 4. Downstream Defense Strategy
- **`Anti-Corruption Layer` (`ACL`)** (Downstream is `Core`, isolated vocabularies diverge, or Upstream is external/legacy):
  - **2 Mandatory Items**: (1) **Translation & Field-Dropping Rules** (how Upstream terms/enums from `ubiquitous_language.md` map into Downstream concepts and which extra fields are discarded at the perimeter), (2) **Strict Placement Inside Downstream Infrastructure/Adapter Layer** (`Adapter + Translator + Facade`).
- **`Conformist` (`CF`)** (Zero leverage over Upstream + translation cost unwarranted):
  - **2 Mandatory Items**: (1) **Explicit Translation Waiver & Coupling Risk Acceptance**, (2) **Non-Core Precondition Verification** (confirm Downstream is `Supporting` or `Generic`, never `Core`).

### Quick Pattern Decision Matrix (Final Verification)
| Decision Question | Answer | Pattern |
|---|---|---|
| Is building separately cheaper than integrating? | Yes | `Separate Ways` |
| Is it an entangled legacy system requiring quarantine? | Yes | `Big Ball of Mud` (+ Downstream `ACL`) |
| Must two teams co-plan and deploy in lockstep? | Yes | `Partnership` |
| Must two close teams share tiny immutable core VOs? | Yes | `Shared Kernel (SK)` |
| Does Upstream serve 3+ Downstream contexts/teams? | Yes | `OHS` + `Published Language (PL)` |
| Can Upstream prioritize Downstream needs in its backlog? | Yes | `Customer-Supplier (C/S)` |
| Must Downstream protect a `Core` model or isolated vocabulary? | Yes | `Anti-Corruption Layer (ACL)` |
| Unnegotiable Upstream + `Supporting`/`Generic` Downstream saving translation cost? | Yes | `Conformist (CF)` |

---

## Stage 2. Generate `terminology-manual/contexts-map.md` (Standard Output Template)
Follow the template below. Write `Verified — None` for any non-applicable section.

````markdown
# <Project Name> Context Map & Integration Contracts

> Last Updated: <YYYY-MM-DD> | Purpose: Single source of truth for inter-context dependency directions, isolation patterns, and boundary guardrails  
> Workflow Position: 1. Event Storming → 2. Bounded Contexts → 3. Ubiquitous Language → **4. Context Map (this document)**  
> Input Sources: `terminology-manual/bounded-contexts.md`, `terminology-manual/ubiquitous_language.md`

---

## Part A. System-Wide Dependencies & Context Map (PMs · Domain Experts · Developers)

### 1. Full Edge Inventory & Communication / Consistency Summary
| # | Upstream (Write / Provider) | Downstream (Read / Subscriber) | Communication & Consistency (Sync Interface·REST·gRPC / Async Bus·Broker·Outbox) | Data Contract (Events / DTOs matching Glossary Sec. 7-2) | Applied Pattern (As-Is → To-Be) |
|---|---|---|---|---|---|
| 1 | `<Context A>` | `<Context B>` | `<Async Event (Outbox · Eventual) / Sync Read Port>` | `<PastTenseEvent { id, ... }>` | `<U: OHS/PL → D: ACL>` |

### 2. As-Is Context Map (Honest Current-State Diagnosis)
> Depict current dynamics, legacy (`Big Ball of Mud`), intentional disconnections (`Separate Ways`), and pragmatic `Conformist` choices without sugarcoating.  
> **Mermaid Compatibility Rule**: **Never use multi-node `&` shorthand (`A & B --> C`)**—write explicit individual arrows so every Mermaid renderer parses cleanly. When edges exceed 12 or cross-cutting backup/audit nodes clutter the diagram, partition domain clusters with `subgraph` or split cross-cutting backup/audit flows into a companion `mermaid` block.

```mermaid
flowchart LR
  A["<Context A (Core)>"] -->|"U: OHS/PL → D: ACL"| B["<Context B (Supporting)>"]
```

### 3. To-Be Context Map (Target Architecture Roadmap)
> Target evolution decoupling tight or deferred edges into clean `OHS+PL` and `ACL` contracts. (Write `Verified — None` if identical to As-Is.)  
> Preserve every Context and external node from As-Is unless explicitly retired; explain any retired/merged node in 1 line below the diagram.

```mermaid
flowchart LR
  A["<Context A>"] -->|"U: OHS/PL → D: ACL"| B["<Context B>"]
```

### 4. Open Integration & Contract Questions
| Priority | Related Contexts | Ambiguity or Conflict | Decision Owner | Confirmation Question |
|---|---|---|---|---|
| `<[High]/[Medium]/[Low]>` | `<Context A ↔ B>` | `<(Assumption) item or consistency/locking tension>` | `<PM / Architect / Tech Lead>` | `<Yes/No or multiple-choice question>` |

---

## Part B. Detailed Per-Edge Contracts & Boundary Guardrails (Developers · Architects)

### 5. Context Mapping Detailed Contracts · Resilience · Guardrails
| Edge (`U --> D`) | Pattern & Selection Rationale (Leverage · Cost · Pollution Risk) | 2 Mandatory Pattern Items | Data Contract & Reference Rule (`Weak ID` / Snapshot) | Failure & Compensation Strategy (MSA: `Retry·DLQ·Saga` / Local·Monolith: `In-Process·LocalDLQ·Savepoint`) | Boundary Guardrails (Forbidden Actions) |
|---|---|---|---|---|---|
| `<A --> B>` | `<Pattern>` — `<1-line rationale>` | 1) `<Mandatory Item 1>`<br>2) `<Mandatory Item 2>` | `<DTO/Event schema + No physical FK · Weak ID or snapshot rule>` | `<Topology-matched retry, failure quarantine, and rollback/compensation>` | `<e.g., No cross-schema SQL JOINs, no direct Entity imports>` |

### 6. Reverse Sync Proposals for Upstream Documents (If Applicable)
> List newly discovered events, cyclic coupling fixes, or overloaded term mappings requiring upstream updates. (Write `Verified — None` if already 100% aligned.)
- `terminology-manual/bounded-contexts.md`: `<Proposed update or Verified — None>`
- `terminology-manual/ubiquitous_language.md`: `<Proposed update or Verified — None>`

### 7. Integration Contract Evolution & Living Changelog
| Date | Change Type | Previous | New | Rationale (Triggering Signal) | Impacted Contracts / Modules |
|---|---|---|---|---|---|
| `<YYYY-MM-DD>` | `<Initial Draft / Edge Added / Pattern Shift>` | `<Before>` | `<After>` | `<Why changed>` | `<Impacted scope>` |
````

---

## Stage 3. Pattern Evolution Rules (Update Mode)
When updating `terminology-manual/contexts-map.md`, apply and log transitions in **Section 7** whenever these signals appear:
- **Pattern Shift**: Upgrade `C/S` → `OHS + PL` when consumers reach 3+, or transition `Partnership` → `OHS + PL` / `C/S` once exit criteria are met.
- **Defense Upgrade**: Replace `Conformist` with `ACL` whenever a `Supporting`/`Generic` Context is promoted to `Core`.
- **Sync → Async Isolation**: Break cascading synchronous failures into `OHS + PL` event subscriptions.
- **Reverse Sync**: Propose updates to `bounded-contexts.md` and `ubiquitous_language.md` in **Section 6** whenever new integration events or boundary adjustments emerge.

---

## Stage 4. Pre-Output Self-Check
Confirm every item before saving or outputting `terminology-manual/contexts-map.md`:

- [ ] **Output Path & 100% Upstream Alignment**: Saved to `terminology-manual/contexts-map.md`, matching every finalized Context/external node from `bounded-contexts.md` and 100% of Domain Event names from `ubiquitous_language.md` Section 7-2.
- [ ] **Zero Missing Edges**: Every inter-context dependency—including bidirectional role reversals such as Export collection vs. Restore overwrite—is explicitly separated across Sections 1, 2–3, and 5.
- [ ] **Topology Fit, Anti-Cyclic Core Rule & Clean Mermaid**: Eliminated mutual synchronous blocking calls between `Core` Contexts, prescribed topology-appropriate async/compensation mechanisms (MSA broker/Saga vs. modular monolith In-Process Bus/Local Outbox/Savepoint), and avoided `&` shorthand in Mermaid (using `subgraph` or companion diagrams when edges > 12).
- [ ] **Complete Per-Edge Contracts**: Every row in Section 5 specifies (1) 2 mandatory pattern items, (2) payload contract + `Weak ID`/snapshot rule (no physical `FK`), (3) resilience/compensation strategy, and (4) explicit `JOIN`/`import` guardrails.
- [ ] **Node Continuity & Zero Example Leakage**: Preserved all As-Is nodes in To-Be (unless explicitly retired), logged `(Assumption)` items in Section 4, and leaked zero reference examples (`Sales`, `Shipping`, `Billing`, `PCI`, `HIPAA`).
