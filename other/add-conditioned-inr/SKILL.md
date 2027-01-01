---
name: add-conditioned-inr
description: Add or change a conditioned implicit neural representation in geonnax — a network whose layers are changed by a context or latent code, like ConditionedINR (a conditioner after each layer of an inner network) or HyperSIREN / GeneratedSiren (a SIREN whose weights a hypernetwork generates) — with docs, index and tests. Use when asked for a conditional INR, a hypernetwork-generated field or latent / context conditioning of a field in src/geonnax/_src/conditioning/. A new conditioner layer itself (concatenation, FiLM-like modulation, a hypernetwork layer) does not go here; it goes to gauss_flows_maps.conditioning, with gauss_flows's add-conditioner skill.
---

# Add a conditioned INR

Read "1. Modules" in `.claude/rules/code.md` and the module docstring of `src/geonnax/_src/conditioning/_inr.py` first; this is the step-by-step.

geonnax keeps the conditioned networks (`ConditionedINR`, `HyperSIREN`, `GeneratedSiren`); the conditioners they are built from (`AbstractConditioner`, `ConcatConditioner`, `AffineModulation`, `HyperLinear`) live in `gauss_flows_maps.conditioning` (jejjohnson/geonnax#205), which both geonnax and gauss_flows import. pyrox-nn wraps the conditioners by swapping `proj.weight` / `proj.bias` and `generator.weight` / `generator.bias`, so field names are its API.

## 1. Make sure it does not exist yet

- `ConditionedINR` puts one conditioner after each non-readout layer of an inner network with a `layers` sequence (`mode="feature"`), or one head conditioner on the input (`mode="input"`). `HyperSIREN` builds a `GeneratedSiren`, the NIF composite whose `parameter_net` turns `μ` into a code and whose `HyperLinear` generators produce every SIREN layer's `W` and `b`. See `docs/api/capabilities.md`.
- A new conditioner (a new way to combine `h` with a code) is a change to `gauss_flows_maps.conditioning`: follow the `add-conditioner` skill in jejjohnson/gauss_flows, then use it here through `ConditionedINR.init(..., conditioner_cls=...)`. A new γ activation is a new `gamma_activation` value of `AffineModulation` there, not a class here.
- Context *encoders* (lon/lat, time, covariates) are the `add-encoder` skill.

## 2. Write it (`src/geonnax/_src/conditioning/_inr.py`)

- Import the conditioners from `gauss_flows_maps.conditioning`; never define one in geonnax.
- The context is written `c` and the call is positional-only: `__call__(self, x, c, /)`, one example, as `ConditionedINR` does.
- Initialise so the conditioned field starts like the plain field. `AffineModulation` and `ConcatConditioner` start as the identity for every context (`readout_scale=0`, `init="identity"`), so a `ConditionedINR` built from them is the plain inner network at init; a generated layer starts at its target layer's initial variance by passing `target_std` (the target layer's own weight std, `a/√3` for SIREN's `U(−a, a)` with `a = siren_W_limit(...)`) and `init_scale=1` to `HyperLinear.init` (hyperfan initialisation, Chang, Flokas and Lipson, 2020).
- Docstring: the formula, the reference, and a plural `Examples:` section (single example; `jax.vmap` over a batch of `(x, c)`).

## 3. Export, document, index

- Add it to `__all__` in `src/geonnax/conditioning.py` and to the import block and `__all__` of `src/geonnax/__init__.py`.
- Add a `::: geonnax.conditioning.<Name>` entry to `docs/api/conditioning.md`.
- `uv run poe capabilities`.

## 4. Tests (`tests/conditioning/test_inr.py`, and the "Tier B: conditioning" section of `tests/test_geonnax.py`)

- shapes on one example and under `jax.vmap`;
- the documented behaviour at init (for a generated layer, its weight std over codes against its target's, as `test_hyper_siren_generated_layers_start_at_siren_variance` does);
- the context passed as a keyword raises `TypeError`, and `c.shape[-1] != cond_dim` raises `ValueError`;
- `test_conditioning_module_no_numpyro` keeps passing.

## 5. Verify

```bash
uv run pytest -o addopts= tests/conditioning/ tests/test_geonnax.py -k "conditioning or conditioned or hyper"
uv run pytest -o addopts= --doctest-modules src/geonnax/_src/conditioning/
uv run pytest -o addopts= tests/test_capabilities.py tests/test_docstrings.py tests/test_docstrings_render.py
```

then the `pre-pr-check` skill.
