---
name: stage3d-action-blocking
description: Block a chase, feint or near miss with actors and camera pins in OpenTV Stage 3D, then carry each captured pose into a separate 2D action panel. Use when screen direction, occlusion or depth must survive a redraw.
---

# Stage 3D to action panels · 从三维走位到二维动作分镜

Use the stage to answer one visual question per cut. For a near miss, can the viewer see daylight between the reaching hand and the other actor? For a chase, which side of the doorway does the runner leave?

**Boundary** — `canvas-confirm`. Local blocking and draft setup use no generation credits. For a plan request, return the marks and prompts without writing to the canvas. Respect approvals for running the external Sculta tool. Leave the panels unrun and quote any proposed generation separately.

## Establish the axis

1. Read the project and canvas IDs with `opentv_get_canvas`. Identify the characters, direction of travel, delivery ratio and a fixed landmark. Use the requested stage. If the canvas has an unrelated stage, use a separate rehearsal canvas with `opentv_create_canvas` when authorized. Omitting `nodeId` in `opentv_stage_update` can reuse the first stage.
2. Reuse the selected set's GLB. For a new set, call `opentv_build_3d_sculta` with the source or preset and a top view. Pass the returned `glbAsset.relativePath` as `glbRelativePath` to `opentv_stage_update`. A top view from `opentv_render_3d_views` shows the mesh alone. Actors and saved cameras live on the stage node.
3. Sculta is Z-up. Stage 3D centres the model horizontally, grounds its lowest point and uses Y for height. Measure the walkable surface above that base. Put both cameras on the same side of the line between actors. Pick a landmark that stays visible in both crops. If a reversal is intentional, plan a visible crossing or a neutral view along the axis.

## Rehearse a near miss

Try `interior-stage-room` in metres on a fresh canvas. The floor is 0.16 m thick. The sofa stays on the left, the lamp on the right. Use 16:9 for this example. For a portrait panel, switch the camera gate in 3D Director and check both silhouettes again.

| Beat | Cyan A · 1.78 m | Red B · 1.70 m | Camera position → target · vertical FOV |
| --- | --- | --- | --- |
| Wide · establish | `[-1.25, 0.16, 1.45]` | `[1.25, 0.16, 1.45]` | `[0, 1.35, 6.15]` → `[0, 1.03, 1.35]` · 35° |
| Slip · change depth | `[-0.46, 0.16, 1.45]` | `[0.68, 0.16, 0.72]` | `[0.35, 1.20, 4.55]` → `[0.10, 1.06, 1.20]` · 39° |

- On the new stage, supply both `cameras` with distinct IDs, labels, positions, targets and `fov`. Give each actor a stable ID, label, colour, position, height and `rotationY` in radians. A faces +X at 0, B faces −X at 3.142. Set `activeCameraId` to Wide. **Capture Wide before moving anyone.** A camera pin alone does not save the actor marks.
- For Slip, move A right and move B away from the lens. Use Action for A and Crouch for B in the actor inspector. Keep the hand short of B's silhouette. If the hand overlaps the face, adjust the depth or the camera and check the image again.
- For programmatic posing, read the stage with `opentv_get_node`. Copy the full `node.data.stage3d`, change the two positions, `activeCameraId` and actor `posePreset` values (`action`, `crouch`). Submit that copy as `data.stage3d` in `opentv_update_node` with the returned `canvasRevision` as `expectedRevision`. Preserve existing snapshots, props, camera pins and other actors. Re-read on conflict. The narrower `opentv_stage_update` actor list replaces the list and does not accept joint poses.

## Pin each panel to its own capture

1. In 3D Director, select the intended camera in Camera mode, wait for the view to settle and use **Capture → Canvas** (截取当前视角 → 画布). With MCP alone, hand off this UI step and report which views still need captures. An isometric preview cannot verify actor placement.
2. Re-read the canvas. Match the new `stage3d.snapshots` entry by `cameraId` and capture time, then find the completed image node whose output `relativePath` matches its `assetPath`. Verify the actor order, negative space and ground contact. Save the beat, camera ID and path together. The stage's own output changes on the next capture.
3. For an editable redraw, use `opentv_add_node` with `type: "image"`, `mode: "image-to-image"` and the target aspect ratio. Copy that capture's image asset object into `data.inputAssets` as a one-element array. Leave the draft independent of the live stage. Keep the original snapshot intact. On a retry, check for an existing draft with that path first.
4. With `opentv_validate_canvas`, scope `nodeIds` to the new panels. Check model availability through `opentv_list_models` before quoting a redraw. A structural check with `checkModels: false` only verifies the setup. If no compatible image editor is available, deliver the marked captures and prompts.

**Slip redraw prompt** — Keep the lens height, window edges and foot positions from this frame. Ink the cyan lead on the left reaching right. The red runner dips away in depth on the right. Leave a sliver of background between hand and face. Draw the jacket trailing the turn. Remove the rig markers and floor grid. Keep the lamp on the right.

Hand off the two captures and their draft IDs, the intended motion across the cut and any unresolved occlusion. When a panel fails the silhouette check, fix that beat on the stage before spending on a redraw.
