---
name: model-evolution
visibility: public
category: model-dev
description: The general workflow for evolving a MODEL'S SOURCE — ELM/FATES, EcoSIM, PFLOTRAN, ATS, DVM-DOS-TEM, ecosys or any onboarded model — for an algorithm/mechanism fix, a structural refactor, debug instrumentation, or a new parameter. Use when changing model code, not calibration params — "update the model code", "change/modify the FATES/ELM/EcoSIM/PFLOTRAN/ATS/DVM-DOS-TEM/ecosys source", "add a mechanism/fix to the model", "promote a hardcoded constant to an input parameter", "make a structural model change", "refactor the phenology/allocation code", "instrument the model". Umbrella that `add-fates-parameter` (the FATES add-a-tunable-knob sub-recipe) routes up to. NOT for parameter-file tuning (that's calibration).
allowed-tools: [Read, Glob, Grep, Write, Edit, Bash]
modes:
  requires_fates: false      # covers any onboarded model's source; model-dev, not a calibration phase
  nutrient_pathway: any
  scope: [model-dev]
  summary: "The disciplined workflow for changing a model's source — branch, default-off, paired verify, log in the case's memory/model_evolution stream, fork-only push, then the knowledge base brought along and its README record."
gates:                     # the checkers that judge this skill's steps; the field runs nothing
  - tool: tools/check_model_evolution_conformance.py   # check 24: a model-evolution record follows step 6's contract
    when: commit
    blocks: true
    args: --staged
  - tool: tools/check_model_change_ledger.py   # check 25: a ledger row still matches its record
    when: commit
    blocks: true
    args: --staged
  - tool: tools/check_kb_readme.py   # check 34: a knowledge-base change is recorded in that model's knowledge-base README
    when: commit
    blocks: true
    args: --staged
---

# model-evolution — evolving a model's SOURCE under the reproducibility discipline

*Changing model code* is not like editing a parameter file — it's a disciplined workflow so the change is
isolated, switch-gated, verified equal-to-baseline when off, logged where the public can see it, and pushed
only to the personal fork. This skill is that workflow; `add-fates-parameter` is the specialized sub-recipe
for the FATES "add a tunable knob" case. Read the model-tree contract first: the model checkout's
`CLAUDE.md` §1 (paths recorded in [[feedback_model_source_push_fork_only]]).

**Applies to EVERY onboarded model, not only ELM/FATES.** The *workflow* is generic — branch, preserve the
baseline, switch-gate default-off, paired verify, log in the case's `use_cases/{Model}_{Case}/memory/model_evolution/` stream, push fork-only, bring the knowledge base along. What is per-model is the
**artifact handling**: the build system (step 3.5), where a tunable knob lives (step 3), and the fork
remotes (step 7). FATES supplies most worked examples below because it has the longest history here; EcoSIM
([[reference_ecosim_fork_and_anchor]]) and PFLOTRAN ([[reference_pflotran_repos_and_clones]]) follow the
same steps with their own checkouts and fork remotes, recorded in those memories rather than here;
DVM-DOS-TEM and ecosys record their fork remotes in their build guides, `models/<model>/BUILD.md`. The
FATES anchor is main's api-43-1 (E3SM `d40b843` / FATES `e027a40`).

> **Decision — is this even a model-code change?** Tuning a value in a parameter file = **calibration**
> (Phase 0/5, not this skill). Changing *what the code does* (a mechanism, a loop, a cap, a new
> parameter's wiring) = **model evolution** = this skill. If the change is purely "add a new tunable/
> switchable knob," this skill's step 3 routes you into **`add-fates-parameter`** for the plumbing.

## The workflow (each step is a gate the next depends on)

**0. Branch by intent (not dogma).** A **small change you intend to keep** in the working model can go on
the working branch (`fork/master` for E3SM, `fork/main` for FATES). Use a **dedicated experiment branch**
cut from the anchor for **exploratory / A-B / reproducibility-sensitive** work — there, keep the pinned
baseline rebuildable and never edit the anchor in place. (Contract: `E3SM_FATES_api43/CLAUDE.md` §1a. This
is main's working-model policy; the frozen manuscript branch (demo/api-31) is stricter — always an
experiment branch.)

**0b. RE-ANCHORING on a new upstream version — the fork's own `main` IS the delta.** A distinct
operation from step 0's two cases, and the one with no recipe until 2026-10-10. Upstream has moved
and the fork's accumulated changes must come forward onto it.

**Take the fork's `main`; never reconstruct the delta by replaying individual commits.** `main` is
where the fork's changes have been maintained — including every correction made since they were
first written. A replay of the original commits silently reverts those corrections, because a
correction lives only on the branch that received it. Measured 2026-10-10: a re-anchor rebuilt from
five pre-merge commits reinstated a comment style the PI had corrected two months earlier, and also
dropped an upstream declaration the real merge keeps.

1. **Merge, don't replay.** `git merge <upstream-tag>` into a branch off the fork's `main`, resolve,
   and treat the result as the reference TREE.
2. **Drop what upstream has since adopted.** A fork change upstream has independently made is one
   fewer file in the delta and one fewer conflict every future re-anchor. Dropping it is a
   MAINTENANCE decision with a cost either way — surface it rather than deciding silently.
3. **Check what upstream CHANGED under you.** Resolve each conflict as a union by default, but a
   shared declaration upstream has widened or retyped takes upstream's version; the fork's older
   copy is stale. A duplicate here is caught by the build, a wrong-width array may not be.
4. **Then reshape for readability per step 7**, and verify the reshaped tree is byte-identical to
   the merged one (`git diff` empty) before trusting any build made from either.

**1. Mechanism-first — GATE the build on evidence, don't assume.** *Wiring is easy; the control point is
where it fails.* Before paying for a structural change, verify **on existing data (cheap, no HPC)** that
the mechanism can actually move the target.
- Positive precedent (demo #17 `phen_gddthresh_c`): a partial-dependence analysis showed PFT9-leaf and
  PFT10-fineroot want *different* values of the shared parameter → decoupling it per-PFT is justified. The
  gate PASSED *before* any code was written.
- Negative precedent (demo #16 `max_plant_density`): Options A (per-event cap) and B (crown-area) were
  wired perfectly and **still failed** — wrong quantity controlled; only C (count-based) worked, found by
  **instrumentation** (debug dumps). When the right control point is unclear, **instrument first**
  (temporary debug output, run through the model's run skill per step 5), analyze, *then* implement.
- Do not escalate to model-dev on an unverified assumption ([[feedback_performance_experiment_is_the_objective]]
  — earn model-dev only after the calibration loop is provably exhausted).

**2. Scope from source, THEN implement (annotate per THE FORM at the end of this step).** *The real scope is routinely bigger than
the sketch — read before you write.* (demo #17: the "redimension a scalar + a phenology tweak" sketch was,
in the source, a ~6-file refactor + a restart-format change.)
- **Map the subsystem from the CODEBASE WIKI first — in-repo, free, and no traversal at all.**
  `docs/<model>-knowledge-base/<model>-codebase-wiki-<commit>/` carries `file:line` citations for the
  register/retrieve paths, state couplings and module layout, so
  `git grep -n '<symbol>' -- 'docs/<model>-knowledge-base/'` answers "which files hold this, and how
  does it work" without reading the checkout. This is the cheap step that makes the next one small: a
  consumer census scoped to files you already know matter, instead of a blind sweep. It is what root
  `CLAUDE.md` rule 7 already requires (knowledge base before assumption), and on a shared filesystem it
  is the difference between a compliant search and a prohibited one
  ([[feedback_nersc_no_recursive_traversal]]). When you don't yet know the symbol's name, enter through
  RAG (`HybridRetriever.get_targeted_context()`).
  **Check the pin before trusting a line number** — `git -C "$A2MC_MODEL_PATH" rev-parse --short HEAD`
  (and the submodule's own HEAD) against the commit the wiki describes: the directory's commit suffix, or, for an adapter profile patched in place (`generate-codebase-wiki` Workflow P), its last patch (`kb` in `python tools/kb_profile.py --model <m> --list`, and each page's `**Source pin:**` line). Drifted is the *normal*
  state mid-experiment. The wiki's **file names and symbols still hold**; its **line numbers may not**.
  Tier the damage rather than distrusting the whole wiki, and note that "page cites a changed file" is
  the WRONG filter — core modules are cited nearly everywhere (measured 2026-08-14: **55 of 56** FATES
  pages). Compare `git diff -U0 <pin>..HEAD` hunk ranges against each page's own `File.F90:NNN`
  citations:
  | Citation lands… | Meaning | Action |
  |---|---|---|
  | **inside** a changed hunk | content may be wrong | re-verify, or regenerate that page (**6** pages) |
  | only **after** a hunk | content intact, line shifted | tolerate; re-anchor if it matters (43 pages) |
  | neither | untouched | nothing |
  **Refresh the wiki when your change LANDS, not when upstream cuts a release** (PI, 2026-08-14).
  While you are still on the experiment branch, just re-verify the handful of tier-1 pages with
  `git grep` — the branch may yet be reworked or abandoned, so pinning a wiki to it is churn. Once it
  has passed paired verification (step 5) and merged to the fork's `main`, the change is permanent in
  the tree `A2MC_MODEL_PATH` resolves to, and the wiki is now wrong about the model you actually run:
  that is the moment to bring the knowledge base along (step 8): `generate-codebase-wiki` **Workflow P** (patch the round's profile in place) when a round adopts the change on top of its base binary, for an adapter model only since FATES has no P, **Workflow C** (targeted drift refresh) when it becomes a new round's base. Do not wait
  for an api-epoch milestone — those are rare and expensive in FATES, so milestone-gating would leave
  the wiki stale for months against a model that has moved.
- **THEN grep EVERY consumer** of the symbol/state — now scoped by the files the wiki named, not the
  whole tree. Removing or redimensioning a variable
  breaks every reader you miss — a compile error at best, a silent wrong-answer at worst. (demo #17:
  `ED_val_phen_c` had one consumer; the *state* it feeds, `%cstatus`, had 15.) **Pick the tool from the
  filesystem the checkout is on:**
  ```bash
  # Personal workstation (local clone) — a filesystem walk is fine, and it sees submodules:
  grep -rn '<symbol>' --include='*.F90' "$A2MC_MODEL_PATH"

  # Shared HPC filesystem (NERSC /global, /pscratch, any site scratch) — recursive traversal is
  # PROHIBITED there ([[feedback_nersc_no_recursive_traversal]]); use the index instead:
  git -C "$A2MC_MODEL_PATH" grep --recurse-submodules -n '<symbol>' -- '*.F90'
  ```
  **If you take the `git grep` branch, `--recurse-submodules` is mandatory.** FATES is a git *submodule* of
  E3SM (`components/elm/src/external_models/fates`), and `git grep` stops at the submodule boundary:
  verified 2026-08-14, `EDPftvarcon` returns **0** files from the E3SM root without the flag and **31** with
  it. `grep -r` never had this problem, because a filesystem walk descends into the submodule directory
  regardless — so the HPC-safe tool is the one needing extra care, not the reverse. A silent zero reads as
  "no consumers" and is exactly the miss this step exists to prevent
  ([[feedback_dont_assert_absence_from_one_grep]]). Note also that `git grep` searches only **tracked**
  files, so an untracked scratch `.F90` in the checkout is invisible to it.
  **This covers the harness's own search tool, not just the shell.** A coding agent's `Grep`/`Glob` tool is
  ripgrep doing a recursive walk, so aiming it at a checkout under `/global`/`/pscratch` is the same
  prohibited operation as typing `grep -r` — reach for `git grep` via Bash there instead. (On a personal
  workstation the tool is fine and is the better ergonomic choice.)
- **Verify the framework mechanism EXISTS — don't assume.** #17's sketch assumed `EDParamsMod` could hold a
  PFT-dimensioned param; the source showed it has no clean array-retrieve, so the param moved to the
  idiomatic per-PFT container `EDPftvarcon`. Read the actual register/retrieve path before choosing where a
  thing lives.
- **MIN vs FULL — a local change can be a bug if the quantity is coupled to global state.** A "minimal"
  local edit that leaves coupled downstream state inconsistent is not a shortcut. (#17: a per-cohort
  leaf-out gate was *not* viable — site-level status drives cohorts through two coupled channels, flush
  trigger + biomass target — so it had to become a full per-PFT state promotion.)
- **Find an existing working TEMPLATE in the same codebase and MIRROR it — don't invent.** #17's per-PFT
  cold-status refactor mirrors the already-working drought-deciduous `dstatus(maxpft)` design. Mirroring a
  proven pattern is far lower-risk than a fresh structural change. Look for the analogue in the **wiki**
  first (it describes subsystems, so an analogous feature is usually named there), then confirm in source
  with the scoped `git grep` above.
- For a genuinely large map, **fan out a read-only subagent** to enumerate consumers + the state coupling +
  the template — point it at the **wiki** as its entry point, and if the checkout is on a shared HPC
  filesystem, state the constraint IN its prompt (`git grep --recurse-submodules` only, no
  `grep -r`/`find`). A subagent runs its own tool loop and inherits neither this rule nor the harness's
  traversal hook if it shells out from a different working directory.

Then implement, annotating every edit. This is the in-source audit trail.

**THE FORM — two of them, chosen only by LENGTH (PI, finalized 2026-10-10).**

```
! ONE LINE:
!Jing Tao (2026-10-10, branch exp/my-change): short one line comment

! MULTI-LINE: the header sits ON TOP of the paragraph; continuations are PLAIN comments
! --- Jing Tao (2026-10-10, branch exp/my-change) ---
! The mechanism this targets, the units of any value, why that value, any follow-up.
! Further lines stay plain.
```

Use the language's own comment character (`!` Fortran, `#` CMake/shell). **"a comment on every
edit" means the ONE-LINE form — it does NOT mean prefixing every line of a block.** A repeated
per-line prefix is the anti-pattern: it makes one explanation read as many and buries the content.
Corrected twice ([[feedback_model_code_comment_jing_tao]]). **Existing annotations are NOT retroactively
reformatted** (PI, 2026-10-10): this governs future edits, and a reformatting pass over
published source is explicitly not wanted.

**3. Switch-gate — DEFAULT-OFF = bit-for-bit baseline.** For a **reproducibility-sensitive or exploratory**
change, make it **default-off**: a no-op value or a switch such that a switch-off build reproduces the
baseline **bit-for-bit** (the *V0-at-equality* gate). If the change is a tunable/switchable knob, promote it
to a **parameter of that model's own input surface** — for FATES, **follow `add-fates-parameter`** for the
declare/register/retrieve + every-param-file wiring (a **scalar/global** knob goes in `EDParamsMod`, a
**per-PFT** knob in `EDPftvarcon`, which has the clean array-retrieve `EDParamsMod` lacks). For a model
whose parameters come from a NetCDF read path (EcoSIM's `MicrobePars.nc`, via `NitroPars::ReadPars`), the
equivalent is a module-level carrier + a **guarded** read, so a file lacking the new variable falls back to
the old hardcoded default instead of aborting — that guard *is* the default-off. Whichever surface: the
default must reproduce the pre-change values exactly, and you should prove it (compare the new default
against the literal it replaces element-for-element, not by eye). (A small keep-it change on the working
branch need not be
switch-gated — but you then can't V0-at-equality it against the anchor; build from the anchor for a clean
baseline.)

**3.5. PRESERVE THE BASELINE BEFORE YOU BUILD THE CHANGE — a branch isolates SOURCE, not ARTIFACTS.**
*Know your build system before step 4, because the two families behave oppositely here.*

| Build system | Where the executable lives | Consequence |
|---|---|---|
| **CIME** (ELM/FATES) | per **case**: each case owns its `bld/` | a baseline case is independent; you can build it later |
| **Shared CMake/make tree** (EcoSIM, PFLOTRAN, ATS, DVM-DOS-TEM, ecosys) | **ONE** tree in the checkout, e.g. `build/<config>/bin/<exe>` | **every build overwrites it in place, whatever branch is checked out** |

On a shared tree, **step 4 destroys the baseline** — which means following steps 0-5 in order is *wrong*
for these models unless you preserve first. Before building the change, either **archive the current
binary** keyed `<branch>_<commit>` with its content hash and a `PROVENANCE.txt`, or **build the baseline
first**. Once overwritten, the only recovery is a rebuild, and a rebuild is no longer the artifact that
produced the published results (a recompile can perturb FP; see step 5).

**Archiving is not finished until the manifest records it.** The archives live OUTSIDE git (25 MB
each), so "archived" used to mean nothing was written down that they existed: every SHA256 sat only
in a gitignored `PROVENANCE.txt`, and a deleted or altered archive would be discovered by a run
failing. Record it, then verify:

```bash
python tools/binary_archive_manifest.py --generate --model <model>   # after archiving a new build
python tools/binary_archive_manifest.py --verify                     # M1-M7; exit 0 required
```

`--verify` is what makes the round ledger's provenance claims checkable rather than asserted: **M7**
resolves each round's `archived_build` + `sha256_prefix` in `config/calibration_rounds.yaml` against
the manifest, so a round citing a binary the manifest does not hold, or citing the wrong checksum,
is an ERROR. Run it after archiving, and again at the round close when
`summarize-calibration-round` writes `round_binaries`.

**The model's build page publishes FINISHED rounds.** Each model template carries
`use_cases/<Model>_template/memory/model_evolution/MODEL_BUILDS.md`, generated by
`tools/model_build_lineage.py`: every archived build a finished round ran, the records that name it,
and the changes each case verified and decided. During a round a model change and its record stay
with the case, and nothing outside the case reacts to them. At the end of the round
`round-housekeeping` (step 7b) regenerates the page, and a case starts from it only when it is created
(`onboard-case` Step 1A) or opens a new round (`phase0-design`, step 0c). **Read it before scoping a
change (step 0):** another case on the model may already have made it in a finished round.

Two rules learned the hard way (2026-08-07, EcoSIM `SPOSC`): **(a)** `git checkout <parent>` carries
UNCOMMITTED changes with you, so commit (or stash) the change before any baseline branch-switch, or you
will build a "baseline" that silently contains it — the confirm-on-parent grep in step 5 is what catches
this. **(b)** Never derive an archive label from the *checked-out branch*: after a guarded baseline build
the tree is restored to one branch while the build dir still holds the other's binary, so branch-derived
labelling mislabels it. Label explicitly.

**(b2) If the branch is later REWRITTEN, the archive's label points at a commit nobody can reach.**
An archive is filed `<label>_<shortsha>`, so a rebase, amend or reshape leaves it naming a dead
commit while the binary is still correct. **Re-file it under the new head and prove the bytes are
the same (`cmp`) rather than rebuilding** — a rebuild is a different artifact and forfeits any
verification already run against the old one. Then repoint the round config, the round ledger's
`model_change_ledger.round_binaries`, and the model-evolution record, and re-run
`binary_archive_manifest.py --verify`.

**(c) Archiving is only half the job — POINT THE RUNS AT THE ARCHIVE.** Preserving the baseline stops
you *losing* an artifact; it does not stop a later rebuild *swapping* the artifact a run resolves. A
queued job resolves its executable at **run** time, and on a shared tree the rebuild need not even be
yours. So **every run whose output you will rely on — both verification arms and the production
ensemble — must name an archived, content-addressed binary, never the live build path.** Make the
launcher *refuse* a live path rather than trusting the caller:

```bash
case "$EXE" in */build/*) echo "ERROR: refusing the LIVE build path" >&2; exit 1;; esac
```

Two silent near-misses on this tree, neither of which produced an error message: a V0 job exec'd
19:53:24 while the shared binary was relinked 19:59:07 (**5m43s** of margin, 2026-08-07), and an
unrelated CIME `case.build` from a different effort starting on the same login node **four minutes**
after a link step (2026-08-21). Full rule + the A2MC-specific exposure (the EcoSIM template site config defaults `A2MC_ECOSIM_BINARY`, and so the shared
`A2MC_MODEL_BINARY` set from it, to the live build path): [[feedback_bind_runs_to_archived_binaries]].

**4. Build — verify by ARTIFACT, never by exit status.** Fresh build of the changed source (the code
changed, so the executable must recompile). For a subsequent multi-variant experiment on that build, reuse
it per `offline-testing-workflow` Step 5 (one build serves all param-file variants; `e3sm.exe` is
phase-agnostic).

**Gate it on things the build actually produced** — the executable's mtime, the *changed modules'* object
files, and a zero count of `error:` in the log. An exit status is not evidence: on 2026-08-07 three
consecutive "exit 0"s were all false — `nohup` on a non-executable script (nothing ran at all),
`nohup … &` returning while nine compilers were still going (mid-build), and a wait loop whose `pgrep -f`
pattern **matched its own command line** while the success string it grepped for was printed by the
invoking wrapper rather than the build script, so neither branch could ever fire.

**5. Paired verification — ON vs OFF, before trusting anything.** For a switch-gated change, run it **ON**
(does the intended thing) *and* **OFF** (reproduces baseline) — do not interpret any result until the OFF
run confirms V0-at-equality (build/env/seed drift otherwise masquerades as signal).

**Every run this skill makes goes through the model's RUN skill** — an instrumentation probe (step 1),
a V0 arm, an ON arm, a rerun of a failed case: `ecosim-run-workflow`, `pflotran-run-workflow`,
`ats-run-workflow`, `dvmdostem-run-workflow` or `ecosys-run-workflow`, and `offline-testing-workflow` for FATES/CIME. Invoke it before building the run.
Those skills own what this one does not restate: staging a case's inputs, the namelist's limits, the
submit-and-register path (`tools/submit_run.py`), monitoring and settling. A probe built from this
skill alone skipped them and had to be audited against the run skill afterwards.

> **⚠ V0 CANNOT VALIDATE ITSELF — make the pass criterion a CONJUNCTION.** A V0 pass is "outputs
> identical". But **running the same binary twice also produces identical outputs**, so the check's
> success state is indistinguishable from a specific, plausible harness error
> ([[feedback_a_check_that_cannot_fail]] — in the very gate that certifies a model change as safe).
> Two requirements, both necessary:
> - **Bind each arm to an IMMUTABLE, content-addressed binary** (the archived copies from step 3.5) —
>   never the live build path. This is the general rule of step 3.5(c) applied here, not a V0-only
>   precaution: it governs the production ensemble too ([[feedback_bind_runs_to_archived_binaries]]).
>   A queued job resolves its executable at **run** time, so a rebuild between
>   submit and start silently swaps it. Real near-miss: a V0 job exec'd at 19:53:24 while the shared
>   binary was relinked at 19:59:07 — 5m43s of margin between a valid V0 and a parent-vs-parent run that
>   would have "passed" perfectly.
> - **Record both arms' binary hashes and assert they DIFFER**, as part of the pass. Identical outputs
>   plus provably different executables is evidence; identical outputs alone is not.

> **⚠ A SUPPRESSING GUARD CANNOT BE VALIDATED BY ITS OWN SILENCE — trace the boolean, and test the case
> it must still catch.** "ON ran, nothing crashed" tells you nothing about whether a new condition that
> disables part of an existing check is scoped correctly: an over-broad guard and a correctly-scoped one
> are indistinguishable by that observable on every case that isn't the exact boundary
> ([[feedback_a_check_that_cannot_fail]] — the same shape, one gate over). Two things close this,
> neither of which is a run:
> - **Trace the compiled expression against the stated invariant, not the comment describing it.** A
>   multi-term `.and.`/`.or.` reads as "skip B when C" in prose but may silence A too — write out what the
>   expression evaluates to with the suppressing term TRUE, term by term, before trusting a comment that
>   asserts otherwise.
> - **Construct and run the case the guard must still catch** — the new condition true, but the original
>   error large enough the check should still fire — and confirm it still does. A pilot that never
>   exercises that exact boundary proves nothing about the guard, however many ordinary cases pass.
- **Read the whole subroutine end-to-end, not just the edited hunk, before trusting the edit.** A
  locally-correct condition can still be unreachable or ineffective because of an ENCLOSING
  `if`/`do`/`associate` the edit never touched — the nesting is only visible by reading the subroutine as
  a whole, never by re-reading the cited lines alone.
- **If the change alters the restart or history I/O layout** (e.g. promoting a scalar to per-PFT changes
  the restart variable's *shape*), the V0-at-equality check **must be a fresh COLD-START chain** (a spin-up
  *is* a cold start), NOT a warm restart across the format boundary — and an old-format restart cannot be
  read across the change. Check whether your edit touches `FatesRestartInterfaceMod` /
  `FatesHistoryInterfaceMod` before planning the verification run.
- **Same-env PAIRED build — never diff against an *old* build.** A recompile can perturb FP
  (`E3SM_FATES_api43/CLAUDE.md` §1), so V0 is only meaningful between the change branch and its **parent
  built in the SAME env/session**. Clean control: `git diff <parent> <change-branch>` = **exactly the
  changed files**, so any output diff is attributable solely to the change. Diff the paired runs' science
  outputs for **exact** equality (`max|A−B| = 0`), excluding variables the change intentionally reshaped.
- **Build the same-env baseline with a GUARDED in-place branch-switch — a submodule worktree does NOT
  compose with CIME** (CIME compiles FATES from the one fixed in-tree path; no per-case source override, so
  a `git worktree add` of the parent is never seen by the build). On a **committed, clean** submodule:
  `git checkout <parent>` in place → build a dedicated baseline case → **always restore** the change branch
  (`trap restore EXIT` + `set -e` + a clean-tree hard-gate + a "confirm-on-parent" grep); verify afterward
  that the branch is restored and the tree clean. Safe because the already-submitted change-branch chain
  reuses its **frozen exe**, not the source.
- **A scalar→per-PFT V0-off param broadcasts the baseline CASE's own value, not the code default.** If the
  promoted parameter is Morris-varied, the test case carries its *own* value — set **all PFTs to that
  scalar** so off = bit-baseline; the code default makes a *different* run, not a V0.
- **The V0 param file must carry EVERY registered param the build's lineage added — derive it from a
  *post-change* file, not the pristine ensemble/default file.** When experiment branches **stack**, the
  executable needs the *union* of all registered params added anywhere in the lineage. A V0 file built from
  the pristine Morris/default file silently drops them and the run **aborts at param read**
  (`check_var: <name> is not on dataset` → `ENDRUN` — a runtime abort, NOT a build error, so it slips past
  the compile gate). Build the V0/test file from the immediately-prior experiment's param file. This bites
  BOTH the OFF and the baseline file. (Worked recipes — `compare_v0.py` / `build_baseline.sh` — and the
  driving failure live on the **demo branch**: #17 phen-split V0 aborting on #16's missing
  `fates_max_plant_density`, demo branch's model-dev logs of 2026-07-09 and 2026-07-10.)

**6. Log it — under the CASE, in one place.** (PI, 2026-08-24: model update logs now live with the case that runs them, so the mechanism and its effect on the calibration are readable together and both ship with the case.)

- **The change itself** — what you altered and why, the mechanism, the `!Jing Tao:` source comment, the V0-at-equality result, the commit and branch — goes in the case's `use_cases/{Model}_{Case}/memory/model_evolution/{stem}.md`, stem `YYYYMMDDx_model_evolution_r{RR}_{descriptor}.md`.
- **Which rounds ran it, and what that means for comparing them**, goes in the same stream's per-round record plus the case's `config/calibration_rounds.yaml` `model_change_ledger` (commit, branch, `kind`, default-off or not, V0 result, `rounds_before` / `rounds_after`). Written at the round close by `summarize-calibration-round`; what this skill owes it is an accurate commit, branch, `kind` and V0 result to copy, and the adoption decision below, which cannot wait for the round close.
- **Write it to be self-contained.** Define the terms, restate the approach, do not write a pointer and call it a record. Whoever reads it will not have your session.
- **Required sections** (PI, 2026-09-24), each checked:
  - **`## Summary`** — what changed and what it did, in one honest paragraph.
  - **`## Files Changed`** — which source files, with the `!Jing Tao:` annotation named. A record of a source change that does not say which files is missing the part a reviewer acts on.
  - **`## Verification`** — carrying a **`**V0-at-equality:**`** line. **The verdict alone is not evidence:** step 5's pass criterion is a CONJUNCTION, because running the SAME binary twice also produces identical outputs, so "outputs identical" is indistinguishable from a plausible harness error. Put **both arms' binary hashes** in this section and show they DIFFER. If no source was authored — an activation record, a build-provenance record — write `**V0-at-equality:** not applicable — <reason>`; silence is not an escape.
  - **`## Skills and memory invoked`, naming `model-evolution`.** Writing one of these means invoking this skill, so a record that does not claim it was written without the source of truth open — the same reasoning as the dev-log claims check one level down.
  - `## Cross-references` and a commit-like identifier are expected (warnings); the round's `model_change_ledger` copies a commit out of this record.
- **A verified change that affects the science needs an ADOPTION DECISION in its ledger row, as soon as it passes step 5.** `adoption:` with `status: adopted` (and `round`, `from_cycle`), `deferred` (and `reason`), or `pending` (and `asked`, the date the PI was asked, and `question`, as asked); write `pending` only once the question has actually been put. A round that adopts it mid-round also gets an entry under `round_binaries[<round>].adoptions` (`from_cycle`, `commit`, `archived_build`, `sha256_prefix`, `runtime_switches`), which is what `tools/submit_run.py` then requires of every new run. A Phase-5 run is a copy of its base and inherits the base's binary, so nothing else ever moves a running round onto a fix; `check_model_change_ledger.py` G10 and G11 hold the decision's shape and presence, and `tools/binary_archive_manifest.py` M7 verifies each adoption's checksum (account: `memory/dev_logs_adapterkit/20261020g_*`).
- **The ledger row is a COPY of this record, and the copy is checked.** `model_log` points at the record; write it **case-relative** (`memory/model_evolution/<stem>.md`) — it is resolved against the case first, then the repo root, so the retired repo-root archive stays expressible. `python3 tools/check_model_change_ledger.py` asserts the pointer resolves to a FILE, that the record carries the row's `commit`, and that every record is named by some row. Pre-commit check (25). The record is the SOURCE; when they disagree, the row is what changed.
- **Check it before committing:** `python3 tools/check_model_evolution_conformance.py <record.md>` (exit 0 clean / 1 warn / 2 error), which the pre-commit hook runs on a staged record as check (24). It is the third sibling beside `check_log_conformance.py` (dev logs) and `check_calibration_log_conformance.py` (calibration logs), and each refuses the others' streams by name rather than mis-checking them — this stream has its own stem and a `**Round:**` header instead of `Version`/`Branch`, REQUIRES `## Summary`, `## Files Changed` and `## Verification` (M7-M9, errors), and adds the V0-at-equality evidence above. Records dated before 2026-09-24 are exempt and counted, not blocked.
- **Record what the record establishes in the case's offline state, in the SAME commit.** Each finding a record adds or updates (a measured mechanism, a V0 verdict, a fix made the round's base) is also a decision in the case's active `workflow_state_offline_r{RR}.json` (when the case has one): `WorkflowStateOffline.load(calibration_round=RR, site_dir=...).add_decision(finding, rationale).save()`. The state is what the next session resumes from and what `PhaseLogger` rebuilds its reasoning chain from, and a model-evolution record is not read at resume. The commit-msg hook refuses a commit that changes a record without staging the state, unless the message carries `State-Unchanged: <why>` (a typo, a cross-reference).

**7. Push — fork only, NEVER upstream.** Push to your **own fork** of the model repo (your fork of
`NGEET/fates` for FATES, of `E3SM-Project/E3SM` for ELM), **never** the upstream repos themselves. On the
model clone the fork is the `fork` remote and `origin`'s push URL is a `DISABLE`d sentinel — so
`git push fork <branch>`; verify with `git -C <tree> remote -v` (origin push must be the DISABLE sentinel).
Full setup: the model checkout's `CLAUDE.md` §1a; [[feedback_model_source_push_fork_only]]. Contributing
upstream is a separate, deliberate PR.

**THE BRANCH IS READ AS A COMPARISON AGAINST UPSTREAM — shape it that way (PI, 2026-10-10).** What a
reader opens is `upstream/main...your-branch`, so the branch's HISTORY is part of the deliverable,
not just its tree:

- **One commit per substantive change**, each with its annotations correct from the first line.
- **No merge commits**, and none of the fork's internal development: an intermediate merge, a
  build-artifact `.gitignore` commit, or a commit that only FIXES earlier comments are all noise
  against upstream. A style-fix commit in particular is incoherent on a branch whose comments were
  right from the start — if one is needed, the comments were written wrong.
- **Order so each commit is self-consistent** (declare a switch before the commit that reads it).
- **Say whether intermediate commits are individually build-tested.** Usually only the final tree
  is; that is fine and worth stating rather than implying.

Measured: a re-anchor merged from the fork's `main` put ELEVEN commits in the comparison — two
merges, two artifact-ignore commits and a comment-style commit — for a net change of 8 files.
Rebuilt as six, the comparison reads as the change itself.

**8. Bring the knowledge base along — and record the commit.** Once the change has passed step 5 and a
round runs it (merged to the fork's working branch, or adopted as a round's binary), the knowledge base
describes a model that no longer exists until it is updated. In order:

1. **Wiki** — `generate-codebase-wiki`: **Workflow P** (`tools/kb_patch.py plan`, then `apply`) when a
   round adopts the change on top of its base binary, for an adapter model; **Workflow C**, or B across
   an api epoch, when the change becomes a new round's base (FATES is always C). Rewrite every claim the
   plan flags by hand, against the new source.
2. **Curated network** — a mechanism or relation the change creates or removes goes into the curated seed:
   `inject-knowledge` for a new fact, `wire-knowledge-graph` when the graph cannot reach what the seed says.
3. **Update** — after a patch, the SAME profile's builder with no flags (`rebuild-rag` Step 1b), with the patch's tagged golden query added first (`generate-codebase-wiki` Workflow P step 4); after C, the new profile is built (`rebuild-rag`). Then its Step 4 commit sequence, because the index silently fails to commit otherwise, and the graph's HTML view regenerated in the same commit wherever the knowledge base has one (`tools/render_kg_html.py`, the command in `docs/<model>-knowledge-base/graph_html/README.md`).
4. **Validate** — `validate-rag-chain`: wiki against source, the seed's citations, the golden queries.
5. **Record it** in `docs/<model>-knowledge-base/README.md`: a row in its update history and its current
   working version of the model, in the same commit. `tools/check_kb_readme.py` (pre-commit 34) refuses a
   knowledge-base change that does not.

**Two timings, not one.** A defect the work finds IN the knowledge base (a missing or wrong claim about the
code the round runs now) is fixed at once, against that binary; the knowledge base for the CHANGE waits
until the change lands, since an in-flight branch may be reworked (step 2). The model-evolution record
says which state the knowledge base is in.

## Footguns

- **Building the change before preserving the baseline (SHARED build tree)** — the branch protected the
  source and nothing protected the binary; on any shared-tree model (step 3.5's table) the baseline executable is gone. Step 3.5.
- **Archiving a binary and never RECORDING it** — the archives are outside git, so an unrecorded one
  exists only as a directory nobody tracks, and every round citing it has provenance that cannot be
  checked. `--generate` after archiving, `--verify` (M1-M7) before trusting the ledger; step 3.5.
- **Trusting a build's exit status** — three consecutive false "exit 0"s in one session. Gate on the
  artifact (binary mtime, the changed modules' `.o`, zero `error:`), step 4.
- **A run pointing at the live build path** — a queued job resolves its executable at run time, so a
  rebuild between submit and start swaps it silently, and on a shared tree the rebuild need not be
  yours. Applies to the PRODUCTION ensemble as much as to a verification arm. Point every run at an
  archived binary and make the launcher refuse a `*/build/*` path; step 3.5(c) and step 5,
  [[feedback_bind_runs_to_archived_binaries]].
- **Attributing a fault from a routine name when the backtrace has no LINE number** — a release build
  carries no `-g`, so `addr2line` resolves to the routine and you fill the rest in by reading code.
  That is a guess. **Disassemble the faulting address** (`objdump -d --start-address=…`) and read the
  instruction; two minutes. Measured 2026-08-21: a SIGFPE was attributed to the one division in the
  routine, the faulting instruction was a `subsd`, and the resulting "fix" was inert against 79% of
  the failures — a wrong fix, a build and a full gate cycle. Confirm the exception class too, from
  MXCSR under `gdb` (`info registers mxcsr`), not from the signal name.
- **Reading a V0 pass as proof without checking the arms differed** — same binary twice passes perfectly.
- **Trusting an ON run's "nothing crashed" for a SUPPRESSING guard** — that observable is identical whether the guard is correctly scoped or over-broad; it proves nothing unless the run specifically exercises the boundary the guard must still reject. Step 5.
- **Editing the anchor in place for a repro-sensitive change** — breaks the reproducibility baseline. Use an
  experiment branch for those; keep the anchor rebuildable.
- **Skipping default-off on a switch-gated change** — a change that alters baseline even when "off" makes the
  reference drift; the OFF run must be baseline-identical.
- **Trusting a run before V0-at-equality** — an "on" result is meaningless until the paired "off" run proves
  the harness reproduces baseline.
- **Assuming the mechanism moves the target** — build the gate (step 1) first; #16's A/B are the cautionary tale.
- **Assuming the scope is small / the framework mechanism exists** — the sketch under-counts. Map it from
  the codebase wiki first (it gives the file set with no tree walk), then grep every
  consumer and read the register/retrieve + state-coupling from source *before* editing; a structural change
  routinely spans several files + a restart-format change. Mirror an existing template, don't invent.
- **Pushing upstream** — a stray `git push origin`/`upstream` targets the community repo; the `DISABLE` guard
  blocks it, but keep the discipline.
- **Leaving the knowledge base behind** — the change lands, the round runs it, and the wiki and graph
  still describe the old code, so every later diagnosis reasons about a model that no longer exists.
  Step 8, and its README record.
- **Building a run from this skill alone** — the model's run skill owns staging, the namelist's limits and
  the submit-and-register path; step 5.
- **Writing a pointer instead of a record** — "see the branch" is not a log. The case's model-evolution record must stand alone: mechanism, verification, commit, and what it means for the rounds.

## Cross-references

- **Reciprocal skills** — `phase0-design` (Step 4a hands it a failure no parameter bound explains), `ecosim-run-workflow`, `pflotran-run-workflow`, `ats-run-workflow`, `dvmdostem-run-workflow`, `ecosys-run-workflow` (step 5: every probe and verification run goes through the model's run skill), `query-knowledge-base` (step 2 scopes from the knowledge base), `generate-codebase-wiki`, `rebuild-rag`, `validate-rag-chain` (step 8 brings the knowledge base along). Each names this skill back.
- **Knowledge base, further:** `inject-knowledge`, `wire-knowledge-graph` (step 8.2); the record of each update is `docs/<model>-knowledge-base/README.md`, checked by `tools/check_kb_readme.py`.
- **Sub-recipe:** `add-fates-parameter` (the "add a tunable/switchable knob" case — `EDParamsMod` scalar or
  `EDPftvarcon` per-PFT plumbing).
- Build reuse + paired-run pilots: `offline-testing-workflow` (Step 5 build reuse; the pilot pattern).
- Contract + memories: `E3SM_FATES_api43/CLAUDE.md` §1; [[feedback_model_code_comment_jing_tao]],
  [[feedback_model_source_push_fork_only]], [[feedback_performance_experiment_is_the_objective]].
- Model-dev-track adoption on main: `memory/dev_logs/20260709i_Model_Development_Track_Adoption.md`.
- Worked examples live on the **demo branch** (api-31): #16 `fates_max_plant_density`, #17 `phen_gddthresh_c`
  PFT-split — their logs live on the demo branch (under its `use_cases/{Model}_{Case}/memory/logs/`), not on main.

## Notes

- **Branch fit:** the *workflow* (branch-by-intent, default-off, paired verify, log in the case's `use_cases/{Model}_{Case}/memory/model_evolution/` stream, fork-only
  push) is generic model-dev. The specific forks/paths are Jing's; the frozen-manuscript branch (demo) is
  stricter on step 0 (always an experiment branch).

