---
name: bounded-contexts-en
description: "Use when creating or updating terminology-manual/bounded-contexts.md from Event Storming outputs (divergent event pools), project descriptions, PRDs, or existing codebases by aggressively drawing Bounded Context boundaries wherever pivot events, policy triggers, rates of change, or external dependencies diverge, complete with 6-item context specifications. [Workflow Stage 2: Event Storming → bounded-contexts-en → ubiquitous-language-en → contexts-map-en] Use for English requests."
license: MIT
metadata:
  author: "Jinhan Han (pathcraft - Path Creator)"
  version: "1.2.0"
  language: "en"
---

# Bounded Context Discovery Generator (`terminology-manual/bounded-contexts.md`)

## Purpose & Workflow Position
Handles **Stage 2** of the full DDD pipeline (**1. Event Storming → 2. Bounded Context Discovery (this skill) → 3. Ubiquitous Language Refinement → 4. Context Mapping**).

From divergent Event Storming artifacts and project specs, this skill derives **Contexts (natural operational settings) → fine-grained Bounded Contexts (explicit linguistic, policy, and ownership boundaries)** using an **Aggressive Separation Principle**, generating and maintaining **`terminology-manual/bounded-contexts.md`** as the structural foundation for Stage 3 (`ubiquitous-language-en`) to lock down 100% context-independent glossaries.

### Why Aggressively Separate Boundaries First? (3 Direct Engineering Outcomes)
- As Eric Evans established, **a Ubiquitous Language is strictly valid only inside its Bounded Context**.
- Prematurely lumping domains together out of fear of over-engineering forces Checkout, Fulfillment, Notification, and Settlement to share one bloated `"Order"` model that pollutes every domain.
- Therefore, instead of looking for excuses to merge and simplify, draw boundaries wherever separation yields **clear independence (fault isolation, independent deployment, policy isolation, and zero model pollution)**. (The resulting increase in inter-context edges and translations is systematically governed in Stage 4 `contexts-map-en` via `ACL` and `OHS/PL`.)
- **3 Direct Outcomes in Production Development**:
  1. **1:1 Physical Package & DB Schema Isolation**: `1 Bounded Context = 1 Top-Level Package (or Microservice) = 1 Independent Logical DB Schema (table write ownership)`.
  2. **Zero Merge/Write Conflicts in Parallel Development**: Multiple developers or AI coding agents can implement different contexts simultaneously without overlapping file ownership or table write authority.
  3. **Fault Isolation & Independent Scaling**: External API latency and read-heavy traffic spikes are isolated from Core domains, enabling targeted scale-out and independent releases.

### Three-Tier Conceptual Hierarchy
1. **Context**: The **operational setting** that determines the meaning of a word or concept, where the same term carries different interpretations depending on workflow intent.
2. **Bounded Context (Output of this skill)**: An **explicit linguistic and ownership boundary** within which a single Domain Model and vocabulary apply unambiguously. Defined not by technical layers, but by pivot events, policy triggers, semantic conflicts, write authority, rate of change, and cognitive load.
3. **Context Mapping (Delegated to Stage 4 `contexts-map-en`)**: Designs Upstream/Downstream directions, integration/defense patterns (`ACL`, `OHS/PL`, etc.), and boundary guardrails across finalized Bounded Contexts and their isolated languages.

### Living Documentation Operating Principles
- **Default Output Path**: Save to `terminology-manual/bounded-contexts.md` at the repository root unless specified otherwise. (If file-writing tools are unavailable, output the complete copy-ready Markdown.)
- **Create vs. Update Mode**: Create the file if absent. If present, preserve previously agreed Contexts while applying splits, merges, or reclassifications and logging the rationale and downstream impact in **Section 6 (Living Changelog)**.
- **Bidirectional Sync with Sibling Skills**:
  - Pass finalized Context boundaries, Aggregates, and initial language anchors to **Stage 3 (`ubiquitous-language-en`)** to refine 100% context-isolated vocabularies (`terminology-manual/ubiquitous_language.md`).
  - If an older `terminology-manual/ubiquitous_language.md` already exists, read it first for overloaded terms and open questions, **but always prioritize the 4 Event Storming Split Triggers over legacy coarse groupings** (never hesitate to split just because an old glossary grouped domains broadly). Whenever boundaries split, merge, or rename, propose sync updates for `ubiquitous_language.md` and `contexts-map.md`.
- **No Arbitrary Decisions or Fabrication**: Prefix unconfirmed organizational structures or policies with `(Assumption)` and promote them to **Section 3 (Open Questions)**. If a section genuinely does not apply, write `Verified — None`.
- **No Forced Unification or Example Leakage**: When the same word has distinct meanings or fields across areas (e.g., different `Customer` models in Sales, Shipping, and Billing), split them into independent models. Never leak reference examples from this skill into the output.

### Overloaded Concept Split Reference (Illustrative Only)
| Term | Sales Context | Shipping Context | Billing Context |
|------|--------------|------------------|-----------------|
| Customer | Prospect or account with contact info and purchase history | Delivery recipient with shipping address and drop-off instructions | Bill-to party with payment methods and credit terms |
| Product | Catalog item with descriptions, media, and pricing tiers | Physical SKU with weight, dimensions, and handling rules | Line item with unit price, tax code, and discount rules |
| Order | Negotiated quote or deal | Shipment to pick, pack, and dispatch | Invoice to issue and collect |

---

## Stage 0. Identify Input Type & Gather Context
Detect the input format upfront to minimize back-and-forth questioning.

- **A. Event Storming Output (Recommended · Priority 1)**: Immediately analyze the full event pool, pivot events (`★`), automated policies, rule clusters (Aggregates), external systems, and open issues to generate a draft without extra questions. Migrate every `(Assumption)`, `Unknown`, `?`, and open issue into **Section 3 (Open Questions)**.
- **B. Freeform Description (Chat) / PRD**: Check against the 5-item intake checklist below. Fill in what is already answered and ask **only the missing items in a single batch**. If the user says `"just proceed"`, mark inferences with `(Assumption)` and log them under Open Questions.
- **C. Existing Codebase**: Scan package structures, domain models, DB schemas, external API clients, and legacy modules first to surface coupling bottlenecks and boundary candidates.

### Intake Checklist (For Freeform Input)
1. **Core Business Capability**: What primary workflows does the project solve, and what is its competitive `Core`?
2. **Team & Policy Ownership**: How many teams (or solo/small unified team) build and operate it, and who owns business policy decisions per area?
3. **External Integrations & Legacy**: Which external services (payment gateways, OAuth, Slack/Discord, government APIs) or legacy systems interact with the project?
4. **Write Ownership & Operational Traits**: How do authoritative write domains separate from read/visualization/notification consumers, and where do traffic load, release cadence, or security tiers diverge?
5. **Current Pain Points**: Where do terminology collisions, deployment bottlenecks, legacy pollution, or cascading failures happen today?

---

## Stage 1. Aggressive Bounded Context Discovery Procedure
Execute strictly in order: **Step 1 (Extract Raw Candidates from Event Pool) → Step 2 (4 Split Triggers + 3 Boundary Signals + Minimum Merge Safety Valve) → Step 3 (6-Item Detailed Specification)**. Never write low-level I/O contracts before finalizing boundaries.

### Step 1. Raw Context Candidate Extraction (Subdomain & Single Purpose)
Extract every distinct operational setting from the event pool as a **raw candidate list** without omission. Record only **1. Subdomain Classification (`Core` / `Supporting` / `Generic`)** and **the single core purpose this Context solves** to prevent confirmation bias. *(Run Steps 1–2 as internal reasoning; output the consolidated summary table in Stage 2 Section 1.)*

| Field | Criteria | Supporting Signal |
|---|---|---|
| **1. Subdomain & Purpose** | `Core` / `Supporting` / `Generic` classification + the single core purpose solved | Holistic synthesis |

---

### Step 2. Aggressive Separation Check & Boundary Finalization
**Guiding Principle: Split aggressively whenever separation creates tangible independence (fault isolation, independent deployment, policy isolation, or model purity).**

#### 1) 4 Primary Split Triggers (Direct from Event Storming — Draw a candidate boundary whenever any trigger fires)
1. **Pivot Event (`★`)**: A business milestone where workflow phase, accountability, or data purpose shifts decisively.
2. **Policy Trigger Boundary**: An automated reactive rule (`Whenever Event A occurs → execute Command B`) that can be decoupled asynchronously rather than locked inside one synchronous transaction.
3. **Rate-of-Change Divergence**: High-frequency mutable operational state versus append-only historical, analytical, visualization, or archival projections.
4. **External Dependency Boundary**: Touchpoints with third-party APIs, SaaS webhooks, local file systems, or untrusted backup files requiring fault and security isolation.

#### 2) 3 Boundary Signals (Refining the Split Rationale)
1. **Linguistic Signals** — *Semantic, lifecycle, and invariant divergence*
   - The same noun carries different **attributes, lifecycle states, or invariants** across areas (evidenced by `if type == ...` branches or unused nullable columns).
   - Communication between two areas requires term translation ("Is your X our Y?").
   - A first-class concept in one area has no counterpart in the other.
2. **Organizational & Cognitive Signals** — *Authority, actor handoff, and cognitive load*
   - **Policy Ownership**: Different stakeholders or departments approve rule changes.
   - **Actor Handoff**: One actor hands a work object over to a different actor or operational stage.
   - **Cognitive Load Ceiling**: The combined rules exceed what a single team (5–9 engineers) or solo developer/agent can hold in working memory and modify safely. *(For solo/small-team projects, use Cognitive Load rather than headcount to draw boundaries.)*
3. **Technical & Operational Signals** — *Consistency, traffic, cadence, and security*
   - **Transactional Consistency Shift**: Strong ACID write authority versus post-pivot eventual consistency for read views, timelines, billing, or notifications.
   - **Traffic & Scaling Profile**: Read-heavy spikes vs. write-intensive mutations, or real-time requests vs. background batch workloads.
   - **Deployment Cadence & Fault Isolation**: Divergent release frequencies, or shielding Core workflows from external API/file failures.
   - **Security, Compliance & Storage Profile**: Different encryption/access/compliance tiers (e.g., masked credentials, PCI, PII) or storage engines.

#### 3) Minimum Merge Safety Valve (Blocks Meaningless CRUD Fragmentation Only)
Merge two candidates **only** when splitting produces pure technical fragmentation with zero domain independence:
- **Indivisible Single ACID Transaction**: A and B must commit or roll back atomically in one local transaction, and eventual consistency would violate a core business invariant.
- **Pure Table / CRUD Decomposition**: Splitting solely because DB table names differ (`Board`, `Tag`, `Attachment`) with no independent policy or state lifecycle.
- **Zero Independent Rules**: Holds only passive child attributes of a parent Aggregate with no standalone invariants.

#### 4) Finalization Rule & Aggregate Sizing Check
- **Confirm Split**: If not blocked by the Minimum Merge Safety Valve, finalize as an independent Bounded Context whenever **any** of the 4 Split Triggers or 3 Signals yields clear independence. Never merge contexts merely to "keep the count small."
- **Core Concepts (Aggregates) per Context**: Maintain **1–5 Aggregates** per Context (ideally 1–3 for high cohesion). Remove 0-concept candidates; split further if 6+ Aggregates or unrelated policies accumulate.

---

### Step 3. 6-Item Detailed Bounded Context Specification
For each finalized Context, lock in Item 1 from Step 1 and complete Items 2–6 without omission. Every Command and state-changing Domain Event from Stage 1 Event Storming must be assigned to exactly one owning Context.

| Item | Required Specification | Grounding Signal |
|---|---|---|
| **1. Subdomain & Single Responsibility** | `Core` / `Supporting` / `Generic` tier + 1-sentence Single Responsibility explaining why this boundary exists | Holistic |
| **2. Split Signal & Physical Isolation** | Exact split trigger/signal + 1:1 mapped **top-level package/directory path** + **independent DB schema (exclusive table write ownership)** | Split Triggers + 3 Signals |
| **3. Owner & Stakeholders** | Policy decision owner, owning team/role/agent, affected users/departments, and security/compliance requirements | Organizational & Cognitive |
| **4. Data Ownership & Language Anchor** | **Exclusive Write dataset (Aggregates/tables)** owned solely by this Context + core nouns, verbs, and enum anchors for Stage 3 (`ubiquitous-language-en`) | Linguistic + Technical |
| **5. Assigned Commands, Events & I/O** | • **Inbound**: All assigned Commands and Queries *(classify stateless reads, list fetches, and tab switches strictly as `Inbound Query`)*<br>• **Outbound**: Only genuine state-changing **Domain Events** and public APIs *(exclude stateless reads from Outbound Events; feeds Stage 4 `contexts-map-en` directly)* | Technical & Operational |
| **6. Explicit Out of Scope** | Confusable responsibilities that this Context strictly refuses to handle and delegates elsewhere *(e.g., "Order Context knows nothing about payment gateway authorization")* | Linguistic + Organizational |

---

## Stage 2. Generate `terminology-manual/bounded-contexts.md` (Standard Output Template)
Follow the exact template below. Write `Verified — None` for any section that genuinely has no entries.

````markdown
# <Project Name> Bounded Contexts Specification

> Last Updated: <YYYY-MM-DD> | Purpose: Single source of truth for aggressive Event Storming boundary separation and isolated domain ownership  
> Workflow Position: 1. Event Storming → **2. Bounded Contexts (this document)** → 3. Ubiquitous Language → 4. Context Map  
> Input Source: <Summary of Event Storming / PRD / Codebase input>

---

## Part A. Strategic Boundary Separation Summary (PMs · Domain Experts · Developers)

### 1. Raw Context Candidates → Aggressive Separation Decisions
| Candidate Context | Subdomain | Single Core Purpose | Decision (Keep / Split / Merge) | Rationale (Split Trigger · 3 Signals · Independence Gain) |
|---|---|---|---|---|
| `<Candidate>` | `Core` / `Supporting` / `Generic` | `<Single core purpose>` | `<Keep / Split / Merge (→ Target)>` | `<1-line fault/deploy/policy isolation rationale>` |

### 2. Boundary Split Matrix (Pivot Events · Policies · External Dependencies)
| Finalized Bounded Context | Tier | Defining Pivot Event / Policy Trigger | Independence Gained (Fault · Deploy · Policy · Model) | Expected Connected Contexts (Stage 4 Input) |
|---|---|---|---|---|
| `<Context Name>` | `Core` / `Supporting` / `Generic` | `<Pivot Event ★ or automated Policy>` | `<1-line independence benefit>` | `<Peer Contexts / External Systems>` |

### 3. Open Boundary Questions
| Priority | Related Contexts | Ambiguity or Conflict | Decision Owner | Confirmation Question |
|---|---|---|---|---|
| `<[High]/[Medium]/[Low]>` | `<Context A ↔ B>` | `<(Assumption) item or boundary tension>` | `<PM / Architect / Tech Lead>` | `<Yes/No or multiple-choice question>` |

---

## Part B. Finalized 6-Item Bounded Context Specifications (Physical Isolation · Stage 3 & 4 Input)

### 4. Finalized Bounded Context 6-Item Specs
#### `<Context Name>` (`<Core / Supporting / Generic>`)
| Item | Specification |
|---|---|
| **1. Subdomain Tier & Single Responsibility** | `<Core/Supporting/Generic> — <1-sentence Single Responsibility>` |
| **2. Split Signal & Physical Isolation** | • **Split Signal**: `<Pivot Event ★ / Policy Trigger / Rate of Change / External Fault Isolation>`<br>• **Top-Level Package / Directory**: `<e.g., modules/order or services/order>`<br>• **Independent DB Schema Ownership**: `<e.g., order_schema (cross-context direct writes & SQL JOINs forbidden)>` |
| **3. Owner & Stakeholders** | `<Policy owner, owning team/agent role, stakeholders, security/compliance rules>` |
| **4. Data Ownership & Language Anchor** | • **Exclusive Write Dataset**: `<Aggregates / tables writable only by this Context>`<br>• **Stage 3 Language Anchors**: `<Core nouns, commands, and state enums to define independently>` |
| **5. Assigned Commands & Events (Inbound / Outbound)** | • **Inbound (Assigned Commands / Queries)**: `<All commands + stateless queries/tab switches>`<br>• **Outbound (State-Changing Domain Events / APIs)**: `<State-changing Domain Events only (stateless reads excluded) · public read ports>` |
| **6. Explicit Out of Scope** | `<Responsibilities explicitly excluded and delegated to <Other Context>>` |

### 5. Handoff Guide for Downstream Stages (Stages 3 & 4)
- **Stage 3 (`ubiquitous-language-en`) Handoff**: Lock in the `<N>` finalized Bounded Contexts above and define every noun (`Aggregate`/`Entity`/`VO`/`Domain Service`), verb (`Command`/`Domain Event`), state machine (`Enum`), and invariant 100% independently per Context.
- **Stage 4 (`contexts-map-en`) Handoff**: Connect every edge across Section 2 and Section 4 Inbound/Outbound contracts with explicit isolation and translation patterns (`ACL`, `OHS/PL`, etc.).

### 6. Boundary Evolution & Living Changelog
| Date | Change Type | Previous Boundary | New Boundary | Rationale (Triggering Signal) | Downstream Sync Targets (`ubiquitous_language.md` · `contexts-map.md`) |
|---|---|---|---|---|---|
| `<YYYY-MM-DD>` | `<Initial Draft / Split / Merge / Reclassify>` | `<Old>` | `<New>` | `<Why changed>` | `<Impacted documents/modules>` |
````

---

## Stage 3. Boundary Evolution Rules (Update Mode)
When updating an existing `terminology-manual/bounded-contexts.md`, apply changes immediately upon detecting these signals and log them in **Section 6**:
- **Further Splitting**: Split immediately when a Context accumulates 6+ Aggregates or gains a new pivot event, automated policy, or external dependency.
- **Exceptional Merging**: Merge two separated Contexts only if every change requires lockstep single-ACID transactions and simultaneous deployment with zero operational independence.
- **Reclassification**: If strategy shifts elevate a `Generic`/`Supporting` Context to `Core`, update its tier and propose upgrading `Conformist` → `ACL` in `terminology-manual/contexts-map.md`.
- **Bidirectional Sync**: Whenever boundaries split, merge, or rename, propose synchronized edits for `terminology-manual/ubiquitous_language.md` and `terminology-manual/contexts-map.md`.

---

## Stage 4. Pre-Output Self-Check
Confirm every item before saving or outputting `terminology-manual/bounded-contexts.md`:

- [ ] **Output Path**: Saved to `terminology-manual/bounded-contexts.md` unless another path was requested.
- [ ] **Aggressive Separation Enforced**: Separated wherever pivot events, policy triggers, rates of change, or external dependencies diverged (and prioritized the 4 Split Triggers over any coarse groupings in an older `ubiquitous_language.md`).
- [ ] **Minimum Safety Valve Applied**: Filtered out meaningless CRUD/table fragmentation only, keeping 1–5 Aggregates per Context.
- [ ] **100% Command/Event Ownership & Clean Outbound Events**: Followed `Step 1 → Step 2 → Step 3`, mapped 1:1 top-level packages and DB schemas, assigned every Command/Event without overlap, and kept stateless reads strictly in `Inbound Query` (excluded from `Outbound Domain Event`).
- [ ] **Downstream Handoff Ready**: Every finalized Context specifies language anchors and clean Outbound Domain Events ready for `ubiquitous-language-en` and `contexts-map-en`.
- [ ] **No Fabrication or Example Leakage**: Unconfirmed items are marked `(Assumption)` in Section 3, and none of this skill's reference examples (`Sales`, `Shipping`, `Billing`, `PCI`, `HIPAA`) leaked into the output.
