---
name: world-lod
description: Build the new world's LOD (far terrain, trees, objects, the map) on the play machine from the world file, running only the steps a change made stale, the small test world first; then check it and deploy. Holds what gets LOD by which mechanism, the rule that LOD is made for our worldspace alone, each step's key and save points, and the machine's care. Use once, at the very end, when the walks are done and place changes have stopped, and for any change to the LOD plan, scripts, settings or tools.
---

# Build the new world's LOD

What the player sees beyond the loaded cells of ArgoniaBlackMarsh, and the world map drawn from it. The LOD is
made on the play machine from `ArgoniaNewWorld.esm` by three tools (xLODGen, TexGen, DynDOLOD), laid in the NewWorld
profile, archived in the private bucket, never committed. One script drives it from the build VM:
`infra/gpu-box/lod.sh`; `lod.ps1` is the machine's half. A step runs only when something it reads has changed.
Measurements and reasons are in [the LOD design](../../../docs/design/lod.md).

## When the LOD is built

Once, at the very end: when the walks of the places are done and place changes have stopped. The game files are slow, and
every change to a thing with a distant model makes it stale, so a LOD built earlier is built again. Until then no
LOD stage is run on the whole world. A stale LOD never holds a deploy or a walk: both go ahead on the LOD that is
laid, or on none. Work on the LOD plan, scripts, settings and tools is proved on the small test world (section 4).

## The order of work

| Step | What | Where |
|---|---|---|
| 1 | The walks are done and place changes have stopped; the world file is green, settled and on the play machine, and every built place is level and checked on it | the skill `world-build`, section 7 |
| 2 | Read which steps the change makes stale | section 3, `lod.sh keys` |
| 3 | Run the stage on the small world when a script, a setting, a tool or the plan's code changed | section 4 |
| 4 | Preflight, and mend every fault it names | section 5 |
| 5 | Run the stage once, under the job guard | section 6 |
| 6 | Read the checks | section 7 |
| 7 | The whole read-back, then the owner's walk | section 8 |

What gets LOD: section 1. The worldspace rule: section 2. Costs and the machine: section 9.

## 1. What gets LOD, and by which mechanism

`tools/newworld/world/lodplan.py` decides for each placed base and writes `out/newworld/plugin/map/lodplan.json`
(each base with its mechanism and the reason); `ArgoniaPlugin nwmap apply` turns the plan into records and the
files the tools read. Change the plan there, never in a tool's window.

| What | Mechanism | How it is made |
|---|---|---|
| Land and water | Terrain LOD: meshes and textures at levels 4, 8, 16 and 32 | xLODGen; then LODGen again on xLODGen's own input with our mesh settings (`lod-settings.json`, `terrain.post`) |
| Trees: TREE bases and static trees, at TexGen's size | Tree LOD: one billboard a base | The base is listed in our billboard file; a static tree carries "Has Tree LOD". A master's tree with a texture repair is placed as our copy, and the flag and billboard go to the copy. At most 256 billboards a world |
| Statics with LOD models of their own (cliffs, mountain trims, cairns, cypresses: `lod_models.json`) | Object LOD from those models | Nothing: DynDOLOD finds `<model>_lod_N.nif` by name |
| Large statics without LOD models, where the block budget allows | Object LOD from the full model at LOD4 (cliffs also LOD8) | A mesh rule in our rule file |
| Heavy statics: the full model is past the block budget | Object LOD from a derived LOD model at LOD4 | `lodmodels.py` derives `meshes\lod\<model>_lod_0.nif`; a mesh rule names it. A model that fails its checks is not made, and its bases get none |
| A place's pieces (`ArgoniaNWPlaces.esp`, loaded after the world file in the real run) | The same mechanisms: LOD models of their own found by name; a large static without (a house, a tower, a temple, a hull: bounds diagonal 1,024 units and 256 high) the full model at LOD4 within the same block budget, a heavy one a derived LOD model; static trees and plants, small pieces and small rocks none; a place's TREE gets tree LOD only where the world already billboards its base | `lodplan.py --places` reads the built plugin's enabled exterior statics; `lod.sh` passes it in the real run, never in the small world (whose file stands in for the places plugin's master) |
| A place's landmark: a reference flagged Visible When Distant (a Hist, a Xanmeer, a ship at a landing: the skill `place-adapt`) | As Skyrim's landmarks (High Hrothgar's tower, the Blue Palace, Windhelm's bridge: LOD models at LOD4, LOD8 and LOD16, none at LOD32; Skyrim's Is Full LOD flag is for clouds, dragon perches and lights, never a landmark): its full model at LOD4, LOD8 and LOD16 within the LOD4 and LOD8 budgets; past them (a Hist of 38,018 triangles) its derived LOD model at the same three levels; a static tree as well, since it has no billboard | One rule per reference (`ArgoniaNWPlaces.esp;<form id>`: the plugin that adds the reference, its form id with the load-order byte as 00), listed ahead of the model rules. A reference rule only overrides the rule that drew its base: DynDOLOD passes over a base that no model rule draws (no LOD models of its own and no rule naming its model), reference rules and all, and a model rule with every level None draws nothing. So a landmark whose base has no LOD models of its own also gets a model rule for its model at LOD4 (every other reference of that model is drawn at LOD4 too); the preflight refuses a reference rule without one. A model rule draws every base of that model, TREE bases too, and takes their billboards away, so a landmark whose model is also a billboarded tree's (a Hist, a Hist shrine) gets no model rule: it is planned heavy, `lodmodels.py` derives `meshes\lod\<model>_lod_0.nif`, DynDOLOD finds that by its file name for a static or an activator alike, and the reference rule draws it at Level0 at LOD4, LOD8 and LOD16; the preflight refuses a model rule on such a model, and such a landmark whose LOD model is not made. An activator (a Hist that is a shrine) only as a landmark |
| Grass, beyond the loaded cells | Grass LOD at LOD4: billboards of the grass models, drawn where the grass cache says grass grows | FasterNGIO makes the cache (`Data\Grass\*.cgid`) on the machine from the laid Data, headless and for our worlds alone, inside the `dyndolod` step; TexGen ticks Grass LOD billboards, DynDOLOD ticks Grass LOD, in grass mode 1 (no NGIO in the game). `lod-settings.json` `grass.on: false` makes the far landscape without grass, every other key unchanged |
| Skyrim's own no-LOD families (small rocks, rock piles), harvestable flora, things under 512 units, ground cover under 256 units high | None | Drawn in the loaded cells only, as in Skyrim |

DynDOLOD does not decimate, so what a rule adds to one LOD block is capped at what Skyrim's own object LOD carries
there. Dynamic LOD, occlusion data and the terrain underside are not made: only DynDOLOD's own plugins use them,
and none is enabled.

### The world map

The world map is drawn from this LOD alone, as Tamriel's is (Skyrim.esm and its LOD archives, read 2026-12-15): the
ground at LOD32, the objects at LOD16 (the game's `[MapMenu] uLockedObjectMapLOD`), roads as part of the ground's
texture (Tamriel's road meshes carry no LOD; its roads are painted ground baked into the far ground's texture). So the
build that gives the map its trees, buildings and roads must hold:

- the roads: the `terrain` step (xLODGen) bakes the world file's ground paint, the road paint among it, into the far
  ground's textures, and the map draws the LOD32 ones; so the roads reach the map when `terrain` runs on a world file
  that holds the road paint, with its textures at LOD8, LOD16 and LOD32 made with mip levels (Tamriel's: 256 px,
  eight mips; ours of the last run, DXT1 with none). xLODGen keeps its texture options only in its window, so the
  `terrain` step's settings must carry the mip choice and its check must read every LOD32 texture's mip count (owed);
- objects at LOD16 beyond the landmarks: each place's key buildings flagged as landmarks (`place-adapt`), or model rules
  at LOD8 and LOD16 for a place's large buildings, within the LOD budgets; a place with nothing at LOD16 is bare on the
  map;
- trees on the map: Tamriel's tree LOD is at LOD4 only, none at LOD16, so trees reach its map only as objects at
  LOD16 or as the ground's colour; ours are planned the same way, a tree drawn on the map only as a landmark;
- a map session in the read-back (section 8): a still of the map over the province, the south coast at the camera's
  lowest pan, and a road between two places, judged against a still of Skyrim's map.

## 2. The worldspace rule

LOD is built for our worldspaces alone, never for another world in the load order. Ours are the mainland and the
two isles ([worldspaces](../../../docs/design/worldspaces.md)), read from the plan beside the world file
(`out/newworld/plugin/worldspaces.json`), and each tool makes all three in one run (`lod.ps1 -World A,B,C`). Each isle
has its own `.lod`, written by the plan from its scenery box, and each step's key covers every `.lod`. The mainland's
own LOD grid is the one it always was: the isles add only their scenery boxes. Each run holds each tool to the rule
and stops at the first breach:

| Tool | Held by | Checked by |
|---|---|---|
| xLODGen | Its world list: ours ticked (all three), Tamriel unticked | The step stops the moment a folder of another world appears under its output |
| DynDOLOD | Its preset file, written before every run with our worlds at 1 and every other at 0 | The preflight writes it the same way and reads it back; the step stops when a LODGen log of another world is written |
| TexGen | It has no world: it makes textures for the load order. Its preset's output path is written before every run, as DynDOLOD's is | Every planned billboard is found by form id; each tool's step fails when it wrote nowhere under its own folder |
| collect | Files of any other world in an output folder are dropped before the mod is laid | `mapdata.py check` on the laid folder's listing |

## 3. What each step reads, and what a change reruns

| Step | Where | What it does | Keyed on | Time |
|---|---|---|---|---|
| `map` | build VM | Map box, markers, the `.lod` file, teleports, the plan; the derived LOD models; the records and plan files applied to the world file and checked. While the plan and the markers stand, every apply writes the same bytes | Not keyed: seconds; each LOD model on its full model and target | under a minute |
| `prepare` | machine | The NewWorld profile laid fresh without our LOD; the outputs that stand linked into Data again | Runs when a step will | 1 min |
| `terrain` | machine | xLODGen, then our mesh pass | The ESM's land, water, cell grid and ground textures (each land texture and the texture set it names); the `.lod`; the xLODGen archive; `terrain.tool` for the tool run, `terrain.post` for our pass | 34 min, then 82 s |
| `texgen` | machine | TexGen with our billboard files, then every planned billboard checked | The billboard files; the ESM's tree and static base records; the DynDOLOD archives; `texgen.tool`, `texgen.post` | 6 min |
| `dyndolod` | machine | DynDOLOD (preset Medium) with our rule file and the derived LOD models, over the world file and the places plugin | The whole ESM bar markers and names; the places plugin's bytes (the one `places_deploy.sh` laid: `lod.sh send` stops when the machine's differs from the game files'); the plan files; the LOD models' key; the terrain and texgen keys; the `dyndolod` settings; the preset; the archives | 16 min |
| (grass) | machine | Inside `dyndolod`, before the tool: FasterNGIO's cache, linked into Data; skipped when its folder's `grass.key` is the one wanted | The whole ESM, the places plugin, `grass` settings, the tool; enters `dyndolod`'s key; `texgen-tool` reads only the `grass` settings | measured in the selftest |
| `collect` | machine | The three outputs into the derived mod folder; the profile laid again with it | Skipped when the mod holds the three keys | 2 min |
| `check` | both | Every expected terrain LOD file a level; then the plan's coverage | | seconds |
| `archive` | build VM | The mod folder and the LOD models to the private bucket | The three keys | 2 min |

`infra/gpu-box/lod.sh keys` prints each step's key as wanted and as the machine holds it. A step whose key stands
on the machine is skipped; nothing that is current is made again. A key is read from the world file's own records
and from the settings of its step, never from a script's text or a stamp beside the file, and each step has its
own: a change reaches only the steps that read it.

| A change to | Reruns | Leaves alone |
|---|---|---|
| Placed references only (places built and laid by `places_deploy.sh`, plants scattered again with the same bases) | `map` (the plan reads the places), `dyndolod`, `collect` | `terrain`, `texgen` |
| A re-place or a navmesh rebuild (land, water and ground paint as they were) | `dyndolod`, `collect`; `texgen` only when a tree or static base is new or changed | `terrain`, always: every record keeps its registered form id (the skill `world-build`) |
| Edits of placed things, one thing or every thing of a base (`seat`, `drop`) (the skill `world-build`, [changes.md](../world-build/changes.md)) | `dyndolod`, `collect`, once for a session's edits; `texgen` only when an edit brings a tree or static base new to the world. Without the run an edit shows in the loaded cells and not far off: a seated or dropped tree's billboard stands where it stood | `terrain`, always |
| A new or changed tree base, or the billboard plan | `texgen`, `dyndolod`, `collect` | `terrain` |
| A new or changed static base that is no tree | `texgen` (it reads every static base record), `dyndolod`, `collect` | `terrain` |
| Terrain, water or ground paint, in any cells | `terrain` (its textures are made again only for what is missing: section 6), `dyndolod`, `collect` | `texgen` |
| The mesh settings of our pass (`terrain.post`) | Our mesh pass alone (82 s), `dyndolod`, `collect` | xLODGen's run, `texgen` |
| A rule, a derived LOD model, the DynDOLOD settings or preset | `dyndolod`, `collect` | `terrain`, `texgen` |
| Map markers, teleports, cell names, the map box | Nothing on the machine: `map` alone | every machine step |
| A fix to how `lod.ps1` or `lod.sh` drives a window or a step | Nothing by key. The small world first (section 4); raise the step's `rev` in `lod-settings.json` only when the fix changes what the step writes | every output |
| The plan's code or list, the plan coming out the same (`lodplan.py`, `lod_models.json`, `NewWorldMap.cs`) | Nothing by key. The small world first (section 4) | every output |
| A leaf recolour (`newworld/sources/flora/recolour.json`, laid by `stack.py stage`) | No key reads textures: after the stack is pushed, `LOD_FORCE="texgen dyndolod"` so the billboards take the new colour | `terrain` |
| A tool update (`lod-tools.json`) | That tool's steps and what stands on them: xLODGen `terrain` and `dyndolod`; DynDOLOD or its Resources `texgen` and `dyndolod` | the other tool's step |

## 4. The small world first

    tools/newworld/rebuild.sh small
    tooling/job_guard.sh run --gpu nw-lod-selftest -- infra/gpu-box/lod.sh selftest
    tooling/job_guard.sh wait nw-lod-selftest

The small world is one 16 by 16 cell block of the real build with one of everything the plan has a rule for,
written by the real writer (the skill `world-build`, section 5). `lod.sh selftest` runs this whole stage on it
(preflight, prepare, terrain with the mesh pass, TexGen, DynDOLOD with the rules and LOD models, collect, check,
coverage) on its mainland and its test isle `ArgoniaTestIsle`, so an isle's distant land is made and checked as
in the real run, under its own names: the world `ArgoniaSmallWorld` in `ArgoniaSmallWorld.esm`, `out/newworld-small/lod/`
here, `C:\argonia\lod-small\` there, with a game folder of its own that the tools are pointed at (hard links to
the game's Data without our LOD mod). It never lays the profile and never writes the game's Data or the real
LOD's folders and keys. About ten minutes from nothing; a step proven for today's code is skipped, and when
every step is proven for today's code on today's small world (the block's own LOD key, recorded beside the code
keys) it ends at once, before anything is laid.

- Run it whenever `lod.sh`, `lod.ps1`, `pscheck.ps1`, `lodkeys.py`, the plan's code (`mapdata.py`, `lodplan.py`,
  `lodmodels.py`, `niflod.cpp`, `lod_models.json`, `NewWorldMap.cs`), `lod-settings.json` or a tool changed. Each
  step that ends green is recorded on the machine with its code key; `lod.sh stage` refuses a step that will run
  and whose code key is not recorded. A step whose code stands is skipped here and asks for nothing there.
  `lod.sh keys` prints each step's code key beside the one proven.
- Mend what it finds and run it again: a fault costs minutes here.
- `lod.sh selftest pass` runs our mesh pass alone over the standing terrain output;
  `LOD_FORCE=terrain SELFTEST_STOP=<seconds> lod.sh selftest prepare terrain` stops the terrain tool part-way, and
  `lod.sh selftest prepare terrain` then carries the run on.

The small world holds no place, so its plan carries one LOD probe of its own: `ANW_LodProbeLandmark`, a static whose model is the block's most-placed billboarded TREE's, its one reference flagged Visible When Distant beside those trees (`lodplan.py probe_row`, made at fixed ids by `NewWorldMap.cs Probe`, never in the province's file). The self-test's coverage reads both sides of a landmark that shares a tree's model: the probe drawn from its derived LOD model, and the trees still billboarded. A full run after a change to landmarks' rules or LOD models comes only after a green self-test, once, with the whole LOD at the end of a round of work.

What the small world cannot prove, so what a full run still risks: memory and time at the province's reference
counts (DynDOLOD's own pass above all); the limits a whole world reaches and a block does not (256 billboards, the
object atlas's size, the block budget where placing is densest); the bases, rules and LOD models of ground the
block does not hold (its plan carries about half the world's tree bases and one of the three derived cliff
models); the terrain at sea, at the province's edge and on the map.

## 5. Preflight

    infra/gpu-box/run.sh up
    infra/gpu-box/lod.sh map
    infra/gpu-box/lod.sh preflight

One `FAULT ...` line a fault, exit 1 on any, kept in `out/newworld/lod/preflight.txt`. It proves, before any long
step:

- the world file is settled (`tools/newworld/rebuild.sh settled` exits 0; the skill `world-build`, section 7,
  step 3), so the file cannot change under the run;
- the map and plan against the world file; the plan is this build's, the billboard files list the planned
  trees and no others, the rule file names the planned models and no others, every planned and derived model is
  there;
- the tools are at their pinned hashes on both machines; the machine holds the world file, the `.lod`, the plan
  files and the LOD models built here;
- the machine's scripts pass the script checker (`pscheck.ps1`: a parse error, a function's variable that hides
  one of the script's own under another case, an exit code read from a process whose handle was never taken), and
  every step has its code;
- no tool or game is running; disk and memory are enough; DynDOLOD's preset holds our world alone;
- every step that will run was proven on the small world.

A fault about the machine quotes what the machine printed, in place of the line the preflight wanted. A machine
that answered with no report at all gives one fault that says so. Mend every fault and run the preflight again: no
long step starts on a red preflight.

## 6. Run

    NW_LOD=1 tooling/job_guard.sh run --gpu nw-lod -- infra/gpu-box/lod.sh stage
    tooling/job_guard.sh wait nw-lod

- Run it from the main tree. `stage` runs `map`, the preflight, the stale machine steps, `check` and `archive`.
  Never stop a `--gpu` job with `job_guard.sh stop`: it stops the machine.
- No lane that changes a source of the world file is started or landed while the stage runs.
- A stopped or failed run is started again with the same command. Finished steps are skipped by their keys.
- Save points inside a step, each marked the moment it is whole:

| Save point | Marked when | What is lost by a fault after it |
|---|---|---|
| each terrain texture | xLODGen has written it | Nothing: a stopped terrain run of the same key is carried on, the newest textures made again, the rest skipped; meshes are written again (seconds) |
| `terrain-tool` | xLODGen says it has finished | Our mesh pass, the counts and the link: 82 s |
| `texgen-tool` | TexGen says it has completed | Our billboard check and the link: seconds |
| `dyndolod` | DynDOLOD's finish line | Leaving the tool, collect, check, coverage, archive |

- TexGen and DynDOLOD keep nothing part-way: a fault inside either costs that run again (6 and 16 minutes).
  That is the worst rerun.
- `LOD_FORCE="texgen dyndolod"` runs the named steps, tool and all, whatever their keys. Use it only when an output
  is wrong for a reason no key reads, and say why in the commit message.

## 7. The checks after

- `out/newworld/lod/check.txt`, for every worldspace of `worldspaces.json` (the mainland and each isle): its
  `.lod`, its terrain at every level with each mesh's two textures (the mainland's every expected file), its
  object and tree LOD; then each world's DynDOLOD lists (billboards found, export rows), a world without them a
  fault; then the coverage over all the worlds' lists together: every base planned for a billboard has one in
  some world, every base planned for object LOD is in some world's DynDOLOD export
  drawn from the model planned, every rule of ours matched references; then the far forms: every billboard drawn
  is of a base the plan draws as a tree (a stale one means the LOD predates a drop or a rename: a fresh run mends
  it), made from that base's own model and of its size, and every base's own LOD model of its full model's size
  (`lodplan.far_form`). Exit 1 on any miss.
- `out/newworld/lod/logs/`: each step's log and the tools' message panes; `metrics/`: seconds and peak memory.
- A miss is mended at its cause: the plan (`lodplan.py`), a model, a rule, a setting. Then the same command runs
  the one step that reads the mend.
- A `note:` line of the coverage names a model DynDOLOD found LOD models of that the list lacks: add it to
  `tools/newworld/world/lod_models.json` in its sorted place, so the plan gives its bases no rule of ours.
- Findings beyond the checks are weighed by what the player would notice (the skill `world-build`, section 6).

## 8. Deploy, read-back, walk

- Every step that writes game files on the machine or starts a program there (`lod.sh send`, `deploy`, `preflight`, `run`,
  `survey`, `selftest`, and `stage` with `NW_LOD=1`; `deploy.sh`; `places_deploy.sh`) asks one guard first
  (`infra/gpu-box/stream_guard.sh`). While the owner is streaming it refuses at once, never waiting: `lod.sh` exits 4
  (5 when the state cannot be read), saying nothing was sent; run it again when the stream has ended. Ask the state
  alone with `infra/gpu-box/run.sh streaming` (`streaming`, `idle` or `stopped`).
- A world-file-only change is deployed by `lod.sh deploy`: `lod.sh send` (the world file to
  `C:\argonia\ours\newworld\`, the `.lod`, the plan files and the LOD models to `C:\argonia\lod\`, each when
  changed), then the NewWorld profile set up (`stack.ps1 -World NewWorld on`), then the SHA-256 of the world file in the
  game's Data folder read back and compared with the game files' (`infra/gpu-box/readback.sh`; exit 1 when it differs).
  The game loads the Data copy, which changes only when the profile is set up, so that hash is the proof of a deploy;
  `send` alone proves nothing about it. `collect` sets up the profile again with the LOD folder.
- The place layer follows with `infra/gpu-box/places_deploy.sh`, and the whole stack with `infra/gpu-box/deploy.sh`;
  each reads back the Data copy of the plugins it copies by the same function and fails when one differs. A changed
  mod stack goes with `python3 infra/gpu-box/stack.py stage` and its push.
- Then the whole read-back on the build VM: `python3 -m tools.newworld.verify` (the `lod` and `deploy` rows read
  this stage's files and the machine's copy of the world file). It passes in full before the owner is asked to walk.
- The owner judges the look in the walk; what a file proves is never asked of the owner.

## 9. Costs, and the machine's care

- The play machine costs about $0.80 an hour while it runs and stops itself when idle. Start it for this stage
  (`infra/gpu-box/run.sh up`), run every machine step as a job under `tooling/job_guard.sh run --gpu`, and stop it
  when the stage and the deploy are done (`infra/gpu-box/run.sh stop`). Never leave it waiting on a build that has
  not finished on the build VM.
- A whole LOD is about an hour of machine time; object and tree LOD alone (after places) about 20 minutes; the
  selftest ten minutes.
- The three tools have no unattended mode: each is driven by window messages in the desktop session. An unknown
  pop-up stops the step and is named in its log; add it to the known list in `lod.ps1` with its answer only when the
  tool's documentation gives the answer.
