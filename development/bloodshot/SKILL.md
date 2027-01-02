---
name: bloodshot
description: Direct, write, render and check Bloodshot films — the code-first film studio written in Blood. Use for motion graphics, kinetic type, 3D modeling, materials, lights, simulation, cameras, acting, tracking, editing, sound, grading, slow renders, QA, film-in-code, video generation in Blood.
metadata:
  version: 1.0.0
personas:
  - DEV
  - UX
  - MARKETING
triggers:
  - bloodshot
  - film studio
  - code-first film
  - motion graphics blood
  - kinetic type
  - path tracing blood
  - render film blood
  - فيلم بلوود
tech_stack:
  - blood
---

# Bloodshot

**The pin touches the socket. The socket lights.** Start with a change that specific. It gives you the pose to draw, the frame to inspect and the instant the sound should land.

**Author in Blood.** A film is `t_ns -> Frame`. Build the rig, assets, simulation and soundtrack once. Draw from `sample.t_ns`. Seed variation. A backward seek, a verifier run and a shutter sample must all find the same world.

## From a question to a shot

Run `./scripts/bloodshot setup` at the repository root after checking [platform requirements](https://github.com/anomalyco/bloodshot/blob/dev/docs/setup.md).

1. **Discover.** `./scripts/bloodshot catalog "Scene3D.diffuser" --limit 3 --json` finds the soft-edged light. Read `signature` and the `///` contract at `source`. Try a type name if the phrase misses. `./scripts/bloodshot list --names` lists runnable films; [`./scripts/bloodshot probe --json`](references/engine.md#find-the-owner) dumps live limits and env vars.
2. **Write and verify.** Copy a [lesson](references/first-film.md#start-your-own-film) into `src/examples/flagship/`. Block approach, contact and result. `./scripts/bloodshot verify <film>` builds as needed, then checks the scene on the CPU; run `./target/<film> --lint --json` (with optional `--from`/`--to`, plus `--loop` for seamless loops) to collect up to 64 defects in one pass. Reach `CLEAN`.
3. **Check the look.** [Bind controls](references/iteration.md#give-a-film-controls) with `FilmParams`. On the built film, inspect `--params --json`, vary one `--set name=value` (or `--params-json` / `BLOODSHOT_PARAMS`) and request `--stills target/pass --at f0,f30,f60`. Use a standalone [region `--crop x,y,w,h[@t] --out` or `--pick x,y`](references/iteration.md#inspect-a-detail) to check details and reflections, and [`./scripts/bloodshot sheet` or `image`](references/iteration.md#batch-the-pictures) for contact strips and image ops. Approve stills before a 60 fps run.
4. **Render and check.** Watch a short range at delivery speed. Then `./scripts/bloodshot render <film> target/cut.mp4`. Run [`./scripts/bloodshot qa`](references/qa.md#choose-the-output) and [check the decode](references/qa.md#inspect-the-decode). Say what you watched and heard. Flag any unreviewed picture or sound.

## What already exists

| Job | Start here |
|---|---|
| Make a first shot | [Copper Relay and Celadon](references/first-film.md) · [fast iteration, takes, `sheet`, `AssetCache`](references/iteration.md) |
| Stage an action or a loop | [BeatGrid, Seq, spacing and springs](references/direction.md) · [acting, rigs and lip sync](references/acting.md) |
| Set kinetic type, UI or a diagram | [TextReveal, `.ttc`/`.otc` faces, PanelSpec/TextSpec, ShapePath, Stage.surface, LayerTransform, InkWater, OpticalBeam](references/graphics.md) |
| Frame or focus a move | [CameraRig, MacroLens, Camera3D, roll and shutter](references/camera.md) · [CPU scout](references/iteration.md#give-a-film-controls) · [shot calculator](scripts/shot) |
| Model a hero prop | [Mesh3D builders, hard-surface ops, QuadMesh, splines, ribbons, KdTree3D, SdfGrid, DynamicMesh3D, Paint3D and glTF](references/geometry.md) · [grooms, growth and sphere clouds](references/geometry.md#hair-foliage-and-particles) |
| Paint a surface | [20 OpenPBR recipes, shader-time Weathering/AO/triplanar, Tex2D & text-to-texture, swatches, noise and Medium/Phase/Vol3D/Medium3D](references/materials.md) · [direct, HDR and R16 textures](references/materials.md#images-and-hdr-textures) · [23 MaterialMasks3D slots](references/materials.md#pack-the-maps) · [silk, dust, sand and stone](references/materials.md#recipes-that-hold-up-beside-a-photograph) |
| Shape a reflection | [Soft-edged lights, `specular_scale`, `ignore` shadow groups, soft `PointLight3D.radius`, `bake_physical_sky` (incl. `moonlit_night`), `bake_cloud_shadow`, `Trace3D.fog`, scrims and IES](references/lighting.md) |
| Simulate cloth, breakage, fire or water | [Take<F>, Solver<F>, TimeMap, Events, Field, Collider, Emitter, Volume and DustSim](references/simulation.md#composable-simulation-and-takes) · [study shelf, rigid bodies, glass, debris and plumes](references/simulation.md#the-study-shelf) · [cloth, hair, soft bodies, sim QA, rough breaks and sand](references/simulation.md#hit-and-break) · [jets, wet films, splash crowns and open sea](references/liquid.md) · [solver limits and verification](references/sim-limits.md) |
| Edit, track or composite | [Blood project CLI, KLT tracking, masks, pins and clone search](references/footage.md) |
| Score and mix | [Score, audio.sfx.Track, MixGraph and mastering](references/sound.md) · [loudness, sections, chroma and partials](references/sound.md#read-loudness-without-changing-it) |
| Grade or match a reference | [CinemaGrade, AgX, `isolum` and linear outputs](references/grade.md#which-output-is-linear) · [read EXR floats](references/grade.md#keep-a-negative) · [measure (SSIM, ΔE), relight-diff and audit](references/rendering.md#measure-two-pictures) |
| Fix grain, fireflies or slow frames | [BLOODSHOT_SPP, adaptive error, OIDN, GPU diagnostics, 19 AOVs and remote farm](references/rendering.md) · [Metal and asset caches](references/iteration.md#spend-time-on-the-right-pass) |
| Deliver or debug | [Verifier JSON, `--lint --loop`, `--strict-peak`, `--audio-copy`, encoding, WCAG 2.3.1, picture and audio QA](references/qa.md) · [locate a stall](references/engine.md#locate-a-stall) |

## Why 3D looks flat, dark or noisy

| Symptom | Exact fix |
|---|---|
| Flat or dark frame | Build a 3-point rig: key (`Scene3D.area_light`, `Scene3D.aimed_silk` or `Scene3D.softbox`), fill or negative `Scene3D.bounce_card`, and rim `Scene3D.silk`, plus `Trace3D.hdri` (`Environment3D { studio: true }`, `daylight: true`, or `bake_physical_sky` + `Color2D.upload_env_hdr`). Shape pools with `Spot3D { door_x, door_y, gobo, .. }.irradiance_at_aim(irr)`. Raise linear `Trace3D.exposure` (`2.0` = +1 stop). See [lighting](references/lighting.md). |
| Razor CG edges or off scale | Model in SI metres (`1.0` = 1 m) so lights, `ao_radius` and lens units agree. Break sharp edges with `Mesh3D.beveled(BevelOptions { width, segments, angle_deg })` and `Mesh3D.creased_normals(crease_deg)`. Pass per-triangle `part_ids` to `Mesh3D.decimated(spec, part_ids)` to keep multi-part seams locked. See [geometry](references/geometry.md). |
| Flat plastic surfaces | Move off default `Material3D` (`roughness: 0.55`) with `roughness_map`, `normal_map` (`normal_strength`), `ao_map` (`ao_strength`), or UV-free `Material3D.weather` (`Weathering { ao_strength, ao_radius, mottle, roughness_breakup, micro_bump, scale }`) and `triplanar_scale`. Use `Material3D.masks` (`MaterialMasks3D`, 23 slots) and `specular_aa` to tame fine-bump sparkle. See [materials](references/materials.md). |
| Washed or clipped highlights | 3D plates always pass through AgX. Call `stage.set_cinema_grade(bloodshot.gpu.CinemaGrade.studio_neutral().with_grain_frame(sample.frame, 0))` (or a film stock; pass `loop_frames` for loops so grain never freezes at `grain_seed = 0`, and set `agx_ocio: true` for OCIO AgX Base Rec.1886) with `CanvasSpec { deep: true, .. }` for 16-bit linear grading. See [grade](references/grade.md). |
| Grain, fireflies or noisy glass | Raise `Trace3D.spp` (`BLOODSHOT_SPP`) and `Trace3D.bounces` (default `8`). On Metal, set `BLOODSHOT_DENOISE=oidn` (replaces `Trace3D.denoise_passes`; rejected with an error on Linux and Windows; add `BLOODSHOT_DENOISE_AUX=prefilter` for noisy guides or scattering liquids behind smooth glass). Keep `Trace3D.firefly_limit` (default `18.0`) and set `Trace3D.filter_glossy` (`0..10`) for noisy indirect glossy bounces. See [rendering](references/rendering.md). |
| Wide, stiff or pinhole framing | Use `Camera3D.photograph(eye, target, focus, sensor_height, focal, stop)` (for example `0.024` m sensor height, `0.050`–`0.085` m focal for props, `stop > 0.0` for DOF) or `Camera3D.f_stop(sensor_height, stop)` with `focus_distance` on the hero edge. See [camera](references/camera.md). |
| Rubbery, sagging or crossing cloth | Pair `Material3D.weave` (`Weave`: `warp`, `weft_tint`, `weft_roughness`, `weft_anisotropy`, plus `cover_warp`/`cover_weft` and `fiber_r_weight`/`fiber_tt_weight` for sheer/silk) with `XpbdWorld.add_woven_mesh`. At 60 Hz set `XpbdConfig` `(substeps, solver_iters)` to `(12, 1)` default, `(20, 1)` for 64×64 drapes, `(24, 2)` for 64×64–96×96 hero drapes, or `(26, 3)` for weighted-hem 64×64 drops; keep `self_collision: true` for particle-particle, vertex-triangle and edge-edge separation. See [simulation](references/simulation.md#hit-and-break). |
| `wgpu` error on Linux or Windows | Keep `BLOODSHOT_TRACE=auto` for CPU fallback. For `SphereCloud3D medium_id` or `MatExt` errors, check for a visible sphere cloud with a medium or a visible mesh referencing a medium without an attached medium table. See [wgpu media and fallback](https://github.com/anomalyco/bloodshot/blob/dev/docs/setup.md#wgpu-media-and-fallback). |
| Slow frame, unclear stage | Run with `BLOODSHOT_GPU_INFO=1` and read stderr: on macOS `trace: stages` logs `setup_ms`, `blas_ms`, `accel_ms`, `photon_ms` and `air_ms`, and `cinema: grade` logs `grade_ms` (alongside `tier=surface` / `tier=full` and `oidn_init_ms`/`oidn_exec_ms`). See [engine](references/engine.md#locate-a-stall). |
| Flash-limit ghost trails | Run `./scripts/bloodshot image flash-limit --in DIR --out DIR --mode contrast` to compress only the current frame's bright peaks and saturated reds with no previous-frame blending (default `--mode blend`), using a bounded-memory, cut-aware sliding offline lookahead to spare steady terminal bright rises and prefer damping shorter closed pulses. Both modes preserve each input PNG's 8-bit/16-bit RGB vs RGBA layout (keeping RGBA for 8-bit RGB PNGs with a `tRNS` chunk). See [QA](references/qa.md#flash-safety). |

## Trace frame 90 without rendering

```sh
./scripts/bloodshot verify copper_relay
./target/copper_relay --dump-layout f90 --json
```

Expect `CLEAN` across 150 frames, then `frame: 90`, `time_ns: 1500000000`, `beat: Contact`. The warm CPU check takes milliseconds for this shot. On the film clock `f90` is a frame; bare `90` means milliseconds.

In [Copper Relay](examples/copper_relay.blood) the 120 BPM clock puts beat 3 at 1.5 s. `position` stops the pin at x = 750 pt, exactly 52 pt from the receiver. The radii are 16 and 36. The same beat starts the lamp and a 660 Hz tick. Moving only the label in `Seq` would move neither. [Inspect the exposures](references/first-film.md#lesson-1-hear-the-contact) to see what the shutter does to that instant.

## Keep these promises

- **Layout:** HD is 960×540 points → 1920×1080 pixels at 2×. `--layout-size` renders at 1 pixel per layout point for any resolved canvas (including portrait cuts) while keeping framing, fps, shutter and audio; `--size 960x540 --scale 1` is the explicit HD equivalent. 1920×1080 at 1× doubles the room in points. Measure type at rest. Zoom vectors with `CameraRig`; `MacroLens` resamples pixels.
- **Motion & blur:** choose spacing for the force; keep `Smoothstep` and `smoother` off position, scale and camera glides. 2D renders default to `ShutterMode.Auto` (180°, `ShutterKernel.Hann`, 1–16 taps); bridge fast moves (`> ~1.5–2 px/tap`) with `DirectionalBlur.bridge_taps` (or `from_velocity` on 1-tap passes) for copy-free streaks. 3D `Scene3D` stays at 1 outer tap and blurs in-path via `Scene3D.begin_shutter` and `moving_instance_trs`. Declare `Scene.cuts`, `Scene.whips` and `Scene.holds`.
- **Color & delivery:** for dark or saturated gradients, set `CanvasSpec { deep: true, .. }` (16-bit float compositing, plus 16-bit RGBA PNG stills on macOS, Linux and Windows, failing closed on readback error) with `CinemaGrade`, and encode with `--preset print` to prevent H.264 banding. FFmpeg `--transparent` WebM VP9 and ProRes 4444 unpremultiply in linear light on all three platforms using `setparams=alpha_mode=premultiplied` (for FFmpeg 8.1+) and built-in `scale` transfer conversion, and macOS 10-bit HEVC/AV1 wide capture likewise uses built-in `scale` (no `zscale`/`libzimg` required).
- **Budget:** 4,096 each of UI triangles, quads and strokes per frame; 256 shader rects per pass. [Check the counters](references/qa.md#find-the-first-broken-frame).
- **Sound:** silence stays silent. No hiss or room bed unless requested. Master once. Bounce loops with `Score.bounce_loop` and verify a doubled (`loop + loop`) WAV with `./scripts/bloodshot qa --audio <file.wav> --loop`. Listen to the compressed result.
- **Safety:** aim for ≤2 flashes in any sliding second, never more than 3. [Check red, local patches and the loop seam](references/qa.md#flash-safety).

Check the map before writing a generator. If a capability is missing, [add it at the source](references/engine.md). The [repository rules](https://github.com/anomalyco/bloodshot/blob/dev/AGENTS.md) keep the repo strictly in Blood: every engine module, tool, generator, measurement, and test is written in Blood. Runtime shader lowering on Linux and Windows needs only `glslc`.
