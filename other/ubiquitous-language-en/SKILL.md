---
name: ubiquitous-language-en
description: "Use when creating or updating terminology-manual/ubiquitous_language.md from finalized Bounded Contexts (terminology-manual/bounded-contexts.md), project descriptions, Event Storming outputs, PRDs, or existing codebases by defining each Context's nouns (Aggregate/Entity/VO/Domain Service), verbs (Command/Domain Event), state machines (Enum), and invariants 100% independently without cross-context sharing. [Workflow Stage 3: Event Storming → bounded-contexts-en → ubiquitous-language-en → contexts-map-en] Use for English requests."
license: MIT
metadata:
  author: "Jinhan Han (pathcraft - Path Creator)"
  version: "1.2.0"
  language: "en"
---

# Ubiquitous Language Generator (`terminology-manual/ubiquitous_language.md`)

## Purpose & Core Principles
Extract business concepts, behaviors, state machines, and invariants from the user's finalized Bounded Contexts, project specs, Event Storming output, or codebase, resolve semantic ambiguity, and generate or update **`terminology-manual/ubiquitous_language.md`** so **domain experts, PMs, and developers** align on planning and code naming with zero mental translation.

### Operating Principles
- **Workflow Position & Upstream Boundary Sync**: Handles **Stage 3** of the DDD pipeline (**1. Event Storming → 2. `bounded-contexts-en` → 3. `ubiquitous-language-en` (this skill) → 4. `contexts-map-en`**). Whenever `terminology-manual/bounded-contexts.md` exists in the workspace, **read it first** and adopt every finalized Bounded Context name and initial language anchor verbatim.
- **100% Per-Context Isolation Principle**: Following Eric Evans, a Ubiquitous Language is **valid strictly within its own Bounded Context**. Even for identical English words (e.g., `Order`, `User`, `Task`, `Status`), **redefine nouns (`Aggregate`/`Entity`/`VO`/`Domain Service`), verbs (`Command`/`Domain Event`), and state enums (`Enum`) independently inside each boundary without sharing across contexts**.
- **Default Output Path**: Save to `terminology-manual/ubiquitous_language.md` at the repository root unless specified otherwise. (If file-writing tools are unavailable, output the complete copy-ready Markdown.)
- **Create vs. Update Mode (Living Documentation)**: Create the file if absent. If present, preserve agreed terms, apply additions/revisions, and record the rationale and affected code/DB/API targets in **Section 8 (Terminology Changelog)**.
- **Single Verification Criterion**: Domain experts and PMs must be able to read both the prose and code identifiers (classes, methods, events) and immediately recognize the business concepts.
- **No Arbitrary Naming or Fabrication**: Prefix unconfirmed rules with `(Assumption)` and promote them to **Section 6 (Open Questions)**. If a table genuinely has no entries, write `Verified — None`.
- **Audience Separation**: Keep **Part A** in plain business language so PMs and domain experts can make decisions directly; isolate code identifiers, context-exclusive attributes, invariants, and refactoring mappings in **Part B**.
- **No Example Leakage**: Insurance claim examples in this skill illustrate notation only. Never mix example terms into the output; include **only** concepts from the user's project.
- **Empty Cell Convention**: Mark non-applicable or unrelated table cells explicitly with `-` rather than leaving them blank.

### Why Per-Context Language Alignment Matters (3 Direct Engineering Outcomes)
The same word means different things across roles and contexts. To a developer, `"client"` is an HTTP/RPC caller; to a PM or domain expert, it is a paying customer. Leaving semantic gaps unresolved forces constant mental translation and breeds structural bugs that unit tests miss.
- **3 Direct Outcomes in Production Development**:
  1. **1:1 Design-to-Code Mapping**: Glossary nouns, verbs, and states become exact class names, method names, `Enum` values, and DB column names—eliminating spec-to-code translation friction.
  2. **God Class Prevention**: Blocks 50-column `User` or `Order` monolith classes by restricting each Context's model to only its context-exclusive required attributes.
  3. **Direct TDD Unit Test Generation**: Explicit state transition paths (`PENDING → PAID → CANCELLED`, reverse transition bans) and domain invariants map directly to unit test assertions.

**Translation Cost Examples:**
| Poor Code Name | Domain-Aligned Name | Domain Expert Reaction | Resulting Risk |
|---|---|---|---|
| `UserEntity` | `Policyholder` | "User? We don't have users, we have policyholders" | Models a concept the business does not recognize; edge cases are missed |
| `processData()` | `adjudicateClaim()` | "Process what? Which business operation?" | Core business rules are buried in implementation; impossible to validate |
| `status = 3` | `ClaimStatus.APPROVED` | "What does 3 mean?" | Magic numbers hide meaningful domain states |
| `ServiceManager` | `ClaimAdjudicator` | "Manager of what?" | Catch-all class accumulates unrelated responsibilities (God class) |

---

## Step 1. Identify Input Type & Gather Context
Determine the input format first to avoid unnecessary back-and-forth.

- **A. Freeform Description (Chat)**: Check against the 5-item intake checklist below. Fill in what is already answered and ask **only the missing critical items in one batch**. If the user says `"just go ahead"`, infer carefully, prefix with `(Assumption)`, and log each item in **Section 6 (Open Questions)**.
- **B. Structured Document (`bounded-contexts.md`, Event Storming, PRD, Spec)**: Generate the draft immediately without extra questions. If `terminology-manual/bounded-contexts.md` exists, lock in its finalized Bounded Context boundaries and refine context-isolated vocabularies per boundary. Migrate every `(Assumption)`, `Unknown`, `?`, and open issue into **Section 6**, and link package/directory paths in Part B's Context column.
- **C. Existing Codebase**: Scan domain models, enums, services, and DB schemas first. Capture mismatched legacy identifiers in **Section 7-2** under `Names to Avoid / Legacy Code`.

### Intake Checklist (For Freeform Input)
1. **Product Definition**: Who faces what problem, and how does this system solve it? (Include value exchange / revenue model.)
2. **Actors & Roles**: Which user types, internal roles, or automated actors/agents interact with the system?
3. **Core Workflows**: What are the 1–3 primary end-to-end scenarios from start to finish?
4. **Key States & Transitions**: What lifecycle stages do core objects pass through, and what triggers each transition?
5. **Confusing or Overloaded Terms**: Which words do people use inconsistently or with different meanings across areas?

---

## Step 2. Extract Context-Isolated Domain Language & Run the 4 Conflict Checks
Walk through the scenarios end to end (Model Exploration Whirlpool) to extract terms and expose specification gaps.

### 5 Extraction Targets (Strictly Scoped Inside Each Context)
- **Core Nouns (`Aggregate` / `Entity` / `Value Object` / `Domain Service`)**: Object definitions valid solely within the owning Context plus **context-exclusive Required Attributes** (exclude attributes belonging to other contexts; classify multi-object rules or cross-snapshot validators that do not belong to a single entity as `Domain Service`).
- **Core Verbs (`Command` / Operations)**: Exact business intent and code identifier for state-changing requests *(e.g., Pay Order / `PayOrder`)*.
- **State Machines (`Enum` & Transition Rules)**: Permitted `Enum` values, allowed transition paths *(e.g., `PENDING → PAID → CANCELLED`)*, and forbidden reverse/illegal transitions.
- **Domain Events (Past-Tense Facts)**: Past-tense business facts recorded or published after a genuine state mutation *(e.g., Order Paid / `OrderPaid`; exclude stateless read/query actions)*.
- **Business Invariants (`Invariants`)**: Domain rules that must never be violated under any circumstance *(e.g., "Cumulative partial refunds cannot exceed original captured amount" — direct TDD unit test criteria)*.

### Participant Activity Archetypes
When filling `(Activity Type)` in the templates, select one or more archetypes from the table below.  
Format example: `(Backer)` or `(Maker, Connector)`

| Archetype | Core Activity | Related Concepts |
|---|---|---|
| `Backer` | Provides owned assets (capital, space, rights) for others to use | Assets · Resources · Ownership · Risk-bearing · Credit · Leverage |
| `Maker` | Invests materials, time, or skill to create or transform value (products, services, work) | Value creation · Production · Transformation · Execution · Craft |
| `Connector` | Matches two sides that need each other | Brokerage · Matching · Networking · Distribution · Transaction-cost reduction |
| `Consumer` | Exchanges money, time, or attention to receive a product, service, or experience | Demand · Consumption · Utility · Selection · Willingness to pay |
| `Watcher` | Collects, measures, and records facts to create visibility for others | Information · Observation · Measurement · Logging · Visibility |
| `Judge` | Evaluates information to assign quality, rank, grade, or pass/fail verdicts | Assessment · Rating · Trust · Signaling · Certification · Authority |
| `Guard` | Defines or enforces boundaries of what is allowed, with authority to permit or block | Permissions · Rules · Order · Control · Enforcement · Governance |

### 4 Language Conflict Checks (Record Immediately)
1. **Synonym Check**: Are multiple words used for the same concept within one context? → Standardize on one term and list the rest in **Section 4 (Forbidden Synonyms)**.
2. **Overloaded Term Check (2-Pass Cross-Context Scan)**: Identify words carrying different meanings, attributes, or invariants across Bounded Contexts and document them in **Section 5**:
   - **Pass 1 — 4-Category Candidate Scan**: From Section 2 and the input scenarios, pull **2–20 candidate words** spanning 2+ contexts across these 4 categories:
     1. **Core Subject Nouns**: Entities whose role or fields shift across write model, read projection, billing, or backup snapshot *(e.g., Task, Board, Customer, Product)*
     2. **Shared Abstract Nouns**: Terms pointing to distinct concrete mechanisms per context *(e.g., Status, Connection, Reference, Position, Event, History)*
     3. **Action Verbs**: Operations whose severity or effect differs *(e.g., Validate, Cancel, Delete, Restore, Approve)*
     4. **Boundary / Timing Terms**: Milestones that differ between execution and visualization/settlement *(e.g., Start, Complete, Restart, Cutoff)*
   - **Pass 2 — Material Difference Filter**: Retain **only** candidates genuinely defined differently by **2 or more distinct contexts**. Drop candidates that do not meet this bar (no fabricated rows).
3. **Boundary & Transition Check**: Are preconditions for state transitions explicit? → Log ambiguities in **Section 6 (Open Questions)**.
4. **Vague Verb Check**: Replace generic words (`process`, `manage`, `handle`, `data`, `update status`) with specific domain operations anchored by **Actor / Target / Precondition**.

### Scope Guardrails (Adapting to Fine-Grained Contexts)
- **Core Glossary (Section 2)**: Target **10–25** core terms when run standalone. When multiple fine-grained Contexts are provided from Stage 2 (`bounded-contexts.md`), define **3–8 core terms per Context** so every finalized Context is covered independently without omission. Exclude UI chrome (buttons, modals) and technical terms (`Repository`, `Service`, `Controller`, `DTO`, table names, API paths).
- **State Machine & Invariants (Section 3)**: Focus on core concepts with **3 or more lifecycle states** (up to 3 concepts standalone, or per stateful core Aggregate when fed from fine-grained Contexts). Absorb simple 2-state flags (`ON`/`OFF`, `Active`/`Deleted`) into Section 2 definitions.

---

## Step 3. Code Naming & Refactoring Rules (Part B Reference)
Project the agreed business vocabulary directly onto classes, methods, and events.

### 3 Code Naming Rules
- **Classes / Types (Domain Concepts)**: Singular nouns the business recognizes.
  - Use: `LoanApplication`, `CreditDecision`, `PaymentSchedule`
  - Avoid: `ApplicationDTO`, `PaymentService`, `DataProcessor`, `BaseEntityAbstractFactory`
- **Methods (Domain Operations)**: Read like domain sentences without hiding rules behind generic verbs.
  - Use: `policy.renew(effectiveDate)`, `claim.submitForAdjudication()`, `account.debit(amount)`
  - Avoid: `policy.update(data)`, `claim.process()`, `account.calculate()`, `order.setStatus(3)`
- **Events (Past-Tense Domain Facts)**: Describe state-changing business occurrences, never storage mutations or stateless reads.
  - Use: `PolicyIssued`, `ClaimDenied`, `PaymentOverdue`
  - Avoid: `PolicyUpdated`, `ClaimProcessed`, `DataChanged`, `TabSelected`

### Detecting Design Flaws Through Naming
- If a helper is needed (`OrderProcessorHelper`), move the behavior into `Order` or extract a dedicated `Domain Service` / domain concept.
- If a class name is vague (`MiscService`, `DataValidator`), split it by specific domain rule (e.g., `CreditApplicationValidator`, `SnapshotIntegrityValidator`).
- If one name hides diverging behaviors by state or context, split the type or context (`PendingOrder` vs. `ConfirmedOrder`).

### Evolution Triggers & 6-Step Synchronized Refactoring
Update the glossary and code together whenever these signals appear:
- **Triggers**: (1) Awkward explanations, (2) Type-switching workarounds (`if x.type == ...`), (3) Domain expert corrections, (4) New domain rules discovered.
- **Synchronized 6-Step Refactoring**: (1) `terminology-manual/ubiquitous_language.md` → (2) Domain classes → (3) Repositories → (4) Domain events → (5) DB tables/columns (migration) → (6) API routes/schemas (versioned).

---

## Step 4. Generate `terminology-manual/ubiquitous_language.md` (Standard Output Template)
Follow the exact structure below. Write `Verified — None` if a table genuinely has no entries.

````markdown
# <Project Name> Ubiquitous Language

> Last Updated: <YYYY-MM-DD> | Purpose: Single source of truth for domain experts, PMs, and developers across planning and code naming  
> Input Source: <e.g., terminology-manual/bounded-contexts.md, Event Storming spec>

---

## Part A. Shared Business & Planning Language (Domain Experts · PMs · Developers)

### 1. Product Summary & Bounded Contexts
- **Product Definition**: <One sentence: who faces what problem and how this system solves it>

| Bounded Context | Core Responsibility | Key Roles (Activity Type) | Core Concepts |
|---|---|---|---|
| <Context Name> | <Scope of responsibility> | <Role (Archetype)> | <Representative domain terms> |

### 2. Core Domain Glossary (Living Glossary)
| Term | Definition | Actor (Activity Type) | Target / Recipient | Precondition / Trigger | Context | Example |
|---|---|---|---|---|---|---|
| <Term> | <Clear business definition> | <Actor (Archetype)> | <Target object or role> | <When/why this term applies> | <Owning Context> | "<Concrete business sentence>" |

### 3. State Machines & Business Invariants (Core Lifecycles)
> Cover core concepts with 3+ states, specifying `Enum` values, allowed transition paths, forbidden transitions (e.g., reverse bans), and invariants. (Maps directly to domain TDD test cases.)

| Context · Concept | State Term (`Enum`) | Meaning | Entry Condition (Triggering Command) | Allowed Transitions (Next States / Actions) | Forbidden Transitions & Business Invariants |
|---|---|---|---|---|---|
| <Context · Concept> | <State (`ENUM_VALUE`)> | <Business meaning> | <Entry trigger> | <Permitted next states/actions> | <Reverse transition bans & non-negotiable invariants> |

### 4. Confusing Terms & Forbidden Synonyms
| Standard Term (Use) | Forbidden Synonyms (Do Not Use) | Distinction & Rationale |
|---|---|---|
| <Standard Term> | <Banned aliases> | <Why they differ or must be unified> |

### 5. Overloaded Terms Across Contexts (Same Word, Different Meanings)
> Declare **2–5 context perspectives** first (if 6+ finalized Contexts exist, prioritize the 2–5 highest-collision perspectives or split into grouped sub-tables), retain only terms passing the **Step 2 4-Category Scan** (defined differently by 2+ contexts), and expand columns dynamically as `<Context>: Meaning`. Mark non-applicable cells with `-`. (Write `Verified — None` if only 1 context exists or no material differences exist.)
> - **Compared Context Perspectives (2–5)**: `<Context 1>`, `<Context 2>` *(up to `<Context 5>`; split into grouped tables if 6+ contexts)*

| Term | <Context 1>: Meaning | <Context 2>: Meaning | ... (up to <Context 5>: Meaning) | Planning & Integration Notes |
|---|---|---|---|---|
| <Overloaded Term> | <Meaning in Context 1 or `-`> | <Meaning in Context 2 or `-`> | <Meaning or `-`> | <UI / Spec / API disambiguation rule> |

### 6. Open Questions for Planning Review
| Priority | Term / Area | Ambiguity or Conflict | Decision Owner | Confirmation Question |
|---|---|---|---|---|
| <[High]/[Medium]/[Low]> | <Term or Context> | <Summary including `(Assumption)` items> | <PM / Domain Lead / Tech Lead> | <Yes/No or multiple-choice question> |

---

## Part B. Engineering & Domain Model Mapping Guide (Developers)

### 7. Domain Model (Nouns · Attributes · Invariants) & Code Identifier (Verbs · Events) Mapping
> Specify context-isolated objects (`Aggregate`/`Entity`/`VO`/`Enum`/`Domain Service`), context-exclusive required attributes, and invariants to prevent God Classes and drive TDD tests. Keep cross-context Domain Event names 100% identical to Outbound Events in Stage 4 `terminology-manual/contexts-map.md`.

#### 7-1. Context-Isolated Domain Objects · Required Attributes · Invariants (God Class Prevention & TDD)
| Context (Package Path) | Standard Term | Class / Type (`Aggregate` / `Entity` / `VO` / `Enum` / `Domain Service`) | Required Attributes (Exclusive to This Context) | Business Invariants (TDD Unit Test Criteria) |
|---|---|---|---|---|
| `<Context (path)>` | `<Term>` | `<PascalCase (Classification)>` | `<Exclusive required fields>` | `<Rules that must never break>` |

#### 7-2. Core Verbs (`Command`) · Past-Tense Facts (`Domain Event`) · Forbidden Names
| Standard Term | Context | Target Class (`Aggregate` / `Domain Service`) | Key Methods / `Command` | `Domain Event` (Past-Tense State Changes Only) | Names to Avoid / Legacy Code |
|---|---|---|---|---|---|
| `<Term>` | `<Context>` | `<PascalCase>` | `<commandMethod()>` | `<PastTenseEvent>` | `<Banned synonyms, vague verbs, stateless read events>` |

### 8. Terminology Changelog
| Date | Previous Term | New Term | Rationale | Code · DB · API Impact |
|---|---|---|---|---|
| <YYYY-MM-DD> | <(Initial draft) or old term> | <New term> | <Reason for change> | <Affected modules/schemas> |
````

---

## Step 5. Pre-Output Self-Check
Verify every item before saving or outputting `terminology-manual/ubiquitous_language.md`:

- [ ] **Output Path & Upstream Boundary Sync**: Saved to `terminology-manual/ubiquitous_language.md` (unless specified otherwise), matched 100% of finalized Context names from `terminology-manual/bounded-contexts.md` when present, and defined nouns, verbs, and state enums independently per Context.
- [ ] **No Fabrication**: Unconfirmed items are marked `(Assumption)` in **Section 6**; empty sections use `Verified — None`.
- [ ] **No Example Leakage**: None of this skill's insurance claim examples (`Policyholder`, `Adjudication`, etc.) leaked into the output.
- [ ] **Table Completeness & Archetypes**: All 7 glossary columns and `(Activity Type)` annotations follow the rules, with `-` used for non-applicable cells.
- [ ] **4-Category Overloaded Term Scan**: Scanned 2–20 candidates across core nouns, abstract nouns, verbs, and timing terms, retaining only words defined differently by 2+ contexts.
- [ ] **No Technical Jargon in Part A**: Part A contains no technical implementation terms (`Repository`, `Service`, `Controller`, `DTO`, DB table names, API endpoints).
- [ ] **State Machines · Exclusive Attributes · Invariants Complete**: Section 3 state machines (`Enum`, transitions, reverse bans) and Section 7-1 context-exclusive attributes, `Domain Service` classifications, and invariants are concrete enough to block God Classes and write TDD unit tests directly.
- [ ] **4 Naming Anti-Patterns & Stateless Event Pollution Avoided**: Part B contains no internal jargon, cryptic abbreviations, mixed synonyms, persistence suffixes (`Record`, `Row`, `Table`), vague verbs (`Manager`, `Processor`, `update()`), or stateless query events (`*Queried`, `*TabSelected`).
