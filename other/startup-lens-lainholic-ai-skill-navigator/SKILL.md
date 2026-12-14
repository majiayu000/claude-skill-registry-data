---
name: startup-lens
license: MIT
description: >-
  Product planning and MVP scope-cutting framework based on early-stage startup principles.
  Audits problem definition, demand evidence ladder (L0–L3), strict MVP scope cuts
  (3 or fewer build items), pre-launch instrumentation, and common startup anti-patterns.
  Use when asked to scope an MVP, cut features, validate a product idea, or audit product plans.
---

# Startup Lens (MVP Scope & Demand Validation Gate)

Translates early-stage startup principles into concrete engineering gates for planning web apps, services, and product expansions.

> **Operating Rule**: If the user directly requests code implementation or prototyping, do not block coding—implement as requested. Apply the G0–G3 gates when the user asks for idea review, MVP scoping, feature cutting, stack selection, or pre-launch metrics planning.

## 4-Stage Gate Checklist (G0 – G3)

Run all stages in sequence or evaluate only the requested stage.

### G0. Problem Definition
- Is this a real problem you personally experienced or directly observed with named users?
- **How are users hacking around it today?** (If nobody uses a workaround, demand may not exist.)
- Can you name concrete reachable contacts rather than anonymous personas?
- Can you state in one sentence what existing competitors miss?

### G1. Demand Evidence Ladder
Determine the current rung. Do not jump to higher rungs before passing the lower ones.

| Rung | Deliverable | Pass Criterion |
| :---: | :--- | :--- |
| **L0** | Spreadsheet / Notion / Manual | Someone other than the builder uses it for 2+ weeks |
| **L1** | Landing page + Waitlist | Signups reply to direct follow-up outreach |
| **L2** | Concierge / Human-run workflow | The same user requests the service again |
| **L3** | Core-feature MVP | Paid revenue or weekly recurring usage |

**Evidence Strength**: `Paid > Repeat use > Single use > Signup only > "Sounds great!"` (The last two are not demand evidence.)

### G2. MVP Scope Cut (Build <= 3)
Assign every candidate feature into four buckets: **`build` / `fake` / `manual` / `cut`**.

- Keep the **`build`** bucket to **3 features or fewer**; cut again if it exceeds 3.
- Attach a **numeric resurrection trigger** to every cut feature (e.g., "revisit after 50 weekly active users").
- Cap time to soft launch at **6 weeks**. If it slips, cut scope—never extend the timeline.
- **Boring Stack Rule**: Managed backend, third-party auth, third-party billing, and one framework the team already knows. Ban learning a brand-new tech stack during MVP build.
- **6 Non-Negotiables (always keep)**: No data loss, basic auth/permissions, billing accuracy, minimal PII collection, error logging, and basic accessibility.

### G3. Pre-Launch Instrumentation
Include these tasks **before launch**, not after:
- Event logging (`user_id`, `event`, `ts`, `props`)
- Exactly **1 activation event** defined clearly
- Persisted `signup_date` and acquisition source (cannot be reconstructed later)
- Weekly retention/usage summary script
- One direct feedback channel routed to a place checked daily
- User identifier attached to error alerts

## Red Flags (Rationalization Check)
- *"I have this problem myself, so skip validation"* → Passes G0 only; G1 checks whether others care.
- *"Let's build it first and see"* → Solution in search of a problem; L0–L2 is far cheaper.
- *"We'll add analytics later"* → Permanently loses your first cohort data.
- *"Let's make it configurable just in case"* → Premature abstraction before a second real use case.

## Output & Guardrails
- Present a concise **Gate Verdict Table (G0–G3)** and a **4-Bucket Feature Cut Table (`build` / `fake` / `manual` / `cut`)**.
- Do not modify repository files unless the user explicitly asks to save planning docs (e.g., `docs/startup/`).
- Explicitly note what assumptions were inferred vs. confirmed by user input.
