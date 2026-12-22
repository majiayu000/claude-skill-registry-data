---
name: sculta-3d-modeling
description: "Use when a task needs a watertight, parametric 3D model from Sculta, covering CLI and MCP workflows, Sculta-Pipe authoring, verification, rendering, drawing, and export of GLB, STEP, 3MF, STL, OBJ, SVG, PNG, or Blender files."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Sculta 3D Modeling

Sculta is a headless, script-driven 3D modeling engine written in Rust. A declarative Sculta-Pipe program builds polyhedral parts; strict evaluation rejects non-finite, open, or non-manifold geometry before export. Use it for parametric parts, assemblies, printable or CAD-style meshes, cross-sections, previews, and blueprints. It is not a full Blender replacement and does not replace a 2D illustration or interface-design skill.

The published `sculta-3d` npm package supplies both the CLI and the stdio MCP server. Run them directly through `npx`; the package was verified at version 0.4.7 on 2026-12-18. Node.js 18 or newer is required; this repository uses Node.js 22.

## Choose an entry point

| Situation | Use |
| --- | --- |
| A script, one-shot build, render, or export | The CLI: `npx -y sculta-3d ...` |
| Iterative work in an MCP client: keep scalar bindings, inspect, checkpoint, and edit | The `sculta-mcp` server |
| Confirm the CLI and rendering work on this machine | `npx -y sculta-3d --version`, then run a strict evaluation on a small test model |

Run these commands from your model project. `npx` uses the published package and fetches it when needed; append `@0.4.7` to the package name to reproduce the verified release. If a native `sculta` executable is already on `PATH`, it can be used in place of `npx -y sculta-3d`.

## CLI workflow

1. Read the installed language reference instead of guessing syntax or assuming the local copy is still current: `npx -y sculta-3d spec`. Load a topic only when needed, such as `npx -y sculta-3d spec --topic deform` (also `curves`, `uv`, `normals`, `remesh`, and `scene`).
2. Fix the unit before writing dimensions. Sculta defaults to metres. Put `units("mm")` at the top of the script for a millimetre model; alternatively pass `--unit mm`. `--unit` changes the evaluation unit, not the semantics of every export: GLB is scaled to metres, STEP and 3MF keep their units, and STL and OBJ keep model units.
3. Write a named-part script. Keep reusable shapes in functions or comprehensions, give exported parts clear names, and put `_` on helpers that should not become scene parts. Use `del("name")` to discard a part. Use `section(part, z)`, `features(part)`, and `clearance(a, b)` to check geometry numerically rather than judging only from a preview.
4. Evaluate with strict checking and ask for the files you need:

   ```
   npx -y sculta-3d eval --strict --json --out out/part.glb --render out/part.png --draw out/part.svg part.sculta
   ```

   `--scene` exports and renders all parts. Without it, output is limited to the last modified part, so pass `--scene` for assemblies and multi-part files. `--view quad|front|back|right|left|top|iso` and `--size` tune renders. `.blend` output needs a local Blender installation; check that it is available before promising that format.
5. Read both the process exit code and the JSON observation. Exit 0 with `"ok": true` is the success gate. Also check that every intended part exists, `watertight` is true, `non_manifold_edges` is 0, the volume is plausible, and the bounding box matches the requested dimensions.

| Exit | Meaning |
| --- | --- |
| 0 | Evaluation and requested outputs succeeded |
| 1 | Script, evaluation, export, or I/O error |
| 2 | Command-line argument error |
| 3 | Strict geometry check failed |

Do not hide a failed check or disable strict mode to make a deliverable pass. `--no-strict` is only for diagnosing a suspect intermediate operation; a part that fails strict checks is not a finished model. Read the error text, change the operation, and evaluate again. A strict failure rejects the edit; previously checkpointed geometry is not a substitute for a passing result. Use `lint --json <file>` when a second diagnostic is useful. Some upstream documentation and newer builds describe a `--profile general|mechanical|print` option, but the published `sculta-3d@0.4.7` CLI rejects `--profile` as an unknown flag; do not pass it unless the installed CLI's help lists it.

To check an installation, run `npx -y sculta-3d --version`, then evaluate a small strict test model with GLB, PNG, and SVG output. Read the JSON observation and confirm that the files exist and that the geometry checks pass; a version response alone only proves that the CLI starts.

## Modeling rules that prevent most failures

- Keep the model parametric: lengths, hole positions, counts, and offsets belong in named values or functions. Prefer one coherent script over scattered one-off edits.
- Make boolean cutters taller or wider than the material they pass through. Do not leave coplanar faces at the cut boundary.
- Overlap joining pieces slightly before a union; exact face-to-face contact can create non-manifold edges.
- Put repeated holes in a list passed to `at=[...]` (or generate the list), not in duplicated operations.
- Bevel structural edges before a thin shell or small features that could collapse; verify the result with strict mode afterward.
- Do not union independent assembly parts just to export or preview them together. Keep them separate and use `--scene` or MCP `scene: true`.
- Inspect the generated geometry, not just its silhouette. Use `section` to confirm holes and wall thickness, `clearance` to confirm moving parts have room, and `features` to audit the found features.
- On a complex model, checkpoint before an uncertain boolean or shell operation when using MCP `tx`. Re-evaluate after each substantial stage instead of debugging one final monolithic failure.

## MCP server

The npm package includes a stdio MCP server. Its client configuration entry for clients that use the common `mcpServers` JSON shape is:

```json
{
  "mcpServers": {
    "sculta": {
      "command": "npx",
      "args": ["-y", "-p", "sculta-3d", "sculta-mcp"]
    }
  }
}
```

For Codex `config.toml`, the equivalent is:

```toml
[mcp_servers.sculta]
command = "npx"
args = ["-y", "-p", "sculta-3d", "sculta-mcp"]
```

Read and show the exact config change to the user before editing a client configuration file; do not assume one client's file path or format for another. Clients load MCP servers at startup or on reload, so a newly added entry may not appear until the client reconnects.

The server exposes exactly four tools:

| Tool | Use | Main arguments |
| --- | --- | --- |
| `eval` | Build or modify geometry; one long-lived session keeps scalar bindings between calls | `code` (required); `strict` (default true), `out` paths, `part`, `scene`, `size`, `view` |
| `inspect` | Read language topics, inspect a part, or run lint diagnostics | `topic`, `part`, `lint` |
| `tx` | Checkpoint before a risky edit, roll back a failed experiment, undo, or reset the session | `action`: `checkpoint`, `rollback`, `undo`, or `reset`; optional `tag` |
| `export` | Export or render the current model without re-evaluating it | `path` or `paths`, `part`, `scene`, `size`, `view` |

Prefer complete named-part builds over dozens of tiny calls. Parameters and `def` functions can be reused inside one `eval`; bindings persist across MCP `eval` calls but not across separate CLI processes. When an MCP result fails or has `isError`, read its text, fix the script, and retry; strict failures reject the edit. The server supports `--root DIR` and `SCULTA_MCP_ROOT` for restricting model file paths when the client needs that boundary.

After adding the MCP entry, reconnect the client and confirm that it lists the four tools. A handshake or tool list only proves that the server starts and registers tools; it does not run a model. Use `--render`/`--draw` or MCP `out` on a real model to verify geometry and images.

## Runtime notes

`npx -y sculta-3d` runs the published WASM CLI. A native Sculta executable removes the npm download dependency but may expose extra native-only commands; do not assume the WASM CLI has every native command. The WASM CLI does not support `inspect <mesh>`; evaluate scripts and the native/MCP inspection tools remain the portable path.

## Provenance and limits

Sculta is maintained by wrong-nebula at [github.com/wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) under GPL-3.0-or-later. This skill is an independent usage guide; it invokes the published `sculta-3d` package and does not redistribute its code. Official references: [CLI reference](https://github.com/wrong-nebula/sculta/blob/main/docs/reference/cli.md), [AI-agent setup](https://github.com/wrong-nebula/sculta/blob/main/docs/agent-setup.md), and [MCP setup](https://github.com/wrong-nebula/sculta/blob/main/docs/how-to/connect-ai-agents.md). Re-read the installed `spec` and `--version` when behavior or flags disagree with this guide; the tool ships frequently.

## Related skills

Use `testing-strategy` when deciding what to verify after changing a model-generation pipeline, `error-handling-and-diagnostics` when surfacing Sculta failures inside an application, `code-clarity-and-types` when writing reusable generator code, and `create-game-assets` when the mesh feeds an existing game-art pipeline. Interface and visual-design rules stay with the repository's Web, App, ToB, ToC, and Spectrum skills; this skill only produces the 3D asset.
