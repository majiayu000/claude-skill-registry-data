---
name: subq-orchestrator
description: "Delegate ultra-long-context tasks (up to 4,000,000 tokens) to SubQ Savant (`subq-savant-1.4` / `subq-savant-latest`), fast structured probabilistic decisions (up to 384,000 tokens, 1–128 questions) to SubQ Snap (`subq-snap-latest`, `POST /v1/systemone`), or stateful Open Souls cognitive turns (`soul` mode—embodying Artifex Maximus across workspace craft, the 2038 Bazaar, and the SynApp, or custom `--blueprint` state machines where Snap powers `mentalQuery`/`decision` and Savant powers `internalMonologue`/`externalDialog`). Enforces egress guards, cost gates, automatic prefix caching ($0.01/M cached, $0.10/M input, $0.50/M output), and exact citation checks. Triggers on 'SubQ Savant', 'SubQ Snap', 'Artifex Maximus soul', 'subq-orchestrator', 'delegate to Savant', 'ask Savant', '4M context', 'run Snap decision', 'systemone', 'soulful orchestrator'."
argument-hint: "<run|estimate|snap|soul> ... [--context <paths>] [--reasoning low|high|max]"
---

# SubQ Orchestrator (Savant 4M + Snap 384K + Open Souls)

Three execution modes over Subquadratic's sparse-attention stack:

1. **`run` / `estimate` (SubQ Savant, 4,194,304 tokens)**: One-shot packed delegation across 10 task personas (`reader`, `synthesizer`, `reviewer`, `adjudicator`, `architect`, `builder`, `extractor`, `seer`, `chat`, `raw`) at flat 4M pricing (`$0.10/M` uncached input, `$0.01/M` cached input, `$0.50/M` output including reasoning).
2. **`snap` (SubQ Snap, `POST /v1/systemone`, 384,000 tokens)**: Fast (~180ms) calibrated probabilities, categorical choices, and rubric scores across 1–128 simultaneous questions (`$0.04/M` input, **`$0.00` output**).
3. **`soul` / `soul-status` / `soul-reset` (Open Souls Cognitive Architecture)**: Stateful `WorkingMemory` + `MentalProcess` state machine + alphabetical `Subprocesses` where **Snap** serves as `mentalQuery`, `dreamQuery`, `decision`, `mentalScore`, and `mentalBatch` while **Savant** powers `internalMonologue`, `internalDialog`, `externalDialog`, `externalActions`, and `brainstorm`. Defaults to **Artifex Maximus** (spanning workspace craft, 2038 Brooklyn's **Bazaar**, and the **SynApp** neural feed) and accepts any custom Python `--blueprint`.

```bash
S=~/.claude/skills/subq-orchestrator/scripts/savant_exec.py

# 1. Savant 4M task profiles (quote first with `estimate`, then `run`)
uv run $S estimate reader "Trace all callers and state mutations of auth tokens." --context .
uv run $S run reader      "Trace all callers and state mutations of auth tokens." --context .
uv run $S run reviewer    "Audit full repo against CLAUDE.md invariants." --context . --reasoning high
uv run $S run adjudicator "Rank rival readings across the entire tablet corpus." --context corpus/ --reasoning max
uv run $S run extractor   "Extract all records matching schema." --context data/ --schema schema.json --reasoning low
uv run $S run seer        "Transcribe pages 1-3 with doubt markers." --attach scan.pdf

# 2. SubQ Snap (/v1/systemone — 1 to 128 typed questions, $0 output; quote with `--estimate`)
uv run $S snap "Does this diff modify auth, crypto, or billing?" --type noul --context diff.patch
uv run $S snap "Which review lane owns this PR?" --type choice --choices security,backend,frontend,docs --context src/
uv run $S snap "Rate test-coverage rigor." --type score --rubric "None|Happy path|Edge & failure cases" --context tests/
uv run $S snap --questions-file triage_rubric.json --context . --json

# 3. Open Souls cognitive mode (default soul: Artifex Maximus; extensible via --blueprint)
uv run $S soul "Inspect the citation verifier and tell me where an adversary could break it." --context scripts/ --trace
uv run $S soul "What are the Alchemists peddling in the Bazaar tonight while Tamar works the room?" --scene bazaar_synapp --trace
uv run $S soul "Evaluate candidate sign values." --blueprint ./my_soul.py --soul-id kothar --context corpus/
uv run $S soul-status --soul-id artifex-maximus
uv run $S soul-reset  --soul-id artifex-maximus

# 4. Diagnostics, spend ledger, and citation verification
uv run $S status | models | spend | failures | verify <output.md>
```

## When to Use Which Mode

- **Savant (`run`)**: Whole-repository or whole-corpus analysis up to 4M tokens without RAG chunking, or independent third-family review/adjudication alongside Claude, Codex (`codex-orchestrator`), and Gemini (`gemini-orchestrator`). Pair with `subq context discovery --robot` when you want fast local symbol discovery before choosing which directories to pack.
- **Snap (`snap`)**: Pre-flight routing gates, binary safety checks (`noul`), multi-way classification (`choice`), or 10–128-question rubric evaluations (`score`) over up to 384K tokens at `$0` output cost.
- **Open Souls (`soul`)**: Multi-turn stateful collaboration with **Artifex Maximus** (or a custom `--blueprint`) where every interaction enters `initial_process` (or the active transitioned `MentalProcess`), gates reasoning effort and state transitions through Snap booleans/decisions, thinks privately in `internalMonologue` before `externalDialog`, and maintains persistent `userModel`, `selfModel`, `emotionalState`, `daimonicWhispers`, and `synappFeed` via Snap-gated subprocesses.
- **Use `codex-orchestrator` or `gemini-orchestrator` (`agy`) instead** when the delegate must interactively execute shell commands or run tests itself.

## Procedure & Safeguards

1. **Quote first (`estimate`, `snap --estimate`, `soul --estimate`).** Inspect `left out:` lines (credentials files, symlinks escaping the context root, binaries, files over `--max-file-mb` 8 MB unless `--allow-large`).
2. **Respect cost gates.** If `.claude/rules/paid-api-spend.md` exists in CWD or above any `--context`/`--out` target, the gate is `$0.00`—ask the user first and pass `--approved-usd <N>`. Elsewhere, calls under `$0.50` proceed when requested; `$10.00` daily ledger ceiling stops runaway spend.
3. **Antigravity sandbox note.** When calling `savant_exec.py` from Antigravity (`agy`), `read_file` can read `~/.claude/skills/subq-orchestrator/*` sandboxed, while `run_command` needs `BypassSandbox: true` to read `~/.config/env/secrets.env`, write `~/.claude/data/subq-orchestrator/`, and reach `api.subq.ai`.
4. **Check trailer & citations.** Every Savant and Soul markdown output ends with `<!-- savant-exec: ... -->` or `<!-- soul-exec: ... -->` reporting `status`, `served`, `cached`, `cost`, and `citations=verified/total` (`verified`, `misplaced`, `not_found`, `unknown_file`, `out_of_range`, `file_changed`, `located`). Discount any claim resting on a `not_found` quote.
5. **Follow-ups with `--session`.** When Savant lists omitted files under `## MISSING:` and you resume with `--session <file.json>`, pass **only** the newly requested files via `--context` on Turn 2 (Turn 1's pack is already inside the session file).
6. **Large (>1.5M-token) packs & 1,800s proxy ceiling.** `api.subq.ai` enforces a hard ~1,800s (30-minute) SSE stream limit and has no wire-level reasoning cap (`--reasoning-tokens` only adds to total `max_tokens`). At ~2M–4M prompt tokens (~12–16 tok/s decode), pass `--reasoning low` so deliberation finishes with ample time to write, and `--pack-order size-desc` when small working files change between calls so multi-MB static corpora stay prefix-cached.

## Key CLI Options

- **Shared (`run`, `estimate`, `snap`, `soul`)**: `--context PATH ...`, `--pack-order path|size-desc`, `--approved-usd N`, `--allow PATH ...` (exempts named files from secret regexes; never exempts denied emails or `<brief>`), `--redact` (replaces denied emails in text with `[email]`), `--allow-large`, `--max-file-mb N`, `--via subq|baseten|anyrouter`, `--out FILE`, `--timeout SEC`.
- **Savant (`run`, `estimate`)**: `--model savant|savant-latest`, `--reasoning minimal|low|medium|high|xhigh|max` (`none` rejected), `--answer-tokens N`, `--reasoning-tokens N` (adds to total `max_tokens`, not a server-side reasoning cap), `--attach FILE ...` (images on all routes; PDFs require `--via subq`), `--schema FILE`, `--session FILE`, `--quiet`.
- **Snap (`snap`)**: `--type noul|yesno|choice|score`, `--name KEY`, `--choices a,b,c`, `--rubric "L0|L1|L2"`, `--criteria JSON`, `--questions-file FILE`, `--state TEXT`, `--estimate`, `--json`.
- **Open Souls (`soul`)**: `--soul-id ID`, `--soul-session FILE`, `--blueprint FILE.py`, `--soul-file MD`, `--process NAME`, `--scene auto|workspace_craft|bazaar_synapp|philology_sacred`, `--speaker NAME`, `--perception-action VERB`, `--trace`, `--no-subprocesses`, `--estimate`, `--json`, `--quiet`.

## References

- `references/open-souls-mode.md`—`WorkingMemory`, `create_cognitive_step`, Snap/Savant cognitive steps, Artifex Maximus state machine (Workspace + 2038 Bazaar + SynApp), and custom `--blueprint` authoring.
- `references/savant-and-snap-api.md`—live endpoint schemas, token accounting, and empirical probe measurements (2026-12-04).
- `references/briefing-4m.md`—packing whole repositories/corpora for 4M sparse attention and two-stage Snap + Savant pipelines.
