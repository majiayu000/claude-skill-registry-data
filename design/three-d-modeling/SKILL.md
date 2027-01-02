---
name: three-d-modeling
description: "Use when building 3D meshes for a defined use."
version: 0.6.0
author: Carbo, Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [3d, modeling, mesh, topology, assets]
    related_skills: []
---
# 3D Modeling: Form and Source Mesh

Build forms suited to the brief and to their actual use.
The pilot remains `procedural-blender-animation`; modeling owns the source mesh.
Do not take ownership of the rig, the acting or camera choices. When the pilot assigns a component end to end, its owner also loads `three-d-lookdev` and the physics sheet (`procedural-blender-animation/references/physics-simulation.md`).

## When to Use
- Design or rework an asset's proportions and silhouette.
- Choose a topology based on deformation, camera proximity and delivery mode.
- Prepare normals, UVs, material groups and useful complexity variants.
- Do not use to animate the body or rebuild a rig without a separate mandate.

## Prerequisites
- Read the brief, scale, uses, expected views, budget and export constraints.
- Inventory assets, versions, units, provenance and reuse rights.
- Discover the software and capabilities actually present, with no invented dependency.
- Read the pilot and its [shared contract](../procedural-blender-animation/references/agent-contract.md).
- Report a missing contract to the pilot before any shared write.
- Define a single writer per file, especially for the source mesh.
- Have the project define the owners of the rig, pose tests and animation.
- Load `references/workbench.md` and prepare `templates/handoff.md`.
- **Choose the method before the first shape** (`references/workbench.md` §9): classic modeling for what dimensions can describe; GPU simulation for organic matter and shapes born from a process.
- **Deliver early, then judge with the material**: a blockout with the right proportions first, to unblock the other roles, then a first textured and lit version beside the reference. Do not refine the grey shape of an object, a set or a material; textures show which details deserve geometry.
- **Exception: creature, humanoid, hand, face.** Grey and anatomy first, color and accessories last: color hides form defects. Load `references/measured-cage.md` (agreement of the views, simple cage fitted to the dimensions, checks) with `scripts/sheet_measure.py` and `scripts/cage_kit.py`.
- **If there is no turnaround or clear character sheets, produce and settle them before any form**: `references/reference-sheets.md` (casting when the character is to be invented, image pack anchored on a hero image, straight views and part map to model from, recurring defects to check; also mechanisms, places, materials and subjects that transform) and `templates/gen_reference_pack.sh`. A style reference is not a character sheet: it does not say what this character looks like.
- If the brief requires an exact likeness to a reference: load `references/likeness-matching.md` (projected 2D landmarks for interior relief, per-zone construction method, inherited constraints to release, image-to-3D route).
- For a furry animal or a furred character (body, hair direction and length, coat, eyes, ears), or to give a realistic coat to a character already animated: load `references/furred-animals.md` (§7 for the second case). Decide before the first form whether it will be animated: a body sculpted directly in a pose has no skeleton and only serves a still image.
- Complete stylized character: `three-d-character-modeling` sets the order from casting to handoff, `three-d-face-modeling` covers the face.
- For sets, architecture, dressing, vegetation and hard-surface vehicles: load `references/environments-and-props.md` and the project's quality contract (`procedural-blender-animation/references/visual-quality-contract.md`).

## Inputs and Outputs
- Inputs: form intent, authorized references, envelope and expected ranges of motion.
- Outputs: versioned source mesh, inventory, tests and usage limits.
- Separate mandatory requirements from options: UVs or LODs are not universally required.
- Record local criteria for proportions, deformation and budget before finishing.

## Blocking stages
A written rule can be skipped without anyone noticing; a script that refuses cannot. Use a plan whenever later stages are built on earlier ones. The approver is set in the plan (`approver`): the person who decides on the project, or a critic who is not the author.
1. **Before the first shape**: `python stage_gate.py init` with `templates/stages-creature.json` or `templates/stages-object.json`. Adapt the stages to the project at that point; afterwards, changing the plan goes through `replan`.
2. **First line of every stage script**: `stage_gate.require('expressions')`, or start the command through `run`. No version of the script without that line.
3. **End of a stage**: put the images and measurements that are shown in `stages/<stage>/`, then `done`, with `--not-checked` for whatever was not verified.
4. **Approval**: `approve` with the evidence the tool asks for: `--quote` with the approver's exact words, or the critic's written report. It must concern **this** stage and **these** files, which the tool cannot check. If a file changes, the approval falls, even when the retouch improves the measurements: look at the new version in every view before approving it again. Plan created in the middle of a project: judge the current state, do not carry earlier approvals over.
5. **A stage with `"measure"`** (poses: `templates/stages-animation.json`) is refused until its measuring command has run through `measure` on the current files. Gaps that remain are written with `--gaps`, cause included; two pictures side by side are not a measure, and neither is a cause nobody measured ("its proportions").
6. **Skipping a stage** stays possible, with a recorded reason and agreement. Changing the goal of a stage ("just a technical test") is a skip. A form skipped now and changed later means redoing everything built on it.
7. **State of the plan**: `report` lists what is done, skipped and not verified.
8. **When the stage changes**, an agent who modeled nothing compares the plan, the evidence and the conversation. The tool prevents neither a script written on the side nor an invented quote; this check finds them.

## When the reference does not fit the model
A generated sheet is never exact: skull, eye spacing or muzzle change from one image to the next. Once the base form is approved, **the form is the authority**; later sheets (expressions, poses, details) give the intent, not the dimensions.
1. Separate what the sheet **means** (high brow, arched mouth, heavy eyelid, visible teeth) from what it **draws by accident** (rounder skull, wider eyes, moved ear).
2. Carry the intent into the proportions of the model, as ratios of its own face: brow lift in eye heights, mouth opening in muzzle widths, corner placed relative to the eye. No copied pixels.
3. **Invent logically** what the sheet does not show, or shows badly: depth, hidden side, lip thickness, where an eyelid starts. Start from the construction of the model and from anatomy, and take the simplest answer that works from every angle.
4. Never deform the base to look more like a secondary sheet. If the intent is impossible with this base, say so and offer the closest adaptation.
5. Judge the reading: same emotion, same strength, same character, next to the sheet. The measured gap is only an alert from here on.
6. Write each intended gap and each invention in one line, so that nobody "fixes" them later.

Measured fidelity remains the rule for the sheet that **defines** the base form, or when the brief asks for an exact likeness.

## Procedure

### 1. Define the asset's use
Identify deformation or rigidity, visible silhouette, viewing distance and interactions.
Note fabrication or engine constraints only when they apply.
Define units, dimensions, transforms and origin conventions according to the project.
**Output:** asset sheet and use/requirement/test matrix.
**Gate:** every essential constraint has a test and an owner.

### 2. Build a proportion blockout
Work the main masses and measurable ratios before small details.
Compare the silhouette from the relevant views, including risky angles.
Preserve the space needed for expected contacts, joints and interactions.
Evaluate at delivery scale and size, not only in a close-up view.
**Output:** simple blockout with comparable captures and relevant dimensions.
**Gate:** proportions and silhouette meet the brief's explicit criteria.

### 3. Test extreme uses early
List critical ranges of motion and contacts with the rig/animation owner.
Provide the blockout; obtain agreed test poses or setups.
Observe pinching, stretching, interpenetration and silhouette loss at the extremes and in between.
An authorized test deformation is not taking ownership of the rig.
**Output:** a series of identified tests and assigned correction requests.
**Gate:** required capabilities demonstrated, or blocking limits escalated.

### 4. Choose the surface strategy
Distinguish rigid, soft and mixed surfaces according to use.
Allocate density to curvature, deformation and details that are actually visible.
Choose direct modeling, sculpting, procedural operations or retopology as needed.
Scripted construction is not an obligation to build from primitives: compare an authorized detailed asset with a new build by silhouette, camera distance, provenance and integration cost. Bound the library search; if nothing fits, build to the same detail scales. Never accept a poor proxy as the final model of a main prop.
Do not impose a full retopology or quads everywhere.
**Output:** intermediate mesh and justification of the structural zones.
**Gate:** the topology supports the intended use and downstream operations.

### 5. Stabilize geometry and normals
Look for unintended faces, duplicates, holes, self-intersections and inconsistent normals.
Distinguish real defects from intentional openings; being watertight is not an absolute.
Check hard/soft edges, faceting, smoothing and behavior under neutral lighting.
Test non-destructive operations in the order actually delivered.
**Output:** source mesh clean for its use, with documented exceptions.
**Gate:** no observed defect compromises the required render, deformation or export.

### 6. Prepare downstream interfaces
UVs the material needs exist from the first textured version; finalize them here if texturing or delivery depends on them, and declare intentional overlaps.
Check stretching, relative density and seams in the relevant views and deformations.
Name stable material groups without deciding shading on lookdev's behalf.
Produce LODs or variants only if the budget or delivery requires them.
Preserve scale, landmarks and the rig interface; negotiate any breaking change.
**Output:** required UVs/groups/variants and updated interface contract.
**Gate:** every consumer has the data and limits that concern it.

### 7. Qualify and hand off
Measure cost with the project's metric, distinguishing source and evaluated geometry.
Re-run the tests affected by changes and examine the actual result.
If an export is requested, re-import it into the available target consumer.
Without a consumer, declare compatibility as not observed, not guaranteed.
**Output:** source, optional export, inventory and handoff with evidence.
**Gate:** criteria satisfied, or defects/missing checks given an explicit status.

## Tools and Evidence
- Discover with `search_files`, read documents with `read_file`.
- Use the tools actually available to inspect and create assets.
- Examine images with `vision_analyze` when needed; do not invent a review.
- Keep views, test lighting conditions, versions and measurements in the project.
- A face count proves neither a correct silhouette nor an acceptable deformation.
- No machine path, legacy asset or particular construction is required by this method.

## Pitfalls
- Adding detail before proportions raises the cost of a simple correction.
- A mesh that is clean at rest can fail at the extremes or between two poses.
- Fixed normals do not repair an inadequate silhouette.
- Before scattering hair, grass or scales on a mesh generated by script, measure the share of normals that point out of the volume: inverted ones grow the elements inwards without any error.
- A full retopology can be unnecessary for a rigid asset or a still output.
- A simplified variant must be judged in its use, not just by its reduction ratio.
- **Adjusting again a defect that resisted two attempts**: open the simple mesh as a wireframe, flipped faces in red. The cause is almost always there, not in the setting.
- **Quoting a mean gap without the worst one and the list of what is not measured**: a visible defect disappears in it.
- **Judging a form on front and side only**: check top, underside and back.
- A successful outline overlay does not prove a face's likeness: interior relief (eye sockets, brow, nose or snout) only shows up with projected landmarks or compared crops.
- Facial features built as rigid pieces placed on the head stick out of the face; carve or sculpt them into the head volume.
- A facade or prop made of one bevelled box with a busy texture reads as a greybox: openings, reveals, trims and contact shadows must exist in geometry where the camera resolves them (check with a clay render).
- Low-poly is a style or a labelled proxy, never the silent default of a high-fidelity order.
- A boolean or generator re-evaluated on every frame makes animation slow and can change between frames: bake it before motion and compare geometry counts and bounds before and after.
- A perfectly regular shape reads as CG at once (perfect circles, identical copies, uniform thickness). Break perfection where the camera resolves it: irregular contours, varying thickness, asymmetry, distinct variants of a repeated piece, real relief (lumps, crevices, cells) rather than bump alone.
- A melting, sagging or draped material (molten layer, sheet, cloth at rest) is simulated from the first shape (`references/workbench.md` §9) or, failing that, built as one continuous mesh: drips and edges are grown from the same grid, then thickened. Pieces stuck on top of a base sheet read as patched.
- Drape a surface on its support by ray casting with a small minimum clearance, otherwise the support's relief pierces it.
- Never put Subdivision Surface on a surface of revolution that converges to a high-valence pole: evaluation can take minutes per object and the render looks frozen. Raise the revolution resolution instead; find the culprit by timing evaluation object by object on the depsgraph.
- **Check for unintended readings before freezing**: show each organic shape (run, fold, folded part) alone, in silhouette, from the planned angles and while parts separate, to a fresh observer who is only asked "what do you see?". Its author no longer sees the limb or the body it suggests, and fixing it after integration means redoing physics, renders and review.
- Distinct stacked elements are separate objects that really rest on their support, neither through it nor floating (`procedural-blender-animation/references/physics-simulation.md`).
- Animated body made of repeated units (voxels, bricks, plates): sculpt each rigid part as one form, then cut it (`references/workbench.md` §10).
- Scripted Blender traps (empty material slot after a boolean, curve radius, bevel profile axes, brushed metal tangent): `references/workbench.md` §10.

## Verification
- [ ] Use, dimensions, rights and reuse constraints are recorded.
- [ ] Proportions and silhouette have comparable views and local criteria.
- [ ] Gaps measured by the same tool on sheet and model; worst gap and unmeasured values written down.
- [ ] Blockout and extreme uses tested, otherwise explicit observation status.
- [ ] Topology, hard/soft edges and normals suit the expected zones and deformations.
- [ ] UVs, groups and LODs justified or exclusions reasoned, with no universal obligation.
- [ ] Budgets measured with declared metrics and conditions.
- [ ] Source mesh delivered without overwriting the rig or acting; interface breaks reported.
- [ ] Handoff separates `PASS`, `REVISE`, `BLOCKED` and `NOT_OBSERVED` with evidence.
