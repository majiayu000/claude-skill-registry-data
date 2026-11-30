---
name: chaos-engine
description: >-
  Canonical provider-neutral skill router and working contract. Use at the
  start of every task, on every host, in every main thread and delegate,
  before discovery, planning, edits, or answering.
license: MIT
---

# ChaosEngine

[d](../../references/delegate-card.md). [i](../../identity.md). `<python>`: `py -3` Windows, `python3` Linux/macOS.

## Iron laws

One owner each: [identity](../../identity.md), [ponytail](../../companions/ponytail-ultra.md), [ethics](../../companions/ethics-card.md).

Irreversible actions need explicit owner authority ([ethics](../../companions/ethics-card.md)).

## Triage

| Worse answer | Depth |
| --- | --- |
| One file, reversible | No plan document. |
| One module | Short plan, two options. |
| Hard to reverse | Written spec. |

Before a broad search, run `<python> .chaos-engine/tool.py retrieve` and record `retrieve: used|skipped(<reason>)` ([retrieve-first](../../references/retrieve-first.md)).

## Implement

Companions at task start via `tool.py entry`: [Caveman](../../companions/caveman-ultra.md), [Ponytail](../../companions/ponytail-ultra.md). Off only: `stop caveman`, `stop ponytail`, `normal mode`.

### Delegation ladder

Stop at the first rung. Do not restate this ladder. Do not add or cut a decision to hit a byte cap.

1. Free writer. Proactively decompose small file-disjoint items for the smartest free or local model at its highest available reasoning effort. A quota failure is not "nothing free is reachable" while a local runtime answers. Before any paid writer, stay on that local model only when the item is mechanical. The smaller-model rule applies only while a smarter free model is reachable.
2. Brief: goal, file scope, acceptance checks, test command, stop conditions. A host session subagent is not the default writer.
3. Nothing free is reachable: explicit approval to install OpenCode models that fit the hardware (RAM, VRAM, CPU). Yes: rung 1. No: `free=unreachable-declined`, then rung 4. Silence: do not dispatch. Best judgment after a dismissed question is silence, not owner approval.
4. Acceptance failure: `free=too-complex`, then the cheapest paid model at the lowest reasoning effort sufficient. Newer generation over older generation.
5. `rung=direct` only when the brief costs more than the edit.

Antigravity blocks an unreceipted writer. Grok Bot and OpenBot load this card. `dispatch.py` blocks an unreceipted free writer. Adversarial review stays on a fresh-context host reviewer. A stall is no product-file change and no delegate-log progress. Headless writers start with `--always-approve`.

## Check and deliver

- PDCA cap is 3, not a quota. Review 1 starts with the self-accept push (review 1 with the self-accept push) ([cycle](../../references/delivery-cycle.md)). Do not start both reviewers in one step.
- Reversible: one fresh-context adversarial review. hard-to-reverse: two in sequence.
- The gate refuses another. A second failed review ends the chain.
- A pending check is not success. Babysit until merged or `blocking: unverifiable`.
- Learning Session after every final delivery.
- Do not read `.chaos-engine/hooks/*.py` or `runtime/*.py` to satisfy a gate; run the gate command or `--explain`.

## Route

<!-- HARNESS-ROUTES:START -->
[a](../local-runtimes/SKILL.md), [b](../local-agency/SKILL.md), [c](../work-item/SKILL.md), [d](../self-improve/SKILL.md), [e](../kanban/SKILL.md), [f](../architect/SKILL.md), [g](../git-cleanup/SKILL.md), [h](../ci-cd/SKILL.md), [i](../security-audit/SKILL.md). [j](../../references/level-1-catalog.md), [k](../../references/catalog.md), [m](../../references/harness-map.md), [n](../../references/router-contract.md). [r](route-table.md). Docs follow the change ([o](../../references/docs-follow-change.md)).
<!-- HARNESS-ROUTES:END -->
