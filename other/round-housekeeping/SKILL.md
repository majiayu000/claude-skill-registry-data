---
name: round-housekeeping
visibility: public
category: calibration
description: Run the POST-ROUND housekeeping — the step between one round's human gate and the next round's Phase 0, and the one nothing used to schedule. Curate the round's Phase-5-verified findings into the site knowledge base, promote or discard the online agent's staged proposals, record the case's script templates, emit the open-questions list the next round's design must answer, record which bounds are still provisional debt, and ASSERT the knowledge base is non-empty where the round produced findings. Use when the user says "run the housekeeping", "close out the round", "curate this round's knowledge", "what did we learn this round", or when `resolve_next_action()` returns `close("housekeeping")`. A CONVERGED round runs this too, with a FULLER checklist — see the campaign-close section. DISTINCT from summarize-calibration-round / write-report (the round's REPORT, which runs BEFORE the gate) and from curate-knowledge (one of the steps this skill sequences).
modes:
  requires_fates: false
  nutrient_pathway: any
  scope: [calibration, memory]
  summary: "Post-round curation between the gate and the next Phase 0; model-agnostic. Fuller on convergence."
---

# Round housekeeping (after the gate, before the next Phase 0)

**The gap this closes, measured.** After **three calibration rounds and thirty experiment cycles**, one case's site knowledge base held `experiments: []`, `failed_approaches: []`, `parameters: {}`, and its newest write predated that round's Phase 0 entirely. `calibration-discipline` items 11 and 12 described the promotion correctly, but **a checklist is not a driver**: `resolve_next_action()` routed a cleared gate straight to `run_phase("design")`, so there was no state position where housekeeping could be scheduled and it fired only if someone remembered. Every finding that would have prevented that round's four repeated errors belongs in those empty files.

**This skill SEQUENCES and VERIFIES. It does not re-specify.** The procedures already exist — `phase6-refinement` Step 3 carries the knowledge-write routes and Step 3b the script promotion. A third copy would be a fourth place for them to drift. What did not exist is anything that runs them in order and then checks the outcome.

## Where this sits

```
Phase 6  ──▶  close(round_close)  ──▶  ⛔ HUMAN GATE  ──▶  close(housekeeping)  ──▶  Phase 0 (next round)
              the three report                              THIS SKILL              or Phase 7 CONVERGED
              steps, in order
```

**Before the gate: the report. After the gate: this.** The order is not cosmetic. Curating knowledge is a **Tier-3 curated write**, one of the four human gates (`calibration-goal` gate 2, `calibration-discipline` item 11: *"both human-gated Tier-3 writes, so they happen at / after the gate, not before"*). Running it earlier would put a human-gated write ahead of the human gate.

`resolve_next_action()` returns `close("housekeeping")` and the driver executes it — **it is not itself a gate to surface**, because the gate it follows has already cleared.

## The checklist

Work these in order. Each dispatches to the skill or tool that owns the procedure.

1. **Curate the round's VERIFIED findings into the site knowledge base.** Only findings a Phase-5 test actually verified this round — never a mechanism story (`feedback_no_kb_injection_before_verified_test`). Destination is the case's own store, `use_cases/{Model}_{Case}/memory/gained_knowledge/`, **not** the generic one.
   - a finding **you** originated → [`inject-knowledge`](../inject-knowledge/SKILL.md)
   - **Record every refutation as its `(parameter, direction, base)` triple with its mechanism.** A refutation is a property of that triple, not of the parameter: a dose that moved monotonically the wrong way is positive evidence for the opposite direction, not a closed door. Recording only the parameter name is how a lever gets written off on one round's evidence.
2. **Promote or discard the online agent's staged proposals**, and **record what was discarded and why**. → [`curate-knowledge`](../curate-knowledge/SKILL.md) (`tools/review_pending_knowledge.py`). A discard with no recorded reason is re-proposed next round.
3. **Review script promotion.** → `phase6-refinement` Step 3b, which carries both routes and their `tools/promote_diagnostic_script.py` invocations. **The case's own `scripts/` templates are RECORDED, not auto-promoted** — reuse across one site's rounds is evidence a script is reusable *for that case*, not that it generalizes across models (PI, 2026-08-22).
3b. **Recheck the model's case template against this case.** `use_cases/<Model>_template/` seeds every later case of the model, and a case keeps growing run files, config keys and scripts after `onboard-model` step 16 built the template from it; nothing else carries them back. All four checks are read-only:
   - **What the template takes from the case.** `python tools/backfill_model_template.py --case use_cases/<Model>_<Case> --out tmp/template_refresh_r<NN>` (one folder per round: the builder refuses an existing one), then `diff -r use_cases/<Model>_template tmp/template_refresh_r<NN>`. A difference in `case_template/`, the config keys or the targets' fields is either the case's progress, to merge by hand, or a reviewed edit of the template, to keep. Read the builder's REVIEW list, which names every carried comment, literal value and `/dev/null`.
   - **The case's scripts the template lacks.** Compare `use_cases/<Model>_<Case>/scripts/` with `use_cases/<Model>_template/scripts/`, and run `python3 tools/check_case_script_tier.py --site <Model>_<Case>`, which names the scripts several cases share. Sort each: one that reads the model's own files and serves any case of the model is a template candidate; one that serves any model is a `tools/` candidate; one about this case stays.
   - **The sibling templates.** `python3 tools/check_model_file_parity.py --model <model>`; each line is added or answered with why not.
   - **The gates, after any change.** `python tools/check_template_site_free.py --strict --case use_cases/<Model>_<Case> use_cases/<Model>_template` reports 0 findings, and `python tools/create_use_case.py --model <model> --case Demo --dry-run` resolves.

   The candidates go on step 4's list with a recommendation for each. A promotion is a decision (`add-tool` step 2): the script's settings come from the configuration or the targets file rather than the case's values, and it is shown to reproduce the case's committed results before it is committed.
4. **Emit the OPEN-QUESTIONS list.** The ROUND report enumerates the questions; this step carries them forward as a named artifact with a path, so the next Phase 0 has an input rather than just a cleared gate. Each item needs **what would settle it** and **what it blocks**. Write it beside the round report and record the path in the state. Every item of the list also goes on the case board, since each outlives the round by definition (`python3 tools/case_state.py add --case <case> --owner <who> ...` with the owner who can settle it, after `python3 tools/case_state.py person --case <case> <who>` if the board does not list them yet, or `decide --case <case> open` for a decision), unless it is already there; items the board holds carry into the next round as they are, and `phase0-design` lists the new round on the board when it opens it.
   - **Carry every surrogate build's ensemble hand-off into it.** A build that ended because its limit is in the ensemble (`build-surrogate`, the build loop's exit 3) leaves an open thread in the case's state saying what the next ensemble must vary or record (a second forcing record, perturbed management, a starting state that does not drift, an output the cases do not write) and why. Each becomes an item here, because the next round's design is the only place that limit can be removed.
5. **Record the round's BOUND DEBT.** Which rows still carry a `provisional:` `bound_source`, and which the round's own evidence now permits refining. `python tools/check_bound_source.py <the round's param list>` lists them; a `provisional:` bound byte-identical to the previous round's is flagged as carried-not-paid. Measured cost of skipping this: one round ran 15 of 28 bounds on an unread deferral, and four of the six parameters whose lethal ranges killed 81% of that ensemble were among them. When this round's evidence or a literature review settled a bound, copy the settled rows and the review into `models/<model>/reference_bounds/`, so the next case of this model starts from them. Never copy a `provisional:` row as if it were settled.
5b. **Build the model's accepted knowledge-graph gaps into its graph, once per round.** Each cycle end promotes the gaps its report staged into `models/<model>/graph_gap_candidates.yaml` (`phase6-refinement` Step 3, `tools/graph_gaps.py promote`), and nothing else builds them: the file accumulates across cycles and across every case of the model. Build them here rather than during the round, so the round's remaining cycles reason from one knowledge base and its last gaps are included, and build every entry awaiting the build side, whichever case found it.
   ```bash
   python tools/graph_gaps.py verify models/<model>/graph_gap_candidates.yaml      # how many await the build side
   ```
   The procedure is [`inject-knowledge`](../inject-knowledge/SKILL.md)'s "Wiring an accepted graph gap": the facts into the curated seed, the model's builder, the edge count checked by arithmetic, then `verify --mark`, committed with the build; where the builder does not read the seed field, [`wire-knowledge-graph`](../wire-knowledge-graph/SKILL.md) first. The step is done when `verify` reports 0 awaiting the build side and 0 LOST. An entry left unbuilt goes into step 4's open-questions list, with what blocks it, and onto the case board as step 4 says, and step 7 records `graph_gaps_built=False`.
6. **ASSERT the knowledge base is non-empty where the round produced findings — ALL FOUR STORES, plus the run ledger.** The one check that would have caught thirty cycles of silence.
   ```python
   from memory import MemoryManager
   m = MemoryManager("use_cases/{Model}_{Case}/memory/gained_knowledge")
   print(m.stats())   # discoveries / experiments / parameters / failed_approaches
   ```
   `stats()` prints all four. **State the failure condition for each of them, not just for one** — until 2026-09-08 this step named `failed_approaches` alone, so a round could pass it holding nine recorded refutations and `experiments: []`, which is exactly the state one case was in:

   | store | it is EMPTY and the round is not | because |
   |---|---|---|
   | `experiments` | any experiment cycle ran | one entry per cycle: the hypothesis, what was executed, the outcome class, the lesson. This is the **interpreted** record; the raw per-simulation record is the ledger below |
   | `failed_approaches` | any hypothesis was REFUTED | one entry per `(parameter, direction, base)` triple, per step 1 |
   | `discoveries` | any mechanism was CONFIRMED and Phase-5-verified | a diagnosis is not a discovery until a test verifies it ([[feedback_no_kb_injection_before_verified_test]]) |
   | `parameters` | the round measured a bound, a sensitivity or an inert lever | a parameter shown to be gated off at this case is knowledge, and a costly thing to rediscover |

   A round that refuted levers and recorded **zero** `failed_approaches` did not curate — it skipped step 1. The same reading applies to each row. Say so and go back rather than recording the housekeeping as done.

   **And check the RUN LEDGER separately, because it is a different kind of object.** `use_cases/{Model}_{Case}/memory/run_records_r<NN>.json` -- one file PER ROUND since 2026-10-13, matching `workflow_state_offline_r<NN>.json`'s `<NN>` -- is the per-simulation record — case, cycle, status, job id, parameter values, scores. It is written AT SUBMISSION by `tools/submit_run.py` (the route the agent's sbatch hook enforces), resolved to the model's verdict by `record_run_status.py settle` when the job ends (a watcher's on-end hook, or the Stop hook's prompt), and its table `SIMULATIONS_r<NN>.md` is rewritten on every write; scores still arrive by hand through `from-ladder`. A run launched some other way (an `sbatch` inside a script, an ensemble launcher) is not registered unless someone does it. It is **ungated**: nothing in it is a claim, so it needs no curation and housekeeping does not fill it. What housekeeping does is **notice if it is short**, since a gap there means a Phase 5 did not record and the round has lost what it ran:
   ```bash
   python tools/record_run_status.py list --case-dir use_cases/{Model}_{Case} --round <R>
   ```
   Compare the count against the round's cycles and the cases each one submitted. `check_offline_log_evidence.py` warns per phase-5 log when a submitted case is missing from it, so a clean pre-commit run is the cheaper check; this step is the round-level total.
6b. **Bring the model setup report forward to the next round's setup.** The setup is frozen within a round and changes only here, at the boundary (the template's section 14, `templates/reports/model_setup_report_template.md`). A setup alternative tried in this round's Phase 5 is adopted now or not at all, through the round report's next-round plan and the next round's `changes_from_previous` in `config/calibration_rounds.yaml`.
   - **A case with no report yet writes it here** (PI, 2026-12-01): a case that began calibration before the report was required writes it at its next round boundary, not mid-round, from `templates/reports/model_setup_report_template.md` under `write-report`, describing the setup the next round runs. Its first "Setup by round" row is the next round's, saying what changed from the earlier rounds as far as the case's records show. Then record the fingerprint and check it as below.
   - **Update the report in place** (`use_cases/{Model}_{Case}/reports/<YYYYMMDDx>_Model_Setup_<Topic>/`) to describe the setup the next round runs, under `write-report`, every changed value read back from the inputs.
   - **Add the next round's row to its "Setup by round" section**: the commit, what changed from this round, why (the log, experiment or decision), and whether results stay comparable across the boundary. A round that changes nothing still gets its row, saying so.
   - **Record the fingerprint again**, through the config the next round runs with: `source <that config> && python tools/setup_fingerprint.py --case use_cases/{Model}_{Case} --write`. When the next round gets its own config wrapper, that wrapper does not exist yet; the fingerprint is then recorded when `phase0-design` writes it (its "Opening a NEW round" step 1b).
   - **Check it**: `python3 tools/check_setup_report.py --case use_cases/{Model}_{Case}`. Until it passes, `.claude/hooks/require-setup-report-before-ensemble-design.py` holds the next round's ensemble design.

   On convergence the last row records the final setup, which C-1's final configuration cites.
7. **Record it in the state**, so `check_workflow_state_offline.py` can see it happened:
   ```python
   st.set_housekeeping(kb_curated=True, scripts_reviewed=True,
                       open_questions_path="...", bound_debt_recorded=True,
                       graph_gaps_built=True)      # step 5b; False if some were left unbuilt
   st.save()
   ```
   The checker then warns if accepted gaps promoted on or before this day are still not in the graph, or if `graph_gaps_built=True` while some carry no `in_graph` stamp.
7b. **Publish the round's model updates to the model's build page,** `use_cases/<Model>_template/memory/model_evolution/MODEL_BUILDS.md`. The page publishes only finished rounds, and a round counts as finished once its housekeeping is recorded, so this is the moment this round's builds, its verified model changes and its model-evolution records reach every other case on the model; their next round starts from the page (`phase0-design`, "Opening a NEW round", step 0c). The generator reads the git index, so stage the state file step 7 saved first, then regenerate and commit the page with it:
   ```bash
   git add use_cases/{Model}_{Case}/memory/workflow_state_offline_r<RR>.json
   python3 tools/model_build_lineage.py --model <model>      # writes MODEL_BUILDS.md and .json
   ```
   Pre-commit check 51 says when a committed page has fallen behind its sources; it never regenerates one.

## On CONVERGENCE the checklist gets FULLER, never shorter

**PI decision, 2026-08-25**, answering against the recommendation on record at the time. It is tempting to skip the forward-looking items when there is no next round to prepare. That is backwards: **convergence is the CAMPAIGN boundary, not a round boundary.** A mid-campaign round hands work to the next round, and anything it drops gets caught later. A converged close hands work to **nobody** — every omission is permanent and every deferral silently becomes a limitation of the published result.

So every item above still runs, and these six are **added**:

- **C-1 — record the FINAL CONFIGURATION as a reproducible artifact.** Parameter values, the base file they modify, the case that achieved them, the **archived** model binary (never the live build path — a queued job resolves its exe at run time, `feedback_bind_runs_to_archived_binaries`), and the command that reproduces it, **plus the INPUT BUNDLE copied in** — every file the run reads, under `inputs/`, with a `MANIFEST.md5`. This is the campaign's actual product, and nothing else in the workflow specifies it. **Copy, do not point:** measured 2026-09-09, a converged campaign's four forcing files sat under a `.gitignore`d directory, so no clone of the repo held the drivers and the campaign was unreproducible from its own record while every path in it was correct. The bundle doubles as the tar handed back to the contributor who supplied the measurements. Full specification, including the executable-by-reference rule and the repointing recipe: [`phase6-refinement`](../phase6-refinement/SKILL.md), element 7.
- **C-2 — evaluate every site discovery for GENERALIZABILITY and promote what qualifies** into the case's own **model** store: `memory/gained_knowledge/` for a FATES case (unprefixed, because FATES predates the per-model layout), `memory/<model>/gained_knowledge/` for an EcoSIM or PFLOTRAN case. This judgement is only answerable now: what generalizes is what survived, and what survived is not known until the campaign converges.
  ```bash
  python tools/promote_knowledge.py --list                                  # what the site store holds
  python tools/promote_knowledge.py --name X --rationale "why it generalizes" --dry-run
  ```
  **Per discovery, never in bulk — there is no `--all`.** "Generalizes beyond this site" is a scientific judgement the tool cannot make and does not try to; it refuses a promotion with no `--rationale`, one whose discovery is unverified, and one that would overwrite an existing model-store entry. It **copies**, leaving the site entry as the record of where the finding came from, and **caps the promoted confidence at 0.7**, because one site is one observation of generality. **It never writes one model's finding into another model's store:** the model comes from the case's own config declarations (a FATES case declares none), and it refuses when those declarations disagree, when a sourced `$A2MC_MODEL` names a different model, or when the model has no store to promote into.
- **C-3 — discharge or DECLARE the bound debt.** Every bound still `provisional:` at convergence is a range the accepted values sit inside without justification. There is no next round to refine it in: refine it, or state it as a limitation of the result. A converged case's final parameter list and its bounds review go into `models/<model>/reference_bounds/`.
- **C-4 — report against data that was NEVER SCORED.** `targets.yaml` is calibration-only and validation data is not scored (`reference_calibration_vs_validation_data_taxonomy`). Mid-campaign this would leak validation data into calibration; at the terminal it is the result's credibility.
- **C-5 — close the cross-round ledger as a CAMPAIGN ledger** — every parameter's final disposition across all rounds, not a two-round comparison.
- **C-6 — state the campaign's RESIDUAL.** What was not achieved, routed to model development or to data, so the next person does not rediscover it as a surprise. The redesign loop normally carries this forward; convergence has no loop to carry it.

## Known gaps (do not paper over these)

- **C-2's executor has run on one converged campaign.** `tools/promote_knowledge.py` was written 2026-08-25 to close an arrow the root project instructions had documented with **no implementation at all** — no tool, no `MemoryManager` method, no skill step. Its first real use, a DVM-DOS-TEM case's convergence on 2026-11-28, found that it read only a store's nested `discoveries` block and so called every case store `MemoryManager.add_discovery` writes empty; it now reads the flat entries too, matches a duplicate by a model-store entry's `id` as well as its `name`, and gives a promoted list entry the `id` `MemoryManager` reads it by (`memory/dev_logs_adapterkit/20261128n_The_Promotion_Tool_Reads_The_Case_Store_MemoryManager_Writes.md`). Still read the diff before committing: one campaign is one test. Until 2026-09-11 it also wrote every promotion into the FATES store (`memory/gained_knowledge/`) whatever model the case ran; it now routes each one to the case's own model store (`memory/dev_logs_adapterkit/20260911b_The_Promotion_Tool_Wrote_Every_Case_Into_The_FATES_Store.md`).
- **The Phase-7 final configuration gained its contract on 2026-08-25** (it had none: three skills stated the deliverable in the same seven words and nothing said what the artifact was). C-1 above is now the *checklist item*; the *specification* — seven required elements (the seventh, the copied-in input bundle, added 2026-09-09), its location, and the state pointer a checker asserts — lives in [`phase6-refinement`](../phase6-refinement/SKILL.md) under "The Phase-7 CONVERGED deliverable". Follow that; do not re-derive it here.

## Cross-references

- **Reciprocal skills** — `calibration-goal`, `phase6-refinement`, `curate-knowledge`, `inject-knowledge`: the driver that dispatches this step, the phase whose Step 3 and Step 3b own the procedures it sequences, and the two curated-write skills it routes to. Each names this skill back.
- [`calibration-discipline`](../calibration-discipline/SKILL.md) — items 11 and 12 are this skill's checklist in its original checklist form; they now point here rather than restating the procedure.
- [`phase0-design`](../phase0-design/SKILL.md) — "Opening a NEW round" consumes the open-questions artifact this step emits.
- `tools/check_workflow_state_offline.py::_check_round_close` — the mechanical half: it reports a closed round whose housekeeping was never recorded.
- `tools/check_bound_source.py` — step 5's instrument.
- `tools/graph_gaps.py` — step 5b's instrument; `tools/check_workflow_state_offline.py::_check_graph_gaps_built` is its mechanical half, warning when a round's housekeeping is recorded over accepted gaps promoted by then and still not in the graph.
- `tools/model_build_lineage.py` — step 7b's instrument; pre-commit check 51 is its advisory half, saying when a committed build page has fallen behind its sources.
- `tools/setup_fingerprint.py` and `tools/check_setup_report.py` — step 6b's instruments; the ensemble-design hook is their blocking half.

