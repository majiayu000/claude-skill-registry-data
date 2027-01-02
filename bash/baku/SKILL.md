---
name: baku
description: Build, check, render and export 3D scenes with Baku's `ba` CLI, a headless Blender scripted in JavaScript. Use for .blend, GLB or STL files, 3D models, product or turntable renders and 3D animation. Not for before and after videos of a code change, or for terminal recordings (`terminal-control`).
license: Apache-2.0
compatibility: Requires Baku's `ba` CLI 0.7.5 on PATH (Linux x86_64, macOS arm64 or Windows x64). EEVEE and Workbench renders need a GPU; Cycles also runs on the CPU.
---

# Baku

Written for `ba` 0.7.5 (`ba --version`). Upstream's development branch has a different language and commands, so trust the installed build's help over upstream's repository or website.

A repository's own 3D design skill, when it has one, owns units, file layout and export rules.

Needs `ba` on `PATH`. Update it through whatever installed it, not with `ba update`.

## Look things up

- `ba search <words>` finds a command, `ba describe <command>` gives its parameters (`--full` for more).
- `ba guide` covers everything else. It is about 600 lines, so save it and search it.

## Sessions

Every command goes to a warm Blender process named by `--session`. Give each piece of work its own name. Scratch state lives in `~/.baku`, or in `BAKU_RUNTIME_DIR` where that isn't writable or sockets aren't allowed there.

```bash
ba --session <name> session.reset --width 960 --height 540 --fps 24   # new, empty scene
ba --session <name> session.open --path <file.blend>
ba --session <name> session.save --path <file.blend>
ba --session <name> session.info                                      # engine and GPU
ba --session <name> session.shutdown                                  # save first; frees memory
ba session.list
```

Shut down your own sessions when done, and leave other ones alone.

## Script the scene

```bash
ba --session <name> script build.js    # or `script -` to read stdin
```

The program is JavaScript, not Python: `D` is `bpy.data`, `C` is `bpy.context`, and `bpy.ops` works. Where they differ from bpy:

- Keyword arguments go in an object, after any positional ones: `bpy.ops.mesh.primitive_cube_add({size: 2})`, `hero.keyframe_insert("location", {frame: 1})`.
- Vectors have no `*` or `+`: use `.add()`, `.sub()`, `.mul()`.
- `return` a value to get it back as JSON. A script that throws leaves the scene unchanged.

Keep programs in files so a scene can be rebuilt. Before a risky edit, `snapshot.save --name <name>`, and `snapshot.restore --name <name>` to go back.

## Check before rendering

- `camera.fit --objects '["Hero"]' --apply true` frames them.
- `camera.project --objects '["Hero"]'` says whether they're in frame.
- `spatial.clearance --a Hero --b Floor` finds gaps and intersections.
- `scene.validate` lists scene problems.
- `render.frame --path check.png --preset workbench` is a quick look. Open the image.
- `render.contact_sheet --path sheet.png --frames '[1,12,24]' --preset workbench` checks motion.

## Render and export

```bash
ba --session <name> render.frame --path still.png
ba --session <name> render.sequence --out_dir frames --frame_start 1 --frame_end 48 --background true
ba --session <name> job.wait --job_id <id>                       # wait here, don't poll files
ba edit conform --project . --args '{"clips":[{"images":"frames/*.png"}],"canvas":[960,540]}'
ba --session <name> asset.export --path model.stl --format STL --objects '["Hero"]'   # or GLB
```

Without `--objects`, an export takes the whole scene, floor included.

`ba edit conform` makes and verifies the MP4 and prints its folder (`directory`, with `sdr.mp4` inside). `canvas` must match the frames' size. `ba edit help conform` shows holds and audio.

Renders use the GPU when `session.info` says it's enabled. Without one, start the session with `BAKU_GPU=0` and set `C.scene.render.engine = 'CYCLES'`, which runs on the CPU. EEVEE and Workbench need a GPU.
