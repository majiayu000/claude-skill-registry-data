---
name: procedural-blender-animation
description: "Use when producing 3D animation. Brief, preview, verify."
version: 2.2.0
author: Carbo, Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [3d, blender, animation, production, quality]
    related_skills: [three-d-modeling, three-d-lookdev, three-d-mise-en-scene, three-d-finishing, three-d-quality-review]
---
# 3D production: the pilot

Produce a convincing film, shot or 3D still, whatever the subject. This file gives the working order and the gates; the detail lives in the references and the craft skills. The gates guarantee no cinematic result: they make the target checkable.

**Three governing ideas.**
1. **Prove early, produce after:** the hardest part is judged at final quality before the rest is built.
2. **One component, one owner from end to end:** the shape, material and motion of an element are tuned together, not by crafts waiting for each other.
3. **Use every tool from the first hour:** generated or scanned textures, simulation, GPU, parallel agents.

## When to Use
- Creating or improving a film, a shot, an animation, an animated asset or a 3D still.
- Raising a set, a look, an effect or a motion to the level of a reference.
- Do not use to impose the assets, recipes or choices of a past project on a new one.

## Standing rules
- The current brief and references are authoritative. No earlier film is an implicit model.
- **Pure 3D:** image generation serves references and textures, never to repaint rendered frames.
- Copy every client reference into the project's `refs/` folder: an attachment is temporary.
- Preserve approved versions. Delete nothing and close no program you did not start without agreement.
- **Variant requested on the side:** work on a copy, never linked to the original (`references/delegation-and-reporting.md` § Separate variant).
- Show visuals at every stage and say whether each is a generated reference, a blockout or a render. Keep one telling image of every trial before cleaning its folder.
- Say what was actually seen: still, contact sheet or real playback. Without playback, rhythm and stability are `NOT_OBSERVED`.
- Respect the client's stop points; a request for a still authorises neither a sequence nor a test clip.
- Tool names in this suite (`terminal`, `read_file`, `vision_analyze`, sub-agent delegation) stand for your agent's equivalents (`docs/COMPATIBILITY.md` in the repository).

## Procedure

### 0. Frame the work and prove the tools (before any geometry)
Ask in one go the questions the request does not answer, each with a reversible default:
1. goal, intended effect on the viewer, format and length;
2. visual references; without any, generate a board and have it approved. A video or image "in this style" sets the look, not the subject: characters, set and story are still to be designed;
3. image generator available;
4. photoreal or stylised;
5. validation points wanted (stop points);
6. sound: none, ambience, music or voice, and who supplies it.

Defaults and consequences of each answer: `references/quality-pipeline.md` § Intake. Inspect every reference at full size and in crops before writing scene code, then turn them into observable criteria (`references/visual-quality-contract.md`, linted by `scripts/quality_contract.py`).

**Subject left open by the client:** propose three truly different concepts with a mood image each, recommend one, then wait for the choice, or decide if given a free hand (`references/delegation-and-reporting.md` § Subject left open).

**Remake of an existing film, or move to a stronger engine:** the old one is a level to beat, not a model; the gap must show at first glance. Have it judged and write the requirements of the new one before choosing the story (`references/delegation-and-reporting.md` § Remaking an existing film).

Then run `scripts/preflight.py`. It performs a small render, an encode and a mini GPU simulation. Also test, **from a sub-agent**, one image generation and two agents in parallel, then declare the result to the script. A missing tool is repaired now or gets a written fallback: discovered on the way, it costs hours.

**Gate 0:** sequence in seconds and design boards (characters, one or two key images) approved **before the first 3D shape**: modelling an unseen design means redoing it; written brief; no `FAIL` or `NOT_TESTED` without a written fallback (`--fallback`); disk space set from the film; an agent limit high enough for the components and the review.

### 1. Split into components and choose the method
List what will be seen on screen. For each component: nature, shots where it appears, largest size on screen, duration, difficulty. Mark as **hero** those that carry the film's effect or stay long in close-up: they get most of the time. The others take the simplest route that holds.

| Nature of the component | Default route |
|---|---|
| Rigid, mechanical, architecture, manufactured object | Classic Blender modelling, constraints and drivers; scanned assets when they fit |
| Character, creature | Shape, rig and surface under one owner; simulation for clothing, hair or flesh when visible |
| Set, terrain, vegetation | Free scanned assets, procedural scattering; simulation if erosion, accumulation or growth is seen up close |
| **Organic matter, or a shape born from a process** (flowing, melting, creasing, growing, tearing, crushing, eroding) | **Simulation from the first shape**, on the GPU if a compatible one is available, even for a motionless state, when the process or the irregularity it leaves is readable at the planned size and style. Otherwise scan, sculpt or scatter; simple cloth stays in the built-in solver |
| Gas, fire, liquid, destruction | Built-in solver if it is enough; otherwise custom GPU simulation |

**When to simulate.** Can the shape be described by dimensions and a few operations? Yes: classic modelling, faster and more precise. No, because it results from forces, contacts or growth: simulate it. Do not sculpt frozen an element that must move later. Methods, limits and the fallback without a compatible card: `three-d-modeling/references/workbench.md` § 9 and `references/physics-simulation.md`.

**Gate 1:** component table in the brief, with method, owner and time budget.

### 2. Unblock everyone (20 to 30 min)
- **Scene interface:** names, scale, reference frames, rest position, provisional camera, colour management.
- **Simple blockout** of each component at the right proportions (dimensions measured on the profile board), used as a stand-in.
- **Shared time, anatomy and paths** in a module of pure functions that everyone imports; test it with measurements, then on a contact sheet of the whole film, before dispatch (`references/agent-contract.md` § Control contract).
- **`film.json`:** shots, speeds, cameras, module order (format in `scripts/film_timeline.py`).

Then launch in one dispatch: one owner per hero component, one for the secondary components, global light, directing, then titles and sound if any. One agent can hold several small roles. Nobody waits for a final shape. Each role delivers a replayable `apply(scene, shot_id)` module in its own folder.

**At dispatch, start the progress capture:** the assembled scene with whatever exists, from two or three fixed framings, at regular intervals, with the blockout as the starting image. These views reveal the defects between components. Recipe: `references/delegation-and-reporting.md` § Progress capture.

**Gate 2:** the blockout assembles by script; several roles really run at the same time.

### 3. Judge each hero component within the first hour
First version **textured, lit and compared with the reference at equal size**, in the planned framing. A grey shape does not say what the texture will add or hide. Exception: a living being is judged in grey first (`three-d-modeling`). Then iterate on the most visible gap, one factor at a time, keeping the previous version on the board.

- Two passes without visible progress: change the method, not the setting.
- If the component still resists: reduce its size or time on screen and tell the client.
- When the look is approved in steps: baseline still (set alone), then integration still (subject and main props in the approved set), then motion. Freeze each approved still and its dependencies with `scripts/approval_manifest.py`.

In parallel, directing delivers **one animatic at final rhythm**, judged by a fresh agent playing the domain expert and the target audience: is the intended effect there? (`three-d-quality-review`, artistic review).

**Articulated living being (biped or quadruped):** start each sequence from golden poses with two images: the picture to reproduce, then the opposite view, which only helps to read depth (`three-d-body-animation` § 2 bis). Prove the technique on one gesture of 2 to 3 s, in consecutive frames, before the other shots (§ 3b).

**Gate 3:** animatic accepted by that non-author; each hero is recognisable without a caption and close to the reference.

### 4. Prove the film: excerpt and longest-held shot
Produce at final quality **an excerpt of about 3 s of the strongest moment** and **one image of the shot that stays longest on screen**. The excerpt proves motion and effect; the held shot shows the defects speed will not hide. For a transformation, check its midpoint first: it fails most. Each effect first passes its still proof, then a micro clip of about 3 s (`references/fx-and-simulation.md`). Critique by an agent that produced nothing, then the client's opinion if that point is planned.

Fix here, never later: a material defect repeats in every shot.

**Short film (under 15 s or three shots at most):** merge gates 3 and 4, with only a shot table, an animatic and a five-line report per role (done, files, evidence, defects, next).

**Gate 4:** GO from the critic on both, or a defect explicitly accepted by the client. If told to carry on, keep the internal check.

### 5. Extend to the film
One independent scene per shot, from the proven components. Follow `references/agent-contract.md` § Extending an excerpt into a full film. Reassemble **every** shot after the last delivery, then look at at least one final image of each: new angles, start, strong moment, end.

**Gate 5:** every scene is final and newer than its modules; no check image shows a blocking defect.

### 6. Render, edit, verify
**Before any long render:**
1. Check a few final-quality images and settle the corrections that touch every shot: a late one makes everything render again. A shot with a local fix goes last.
2. If another render occupies the card, announce it and wait; never stop it.
3. Check the remaining disk space.

Measure the time per frame on each family of shots and announce the duration. Launch a resumable render, most important shot first, at delivery resolution: a smaller render is a declared preview, never upscaled into fake HD. Then check the encoded file: frame count, full decode, contact sheet, cuts, texts, sound. Deliver the master and a light version, with the remaining defects stated plainly. Detail: `references/field-lessons.md` § Render, assemble and deliver.

**Gate 6:** the delivered media was reviewed, and the limitations are written down.

## Scripts provided
Use them as they are instead of rewriting them; usage is in each header. Declare in `film.json` (`depends`) the textures, caches and libraries the scenes read: otherwise a change in them makes nothing stale (same section of `references/field-lessons.md`).

| Script | Role |
|---|---|
| `scripts/preflight.py` | Proves GPU render, encoding, simulation, disk |
| `scripts/film_timeline.py` | Shots, continuous speeds, film frame to local time, shutter |
| `scripts/assemble_shot.py` | Assembles a shot; refuses a missing module |
| `scripts/render_frames.py` | Resumable render; refuses a draft or stale scene, redoes frames from another version |
| `scripts/gpu_lock.py` | Shares the card in order of arrival; always releases the lock; `report`: waiting time per role |
| `scripts/frame_cache.py` | Isolated animation: redoes only the frames touched |
| `scripts/encode_film.py` | Refuses missing, draft or mixed frames; encodes, verifies, makes the sheets |
| `scripts/quality_contract.py` | Lints the visual quality contract |
| `scripts/approval_manifest.py` | Hashes approved files, checks frame sequences |
| `scripts/blender_scene_audit.py` | Audits a scene before a long render or a delivery |
| `scripts/vehicle_motion_audit.py` | Checks rolling, steering and slip tracks |
| `scripts/blender_recipe_check.py` | Re-checks the cited Blender recipes on the installed version |

```bash
python scripts/gpu_lock.py run --lock gpu.lock --role ROLE --wait 3600 --timeout 600 -- blender -b shot.blend --python-exit-code 3 --python scripts/render_frames.py -- film.json frames
```

## Dividing the work
- **By component**, not by craft: an owner loads several skills (shape, material, simulation). Keep film-wide work separate: directing, global light, titles, assembly, critique.
- As many agents as independent components. A simple subject can fit in one agent, **except the critique**, always given to another.
- Global light has a single owner; a component owner asks for a lamp linked to its element.
- Give each role: exact inputs, exclusive folder, expected output, definition of done **visible at film size**, maximum number of passes, time allowed, and the order to deliver a usable version early.
- Look at the delivered images yourself before passing them on. Full contract: `references/agent-contract.md`.

## Working documents
Load only what serves the current stage.
- `templates/sequence-brief.md`: brief and delegation contract.
- `references/agent-contract.md`: ownership, interfaces, from excerpt to film.
- `references/delegation-and-reporting.md`: steering agents, progress reports, unattended production.
- `references/visual-quality-contract.md`, `templates/quality-contract.md`, `templates/quality-contract.example.json`: observable criteria, fidelity tier, asset sources, budgets, approvals.
- `references/physics-simulation.md`: when and how to simulate, GPU solvers, vapour, fire, integration.
- `references/fx-and-simulation.md`, `templates/fx-contract.md`: credible effect classes, caches, proof ladder, one contract per effect.
- `references/mechanical-motion.md`: machines, vehicles, rolling, steering, slip, periodic flows.
- `references/techniques.md`: free assets, assembled objects, Blender pitfalls.
- `references/field-lessons.md`: rework, short tests, efficiency, production pitfalls.
- `references/quality-pipeline.md`: intake defaults, gate criteria, checks on poses, motion and contacts.
- `references/acting-and-shots.md`, `references/premium-animation.md`, `references/imported-characters.md`: characters.
- `references/fx-showcase.md`: showcase effects, transformations of one material or surface into another.
- `references/suite-maintenance.md`: before changing these skills or comparing them with an outside repository.

Craft skills: `three-d-staging` (story), `three-d-mise-en-scene` (camera, cuts, rhythm), `three-d-modeling`, `three-d-character-modeling` (whole character), `three-d-face-modeling` (face), `three-d-rigging`, `three-d-motion-principles` (one sheet per motion problem), `three-d-body-animation`, `three-d-hands-contacts`, `three-d-lookdev`, `three-d-finishing`, `three-d-quality-review`.

## Pitfalls
- **One agent models for hours** while the others wait. Gate 2 exists to prevent it: check that the roles are really running.
- **A technically clean film that provokes nothing:** defect reviews do not see it. The domain expert steps in from the animatic.
- **Leaving the longest-held shot to the end:** weak materials show most there.
- **Counting on speed, blur or grain to hide a defect:** never on a held shot.
- **Reusing a scene assembled before the last delivery:** it silently keeps the old settings.
- **Waiting for every role before assembling:** each component works alone, but one hides another or transforms in the wrong order. Assemble from the first modules, even incomplete.
- **Redoing a whole series for a small fix:** redo only the frames touched (`references/field-lessons.md` § Efficiency without skipping validation).
- **Capping the means in the brief** ("no more than X % extra time", few triangles): roles then barely improve on the first trial. Give an absolute ceiling per frame and for memory, derived from the render deadline, and say where to spend.
- **Checking a material decision in Workbench or grey**, or a rhythm decision in a final render.
- Green numeric checks never excuse you from looking at the image; a beautiful still never validates motion.

## Verification
- [ ] Gates 0 to 6 passed, or the deviation written with its reason.
- [ ] Each component had a justified method and a comparison with the reference.
- [ ] Excerpt and longest-held shot judged at final quality before the rest of the film.
- [ ] Critique made by an agent that is not the author; technical audit and artistic review reported separately.
- [ ] Approved milestones still match their manifest; later stages started from copies.
- [ ] Encoded media reviewed; whatever was not seen in playback or heard is declared.
- [ ] Report: skills loaded, agents launched, stages skipped, remaining defects.
