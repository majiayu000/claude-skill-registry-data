---
name: scenario-hunyuan-3d
description: "Use when turning images into 3D meshes or finishing a mesh with Tencent Hunyuan 3D models on Scenario via MCP: image-to-3D from one image or eight named views, low-poly meshes to a triangle budget, geometry-only or PBR output, 8K textures, retopology, UV unwrapping, splitting a mesh into parts, texturing a mesh from a reference image. Keywords: Hunyuan 3D, Hy3D 3.6, 3.1 Pro, Multiview, Polygen Flash 3.0, Polygen Mesh 3.0, Hunyuan 3D Texture 3.6, UV 3.0, Hy3D Part, GLB."
license: MIT
---

# Scenario Hunyuan 3D

## Overview

Hunyuan 3D on Scenario is a set of image-to-3D generators plus four mesh tools. Every generator
needs an image, and no member reads a prompt. No member rigs or animates. Each stage is its own
`model_run`, and a tool takes the 3D asset id an earlier stage returned.

| Job                          | Member               | Input that triggers it                  |
| ---------------------------- | -------------------- | --------------------------------------- |
| One image to a textured mesh | Hy3D 3.6             | `image`                                 |
| Several views to one mesh    | Hy3D 3.6 (Multiview) | `frontImage` plus any named view slot   |
| One image to a low-poly mesh | Polygen Flash 3.0    | `image`, `faceCount`, `polygonType`     |
| Dense mesh without texture   | Hy3D generators      | `generateType: "Geometry"`              |
| PBR materials                | Hy3D generators      | `enablePbr: true`                       |
| Flat albedo or lit texture   | Hy3D 3.6             | `bakeLighting` (off returns the albedo) |
| Lighter version of a mesh    | Polygen Mesh 3.0     | `file3d`, `faceCount`, `polygonType`    |
| New UV layout                | UV 3.0               | `file3d`                                |
| One mesh to separate parts   | Part                 | `mesh`                                  |
| New texture, geometry kept   | Texture 3.6          | `file3d` plus one reference `image`     |

Members rotate: read them off `recommend` and `model_schema_get`, never from memory. Connection and
the core loop: see the `scenario` skill; viewer, capture and engine import: the `scenario-3d` skill.
If a sibling skill named here is missing from your available skills, load it with `skill_get`
(Scenario MCP) or ask the user to install it (https://github.com/scenario-labs/skills#install);
unattended, proceed from tool schemas and flag the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

Names from the live schema, caps at authoring time:

| Member                        | Core input                       | Watch for                                                  |
| ----------------------------- | -------------------------------- | ---------------------------------------------------------- |
| Hy3D 3.6                      | `image`                          | `faceCount` 40,000 to 2,000,000, `faceStrictMode`          |
| Hy3D 3.6 (Multiview)          | `frontImage` + 7 optional slots  | same, plus `aoStrength`                                    |
| Hy3D 3.1 Pro, and (Multiview) | same inputs                      | previous generation: no texture settings, no strict mode   |
| Hunyuan 3D Polygen Flash 3.0  | `image` (10 MB)                  | `faceCount` 100 to 60,000 triangles; no texture, no UVs    |
| Hunyuan 3D Polygen Mesh 3.0   | `file3d` (GLB, OBJ, FBX, 200 MB) | `faceCount` 100 to 60,000 triangles; quads in the OBJ only |
| Hunyuan 3D UV 3.0             | `file3d` (FBX, OBJ, GLB)         | meshes up to about 20,000 faces; returns FBX and OBJ       |
| Hunyuan 3D Texture 3.6        | `file3d` (GLB or OBJ) + `image`  | FBX refused; `textureResolution` 2k or 4k                  |
| Hy3D Part                     | `mesh` (GLB)                     | automatic split; `postprocessingThreshold`, `seed`         |

- The view slots are `frontImage`, `leftImage`, `rightImage`, `backImage`, `topImage`,
  `bottomImage`, `leftFrontImage`, `rightFrontImage`. Only the front is required.
- No generator has a `seed`. A second run is a new mesh, so a kept shape cannot be regenerated with
  other settings.
- `generateType` carries `cost_impact`, and so does `enablePbr` on 3.1 Pro. Price the exact payload
  with `dry_run`.
- A job returns several assets (a GLB, an OBJ, and texture maps as images at authoring time). Pick
  the GLB by `mimeType`, and read `properties.faceCount`, `hasUVs` and `materialCount` with
  `asset_get` before the next stage.

## The image is the only steering

With no prompt and no seed, the picture decides the mesh. Prepare it before any 3D run.

- One subject, whole, on a plain or removed background. Leftover background, smoke, flames,
  watermarks and held props can come back as solid geometry: edit them out first (`recommend` with
  `capability="img2img"`).
- Characters headed for a rig: T-pose or A-pose, fingers apart, short hair on the body image.
  Generate long hair, beards, weapons and garments as their own meshes, each from its own image.
- Thin or see-through shapes (foliage, flags, wires, crossed braces, glass panes) may close into a
  solid or vanish: one lantern lost every brace and pane. Keep them out of the hero mesh or build
  them separately.
- Start with one image. Add views when the back or a side carries something the front cannot show:
  two or three views are usually enough, and more views are not more quality.
- Each view is its own file in its own slot, same subject, same pose. Cut a character sheet into
  separate images, never pass the sheet as one image. Missing views can be drawn from the front
  image with an image editing member first.
- No member takes a sketch plus words. Turn a line drawing into a rendered image first (`recommend`
  with `capability="img2img"`).

## Face budget and texture settings

- Pick the generator by budget. Hy3D 3.6 and 3.1 Pro start at 40,000 faces (default 500,000).
  Polygen Flash 3.0 goes from 100 to 60,000 triangles (default 20,000), untextured.
- On Polygen Flash, `faceCount` counts triangles and is approximate. With
  `polygonType: "quadrilateral"` the mesh has about half as many faces.
- The count is a target. A Hy3D run asked for 500,000 faces returned about 430,000 at authoring
  time. `faceStrictMode` (current generation) asks for the exact count and is not guaranteed on
  every input. One run at the 40,000 floor with it on returned 39,285 faces.
- More faces is not always more detail: thin elements kept at the default budget can vanish at the
  ceiling (seen on the previous generation). Props and buildings between 50,000 and 400,000 faces
  with PBR, reduced downstream, are a reasonable start (check the first output).
- `generateType: "Geometry"` skips the texture. Use it to judge shape, to print, or when the mesh
  goes to Polygen Mesh next. The texture settings below then do nothing.
- `enablePbr` is off by default. With it on, check metallic under the destination's lighting: it can
  come back too high (seen on the previous generation).
- Current generation only: `textureResolution` (`2k`, `4k`, `8k`), `textureFormat`,
  `seamlessTexture` (fewer seams, less fine detail) and `bakeLighting`. Leave `bakeLighting` off for
  an engine, which lights the asset itself. Turn it on to keep the picture's own light.
- `aoStrength` (Multiview, current generation) bakes ambient occlusion into the texture and needs
  one view besides the front. Leave it unset for a de-lit base color.

## Mesh tools and the size chain

For a textured low-poly prop, go straight from the low-poly mesh to Texture 3.6: it makes its own
UVs. The UV tools serve when the layout itself is the deliverable: UV 3.0 stops below the Hy3D
floor, Tripo Smart UV at 80,000 triangles.

- From an image, start with Polygen Flash 3.0. From an existing dense mesh, reduce with Polygen Mesh
  3.0.
- One Polygen Flash run asked for 8,000 triangles returned 6,776, no UVs, no material.
- Polygen Mesh 3.0 returns a GLB plus an OBJ with no UVs, material or texture: generate `Geometry`
  before it, texture after it. `keepPlacement` (on by default) keeps the source's size and position.
- With `polygonType: "quadrilateral"`, take the OBJ: the GLB holds the same mesh in triangles. Some
  triangles stay: quads were 39 to 96 percent of the OBJ faces over 11 runs.
- `faceCount` is approximate, in triangles. Over 26 runs, targets of 12,000 and up landed 2 to 30
  percent over, and 3,000 returned 1,766. Ask under a hard cap.
- A low target can open holes in a dense organic shape: a golem at 3,000 did. Check every side.
- Two sources of about 4.9 million faces failed with an internal error, under the size cap. Sources
  up to 2 million worked: reduce a denser one first.
- It has no detail bake: the mesh looks smoother than its source until normals are baked in a 3D
  application.
- UV 3.0 suits up to about 20,000 faces: check `properties.faceCount`. Above that, use Tripo Smart
  UV (`scenario-tripo`), up to 80,000 triangles.
- UV 3.0 can change the triangle count: 6,776 in, 6,764 out on one run. When the mesh must not
  change, compare triangles and bounding box with the source before delivery.
- UV 3.0 returns an FBX, OBJ files and layout images, no GLB. Its OBJ failed twice in Texture 3.6
  with an error that named the image, while the low-poly GLB worked. Treat its output as final, or
  texture it in a 3D application.
- Part splits automatically: no prompt, no click, no choice of where the cuts go. Lower
  `postprocessingThreshold` for fewer, larger pieces, and fix a `seed` to repeat a split.
- Texture 3.6 paints the whole mesh from one reference `image` and keeps the geometry. It has no
  prompt, no mask and no part selection. The image that made the mesh is a natural reference:
  flatten a transparent one on a plain background.
- One run on a GLB without UVs returned one GLB with new UVs and three maps: base color,
  metallic-roughness and normal. Whether it keeps UVs already on the mesh is not known.
- If Texture 3.6 fails on an OBJ, pass a GLB before changing the image.

## When to pick this family, when to look elsewhere

Each job has two lanes. The purpose-built lane is the members above: fixed inputs, fixed output,
suited to volume and to a step in a Scenario workflow. The general-purpose lane is the 3D builder
members that take a mesh or images plus a written instruction. Call `recommend` with
`capability="img23d"` for generation, or `"3d23d"` for a mesh tool, with the job in `prompt`: its
order and prices move. When two candidates are close and the asset matters, run both on the same
image. Unattended, only inside the task's budget or count; otherwise report both prices.

Hard limits that send a job elsewhere:

- text with no image (`txt23d`, or make the image first), a video input, more than eight views;
- a textured mesh under 40,000 faces in one run, an exact face count, or pure quads;
- a rig, an animation, a pose change (`scenario-rigging`);
- a texture described in words, a masked or per-part texture edit, baked normals;
- parts cut where you choose, exact dimensions, a watertight guarantee for print.

## Worked example: prop concept to a textured low-poly mesh

1. `recommend` with `capability="img23d"` and the need (one concept image of a prop, game budget).
   Stop and report on `no_match`; on `ask_user`, follow the `next_step`. For this family, find the
   member with `search` (`target="models"`, `query="polygen flash"`, `public=true`). Search by
   member name: "hunyuan" alone misses the members named Hy3D.
2. `model_schema_get` with that id. `upload_asset` the cleaned concept image.
3. `model_run` with `dry_run: true` and
   `parameters={"image": "asset_concept", "faceCount": 15000, "polygonType": "triangle"}`.
   Unattended, run only inside the task's budget, else report the price and stop.
4. Run it with `wait=false`, then `jobs_wait` with the job id. On timeout, re-call with
   `pending_job_ids`, never a second `model_run`.
5. `asset_get` the GLB and `asset_display` it. Check silhouette, thin parts and the back. If the
   form is wrong, change the image: there is no seed to reroll. Do not texture a wrong mesh: that
   run cost several times the mesh. Unattended with no run left, stop and report.
6. Texture: `model_schema_get` on Hunyuan 3D Texture 3.6, then `model_run` with
   `parameters={"file3d": "<low-poly GLB id>", "image": "asset_concept", "textureResolution": "2k"}`,
   same loop and budget rule.
7. `asset_get` the result: the face count of step 5, `hasUVs`, `materialCount` above 0. Compare it
   with the concept from four sides. Fine grain and thin lines can be lost.

One treasure chest made this way kept its silhouette, bands and padlock at 6,776 triangles. Check
the first asset before a batch.

## Check the result

Use what the job returns, then one local look at the file.

- Count the assets of the job and pick the GLB by `mimeType` (the second asset was the OBJ); read
  `hasUVs` and `materialCount` on the GLB asset.
- One load of the GLB with `trimesh` and `pygltflib`
  (`uv run --managed-python --with trimesh==5.2.6 --with pygltflib==1.16.5`): triangles against
  `faceCount` (a request: 39,285 back at the 40,000 floor; about 430,000 for 500,000 asked) and
  `len(gltf.images)` (a geometry-only run returned no UVs and no material).
- After Polygen Mesh or UV unwrapping, in the same load, compare triangles and bounding box with the
  input (one run: 495,592 in, 20,891 out for 20,000 asked).

## Replaced members

| Old name              | Run instead                                   |
| --------------------- | --------------------------------------------- |
| Hy3D 2.1              | Hy3D 3.6                                      |
| Hy Polygen 1.5        | Hunyuan 3D Polygen Mesh 3.0                   |
| Tencent UV Unwrapping | Tripo Smart UV, in the `scenario-tripo` skill |

Hy Polygen 1.5 and Tencent UV Unwrapping stop working on January 3, 2027: replace them in saved
workflows and API calls. `faceLevel` becomes a `faceCount` number.

A hit tagged `Deprecated` carries `deprecated:<successor id>`. Run the successor, and prefer the
current generation when `recommend` returns it.

## What you can control and keep consistent

- **The image and its views** (`image`; Multiview `frontImage` plus up to 7 named view slots): the
  pictures decide the shape, extra views the hidden sides instead of a guess; see "The image is the
  only steering".
- **Face budget** (`faceCount`; `faceStrictMode` on Hy3D 3.6; `polygonType` on both Polygen
  members): one triangle target across a set of props; see "Face budget and texture settings".
- **Texture look** (`generateType`, `textureResolution`, `bakeLighting`, `seamlessTexture`,
  `aoStrength`): mesh only, texture size, flat or lit color, the same across assets.
- **Part split and retexture** (Part `postprocessingThreshold` and `seed`; Texture 3.6 `image`):
  fewer or more parts, a repeatable split, a new look on kept geometry.

## Related skills

- `scenario-rigging`: when the mesh must be rigged or animated, which no Hunyuan member does.
- `scenario-3d`: for the viewer, captures and engine import.

## Common mistakes

- A prompt on any member: there is no such field, the image is the brief.
- Hy3D 3.6 at its 40,000 floor for a mobile prop: Polygen Flash 3.0 reaches the budget directly.
- A `Geometry` run, then a `Normal` run to "add the texture": the second run builds another mesh.
- Texture settings or `enablePbr` on a mesh that goes to Polygen Mesh next: it returns a bare mesh.
- UV 3.0 straight on a Hy3D mesh: the generators start at 40,000 faces, UV 3.0 stops at about
  20,000. Up to 80,000 triangles, Tripo Smart UV takes the mesh as it is.
- A UV run before Texture 3.6: Texture 3.6 makes its own UVs, and the OBJ from UV 3.0 failed in it.
- `aoStrength` with the front view alone: it needs a second view.
- A whole character in one run when hands or the face matter: fingers fuse and faces drift from the
  reference. Generate the head and one hand alone, then assemble and mirror in a 3D application.
- Lettering and logos expected on the mesh: they rarely survive. Add them to the texture afterwards.
- All eight views filled by habit: views that disagree are followed only roughly.
