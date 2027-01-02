---
name: three-d-lookdev
description: "Use when developing 3D materials, light and render look."
version: 0.4.0
author: Carbo, Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [3d, lookdev, materials, lighting, rendering]
    related_skills: []
---
# 3D Lookdev: Material, Light and Image

Develop a reproducible look from the project's target.
The pilot remains `procedural-blender-animation`; lookdev owns materials, lighting and the rendered look.
Do not move the character or change the acting to solve a lighting problem.

## When to Use
- Build a look bible, a palette, a value hierarchy and materials.
- Compare PBR, NPR or hybrid solutions according to the brief.
- Diagnose rendering, aliasing, noise, temporal instability or compositing mismatches.
- Do not use to impose an inherited style or render pipeline.

## Prerequisites
- Read the brief, artistic targets, outputs, aspect ratio, frame rate and delivery conditions.
- Inventory authorized assets, units, approved cameras and representative animated ranges.
- Discover the software, version, engine and resources actually available.
- Read the pilot and its [shared contract](../procedural-blender-animation/references/agent-contract.md).
- Report a missing contract to the pilot before any shared write.
- Define a single writer per file; have the camera, mesh, rig and animation owners named.
- For a specific Blender feature or setting, consult the official documentation for that version.
- Load `references/workbench.md` and prepare `templates/handoff.md`.

## Inputs and Outputs
- Inputs: target, authorized references, versioned assets and production limits.
- Outputs: bible, documented presets, comparable tests, materials/lights and handoff.
- Define the visual and temporal criteria before choosing the winning variant.
- No engine, shader, palette or view transform is universally prescribed.
- Agree with the client whether the materials of the main subject are made for it or may use a library. At delivery, say which are original and which come from a library, and list any design detail you added.
- Illustrated look (wash, pastel, ink, hatching): `references/hand-drawn-pastel.md`. One-piece sculpt without UVs or textures: `references/untextured-sculpt-shading.md`.

## Start early
Look does not wait for final shapes. From the blockout on: gather or generate the textures, set up the material bench, and show each main element textured and lit beside the reference as early as possible. The shot that stays longest on screen is the main bench, together with the close-up: speed hides nothing there.

## Procedure

### 1. Write the target bible
Describe the palette, value ranges, material families and scale of detail.
Tie each choice to the intended read, the subjects and the delivery media.
Distinguish sequence-wide constants from intentional per-shot variations.
When the client supplies a more accomplished reference, inspect its images first and translate the gap into visible criteria: set geometry and richness, materials and texture scale, light and value hierarchy, compositing and depth. Examine motion and sound only when those media are in the mandate and actually accessible; the reference's source code is not a prerequisite for analysing its images. Rank the transpositions by gain and cost in the project's quality contract (`procedural-blender-animation/references/visual-quality-contract.md`). Keep the mood the client explicitly chose; never invent how the reference was made. For a detailed set, follow `references/workbench.md` §9-10.
**Output:** bible with authorized reference images, observations and visible criteria.
**Gate:** a comparison can be judged against these criteria, not just "looks nicer".

### 2. Build a stable test bench
Use representative assets and framings without modifying their approved poses.
Lock the engine, version, units, exposure, color management and view transform.
Isolate diagnostic lighting, test materials and output processing.
Save the control; a comparison changes one variable or one declared group.
**Output:** reproducible control scene or configuration with recorded conditions.
**Gate:** differences between variants can be attributed to the modified parameters.

### 3. Develop the materials
Choose PBR, NPR or a mix based on the target and its constraints.
Observe light response, values, reflections, transparency and the scale of relevant patterns.
Check UVs and scale with modeling without silently fixing their source mesh.
Do not use texture to hide a silhouette flaw or poor exposure.
**Output:** named material families, parameters and comparable views.
**Gate:** the intended properties remain readable under representative lighting.

### 4. Design the lighting
Compose the value hierarchy and separation according to the bible and the approved framing.
Test direction, size, intensity and environment through controlled variations.
If the geometry or camera causes the problem, ask its owner for a decision. Do not silently replace a mandatory story effect with its glow or a flash: if the effect stays hidden or absent, send the defect to staging or to the FX owner before the full render.
For light linking or any specific feature, confirm availability and behavior in the actual version.
**Output:** documented lighting setup and per-shot exceptions.
**Gate:** the subject and the dominant information read without moving the character.

### 5. Test the render over time, when motion is in scope
For a still deliverable, check the full frame and 1:1 crops at delivery resolution; do not make an animation to satisfy this step. When the project moves to motion, reopen the stability check: approval of the still does not replace it.
Choose a clip of about 3 s covering reflections, thin edges, shadows and risky motion, and show it to the client before a full re-render. For an effect sized in pixels at final resolution, attach a 1:1 crop: its absence from a reduced proxy does not prove its absence from the delivery.
Compare sampling, aliasing and denoising against non-denoised controls when available.
Evaluate DOF and motion blur only if requested or explicitly proposed.
Confirm options and limits against the official sources for the version in use.
Play clips back at real speed and examine consecutive suspicious frames.
**Output:** still/animated comparisons, measured cost and localized defects.
**Gate:** no distracting defect per the agreed criteria, not just a clean still frame.

### 6. Stabilize compositing and output
Define invariants: color management, exposure, passes, alpha and order of applicable operations.
Separate render fixes from approved creative treatments.
Compare input, composite and encode under the intended delivery conditions.
Do not assume the viewport and the final file share exactly the same display.
**Output:** reproducible output chain with parameters and control images.
**Gate:** no unintended shift in values, color, edges or transparency is observed.

### 7. Qualify and hand off
Validate any global look change first on ONE before/after still: same frame, same camera, scene rebuilt from current sources (not an old render), compared at full size, with what changed, what is invisible and the cost of re-rendering the whole film.
After replacing a cache or changing its domain, reopen the look and cost checks in the framings concerned, close-ups and slow motion first: the same object name or voxel size keeps neither the share of the frame, nor the light, nor the render time.
Before a long render, sample each family of shots and weight its cost by its frame count; the mean of a few critical frames does not predict the film. Keep measured time, risk scenario and weighted estimate apart, then have the pilot arbitrate quality vs. cost (`references/workbench.md` §11).
Check consistency across representative shots without flattening intended variations.
Deliver the look sources, authorized dependencies, settings and review evidence. State the order in which modules apply; when a setting targets objects created by another integrator, supply a replayable post-integration hook, make the build fail if the hook or its expected targets are missing, and check its state after reopening. A manual edit of the built file does not replace that recipe.
If no temporal playback or final output was examined, state it explicitly.
**Output:** updated bible and a handoff distinguishing what is settled, limits and external requests.
**Gate:** every criterion has evidence or a missing-check status.

## Tools and Evidence
- Use `read_file` and `search_files` to discover the project's settings and assets.
- Use the available tools to render and open the actual results.
- Examine images with `vision_analyze` when available.
- Record the actual version before citing a feature; do not invent a universal setting.
- Keep parameters, clips, timing measurements and variable changes.
- A series of stills does not prove the absence of flicker on playback.

## Pitfalls
- More samples do not necessarily fix detail aliasing or a poor hierarchy.
- Denoising can change perceived detail; also judge its actual temporal stability.
- An exposure tweak can mask a material problem without solving it.
- DOF and motion blur can hide a defect but can also remove the main information.
- Do not move the subject, modify the camera or rewrite the animation without an interface agreement.
- Switching view transform (for example to a filmic one) without re-balancing exposure turns a scene lit under another transform milky or overexposed: compare mean luminance and clipped-pixel share with the previous version on the same frame. A filmic transform also desaturates strong colours; compensate with saturation in scene-linear before the transform rather than abandoning it.
- A look change judged on a reduced contact sheet hides global overexposure and lost texture: compare at full size, side by side.
- Small fill lights near glossy surfaces show up as coloured discs in reflections: make them invisible to camera and glossy rays where the engine allows, and check a crop.
- An oversized catch light or highlight burns into a flat patch and eats the detail it should reveal: check it on a 1:1 crop.
- An effect or prop placed behind the subject or outside the frame is invisible: project its position into the shot camera before spending render time on it.
- Emission, bloom and haze do not replace geometry or material detail: judge the frame with post and atmosphere off (`procedural-blender-animation/references/visual-quality-contract.md` §9).
- Separate world lights from presentation fills: a sun, a street lamp or a physically motivated reflection does not follow the camera. A camera-driven rim or catch light is acceptable only as an explicit, approved choice; recompute it at each shot change and check the transitions. Parent a fill to a moving subject only when its role justifies it.
- Set elements pushed by wind, impacts or gravity: choose simulation or approximation from the interactions the camera shows, and check a shared force direction, inertia and contacts before adding noise (`procedural-blender-animation/references/fx-and-simulation.md`).
- For an NPR look (toon, pencil) without changing engine, re-shade in compositing from one render's passes (albedo, normal, depth, object index). Derive shading as denoised beauty ÷ albedo, never from raw, non-denoised light passes, which carry the noise into the stylised result.
- Test a look or an animated effect on a short clip of a representative shot, not the whole film, and keep linear EXRs so exposure and grade can be corrected without re-rendering.
- Procedural surfaces plateau short of photorealism on organic materials; the last step usually comes from photographic textures (scanned, licensed or generated). Keep the geometric relief and layer the photo albedo on it.
- A generated or photographed texture must carry no lighting: ask for orthographic, flat diffuse light, no specular highlights, no shadows; reject or de-light any image with baked reflections, or its light fights the render's and the surface reads as CG again. Derive height, normal and roughness from the albedo; map whole cut faces with a planar projection and make tiling textures seamless for sides.
- Small transparent elements on an already glossy surface (droplets, beads) stay invisible without a dedicated glossy-only light linked to them alone; disable their shadows when caustics are off, and size them for their on-screen scale or plan a close-up.
- Compare view transforms (neutral, AgX, filmic) on the same frame before locking: on saturated subjects one transform can wash colours or shift them toward pink.
- Link rim lights to the subject collection so they do not burn the set. For translucency to read, a back light must actually cross the object at the height of the material; a low or grazing one reaches nothing.
- Do each lookdev step in a new versioned folder (copy of the previous sources, interface proved by a script) so staging plugs in unchanged.
- A light volume (steam, smoke) that boils is driven by noise evolving too fast; aim for slow evolution and measure on-screen speed (optical flow on the volume rendered alone) before and after. Apply the domain object's position too: shifted object coordinates can zero the mask, and an invisible volume still costs render time.
- A material that reads as plastic or wax: diagnose in this order, one change at a time on a fixed crop next to the same crop of the reference: silhouette, thickness and scale of details, visible repetitions, contacts; then how the key strikes the surface (a flat frontal key washes it out and shifts its hue); then roughness and specular response, and only then texture and subsurface. Shader settings plateau while the first steps are wrong. Recipes by property: `references/workbench.md` §9.
- Subsurface: start from the material's real scattering (in skin, for example, red travels furthest). If thin parts (edges, drips, rims) shift hue or read as wax, first bring the scale below their real thickness, then reduce the spread between channels and carry the tint in the base colour, comparing a backlit crop with the reference.
- Do not set a colour by sampling pixels of a reference photo: a pixel includes the capture lighting and exposure, so the sampled value is shifted (often too red or too pale). Adjust by small offsets judged by eye side by side with the reference.
- A wet or oily surface reads from well-placed specular highlights, not from a clear coat over the whole object; a uniform coat reads as varnish. Match the size and sharpness of the highlights to the reference: a thin film gives sharp ones, a rough or spread film broad ones. If it stays dull with a strong coat, render each light group alone before touching the shader (`references/workbench.md` §9, "Reflections that do not show").
- A material approved in a close-up must be re-checked in every shot that shows it: a wider lens, another light balance or a staging light can turn a saturated colour pale or shift its hue. If a lighting fix leaves the before/after crop unchanged, the cause is in the material; correct it there for those shots, as a replayable script, and record the change. Any light duplicated by staging inherits the lookdev exclusions.
- Thin sheets (leaf, fabric, paper, membrane) read as plastic when thickness, stiffness and edge are uniform: vary the thickness, set a hierarchy between stiff and soft zones, make the edge irregular, then add moderate translucency visible against the light. One mesh or several pieces: follow how the real object is made.
- Fixing an excess can create the opposite defect: raising roughness and grain everywhere to remove a varnished look gives a dull, waxed one, and detail added to enrich a material can make it read as another. Restart from the most successful setting of each material, change only the faulty factor, and keep the previous version in the comparison sheet.
- A background test render must select the GPU itself (the Cycles add-on preferences and the scene device), otherwise it silently runs on the CPU. For a bench of several stills in one session, turn on persistent data.
- Judge materials without depth of field, or with a small aperture and a focal length well below the focus distance: a long lens focused very close blurs the whole frame.
- A kit of many props built in one pass comes out generic, because effort is spread evenly. Sort out in advance the ones filmed in close-up, require for each a close-up beside the reference with the test "identifiable without a caption", and plan a second pass for the weak ones on a copy of the kit file.
- The film stays rendered 3D: a generative model may supply references and textures, never repaint rendered frames.
- An effect present in the data can still be off frame, hidden or without contrast: check projection, occlusion, on-screen scale and light before adding density or particles (`references/workbench.md` §11).
- Ideas beyond the material, tested on a short clip first: simulated secondary elements during the motion (dust, chips, drops), a strong back light through translucent parts, more samples and less denoising on close-ups, and sound.
- **Making a dark subject readable:** light it with a directional source that casts shadows, linked to it if needed, not with emission added to its material. Emission fills the hollows and removes the shadows, so a solid volume reads as transparent or broken pieces. When a shape looks broken, compare with that fill switched off before searching for a geometry error (`references/workbench.md` §9, "Light recipes").
- Fur, glowing materials, brief impact clouds, dust in a light beam, porting a real-time shader and matching a set to a reference: recipes in `references/workbench.md` §9-11.

## Verification
- [ ] Bible ties palette, values, material and detail to criteria from the brief.
- [ ] Tests isolate variables and declare exposure, lighting and view transform.
- [ ] PBR/NPR chosen according to the target, not an imposed preference.
- [ ] Specific features confirmed for the actual version and engine before use.
- [ ] Sampling, aliasing, denoise, DOF and motion blur addressed according to applicability.
- [ ] Animated clips played back, or temporal status explicitly `NOT_OBSERVED`.
- [ ] Compositing and encoding invariants checked against controls.
- [ ] Handoff includes `PASS`, `REVISE`, `BLOCKED`, `NOT_OBSERVED` and evidence.
