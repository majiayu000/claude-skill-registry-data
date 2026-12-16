---
name: appleworm-completeness-audit
description: Use to make APPLEWORM holistically complete by dynamically auditing surface × bug-class × method coverage, exposing gaps, and evolving skills or heuristics to close them.
---

# APPLEWORM completeness audit — keep the hunt surface-complete, dynamically

APPLEWORM must not miss whole bug classes because they are gated, rare, or outside the current focus. A completeness audit treats the hunt as a coverage problem: enumerate the reachable attack surface, the bug classes that can apply, and the methods APPLEWORM knows how to apply to each. A gap is any (surface, bug-class, method) cell that is reachable and high-value but uncovered. Close the gap by refining an existing skill, authoring a new skill, or recording a validated heuristic. This skill complements `attack-surface-map` (pick a target), `meta-evolve` (improve when stuck), and `feedback-loop-optimizer` (tune the action/observation loop).

Trigger: on build bumps, after a big rulebook/skill change, when `hot-targets` or `coverage -gaps` shows a surprising blind spot, or when a finding arrives that no existing skill predicted.

## Coverage model

Track three axes:

1. **Surfaces** — real delivery boundaries where attacker-influenced bytes cross into an Apple victim. Examples: 0-click parsers, network daemon clients, kernel filesystem/network kexts, IOKit user clients, XPC/Mach services, first-party app bundle surfaces, hardware interfaces. See `attack-surface-map` for the live enumeration method.
2. **Bug classes** — memory-safety (OOB write/read, integer overflow in alloc, UAF, type-confusion), auth/logic (auth-bypass, coarse entitlement reuse, confused deputy), races (TOCTOU, state machine), info-leaks, sandbox/TCC/SIP escapes.
3. **Methods** — disasm-diff, structure-preserving fuzzing, runtime-trace, static lead import, variant cross-build scan, red-team verification.

A cell is **covered** when at least one skill names the surface/bug-class pair and the method has produced validated outcomes on the current build. A cell is **open** when the surface is reachable, the bug class is plausible, and APPLEWORM has no recent validated outcome.

## Dynamic audit steps

1. **Run the existing coverage tools.**
   ```bash
   ./bin/appleworm-mem hot-targets -n 50          # scored reachable-parser queue
   ./bin/appleworm-mem coverage -gaps -n 30       # re-discovery candidates
   ./bin/appleworm-mem suggest -n 30              # highest-payoff arms + knowledge
   ./bin/appleworm-mem diff -old <N-1> -new <N> -top 25   # new build surface changes
   ```
   Look for surfaces that score high but have no matching skill, and for bug classes that are missing from the hot-target list entirely.

2. **Check skill coverage for each high-value surface.** For each hot target, ask which skill would guide the hunt:
   - Is there a component dossier for this exact parser/framework? (`skills/<component>/SKILL.md`)
   - Is there a class skill for the bug shape? (`integer-overflow-alloc`, `info-leak-aslr`, `type-confusion-deserialize`, etc.)
   - Is there a reach skill for the boundary? (`iokit-userclient-reach`, `privileged-sink-gap`, `device-served-parser`, `xpc-entitlement-audit`)
   If the answer is "no" for any needed skill, that is a gap.

3. **Classify the gap.**
   - **Reach gap:** we do not know how to reach the surface from an unprivileged caller. Action: load `iokit-userclient-reach`, `privileged-sink-gap`, `xpc-entitlement-audit`, `spoofed-injection` and record reach experiments.
   - **Bug-class gap:** the surface is reachable but no skill covers the likely vulnerability shape. Action: author or refine a class skill.
   - **Method gap:** the surface and class are covered but the method is not validated on the current build. Action: run the method (fuzzing, diff, trace) and record outcomes.
   - **Gating gap:** the surface is gated by privilege/entitlement and was discarded as a wall. Action: load `privilege-gated-iokit-selector-audit` and audit whether a deputy can bridge the gap.

4. **Prioritize by reward and plausibility.** Prefer gaps where:
   - the boundary is 0-click or pre-auth,
   - the bug class has a recent CVE/Apple patch on a sibling surface,
   - a root daemon or system service already forwards attacker-influenced data,
   - the missing skill is a reusable class skill, not a one-off dossier.

5. **Close the gap.** Use the cheapest medium first (SOFT → SKILL-REFINE → SKILL-NEW), per `meta-evolve`:
   - **Soft:** `appleworm-mem learn -surface <surface> -claim "<what is missing and how to audit it>" -validated` if a quick experiment proves the gap is real.
   - **Skill-refine:** edit the closest existing skill to add the missing surface, wall, or derivation rule. Keep edits additive.
   - **Skill-new:** author `skills/<kebab-name>/SKILL.md` only when the gap is a genuinely new class or component not covered by any existing skill. Ground it in concrete evidence (function+vaddr, IPS, CVE, or a real deputy path).

6. **Verify the closure.** Re-run the audit tools. The new or refined skill should surface in `appleworm-mem recall` and change `hot-targets` / `suggest` rankings. If it does not, the skill is not loaded, not indexed, or not concrete enough.

## The gating blind spot (canonical example)

A common completeness miss is a privilege-gated surface that looks walled from `uid=501` but is reachable through a root daemon. The `AppleT6050MemCacheController` selector-handler case is the template: the user client is entitlement-gated, so unprivileged probes fail, but root daemons hold the entitlement and the selector handler itself has a trusted-size bug. Without a skill that says "reverse the handler first, then hunt deputies," the whole surface is silently dropped. Any surface where the gate is privilege/entitlement/capability-bit must be routed through `privilege-gated-iokit-selector-audit` before it is marked a wall.

## Anti-patterns

- **Do not author a skill for every open cell.** A missing dossier for a one-off parser is lower priority than a missing class skill for a recurring gate shape.
- **Do not rewrite working skills to be "more complete."** Edits must be additive; see `skills/skill-standard.md`.
- **Do not treat "no recent outcome" as "no bug."** An open cell may simply mean APPLEWORM has not tried the right method. The gap is in coverage, not in the target.
- **Do not wait for a build bump.** Run the audit after skill/rulebook changes and when the reward trend flattens.

## The appleworm-mem loop

Record a discovered coverage gap:
```bash
./bin/appleworm-mem observe -surface meta:completeness \
  -strategy appleworm-completeness-audit -outcome hold \
  -note "gap: <surface> reachable via <boundary> lacks <bug-class>/<method> skill; hot-targets rank <N> but no skill guides audit"
```

Record a closed gap:
```bash
./bin/appleworm-mem learn -surface meta:completeness \
  -claim "<surface>/<bug-class> now covered by <skill>; verified on <build> with <outcome>" -validated
```

Record a meta-lesson:
```bash
./bin/appleworm-mem learn -surface meta:completeness \
  -claim "Privilege-gated surfaces must be reversed before they are marked walled; deputy reachability is a required coverage cell" -validated
```

## Evidence anchor

The `privilege-gated-iokit-selector-audit` skill and the `mcc-selector6-oob-write-25g76` static lead are the concrete output of this audit method applied to one cell: `surface=iokit:privilege-gated-selectors`, `bug-class=memory-safety OOB write`, `method=selector-handler disasm + deputy reachability`. The gap existed because `iokit-userclient-reach` covers ungated user clients and `xpc-entitlement-audit` covers XPC entitlement misuse, but neither covered the intersection: in-kernel IOKit selectors gated by entitlements held only by root daemons. Closing it required a new class skill.
