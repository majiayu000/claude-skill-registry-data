---
name: scenario-trellis
description: "Use when turning one image into a textured 3D mesh, or retexturing an existing mesh from a reference image, with Trellis models on Scenario via MCP: single-image image-to-3D with no prompt, dense detailed geometry, form, geometry and texture sampler settings, face count target, texture size, seed variants, texture variants or a new look on the same geometry. Keywords: Trellis 2, TRELLIS.2, Microsoft, Trellis 2 Retexture, img23d, 3d23d, image to 3D, retexture, GLB."
license: MIT
---

# Scenario Trellis 3D

## Overview

Trellis, Microsoft's 3D family on Scenario, does two jobs. A generator turns one image into a dense
textured mesh. A retexture member repaints an existing mesh from one reference image and keeps its
geometry. Neither takes a text prompt: the picture is the whole brief. The generator exposes each of
its three sampler stages (overall form, detailed geometry, texture) as settings, which is the
family's distinctive trait.

The output is a dense triangle mesh for renders, look development, print preparation or a bake
source. Reduction, quads, rigging and part splits are other members' jobs.

Discover members with `search` and treat `model_schema_get` as the contract. Connection and the core
loop: see the `scenario` skill in this repo; model-agnostic 3D work (viewer, capture, engine
import): the `scenario-3d` skill. If a sibling skill named here is missing from your available
skills, load it with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

Jobs and the input that triggers each (names and caps from the live schema, at authoring time):

| Job                             | Member              | Inputs                           |
| ------------------------------- | ------------------- | -------------------------------- |
| One image to textured mesh      | Trellis 2           | `image` (one file, not an array) |
| New surface on an existing mesh | Trellis 2 Retexture | `model` (3D asset) + `image`     |

Shape candidates are one generator run per `seed`. Texture variants are one retexture run per
reference image.

Settings:

| Parameter                             | Generator                             | Retexture                |
| ------------------------------------- | ------------------------------------- | ------------------------ |
| `resolution` (the `cost_impact` knob) | 512, 1024 (default), 1536             | 512, 1024 (default)      |
| `ss*` form stage                      | guidance, rescale, steps, rescale T   | absent                   |
| `shapeSlat*` geometry stage           | guidance, rescale, steps              | absent                   |
| `texSlat*` texture stage              | guidance, rescale, steps, rescale T   | same four, lower default |
| `decimationTarget`                    | 100,000 to 2,000,000, default 500,000 | absent                   |
| `textureSize`                         | 1024, 2048 (default), 4096            | same                     |
| `remesh`, `remeshBand`                | on by default, band 1 to 4            | absent                   |
| `seed`                                | yes                                   | yes                      |

Each stage's steps run 1 to 50. The generator defaults to 20 per stage, the retexture member to 12.
No member has a prompt, a negative prompt, a view slot beyond one image, an output count, a
texture-off switch or a file format selector.

## The image is the whole brief

- Send one subject, isolated on a plain or transparent background. The schema flags `image` as
  expecting it. A kept background gets modeled, and a busy picture can return a flat slab. Remove
  the background first: `recommend` with `capability="img2img"` and "remove background".
- Use a square frame with the subject centered and filling it. A non-square picture can come out
  stretched.
- Choose the angle that shows the geometry that matters. A three-quarter view shows the front and
  one side. Every unseen side is invented: backs, hidden limbs, thin held objects.
- Light it evenly. Shadows, highlights and color casts in the picture end up in the texture.
- Prefer pictures that read as solid objects. Flat graphic art tends to come out flat.
- For a text brief, generate and approve the concept image first. An edit of the reference is the
  only edit there is.
- For a detailed character, give each part the full frame, one generation per part, and assemble
  downstream. A head that fills the image rebuilds with a clearer face than inside a full body.
- A character headed for rigging needs its T-pose or A-pose in the picture. The pose is kept.

## Settings: what each one buys

Start at defaults and change one setting at a time with a fixed `seed`.

- `resolution` is the main quality lever and the one the schema flags for cost. Use 512 for a shape
  check, 1024 for most assets, 1536 when the value is fine ornament or hard-surface detail. The top
  tier runs much longer. `dry_run` each tier.
- Sampling steps buy accuracy for time. Raise `ssSamplingSteps` and `shapeSlatSamplingSteps` toward
  30 for more mesh definition, and `texSlatSamplingSteps` toward 25 with `textureSize` 4096 for
  close-ups.
- Guidance strength sets how closely a stage follows the image. Form and geometry default high,
  texture low. Raising texture guidance can oversaturate; each `*GuidanceRescale` tempers a high
  value.
- `decimationTarget` sets the delivered face count. Keep 500,000 for most assets and go toward
  1,000,000 for renders of detailed subjects. Dark streaks in the texture point to too many faces:
  lower the target and rerun.
- Keep `remesh` on. Turning it off returns the raw generated mesh.
- Results swing with the seed: holes, hands, a face, a dark texture patch. Launch two or three
  seeds, keep one, then refine it.

## Retexture: new surface, same geometry

- `model` takes the asset id of a mesh, generated here or uploaded. Accepted file formats are not in
  the schema: GLB is the safe try, and a refusal names the problem.
- `image` supplies colors and materials only. Use a picture of the same subject, in a similar view,
  with the look you want. A new paint scheme on the same object is the typical variant.
- Split route: build the mesh from a clay or normal-map rendition of the concept, then retexture it
  with the color original. Surface relief gains, and the result drifts from the reference.
- The whole surface is repainted. There is no mask, no part selector and no prompt.

## When to pick this family, when to look elsewhere

Both jobs have two lanes. Purpose-built members have fixed inputs and suit volume or a step in a
Scenario workflow: this family sits there. General-purpose 3D builder members take a mesh or images
plus a written instruction. Call `recommend` with `capability="img23d"` for generation or `"3d23d"`
for retexture, with the user's words in `prompt`. When two candidates are close and the asset
matters, run both on the same input. Unattended, only inside the task's budget or count; otherwise
report both prices.

Hard limits that send a job elsewhere:

- a text prompt as the only input, or a retexture described in words;
- two or more views of the subject (multi-view input);
- fewer than 100,000 faces, quads, clean edge loops, or an exact face count;
- rigging, animation, part splitting, or a masked texture edit;
- readable lettering or logos, hands that must be exact, hard-surface edges that must be crisp.

## Worked example: a prop mesh, then a second colorway

1. `search` with `target="models"`, `query="trellis"`, `public=true`. Take the generator (capability
   `img23d`), e.g. `model_trellis-2`, a live hit at authoring time: re-discover each session. With
   no hit, stop and report.
2. `model_schema_get` with that id. `upload_asset` the concept image, cut out on a plain background,
   square, three-quarter view.
3. `model_run` with `dry_run=true` and
   `parameters={"image": "asset_concept", "resolution": 1024, "decimationTarget": 500000, "textureSize": 2048, "seed": 7}`.
   Unattended, start billed work only inside a budget or count the task states. Otherwise report the
   estimate and stop.
4. Run it with `wait=false`, then `jobs_wait` with the job id. On timeout, re-call with
   `pending_job_ids`, never a second `model_run`.
5. `asset_display` the mesh. Check the back, thin parts and holes. If the shape is wrong, change the
   image or the `seed`, not the texture settings.
6. For the colorway, produce an edited copy of the concept with the new colors. Then `search` the
   retexture member, `model_schema_get`, `dry_run`, and `model_run` with
   `parameters={"model": "<mesh asset id>", "image": "asset_colorway", "textureSize": 2048}` and
   `wait=false`, under the same budget rule.
7. `jobs_wait` (re-called with `pending_job_ids` on timeout), `asset_display`, then
   `asset_download`. Confirm the delivered file format on the returned asset before promising an
   engine target.

## Check the result

Keep checks light: use what the job already returns, then one local look at the file. Run a heavier
check only when the brief depends on that property.

- One load of the GLB with `trimesh` and `pygltflib`
  (`uv run --managed-python --with trimesh==5.2.6 --with pygltflib==1.16.5 --with pillow`):
  triangles against `decimationTarget`, a request (98,168 back for 100,000, inside 80,000 to
  120,000).
- Same load: one mesh with UVs and normals; `len(gltf.images)` and their sizes against `textureSize`
  (base color and metallic-roughness at 1,024 px, no normal map).
- Retexture: triangles equal the input (389,890 in and out), the colors follow the reference, and
  the UV atlas can come back fragmented. The UVs are new, so textures do not swap between the two
  files, and one run came back 0.2 percent smaller.

## What you can control and keep consistent

- **The input image** (`image` on Trellis 2): angle, framing and pose decide the shape; a
  character's T or A pose is kept.
- **Per-stage guidance and steps** (`ss*`, `shapeSlat*`, `texSlat*`; only `texSlat*` on Retexture):
  fidelity against detail and time, set for form, geometry and texture separately (see Settings).
- **Face target and texture size** (`decimationTarget`, `textureSize`): the same polygon count and
  map size across a set of assets.
- **Seed** (`seed` on both members): one shape held while a single setting changes, or a few
  candidates from one image.
- **Retexture reference** (`image` with `model` on Trellis 2 Retexture): new colors and materials on
  kept geometry, one colorway per image.

## Related skills

- `scenario-rigging`: when the mesh needs a skeleton, skin weights or clips.
- `scenario-tripo`: when the input is text or four views, or the mesh needs a face budget or quads.
- `scenario-3d`: for 3D rules shared across families.

## Common mistakes

- Passing a `prompt` or several images: neither member takes them. Edit the reference image.
- `image` as an array: it is one file.
- An uncut photo: the background is modeled or the result goes flat.
- Raising every setting at once: no change can be read. Fix the `seed` first.
- Asking for a low-poly game mesh: the floor is 100,000 triangles. Send the result to a retopology
  or decimation member found with `recommend` (`3d23d`).
- Rigging the raw mesh: dense triangles deform badly at joints. Retopologize first.
- Importing without cleanup: merge vertices by distance, then check holes and internal faces with
  the texture hidden.
- Expecting transparent glass: the material may arrive opaque. Inspect the downloaded file.
- A retexture reference showing another subject, or a retexture run to fix geometry: only the
  surface changes, and the look needs the same subject to map to.
