---
name: area-gameplay
description: "Apeiron Engine, Gameplay: rules, pickups, HUD, Blueprints, Rhai scripts, Rust code tiers, AI and multiplayer — and proving the logic RAN with stepped play."
---

# Gameplay (focus area)

This is a **router**, not the workflow. The area brief and its recipes live in the engine and
always match the build you are connected to, so load them from the running editor before you act:

    ngine.recipes {name: "areas/gameplay"}

It says which recipe to read first and which door answers which need. Then load the recipe the
task needs (`ngine.recipes {name: "<id>"}`), follow its numbered steps and read its warnings first.
The `recipes` skill lists every recipe, in every area.

## Recipes this area routes to

| Recipe | What it covers |
|---|---|
| `gameplay/first-game` | The smallest whole game (collect the coins): a match on Play, counted pickups, a bound HUD, a win banner. |
| `gameplay/blueprints` | Build a Blueprint over MCP and prove it RAN (text authoring, tag and plugin nodes). |
| `gameplay/rhai-scripting` | Attach a Rhai script and prove it RAN - snapshot-in/effects-out, the quiet fuel limit, where runtime errors go. |
| `gameplay/code-tiers` | Blueprint vs Rhai vs Rust (WASM / native) code tiers - which, how; an MMO split. |
| `gameplay/play-step-verify` | Deterministic play-tests: exact tick windows, input timelines, spawn placement, Play on a world copy. |
| `gameplay/game-hud` | A designed game HUD: cards, bars, game-over modal. |
| `gameplay/abilities-and-state-trees` | Ability graphs with latent tasks and StateTree AI with affordances, authored over MCP and proven to run. |
| `gameplay/multiplayer` | Multiplayer: GameMode, replication, RPCs, RepNotify, join codes, voice, proof on every peer. |

## Ops it names

`game.set_ruleset`, `place.actors`, `blueprint.from_text`, `blueprint.validate`, `script.set`, `script.compile_check`, `gui.write`, `game.play`, `game.step`, `game.stop`, `game.make_ai`

Check each op's arguments with `ngine.describe` before the first call: the recipe is the
order and the discipline, the live schema is the spelling.

Start the session with `editor.context`. A `not_entitled` answer means the editor is not signed in:
the `apeiron-editor` skill has the steps. If `ngine.recipes` itself cannot be reached, ask the user
to run `/apeiron:status`.
