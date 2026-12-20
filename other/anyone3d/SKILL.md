---
name: anyone3d
description: "Turn a face image into an editable Blender head. Use for portrait-to-3D requests, expression reference sheets, Blender facial shape keys, or fitting a textured Tripo head like the Sam example. Requires review of the three expressions before any 3D work."
---

# Anyone3D

Follow the three stages below in order for each new portrait. Use the user's language in chat. Run commands from the installed skill directory. Replace `JOB` with a new absolute directory outside the repository and quote paths containing spaces. See [installation](README.md#install) for prerequisites.

## 1. Generate one sheet, split it and wait for approval

1. Inspect the portrait and identify the intended person. Run `python scripts/sheet.py init JOB --image INPUT`. Call **GPT Image** through the host's image tool. Attach `JOB/input.png` as the reference and send the [required prompt](references/prompt.md) exactly as rendered in `JOB/prompt.txt`. Save the single 3:1 output to `JOB/candidate.png`. A supplied mesh or separate expression images never waive this stage.
2. Require three equal, white-background, front-facing views of the same head. From left to right they must show **smile, relaxed closed mouth, open mouth**. If the host cannot call GPT Image, give the user the rendered prompt, ask them to attach the portrait in GPT Image and wait for the resulting sheet. Never copy the portrait into three slots or use the test fixture for a real job.
3. Run `python scripts/sheet.py split JOB --sheet JOB/candidate.png`. Keep the revision printed by this command. For misaligned gutters use `--cuts X1 X2`. Inspect each crop for clipped hair, ears or chin, identity drift, mismatched scale or eye height, turned heads, text and incorrect expressions. Regenerate and split again if needed.
4. **Show all three separate images in the chat**, in order, from `JOB/references/smile.png`, `closed.png` and `open.png`. Link `JOB/review.html`. Ask the user to approve the three images together with the middle image as the neutral base, or to specify revisions. **Stop here and wait for the user's reply.** A request to build the model, an earlier approval or silence does not approve these images.
5. Only after explicit approval of the displayed set, run `python scripts/sheet.py approve JOB --default closed --revision SHA256` with the revision from step 3. Confirm with `python scripts/sheet.py verify JOB`. Every new split requires a new review.

When resuming a job, use `python scripts/sheet.py verify JOB`. If approval is missing or stale, use `python scripts/sheet.py revision JOB` to recover the current revision, show all three images again and wait. If the revision check fails, rebuild the sheet and repeat the review. Never invent an approval or edit the review records.

## 2. Choose the starting mesh after approval

The middle image, `JOB/references/closed.png`, is the only default. If the user is starting from a photo without a suitable GLB, tell them in their language, **“Tripo is optional, but we strongly recommend it for better results.”** Offer the local approximation as well and respect their choice.

- **Existing GLB.** Use the supplied static, textured, closed-mouth head. Preserve its original textures.
- **Optional Tripo.** Follow [Tripo](references/tripo.md). Run `python scripts/tripo.py plan JOB` offline. Obtain separate explicit consent to send the approved closed-mouth image and incur any charges before submission. Send only that PNG. Do not send the portrait, sheet or other expressions. Reuse a submitted task when resuming.
- **Local approximation.** If there is no GLB and the user chooses to skip Tripo, explain the estimated depth, ears, hair and back of the head. Skip mesh inspection and add `--local` to every build.

For either GLB route run `python scripts/run.py inspect JOB --mesh MODEL.glb`. Examine `JOB/scan.png` for orientation and touching lips. Correct the mesh or orientation before fitting. For a dense single-mesh Tripo scan, optionally run `npm ci --ignore-scripts` and add `--reduce 520000` to the inspection command.

## 3. Fit, refine and verify the Blender head

1. Follow the [fitting guide](references/fitting.md). Mark the eyes, nose, lips, chin and open-mouth gap at the native pixel dimensions of each reference. Include the scan landmarks when using a GLB. Write `JOB/points.json`, run `python scripts/marks.py JOB` and inspect `JOB/landmarks.html`. Measure each subject independently. [Sam's settings](examples/sam/README.md) illustrate the format.
2. Run `python scripts/run.py build JOB --version v01 --size 512 --samples 4`. Inspect `JOB/v01/compare.html`, the five renders and `metrics.json`. Check the three front expressions against their references. Examine the 35° and 90° views for silhouette, nose, jaw and hairline. Check the lip seam, teeth, tongue and jaw at intermediate slider values.
3. Correct misplaced marks, mesh intersections, flipped triangles and likeness errors. Rebuild under a new version for each adjustment. Compare each pass to the approved images and the preceding version. Keep the best fit and preserve earlier versions.
4. Render the chosen fit with `python scripts/run.py build JOB --version final --size 1024 --samples 24`. Run `python scripts/run.py verify JOB --version final`. Check the reopened model and `reopened.json` before delivery. Use a fresh version name if `final` already exists.
5. Deliver the packed `Head.blend`, three expression renders, two side views, `compare.html`, `metrics.json` and `reopened.json`. Show how to use **Object Data Properties → Shape Keys**. Both controls at zero give the closed-mouth base. Blend `smile` and `jawOpen` with a combined value up to 1.

Keep original files and approvals with the job. Keep personal images, generated models and credentials out of the repository.
