---
name: build-models-with-geonnax
description: Build geoscientific neural networks in JAX / Equinox on geonnax — Fourier, spherical, wavelet and convolutional neural operators (FNO, SFNO, WNO, MSWT, CNO), local neural operators for time marching (LNO) and Geo-FNO on point clouds (GeoFNO), dimension-flexible U-Nets, SIREN and multiplicative filter networks with FiLM / hypernetwork conditioning, the BayesNF neural-field core, coordinate derivatives of fields (flat and spherical), lon/lat, spherical-harmonic and Gaussian Fourier-feature encoders, spectral and localized bases with their eigenvalues or geometry, random Fourier features, spectral normalisation, SNGP / VSSGP heads, BatchEnsemble and heteroscedastic layers. Use whenever a task builds or trains a neural network on gridded, spherical or coordinate data, writes an FFT / spherical-harmonic / wavelet layer, encodes lon/lat or time, evaluates a basis, or needs a deterministic core for an uncertainty-aware model, in a project that uses (or could use) geonnax.
---

# Geoscience models on geonnax

geonnax is a zoo of deterministic neural-network building blocks for
geoscience in JAX: every model is a plain `equinox.Module` built by an
`init(..., *, key)` classmethod, acting on **one example** (batch with
`jax.vmap`), and every basis is a pure function of arrays. Probabilistic
libraries (pyrox) wrap its cores and kernel libraries (kernellib) build on
its random features and bases. Before writing an FFT convolution, a
spherical harmonic, a SIREN init, random features or a lon/lat encoder, look
it up:

1. **The capability index** lists every public name with a one-line
   summary: <https://jejjohnson.github.io/geonnax/reference/capabilities/>. Or list
   the installed version:

   ```python
   import importlib
   import inspect

   for name in ("geonnax", "geonnax.encoders", "geonnax.encoders", "geonnax.layers"):
       module = importlib.import_module(name)
       for attr in getattr(module, "__all__", []):
           obj = getattr(module, attr)
           doc = (inspect.getdoc(obj) or "").split("\n")[0]
           print(f"{name}.{attr}: {doc}")
   ```

2. Compose what exists. geonnax is not on PyPI:
   `uv add "geonnax @ git+https://github.com/jejjohnson/geonnax.git"` (pin a
   release tag, `@vX.Y.Z`, in a library).

## What lives where

| You need… | Use |
|---|---|
| A neural operator on a grid | `geonnax.FNO` (dense / CP / Tucker / TT spectral weights, `domain_padding` for non-periodic fields), `geonnax.WNO` (wavelets), `geonnax.MSWT` (wavelet-domain attention), `geonnax.CNO` (convolutional neural operator: a band-limited U-Net of local stencils for sharp features; pass `resolution=` to make it resolution-invariant by resampling onto its computational grid) |
| An autoregressive time-stepper `u_t -> u_{t+Δt}` that runs on any domain size | `geonnax.LNO` (local neural operator: a shallow CNO core, padded by its receptive radius with a `"periodic"` / `"reflect"` / `"zero"` boundary and cropped each step; `lno.rollout(u0, n_steps)` scans to `(T, C, *spatial)`; `receptive_range=` raises if `geonnax.cno_receptive_radius` exceeds the step's domain of dependence; `LNO.from_core` wraps another core) |
| A neural operator on per-sample point clouds (ragged, irregular geometry) | `geonnax.GeoFNO` (Geo-FNO: a learned chart `geonnax.LearnedDeformation` onto a latent torus, FNO blocks on a latent grid; `model(u (C, N), x (N, d), w (N,), x_out=…)`, batch ragged clouds by padding with `w = 0` and `jax.vmap`) |
| An operator on the sphere (lat/lon grid) | `geonnax.SFNO`, `functax.transform.SphericalHarmonicTransform`, `geonnax.SphericalSpectralConv`, `functax.transform.SphericalWaveletTransform` with `geonnax.SphericalWaveletConv` |
| An operator on a fixed irregular domain (mesh, region on the sphere) | `geonnax.ManifoldNO` with a shared `geonnax.BasisTransform` (`from_mesh` Laplace–Beltrami eigenvectors, `from_slepian` region Slepians, `from_matrix` any basis) |
| A U-Net (1-D / 2-D / 3-D) | `geonnax.UNet` (ResNet or ConvNeXt blocks, attention, nested U²-Net stages, MC dropout) |
| Layers to compose your own model | `geonnax.layers` (`StandardizedConv`, `ResnetBlock`, `ConvNeXtBlock`, `Attention`, `WindowedAttention`, `SpectralConv`, `WaveletConv`, `Downsample` / `Upsample`, `dwt` / `idwt`, …) |
| An implicit neural representation | `geonnax.SIREN`, `geonnax.SirenDense`, `geonnax.MultiScaleSIREN`, `geonnax.FourierNet`, `geonnax.GaborNet` |
| A spatiotemporal field from scattered observations (BayesNF-style) | `geonnax.NeuralFieldMLP` (learned input scales, gated Fourier / seasonal / interaction blocks, an optional `extra` block such as `geonnax.SphericalHarmonicEncoder` features, NTK-scaled layers; one point `(D,) -> (K,)`; pyrox-nn puts the priors on it) |
| A field on a tensor-product grid (full-grid physics residuals over `(t, x, y)`) | `geonnax.SeparableINR` (one SIREN or tanh MLP per axis, rank-r sum of products; `on_grid((t, x, y)) -> (K, Nt, Nx, Ny)` costs `Nt + Nx + Ny` network calls; one point `(A,) -> (K,)`) |
| Derivatives of a field with respect to its coordinates | `functax.diffops` (`gradient`, `jacobian_field`, `divergence`, `curl2d`, `laplacian`; on the unit sphere `surface_grad`, `surface_grad_enu(f, unit=…)` for east/north components, `laplace_beltrami`) — operators returning callables, not losses |
| Conditioning on a latent or context vector | `geonnax.ConditionedINR`, `geonnax.HyperSIREN`, with the conditioners of `gauss_flows_maps.conditioning` (`AffineModulation`, `ConcatConditioner`, `HyperLinear`) |
| Lon/lat and time encodings | `geonnax.encoders` (`lonlat_scale`, `cyclic_encode`, `spherical_harmonic_encode`), `functax.geometry.lonlat_to_unit`; modules `geonnax.SphericalHarmonicEncoder`, `geonnax.Cartesian3DEncoder`, `geonnax.CyclicEncoder`, `geonnax.GeoContextEncoder`, `geonnax.SlepianEncoder`; Gaussian Fourier features for coordinate MLPs, `geonnax.GaussianFourierEncoder` (`init(in_features, num_frequencies, sigma, key=…)`, frozen frequencies) |
| A basis with its eigenvalues or geometry | the `functax.basis` family modules (`fourier.fourier_basis`, `sphere.real_spherical_harmonics`, `slepian.slepian_cap_basis`, `eigen.graph_laplacian_eigpairs`, `vector.divfree_basis`, `local.rbf_basis`, `local.spherical_rbf_basis`, `local.gabor_frame_grid`, `local.wavelet_basis_1d`, `eigen.eof_basis`) |
| Fourier / seasonal / interaction features | `functax.basis.features.fourier_features`, `functax.basis.features.seasonal_features`, `geonnax.encoders.interaction_features`, `functax.basis.features.gaussian_window_features` |
| Random Fourier features | `functax.basis.features.rff_forward`, `functax.basis.features.rff_cosine_forward`, `geonnax.orthogonal_blocks`, `geonnax.OrthogonalRandomFeatures` |
| Distance-aware uncertainty | `geonnax.SpectralNormalization`, `geonnax.RandomFeatureGaussianProcess` (SNGP head), `geonnax.DeepVSSGPCore` |
| Ensembles and probabilistic heads | `geonnax.DenseRank1`, `geonnax.LayerNormEnsemble`, `geonnax.MultiHeadAttentionBE`, `geonnax.MCSoftmaxDenseFA`, `geonnax.GaussianRegressionHead` (mean plus clamped log σ for heteroscedastic regression), `geonnax.MixtureOfGaussiansDenseHead`, `geonnax.LinearChainCRF`, `geonnax.NCPContinuousPerturb` |

Priors, sample sites and Bayesian versions of these layers live in pyrox
(`pyrox_nn` wraps geonnax cores); kernels and kernel methods live in
kernellib.

## The rules your code must keep

- **One example per call.** Dense / INR modules take `(D,)`; layers,
  operators and U-Nets take channel-first `(C, *spatial)`; batch with
  `jax.vmap(model)(xs)`. Bases are the exception: they take the `N`
  evaluation points and return `(N, M)`.
- **Build with `init` and an explicit key.** `geonnax.FNO.init(..., key=k)`;
  split keys (`jr.split`), never reuse one. Parameter-free encoders are
  constructed directly (`geonnax.SphericalHarmonicEncoder(l_max=4)`).
- **Modules are immutable.** Anything that updates returns a new module —
  keep it: `sn, y = sn(x)` for `SpectralNormalization`,
  `gp = gp.update_precision(features)` for the SNGP head. Change parameters
  with `eqx.tree_at` or `eqx.apply_updates`, filtering trainables with
  `eqx.filter(model, eqx.is_inexact_array)`.
- **Explicit randomness at call time.** Monte-Carlo heads take `key=`;
  models with dropout take `key=` per call, or wrap them in
  `eqx.nn.inference_mode` to evaluate deterministically.
- **Units and grids.** Lon/lat arrays are `[lon, lat]`;
  `geonnax.SphericalHarmonicEncoder(input_mode="lonlat")` takes radians
  (`jax.numpy.deg2rad` first), and the other encoders say their unit (an
  `input_unit` argument or the docstring); `SFNO` /
  `SphericalHarmonicTransform` need `n_lat > l_max` and `n_lon > 2·l_max`;
  an FNO keeps `n_modes` below half of each grid extent.
- **JAX rules.** No Python control flow on traced values; float32 in gives
  float32 out.

## Worked example

```python
import einx
import equinox as eqx
import jax
import jax.numpy as jnp
import jax.random as jr

import geonnax
from functax.basis.fourier import fourier_basis


k_fno, k_x, k_orf, k_lin, k_sn, k_gp = jr.split(jr.key(0), 6)


# 1. A resolution-invariant Fourier Neural Operator on one (C, H, W) field
def field(n):  # a smooth periodic field sampled on an n × n grid, (1, n, n)
    t = jnp.linspace(0.0, 2 * jnp.pi, n, endpoint=False)
    return einx.add("h, w -> 1 h w", jnp.sin(t), jnp.cos(t))


fno = geonnax.FNO.init(1, 1, (8, 8), key=k_fno, hidden_channels=16, n_layers=2)
y_64 = fno(field(64))  # (1, 64, 64)
y_128 = fno(field(128))  # (1, 128, 128): same parameters, finer grid
y_128_on_64 = jax.image.resize(y_128, y_64.shape, "linear")
resolution_gap = jnp.linalg.norm(y_64 - y_128_on_64) / jnp.linalg.norm(y_64)
batch = jax.vmap(fno)(jnp.stack([field(64)] * 4))  # (4, 1, 64, 64)

# 2. Lon/lat (degrees) → spherical-harmonic features, one point per call
lonlat = jnp.array([[-120.0, 35.0], [0.0, 0.0], [150.0, -60.0]])  # (N, 2)
encoder = geonnax.SphericalHarmonicEncoder(l_max=4, input_mode="lonlat")
sh = jax.vmap(encoder)(jnp.deg2rad(lonlat))  # (N, 25), radians in

# 3. A spectral basis returns Φ and its eigenvalues — the half a prior needs
x = einx.id("n -> n 1", jnp.linspace(-2.0, 2.0, 2001))  # (N, 1) in [-L, L]
Phi, lam = fourier_basis(x, num_basis_per_dim=8, L=2.0)  # (N, 8), (8,)
dx = 4.0 / 2000  # grid spacing: Σ Φᵀ Φ dx ≈ ∫ φᵢ φⱼ = δᵢⱼ
basis_gap = jnp.max(jnp.abs(dx * Phi.T @ Phi - jnp.eye(8)))

# 4. Orthogonal random features: φ(x)ᵀφ(y) ≈ exp(-‖x - y‖² / 2ℓ²)
orf = geonnax.OrthogonalRandomFeatures.init(4, 1024, key=k_orf, lengthscale=1.5)
X = jr.normal(k_x, (100, 4))  # (N, D)
F = jax.vmap(orf)(X)  # (N, 2048)
sq_dist = einx.sum("n m [d]", einx.subtract("n d, m d -> n m d", X, X) ** 2)
K = jnp.exp(-0.5 * sq_dist / 1.5**2)  # the RBF kernel, only to check the features
feature_gap = jnp.max(jnp.abs(F @ F.T - K))

# 5. Spectral normalisation: calling returns (updated module, output)
linear = eqx.nn.Linear(32, 32, key=k_lin)
sn = geonnax.SpectralNormalization.init(
    linear, coeff=0.95, n_power_iterations=50, key=k_sn
)
sn, y = sn(jnp.ones(32))  # keep the new module: (u, v) advanced
sigma = jnp.linalg.svd(sn.normalized_layer().weight, compute_uv=False)[0]

# 6. SNGP head: the Laplace variance grows away from the training data
gp = geonnax.RandomFeatureGaussianProcess.init(
    2, 256, 1, key=k_gp, momentum=0.0, ridge=0.1
)  # momentum=0: one full-batch update sets the precision exactly
X_train = 0.3 * jr.normal(k_x, (200, 2))  # clustered around the origin
gp = gp.update_precision(jax.vmap(gp.feature_map)(X_train))  # a new module
_, var_near = gp(jnp.zeros(2), return_cov=True)
_, var_far = gp(jnp.array([4.0, -4.0]), return_cov=True)
```

The same FNO parameters map the field on a 64 × 64 and a 128 × 128 grid to
outputs that agree to about 1 % (relative), the Dirichlet basis is
orthonormal on the grid to within 10⁻⁶, 1024 orthogonal random feature pairs
match the RBF kernel to about 0.06 everywhere, 50 power iterations make the
normalised weight's top singular value exactly the 0.95 asked for, and the
SNGP variance far from the training cluster is about ten times its value at
the centre (≈ 1/ridge, since the far point's features are almost orthogonal
to the training features).

## Don't write it — use geonnax

| Don't write… | Use |
|---|---|
| `jnp.fft.rfftn` → keep low modes → multiply → `irfftn` | `geonnax.layers.SpectralConv`, or the whole `geonnax.FNO` |
| A spherical harmonic transform, Legendre recursions, a Gauss–Legendre grid | `functax.transform.SphericalHarmonicTransform`, `functax.basis.sphere.real_spherical_harmonics`, `geonnax.SFNO` |
| A Haar / Daubechies DWT | `geonnax.layers.dwt` / `idwt`, `geonnax.WaveletConv`, `geonnax.WNO` |
| `sin(ω (W x + b))` layers with hand-tuned uniform inits | `geonnax.SIREN`, `geonnax.SirenDense`, `geonnax.siren_W_limit` |
| FiLM `γ(c) ⊙ h + β(c)` or a hypernetwork | `gauss_flows_maps.conditioning.AffineModulation`, `gauss_flows_maps.conditioning.HyperLinear`, inside `geonnax.ConditionedINR` or `geonnax.HyperSIREN` |
| `cos(xW/ℓ)` random features, orthogonal frequency blocks | `geonnax.OrthogonalRandomFeatures`, `functax.basis.features.rff_forward`, `geonnax.orthogonal_blocks` |
| `[cos 2πBx, sin 2πBx]` with `B ~ N(0, σ²)` in front of an MLP | `geonnax.GaussianFourierEncoder` |
| `jax.grad` / Hessian traces of a field, tangent projections on the sphere | `functax.diffops.gradient`, `functax.diffops.laplacian`, `functax.diffops.surface_grad_enu`, `functax.diffops.laplace_beltrami` |
| The BayesNF network (scaled inputs, gated feature blocks, elu/tanh mix) | `geonnax.NeuralFieldMLP` |
| Per-axis networks combined by a rank-r product (SPINN) | `geonnax.SeparableINR` |
| `lon * π / 180`, lon/lat → xyz, `[cos θ, sin θ]` | `jax.numpy.deg2rad`, `functax.geometry.lonlat_to_unit`, `geonnax.encoders.cyclic_encode` |
| Laplacian eigenfunctions on a box, RBF / Gabor columns, EOFs | `functax.basis.fourier.fourier_basis`, `functax.basis.local.rbf_basis`, `functax.basis.local.gabor_frame_grid`, `functax.basis.eigen.eof_basis` |
| Power iteration for a Lipschitz layer | `geonnax.SpectralNormalization` |
| An SNGP output layer with a Laplace covariance | `geonnax.RandomFeatureGaussianProcess` |
| A U-Net from scratch | `geonnax.UNet` |

## Self-check before you finish

- Every model call takes one example; batches go through `jax.vmap`.
- Every `init` got its own key; no key is used twice.
- Updated modules returned by `SpectralNormalization` / `update_precision`
  are kept, not discarded.
- `eqx.filter_jit` and `eqx.filter_grad` of your loss run and give finite
  gradients.
- A float32 input stays float32.

If geonnax lacks what you need, keep your addition small and shaped like
geonnax (an `eqx.Module` with an `init(..., *, key)` classmethod acting on
one example) and consider proposing it upstream at
<https://github.com/jejjohnson/geonnax/issues>.

<!-- skill-tree:begin · generated by geostack scripts/skill_tree.py; do not edit by hand -->
## Builds on

Each card below says what a library under this skill guarantees.
A card is enough to call it.
Load a skill only when its card's last line applies.

### functax · base dependency · 2 of 10 units

#### Bases · ① · skill `functax:bases-quadrature-and-transforms`

- **Provides.** Basis functions evaluated at points, as a design matrix Φ of shape `(N, D)`: f̂(x) = ∑ⱼ cⱼ φⱼ(x).
- **Nouns.** On a box: `functax.basis.fourier.fourier_basis`, `functax.basis.local.rbf_basis`, `functax.basis.local.wavelet_basis_1d`, `functax.basis.features.fourier_features`. On the sphere: `functax.basis.sphere.real_spherical_harmonics`, `functax.basis.sphere.needlet_basis`, `functax.basis.slepian.slepian_cap_basis`. From data: `functax.basis.eigen.eof_basis`.
- **Verbs.** Call the function with the points to get Φ; fit with `functax.project.least_squares(Φ, y)`; evaluate with `Φ @ c`.
- **Adverbs.** `boundary=` on the box eigenfunctions (`"dirichlet"` by default); `l_max=` sets the degree on the sphere, and `(l_max + 1)²` columns.
- **Keep.** Points on the sphere go in as unit vectors `(N, 3)`, from `functax.geometry.lonlat_to_unit`; several constructors return the eigenvalues or the degrees with Φ, so unpack the tuple.
- **Never.** Import a family from `functax.basis` itself: each lives in its submodule, `functax.basis.fourier`, `functax.basis.sphere` and so on.
- **One rung down.** Open `functax:bases-quadrature-and-transforms` to choose a family or to build a Slepian basis for a region.

#### Transforms · setup · skill `functax:bases-quadrature-and-transforms`

- **Provides.** Transforms between nodal values and spectral coefficients, built once and applied many times.
- **Nouns.** `functax.transform.ChebyshevTransform1D`, `functax.transform.ChebyshevTransform2D`, `functax.transform.SphericalHarmonicTransform`, `functax.transform.SphericalWaveletTransform`.
- **Verbs.** `to_spectral` and `from_spectral` on the Chebyshev transforms; `forward` and `inverse` on the spherical ones; `functax.transform.nonuniform_rfft` and `functax.transform.nonuniform_irfft` between scattered points and a truncated spectrum.
- **Adverbs.** `kind="lobatto"` or `"gauss"` chooses the Chebyshev nodes, which must match `functax.geometry.chebyshev_nodes`.
- **Keep.** Build the spherical transforms with their `init` constructor, not with the dataclass fields; the nodal values live on the grid the transform was built for.
- **Never.** Hand-roll a DCT for Chebyshev coefficients or a quadrature loop for spherical-harmonic analysis.
- **One rung down.** Open `functax:bases-quadrature-and-transforms` for the grids each transform expects and for the non-uniform transforms.

### gauss_flows · base dependency · no skill yet

- **Provides.** Invertible and conditioned maps in `gauss-flows-maps` (bijections, surjections, conditioners, constrained-parameter maps, monotone inverses), and the flows, base distributions, filters and information measures built on them in `gauss-flows-models`.
- **Start from.** `gauss_flows_maps.bijections.AffineCoupling`, `gauss_flows_maps.conditioning.AffineModulation`, `gauss_flows_maps.reparam.Reparametrised`, `gauss_flows_maps.monotone.monotone_inverse`, `gauss_flows_models.flows.gaussianization_flow`, `gauss_flows_models.flows.FFJORD`.
- **Keep.** Every name is reached through its public module (`gauss_flows_maps.bijections`, not `gauss_flows_maps`); a layer sees one event (`x.shape == self.shape`) and returns a scalar log-determinant, as FlowJax does.
- **Never.** Import `gauss_flows_models` from a Core library: only `gauss-flows-maps` sits in Core.
- **Open the repository when.** You need more than these names: it has no skill yet, so read its `AGENTS.md` and its section of GeoStack's GeoML capability index.

Used by (pointers, not skills to load): pyrox, vardax.

<!-- skill-tree:end -->
