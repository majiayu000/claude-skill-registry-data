---
name: blender-anything
description: Rebuild a real scene in Blender from a phone video, at true scale, with the camera path, lighting and exposure matched to the footage. Works for rooms, shops, streets, facades, courtyards and single objects. Use this whenever someone has a video or a set of overlapping photos of a place or thing and wants it in Blender, wants a 3D model, floor plan, digital twin or set "from this video", wants measurements taken from footage, or wants a render or CG element to line up with or be lit like a real clip, even if they never say "reconstruct" or "camera solve". Also use it to fix a Blender scene whose scale, camera match or lighting does not agree with its reference video, and whenever a LiDAR scan, point cloud, or RealityScan or Polycam model of a place comes into it.
---

# BLENDER-ANYTHING: video to Blender

Measure first, model second. Two people can model a chair by eye and both look fine; put them in the same shot as the video and both are visibly wrong. Solving the cameras first means every later question ("how wide is that desk?", "is this lamp too warm?") has an answer you can check against a frame.

The loop: **frames → marks → solve → measure → build → light → compare**, then go round again on whatever the comparison shows.

## What you need

- Python 3.10 or newer; `ffmpeg` on PATH; Blender 5 (tested on 5.3; older versions are untested). Check before starting. The Python packages are yours to install: see "Set up Python" below.
- Optional: a 3D scan of the place (phone LiDAR or photogrammetry), or RealityScan on Windows to make one from the frames.
- Scripts live in `scripts/` next to this file. `scripts/blender/` runs inside Blender.
- Build in **background Blender** (`blender -b`). It is faster, and it leaves any Blender the person has open alone. A Blender MCP server is handy for showing the result, not needed for the work.
- Keep working files in a scratch folder. Only the .blend, the renders, the evidence table and `.venv` belong in the person's folder.

## Set up Python

Do this before anything else, and do not ask the person to do it. The packages go in `.venv` in their project folder, never in their system or user Python.

If `.venv` is already there, reuse it and skip the first line: making it again can wipe it. With `uv`:

```
uv venv --python ">=3.10" .venv
uv pip install --python .venv "numpy>=1.24" "scipy>=1.10" "pillow>=10"
```

Keep `--python .venv` on the install, or `uv` may pick another active environment. Without `uv` (the first `python` may be `python3` or `py`):

```
python -m venv .venv
.venv/bin/python -m pip install "numpy>=1.24" "scipy>=1.10" "pillow>=10"
```

**On Windows, write `.venv/Scripts/python` wherever this skill says `.venv/bin/python`.** Run every script that way, from the project folder, with the full path to `scripts/`. There is nothing to activate. Scripts run with `blender -b -P` use Blender's own Python and need none of this.

If it fails, fix the environment or tell the person what is missing. Do not fall back to a plain `pip install`, `--user` or `--break-system-packages`.

## 1. Look before planning

```
.venv/bin/python scripts/frames.py extract clip.mp4 work/frames --fps 4
.venv/bin/python scripts/frames.py sheet work/frames work/sheet.jpg
```

View the sheets, then single frames at full size. Work out:

- **When it was filmed.** `extract` prints the UTC time; convert it. A clip from 4:47 in the morning has no sun in it, however bright it looks.
- **What lights it.** Follow shadows back to their source. Often one lamp does nearly everything.
- **The surfaces**, as a plan: ground, walls, facades, roofs. Rough sizes are fine. Do not assume right angles.
- **Something of known size**: tiles, bricks, paving, a door (about 2.0 to 2.1 m), a car, an A4 sheet.
- **A 3D scan.** If the person has a LiDAR or photogrammetry scan, or a LiDAR phone to make one, use it: see "With a 3D scan" below.
- **Any second source**: a floor plan, a satellite view, or a screenshot of a robot vacuum's map. Ask for one if the place is a home. Use it to check the solve, not to replace it, and work out its scale rather than trusting it. A vacuum map is drawn in square cells, often 5 cm: count pixels per cell to get its scale, and read a wall's angle from its staircase (one cell across for every three along is 18.4°). The outline is where the robot could drive, so furniture against a wall looks like wall.

If the scene is mostly foliage, terrain, water or crowds, say early that this method fits badly: it needs corners and flat surfaces. Photogrammetry or Gaussian splatting suits those better.

## 2. Mark points

```
.venv/bin/python scripts/frames.py grid work/frames work/g.jpg 12 40
```

Choose 20 to 40 sharp frames that overlap. Read pixel positions of small, unmistakable things (corners, screws, sockets, the end of a rod) off the gridded frames, and write them into `scene.json`. **Read `references/scene-config.md` for the format and what makes a good mark.**

Aim for 8 to 15 marks in every frame, and for each thing to appear in several frames filmed from different spots. This step decides how good everything after it can be; an extra twenty minutes here saves hours later.

## 3. Solve

```
.venv/bin/python scripts/solve_scene.py work/scene.json work/solution.json
```

Read the report rather than just the file:

- **Median miss** of 1 to 3 px is good. Above about 5, look at the "worst marks" list: usually one mark names the wrong thing.
- **"not solved"** frames share too little with the rest. Mark more shared points or drop them. Do not place them by eye.
- **"SCALE IS A GUESS"** means nothing in the config has a real size. Fix it, or tell the person sizes are relative.
- Every point has a standard error in `stderr`. Use it: a desk that is 1.40 m ± 2 cm and one that is 1.40 m ± 30 cm are different facts.

Check scale with `scripts/flatten.py`, which shows the ground from straight above: if the tiles come out at 560 mm instead of 600, everything is 7% small. When two ways of counting tiles both fit, use a second size to decide.

## With a 3D scan

Read `references/scans.md` first. In short:

```
.venv/bin/python scripts/scan.py prepare scan.ply work/scan                    # then look at work/scan/plan.png
.venv/bin/python scripts/scan.py align work/scan work/solution.json            # after solving: where do they disagree?
```

- **Check** every solve against the scan. A gap marked `<-- check` is something to look into on the frames, not something to average away.
- **Size**: only when the video has nothing of known size, `scan.py feed` passes the scan's distances into a second solve. A tape measure beats a scan. A photogrammetry scan has no size until one distance is measured.
- **Cameras**: `realityscan.py` and `scan.py cameras` can replace marking and solving. Prove it by laying renders over frames, and fall back to marks if many frames are missing or the mesh is poor.
- Say which numbers came from the scan, and do not quote it as more exact than it is (a few centimetres).

## 4. Measure the rest

Use `scripts/measure.py` for anything you did not mark: `tri` for things seen from two places, `on` for things on a solved surface, `at_height` for things at a known height, `sun` for daylight direction. Believe its WEAK DEPTH warning.

## 5. Build

Write one Python scene script on top of `scripts/blender/kit.py` and re-run it from scratch each time. `examples/rebuild_example.py` in the repository shows the shape. Start with surfaces and large objects, render, and compare before adding detail.

Tag each object with how you know it:

```python
evidence(obj, 'measured', 'four corners solved', 0.02)
evidence(obj, 'estimated', 'one view, depth from typical size')
evidence(obj, 'guessed', 'behind the curtain, never filmed')
write_evidence('scene-evidence.md')
```

`measured` means the solver or a real triangulation placed it, not that it looks right. This table is what lets the person trust the model, so be strict with it.

**Read `references/light-and-materials.md`** before doing materials, cloth or lamps; it covers what reads as real and what does not.

## 6. Match light and colour

Colour only means something once exposure is handled, because a phone changes exposure constantly.

```
blender -b work/scene.blend -P scripts/blender/render_views.py -- work/raw --scale 0.25 --samples 64 --raw
.venv/bin/python scripts/fit_look.py work/raw work/frames work/look.json
.venv/bin/python scripts/compare.py colour work/renders work/frames work/patches.json
```

`fit_look.py` finds the phone's exposure for each frame and its lens haze. Pass `look.json` to `add_cameras` and `add_haze`. The exposures should behave like a phone: down when a lamp is in shot, up when looking away. If they jump about, the lights are wrong, not the exposure.

`compare.py colour` then gives hue ratios per surface. Correct the light's colour first, using the ceiling or something white, and the materials second.

## 7. Compare, honestly

```
blender -b work/scene.blend -P scripts/blender/render_views.py -- work/renders --frames 4,13,67
.venv/bin/python scripts/compare.py sheet work/renders work/frames work/compare.jpg 4 13 67
```

Look at the sheet at full size and list what is still wrong before deciding you are done. Change one group of things per round, and when a change makes something worse, say so and go back.

Finish with: the .blend, an overview render, the comparison sheet and the evidence table. In the summary give the main sizes with their errors, how scale was set, and what is estimated or guessed. Never describe a guess as a measurement.

## Working with someone's files and home

- **Their edits come first.** Before replacing a .blend, run `scripts/blender/snapshot.py` on their file and on your last version, diff them, and carry their changes over. Keep a copy of theirs. If Blender is open with unsaved changes, check what they are before loading anything.
- **A video of a home shows more than furniture.** Leave people out. Replace readable screens, letters, photos and number plates with neutral stand-ins, and use original designs where the footage shows someone else's characters or artwork. Do not upload or publish the footage or renders unless asked.
