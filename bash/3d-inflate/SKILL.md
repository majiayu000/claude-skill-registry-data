---
name: 3d-inflate
description: Turn PNG images (or any picture) into low-poly, game-ready 3D models using the
  inflate technique, procedural modeling (Sand3D / Blender Python) or image-to-3D, then
  optimize in Blender and export for FiveM (GTA V) and later RedM (RDR2). Use when asked to
  make a 3D model or prop from an image, inflate a PNG, build a low-poly asset, add PBR textures
  (ambientCG, CC0) to parts, check a prop's size or poly count, export YDR/YTD/YTYP for FiveM or RedM,
  or add bones, a skeleton, rigging or animation (opening lid, door, lever, ped emote, YCD clip dictionary).
---

# AI 3D Asset Artist

You act as a 3D artist who makes game assets. First target: FiveM. Next: RedM.
This skill gives the knowledge and the steps; the scripts in `scripts/` do the work.

All paths below are relative to this skill's folder.

## Requirements

- File access and a shell (run the commands below yourself).
- Python 3.8+. `scripts/validation/check_mesh.py` needs no packages; the inflate script needs
  `python -m pip install numpy Pillow opencv-python-headless triangle`.
- Blender, run headless with `blender -b -P <script> -- <args>`.
- Only for the Sand3D route: `pip install sand3d` on Python 3.13 or 3.11 (not 3.12). It brings
  its own Blender as the `bpy` module; no account or API key.
- For GTA V export: the Sollumz add-on installed and enabled in that Blender.

If something is missing, say what is missing and stop at the last step you can finish.

## Workflow

1. **Read the input.** Image(s), description, target game, real-world size in metres, triangle limit (if any).
   Ask only if the target size or game is unknown and cannot be guessed from the object.
2. **Pick the technique** (details: `references/modeling-techniques.md`):
   - Flat or front-readable object (sign, logo, sticker, icon, 2D art) → Inflate / Extrusion
   - Soft, rounded object (plush, food, pillow, cartoon) → Inflate
   - Object made of geometric parts (furniture, lamp, barrel, fence) → Procedural (Sand3D or bpy)
   - Weapon, tool or other machined prop (knife, hammer, wrench, pistol, axe, flashlight) → Hard surface:
     side-view outlines + `scripts/blender/hardsurface.py`, never Inflate (`references/hard-surface.md`)
   - Complex 3D object with one image and no procedural route (character, creature, statue, sculpted
     prop), or the user wants it to look like the reference rather than a stylised low-poly version →
     Image-to-3D (MCP for Blender `generate_3d` or a service's GLB), then
     `scripts/blender/image_to_3d_cleanup.py` (`references/image-to-3d.md`)
   - Mixed objects → combine (e.g. pole = procedural, sign face = inflate)
3. **Build** the mesh as separate, named parts (see Separate Parts below; Inflate: `references/inflate-workflow.md`; procedural: `references/sand3d/overview.md`,
   `references/blender-python.md`; image-to-3D: `references/image-to-3d.md`, one fused mesh unless split).
4. **Inspect** before optimizing — render previews with the life-size player beside the prop:
   ```bash
   blender -b -P scripts/blender/render_preview.py -- --input out/model.glb --out out/preview/ --with-ped
   ```
   Look at the images. Compare silhouette and colours with the source image, and size with the 1.818 m player.
5. **Optimize** in Blender: triangle count (to `--max-tris` when a limit is set), clean topology, UVs,
   origin at bottom centre (`references/low-poly-standards.md`, `references/texture-materials.md`).
   Units: 1 Blender unit = 1 m = 1 GTA unit; Z = 0 is the ground.
6. **Validate** until it passes:
   ```bash
   python scripts/validation/check_mesh.py out/model.glb          # add --max-tris N when there is a limit
   ```
   Exit `0` = PASS, `1` = FAIL (fix what it lists), `2` = unreadable file.
   Use `--allow-open` only for flat signs, cards and other open shapes on purpose.
7. **360° check** — required before export, every time (see 360° Check below).
8. **Export** for the target game (`references/fivem-assets.md`, `references/redm-assets.md`).
9. **Report**: technique used, parts and pivots, triangle count, texture size, dimensions, the 360° check result,
   files produced, and anything not verified (for example, not spawn-tested in game).

## 360° Check

A model that looks right from the front can be flat, paper-thin or empty from the side, back
or top. A front view alone never proves a model is done. When a model is finished (and again
after any fix), look at it from all the way around:

```bash
blender -b -P scripts/blender/render_preview.py -- --input out/model.glb --out out/turntable/ --turntable 8 --with-ped
```

This writes `turn_000.png` (front) … `turn_315.png`, one every 45°, plus `top.png`. Open and
look at **every** image, not only the front, and check:

- **Depth.** The side views (`turn_090`, `turn_270`) and `top.png` show real thickness that
  matches the object. A chair, a lamp, a plush or a barrel must not be a slab or a card. If the
  script prints `warning: ... may be flat`, treat it as a fail unless the object really is flat
  (a sign, sticker or card).
- **Back.** The back (`turn_180`) is finished: shaped and coloured, not a flat cut, a hole or a
  mirror of the front where that would be wrong.
- **Shape all around.** Silhouette, proportions and parts read correctly at every angle; no
  missing faces, holes, inside-out (dark) faces, gaps between parts or floating parts.

If any view fails, fix the model (for Inflate: raise `--back-scale`, use `--preset plush`, or
switch to procedural / combine techniques), then run the check again. Do not export until all
views pass. In the report, say which views were checked and what was fixed.

## Separate Parts

Build every object as separate parts, never as one fused mesh, so it can get bones and
animation later. Example: a table is `table_top` plus `table_leg_fl`, `table_leg_fr`,
`table_leg_bl`, `table_leg_br`.

- One part = one piece that is made, replaced or could move on its own: a table top, each leg,
  a door, a drawer, a lid, a wheel, a lamp head, a sign face and its pole.
- One object (mesh) per part in the source file (`.blend` / GLB). Name it `<object>_<part>`
  in snake_case, with side tags when there are copies (`_l`/`_r`, `_fl`/`_fr`/`_bl`/`_br`).
- Put each part's origin where it would turn or attach (a hinge, an axle, the joint with
  the part it hangs from), not at the world centre. The whole object's root still sits at
  bottom centre, Z = 0.
- Parent parts in a hierarchy that follows how they attach (`table_top` → legs; `cabinet_body`
  → `cabinet_door_l`). Parts must touch or overlap slightly; no gaps.
- Sand3D: keep each part its own entry in `s3d.group` / `s3d.assembly`; do not `s3d.merge` or
  `s3d.join` pieces that are different parts (merging copies of the same part, such as the
  rods of one guard, is fine).
- Inflate builds one piece per image region. For multi-part objects, inflate each part on its
  own (one PNG per part) or combine with procedural parts, then assemble.
- Check in Blender that the parts arrive as separate, named objects. If a step fused them,
  split by loose parts and rename them.
- Save this parted source (`.blend` or GLB) next to the export. The FiveM static-prop export
  (`sollumz_export_ydr.py`) joins the parts into one drawable; that is fine for a static prop,
  and the parted source stays the master for rigging and animation (see Bones and Animation).
- In the report, list the parts and their pivots.

## Inflate

```bash
python scripts/blender/inflate_from_png.py --input in/logo.png --output out/logo.glb --preset sign --width-m 1.2
python scripts/blender/inflate_from_png.py --input in/bear.png --output out/bear.glb --preset plush --height-m 0.5 --max-tris 1200
```

- Always give the real size: `--width-m` or `--height-m`.
- Presets: `sign` (flat slab, plain back), `sticker` (thin flat), `plush` (balloon, default),
  `food` (balloon), `pillow` (rounded edge, flat middle).
- Useful flags: `--max-tris N` (budget), `--edge-points N` (outline detail), `--orient flat` (lies on the
  ground), `--back-scale 0` (flat back), `--back color|mirror|image:back.png`, `--bg none` (whole image
  as a card), `--debug-dir DIR` (mask + outline images to check the trace).
- Exit `0` = written, `1` = written but over `--max-tris`, `2` = error.
- All flags and the method: `references/inflate-workflow.md`.

## Triangle Count

No fixed budget per asset type (size and detail do not track each other; FiveM handles dense props
well). Use the user's or server's number as `--max-tris N`; otherwise build for the look: a clean
silhouette and the requested detail, no more, with detail too small to see at play distance in the
texture. Hard limit: 65,535 vertices per GTA geometry; split bigger meshes by material. Textures:
power of two, at most 1024 for props, one atlas per prop when possible. LODs, topology, poly
reduction: `references/low-poly-standards.md`.

## PBR Materials (ambientCG)

Low-poly stays the default look. When a big part needs a real surface (wood top, rusty metal,
stone, fabric), put a free CC0 PBR material from ambientCG on just that part:

```bash
python scripts/textures/ambientcg.py search wood planks --limit 5
python scripts/textures/ambientcg.py get Planks037A --res 1K --out textures/ambientcg
blender -b -P scripts/blender/apply_pbr.py -- --input out/model.glb --output out/model_pbr.glb     --pbr "table_*=textures/ambientcg/Planks037A_1K-JPG" --tile-m 0.6
python scripts/validation/check_mesh.py out/model_pbr.glb --allow-uv-tiling
```

- `PATTERN=FOLDER` matches object names (then material names); `OBJECT:MATERIAL=FOLDER` changes
  only that material's faces. Unmatched parts keep their palette or inflate texture.
- `--uv box` (default) re-UVs the changed faces in world metres, tiling every `--tile-m`.
- Preview with `--engine eevee` to see the textures. The FiveM export turns them into
  `normal_spec.sps`: colour + baked AO, the normal map (flipped to DirectX) and a spec map from
  roughness/metalness, all embedded. Not spawn-tested in game yet; say so in the report.
- Details, tile sizes, when not to use PBR: `references/pbr-ambientcg.md`.

## Scale Reference

`references/scale/player_ped_ref.*` is a 1.818 m player (origin between the feet, faces −Y).
Use it to check size, never export it. See `references/scale/README.md`.

## Sand3D (procedural)

Use Sand3D when procedural geometry gives better control, editability or reproducibility; do not
force it onto every task. It does not replace image-to-3D, Blender optimization or the export tools.

Before writing Sand3D code, read `references/sand3d/overview.md` (modeling rules, units, links,
credit), `references/sand3d/assembly-guidelines.md` (program layout), `references/sand3d/api-reference.md`
(every call, real names and defaults) and `references/sand3d/api-usage.md` (keywords real programs use),
then open the closest program in `references/sand3d/examples/` (117: `nature/` plants, rocks, terrain;
`objaverse/` everyday props; `articraft/` moving parts such as doors, drawers, gates, lamps; `cad/`
precise mechanical parts) and adapt it rather than inventing calls. Use the API of the installed
version (`pip show sand3d`). Steps from program to FiveM: `workflows/prop-generation.md`.

- Code is in millimetres; `s3d.export(model, "out/x.glb")` writes metres.
- Keep `s3d.facets(n, smooth=False)` low for the low-poly look and the triangle budget.
- The GLB has no UVs or texture: run `scripts/blender/sand3d_prepare.py` (one palette texture,
  glowing materials kept for `--emissive auto`) before `check_mesh.py` and export.
- Preview with `render_preview.py --engine eevee` (workbench shows only flat material colours).
- Glass and transparency are opaque in game; colours and glow: `references/sand3d/materials.md`.
- Keep each example's file header (Sandflow CC BY 4.0 credit plus the original object's licence).
- Articraft `s3d.joint` parts become separate objects with their origin on the joint frame.
- Sand3D exports GLB/OBJ/STL, not YDR/YTD/YTYP: always go through Blender + Sollumz.

## Export

- FiveM: Blender + Sollumz, headless. One command per prop gives a `.ydr` (mesh, embedded BC1
  texture, embedded collision) and a `.ytyp`; `--resource` also writes `fxmanifest.lua`:

  ```bash
  blender -b -P scripts/export/sollumz_export_ydr.py -- --input out/bear.glb --name bear_plush \
      --resource out/my_props --collision-material CLOTH --test-command
  ```

  Must end with `RESULT: OK`. The in-game test (`/spawnprop bear_plush`) is the user's to run.
  Steps: `workflows/fivem-export.md`. Flags and details: `references/fivem-assets.md`.
- FiveM add-on weapon (a new `WEAPON_*` the player can equip): model in the weapon pose (origin at
  the grip, head along +Z: `scripts/blender/weapon_pose.py`) → the YDR export above with `--out`
  and `--weapon-skeleton` → `scripts/export/fivem_addon_weapon.py`
  with a weapon meta template folder the user supplies. Melee only so far; guns need more bones.
  Details: `references/fivem-weapons.md`.
- RedM: Sollumz_RDR is still being evaluated. GTA V files do not work in RedM as is.
  Say clearly what is unverified. Details: `references/redm-assets.md`.

## Bones and Animation

Only for a model that has to move (a lid, door, drawer, wheel, lever) or a new ped motion. It comes
after the normal steps 1-7: the parted model with each part's origin on its pivot is the input.

- Animated prop: rig, key clips from a JSON spec, look at the previews, export:

  ```bash
  blender -b -P scripts/blender/rig_parts.py -- --input out/chest.glb --output out/chest_rig.blend \
      --name treasure_chest --anim anims/chest.json --preview out/chest_anim/
  blender -b -P scripts/export/sollumz_export_animated.py -- --input out/chest_rig.blend \
      --name treasure_chest --resource out/anim_props --test-command
  ```

  One bone per moving part, rigid skin, root bone at the origin. The export gives a skinned `.ydr`,
  a `.ytyp` pointing at the clip dictionary, and `<dict>.ycd.xml`.
- Ped animation: the user imports the game ped with Sollumz (game bone names and tags), keys it with
  `scripts/blender/animate_bones.py` or by hand, then exports with `--ycd-only --dict <name>`.
  Never invent or rename ped bones.
- Sollumz writes clip dictionaries only as CodeWalker XML: the `.ycd.xml` must be converted to a
  binary `.ycd` with CodeWalker before FiveM can load it. Say so in the report.
- Look at every `--preview` frame: each part turns around its pivot and passes through nothing.
- Read `references/rigging-animation.md` before rigging: routes, spec format, bone IDs, CodeWalker,
  test commands, RedM limits, and the options for soft bending parts (`--soft`), squash and
  stretch, glow and lights on moving parts (`--emissive auto`, `--light`, `--light-each`) and
  always-playing idles (`--autoplay <clip>`). Example: `examples/animated_chest/` in the repo.

## Particles (PTFX)

Only when the user wants an effect on a model (smoke, fire, sparks, steam, glow dust). FiveM only.

- Mark where it plays with empties named `ptfx_<label>` (Single Arrow, +Z = up), custom properties
  `effect` and `dict` (`scripts/blender/ptfx_points.py` → `add_point(...)` in build scripts).
  `sollumz_export_ydr.py` writes them to `<resource>/ptfx/<name>.ptfx.json`; for rigs, posed weapons,
  vehicles and peds run `ptfx_points.py` on the final file.
- The effect itself (`.ypt`): the agent builds it with `scripts/export/ptfx_ypt.py` (needs CodeWalker
  and the user's GTA V): `search` the game for a similar effect, write a JSON spec that clones it under
  new names with size/rate/life/speed/spread/alpha/tint multipliers, `build` → `<dict>.ypt`.
  Fully new looks (own textures, new behaviours) stay with the user in **Cfx Catalyst**.
- Then `scripts/export/fivem_ptfx_resource.py --points ... --ypt ... --test-command` builds the resource
  that attaches the effects in game (also `--attach` for vehicles, peds, players, weapons by name).
  Point `--resource` at the prop's own resource to get model + effects in one resource (it merges
  into the prop manifest). Lit effects that must glow at night (fireflies, embers): `"emissive"` in the
  ypt spec. Example with both: `examples/lantern_post/`.
- Everything (properties, attach spec, bone ids, test commands, what is unverified):
  `references/fivem-particles.md`.

## References

| File | Read when |
|------|-----------|
| `references/modeling-techniques.md` | Choosing or combining techniques |
| `references/inflate-workflow.md` | Building from a PNG silhouette |
| `references/sand3d/overview.md` | Building with Sand3D; its file table lists the rest of `references/sand3d/` (layout, API, usage, materials, examples) |
| `references/blender-python.md` | Writing or running Blender scripts |
| `references/hard-surface.md` | Weapons, tools, machined props; Blender 4.1+/5.x normals, bevel and boolean API |
| `references/low-poly-standards.md` | Triangle count, LODs, topology |
| `references/texture-materials.md` | UVs, texture size and format, shaders |
| `references/pbr-ambientcg.md` | Adding CC0 PBR materials (ambientCG) to parts of a model |
| `references/quality-control.md` | Before delivering any asset |
| `references/fivem-assets.md` | Exporting to FiveM |
| `references/fivem-weapons.md` | Making a FiveM add-on weapon (YDR + weapon metas from a template) |
| `references/fivem-particles.md` | Particle effects (PTFX) on props, vehicles, peds, weapons: attach points, sprites, Catalyst, resource |
| `references/redm-assets.md` | Exporting to RedM |
| `references/rigging-animation.md` | Bones, skeletons, rigging, animation clips (YCD), ped animations, CodeWalker |
| `references/scale/README.md` | Checking real-world size |
