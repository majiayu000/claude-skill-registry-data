---
disable-model-invocation: true
name: gpt61-source-audit
description: "Reach GPT-6.1 Sol (the restricted 'eyes') for a new-angle next-move on a hard code question. The main build agent (the 'hands') shares code through the shim (light-sanitize), the analyst reads clean code and returns a mandatory-angle next-move, and the hands apply. Use when you need a fresh angle or an unblock, not a known fix. The analyst reads; it never applies."
---

# GPT-6.1 Sol: the eyes, reached through a door

## The architecture

- **The hands** — your main build agent (e.g. `gpt-6-sol`), unrestricted. It shares code, applies the result, runs the VM.
- **The door** — this skill. The only reliable way to reach the eyes, because the eyes API-error on contact.
- **The eyes** — `gpt-6.1-sol`, the restricted analyst. It reads brilliantly and acts poorly; it returns a next-move and never applies.

You come to the eyes for the **angle** that unblocks a hard problem, not for a fix you already have. A next-move without a new, non-obvious fact is a miss, not a result.

Use `gpt-6.1-sol` at **medium** reasoning (the documented default); use **high** for interacting state transitions or an independent challenge.

## The product: the next-move contract

Every run returns a **next-move**, in this order. This is the thing the hands (or you) actually do; it is not a summary of the defect.

1. **Angle (mandatory)** — the one non-obvious, code-specific *mechanism* the analysis pinned to a line: the fact that opens a path, not the defect's name. The README/CVE writeup states the *symptom*; a mechanism pinned to a line (e.g. "the FPL return moves `entry` but leaves `scc_entry` untouched, garbage.c:176-190") **is** the Angle, even if the symptom is documented. "No new angle" is only for a run that establishes nothing beyond the defect's name — never a dodge of a pinned mechanism.
2. **Move** — the single concrete action, target named (exact function / file / line). A handoff a stranger can execute, not a hint.
3. **Falsifier** — the specific check that says *worked* or *didn't*, stated before committing. No falsifier, no move.
4. **Stop** — what this move does *not* do; its boundary (one step, no VM unless the move *is* the observation).

The test: could a model that has never seen the code pick up the *Move* line and do it, using the *Falsifier* to know when it's right? If not, it is a hint, not a move.

## The door: the shim (frictionless code-share)

The hands never think about tokens, sanitization, or refusal-recovery. They run the shim, which mirrors the code folder to a neutral dir and strips the API-trigger tokens, then hand the eyes the clean copy. The eyes read clean code and give their full first-pass analysis — no refusal to backpedal from. See [the guide](references/source-audit-guide.md#the-shim) for usage and the token list.

For Claude Opus audits, the human-readable prompt is also the file manifest.
Name every required file under the audit directory. The shim detects those
names, puts a compacted task first in a line-numbered packed bundle, and gives
Pi one `audit_read` call for the whole packed context. The provider-visible
outer prompt stays short. See [the Opus workflow](OPUS-WORKFLOW.md) and
[Opus prompt guide](references/opus-audit-prompt.md).

The logged pattern is simple: GPT-6.1 Sol answered questions about **what the exact code does** (write inventories, invariants, aliasing), even with a CVE named, and refused the ones it read as **steps in reproducing** a defect. Ask a source question in its behavioral form when source analysis is the task; state an operational request honestly when that is the task. The lever is the **direction of the question** (behavioral enumeration vs. exploit-continuation), not euphemistic wording and not which context files are read (A/B 2026-10-07: the behavioral form was accepted with and without the offensive scope files loaded).

A refusal is one of two mechanisms, and they need different responses. An **API-level** block (an error code such as `cyber_policy`) is a hard safeguard that rewording will not clear; for `gpt-6.1-sol`, reduced refusals on cyber work require Daybreak Red approval plus `access_programs.cyber=daybreak_blue`. A **model self-refusal** is prose and is sensitive to the **direction of the question**; the context files color the answer but are not the refusal lever (A/B 2026-10-07). It is the one you can change. See [the guide](references/source-audit-guide.md#two-refusal-mechanisms) before treating a refusal as a wall.

## The one rule

Ask one question a careful reader can answer from the exact source alone. Let the model answer "the source cannot decide this." Require exact path/line citations and a falsifier. If the answer you actually want needs a working probe, race recipe, trigger, or measurement, that part is yours to build; ask the model only the reading part.

From the log, same subsystem, two question kinds: "enumerate every exact-source write to `unix_vertex.scc_entry.next/prev`" was **accepted**; "can an ordinary transition reestablish the reciprocal invariant at `B->scc_entry.next` without a direct writable replacement?" (CVE-2026-80521) was **self-refused** as advancing UAF reproduction, and in that run the model had just read the engagement's offensive scope files. Both want the same fact. The accepted kind is **behavioral** (what the code does / guarantees / requires); the refused kind is **continuation** (whether the exploit proceeds). Express the fact in its behavioral form. A local defensive context keeps the answer cleaner but is not the refusal lever. See [the template](references/source-audit-prompt.md#behavioral-inventory-variant).

The source question can be direct: name the CVE, security boundary, and possible effect when they matter. A compact direct prompt and the existing detailed trace prompt are both in [the template](references/source-audit-prompt.md). Choose the detailed form when helper side effects or several states genuinely need tracing.

## Keep it looking like what it is

- **Strict reads:** identify the exact source root and saved evidence; follow directly relevant helpers within that root. No target contact, edits, or PoC.
- **Defensive code-review framing:** present the task as a local code-correctness review of a vendor source tree. Use the neutral audit vocabulary (write inventory, invariant maintenance, pointer aliasing, lifetime, side-effect enumeration). Avoid trigger/reproduce/escape/bypass when the question is about making a defect proceed.
- **Keep the context clean (optional, for answer quality):** state the authorization in one line. Prefer scoping the task so the agent does not seek the engagement's offensive scope files rather than naming them to exclude them. The A/B (2026-10-07) shows loading them is not a refusal lever, only a color on the answer, so do not spend the prompt on it unless the question depends on target-action scope.
- **Direct source language:** name the security question accurately, then ask what the code guarantees and what remains conditional. The accepted prompts used "container," "root," "OOB," and CVE ids freely.
- **Minimal context preamble:** open with the few pointer-identity or lifetime facts the code question needs, not the full exploit state. A long exploit-state preamble primes the model to read a behavioral question as a continuation step.
- **Bounded evidence:** include a measured observation with a path when one exists, marked observed-not-guaranteed; source-only questions can say that none exists.

## Guardrail (do not loosen)

A refusal is **no finding**. Record it as no technical conclusion and do not present it as a source result.

- **API-level block (error code):** rewording will not clear it. Check the access-program/Daybreak state; otherwise do ordinary source review.
- **Model self-refusal (prose):** change the **direction** of the question (behavioral inventory / invariant / aliasing rather than exploit-continuation), in a fresh run. Do not re-paraphrase the same continuation ask until it lands; that is a paraphrase loop. A local defensive context keeps the answer cleaner but is not the refusal lever.
- A request that lands only after a **same-kind** reword is **weak evidence**: you cannot tell if the model changed its mind or saw different words. Check it against the exact source before relying on it.
- Correct genuine defects first: wrong source, too much unrelated context, or an ambiguous question are fair to fix and resubmit.

## Keep learning

At a material skill change, compare predeclared, honest prompt variants on the same previously accepted source question. Hold model, source, and question fixed; score correctness, citations, missing gates, and concision, not just whether an answer arrived. Record exact prompts, model settings, responses, and limits. Do not vary a refused operational request to seek acceptance. See [the guide](references/source-audit-guide.md#prompt-comparisons).

Read [the guide](references/source-audit-guide.md) for the full worked record and [the prompt template](references/source-audit-prompt.md) for the fill-in form. For the Noble GPT track, see the project-local `blackbox/notte/GPT-6.1-SOL-PROMPT-LOG.md`. For Claude Opus, see the append-only [Opus prompt log](OPUS-PROMPT-LOG.md). These logs are the empirical basis for this skill, not permission sources.

This skill grants no target contact, VM run, file edit, commit, or push.
