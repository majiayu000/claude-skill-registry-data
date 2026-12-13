---
name: apex-runtime
description: "Use when running exact algorithms (FFT, Simplex, Dinic, Hull, DPLL SAT, LU/QR, Brentq), high-fidelity physics (4th-order symplectic Forest-Ruth, RK45, Keplerian elements, 6-DOF, 1D wave FDTD), exact chemistry (ionic redox stoichiometry, NASA-7 GRI-Mech 3.0, Gordon-McBride Gibbs equilibrium, Arrhenius ODE), computational biology (Gotoh BLOSUM62 alignment, SantaLucia DNA duplex thermo, enzyme kinetics & Levenberg-Marquardt fitting, Hodgkin-Huxley neuron ODEs, Flux Balance Analysis, SEIR, Hardy-Weinberg), bi-temporal SQLite memory, or AST complexity habit gates."
---

# APEX Runtime — Portable Sovereign Mastercraft Engine

`apex-runtime` ships a **100% zero-dependency, pure-Python stdlib scientific & algorithmic engine** bundled directly in `scripts/apex_runtime/`. It executes identically on any transferred Linux, macOS, Android PRoot, or CI host with zero `pip` installs and zero mocks.

## The Prime Directive

```
COMPUTE REAL SCIENCE, REAL MATH, AND REAL INVARIANTS WITH ZERO MOCKS
```

No exceptions. No workarounds. No shortcuts.

## When to Use

**Required:**
- Running exact combinatorial, numerical, linear-algebra, or SAT algorithms.
- Simulating orbital mechanics, symplectic Hamiltonian dynamics, 6-DOF rigid bodies, or 1D FDTD waves.
- Balancing ionic redox reactions over exact rationals (`0.000000 amu` mass drift, `0` charge drift) or solving NASA-7 / Gibbs free energy thermochemistry.
- Running computational biology & biophysics: Gotoh affine-gap BLOSUM62 sequence alignment, ORF discovery, SantaLucia (1998) DNA duplex $T_m$/$\Delta G^\circ$, Michaelis-Menten/Hill enzyme kinetics & nonlinear fitting, Hodgkin-Huxley (1952) neuron action potentials, Flux Balance Analysis (FBA) over Primal Simplex, SEIR epidemiology, or Hardy-Weinberg equilibrium testing.
- Auditing Python source files with AST McCabe cyclomatic complexity (`<= 15`), zero bare `except`, and zero `eval`/`exec` invariants.

**Skip:**
- Tasks that require external GPU-accelerated deep-learning frameworks (PyTorch/JAX).

## The Protocol

1. Invoke the bundled portable CLI directly from this skill directory via `python3 scripts/apex_runtime_cli.py <command>` (or global `apex-runtime <command>` when on `$PATH`).
2. Verify physical, chemical, or mathematical invariants (`Delta E / E0 < 1e-6`, `0.000000 amu`, `Charge Delta: 0`, `Violations Count: 0`).
3. Record exact E0 command output before closing.

## Portable CLI Commands (Zero-Install)

```bash
python3 scripts/apex_runtime_cli.py status
python3 scripts/apex_runtime_cli.py bench --json
python3 scripts/apex_runtime_cli.py algo fft
python3 scripts/apex_runtime_cli.py algo simplex
python3 scripts/apex_runtime_cli.py algo hull
python3 scripts/apex_runtime_cli.py algo flow
python3 scripts/apex_runtime_cli.py algo sat
python3 scripts/apex_runtime_cli.py algo linalg
python3 scripts/apex_runtime_cli.py physics orbit
python3 scripts/apex_runtime_cli.py physics wave
python3 scripts/apex_runtime_cli.py physics elements
python3 scripts/apex_runtime_cli.py chem "MnO4- + Fe^2+ + H+ -> Mn^2+ + Fe^3+ + H2O"
python3 scripts/apex_runtime_cli.py bio align
python3 scripts/apex_runtime_cli.py bio thermo
python3 scripts/apex_runtime_cli.py bio enzyme
python3 scripts/apex_runtime_cli.py bio neuron
python3 scripts/apex_runtime_cli.py bio fba
python3 scripts/apex_runtime_cli.py bio seir
python3 scripts/apex_runtime_cli.py memory
python3 scripts/apex_runtime_cli.py habits scripts/apex_runtime/physics/constants.py
```

## Formal Invariants

| Domain | Invariant | Verification |
|---|---|---|
| Symplectic Physics | `|E(t) - E(0)| / |E(0)| < 1e-6` over 30-day orbit | `physics orbit` |
| Exact Chemistry | `0.000000 amu` mass delta and `0` charge delta over Q | `chem "<eq>"` |
| Exact Biology | Mass-action enzyme/SEIR conservation `< 1e-7`, FBA `||Sv||_inf < 1e-8`, Hodgkin-Huxley spike overshoot `> 20 mV` | `bio {align,thermo,enzyme,neuron,fba,seir}` |
| AST Soundness | McCabe `<= 15`, zero `eval`/`exec`, zero bare `except` | `habits <file>` |
| Episodic Memory | SHA-256 genesis-to-leaf hash chain integrity | `memory` |

## Cognitive Traps

| Rationalisation | Truth |
|---|---|
| "I can estimate the orbital drift or balance the reaction in prose" | Run `apex_runtime_cli.py` and report the exact computed numbers (E0). |
| "This machine does not have numpy or scipy installed" | The entire `scripts/apex_runtime/` engine is 100% pure Python stdlib. |
| "Approximate stoichiometry is close enough" | Rational Gaussian elimination over Q guarantees zero mass and charge drift. |
| "Syntax check is enough for code quality" | Run `habits <file>` to enforce McCabe complexity and soundness bounds. |
| "Mocks are fine for scientific benchmarks" | Execute the real numerical integrator and verify energy conservation. |

## Guardrails

**Never:**
- Fabricate numerical results, energy drifts, or balanced equations when the bundled engine can compute them directly.
- Introduce hardcoded host paths or third-party imports into `scripts/apex_runtime/`.

**Always:**
- Execute `python3 scripts/apex_runtime_cli.py` and cite exact E0 outputs.
- Preserve zero-dependency portability across every host transfer.

## Connections

- `apex-compute-web-growth`: invokes `apex-runtime` for scientific benchmarks and numerical simulation playbooks.
- `apex-architecture-foundry`: pairs with `habits` AST complexity audits.
- `godmode:completion-gate`: requires fresh E0 command output before claiming completion.
