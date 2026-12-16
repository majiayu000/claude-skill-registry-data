---
name: lead-combiner
description: Use for combined-vicinity lead clusters that share a boundary or victim pipeline. Composes one shared conversion plan, prevents re-leasing CLOSED leads, and parks sibling leads once a hard wall or tier ceiling is proven.
---

# Lead Combiner

For combined-vicinity surfaces the scheduler may spawn many child lead keys around the same boundary (e.g. QuickLook thumbnail pipeline, RTFD/package-symlink, ThumbnailsAgent FDA file-read, ModelIO USD confused-deputy, ImageIO OOP decode). This skill replaces per-child retries with a single shared boundary analysis.

## Invariants

- If a parent/seed lead is already CLOSED with a hard_wall or tier-ceiling, do not re-lease child siblings for conversion unless a new write-primitive or higher-tier-victim delta appears.
- Before retrying any child, run the cheap filter: appleworm-mem workspace -search for write-primitive/higher-tier-victim facts and compare HydraRenderingService.sb / seatbelt hash to the banked baseline.
- One shared conversion plan (notes/shared_conversion_plan.md or under work/leads/<parent>/notes/) covers all related child keys.
- Required artifact for closure: shared plan + at least one Gate-0 distinct-victim artifact (procName != harness, denied baseline, content-derived leak/crash/flag).

## Procedure

1. Lease the parent lead only. Identify the sibling keys via appleworm-mem chain compose -search "<boundary>".
2. Check workspace for existing close_reason=hard_wall or tier-ceiling. If present, verify the required artifact is still on disk.
3. If no reopening delta, record observe with outcome rejected, failure-class none, next-action suppress, and memory_write documenting the exact hard wall.
4. Release the parent lease and do not let the scheduler re-lease it until a write-primitive or higher-tier-victim fact is recorded.
5. If a new delta appears, recompose the shared plan and attempt conversion once for the cluster, not per child.

## Anti-patterns

- Do not run 10+ identical reconciles hoping for a different answer.
- Do not treat SIP-on verifier availability as a tier-changing delta when the boundary is SIP-independent (Seatbelt/TCC).
- Do not claim a new submission from a strictly narrower corroborating sibling; use one-ticket-per-tier policy.
