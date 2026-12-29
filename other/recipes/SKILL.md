---
name: recipes
description: "Index of the Apeiron Engine's task recipes (characters, environments, gameplay, lighting, materials, procedural modeling, reference recreation, VFX, whole games): which recipe answers which task, loaded live with ngine.recipes. Use it when no focus-area skill fits the task."
---

# Every recipe, and the area skill that routes to it

The editor carries its recipes compiled in, exactly in sync with the build you are driving. List
them live with `ngine.recipes {}` and read one with `ngine.recipes {name: "<id>"}` BEFORE you
author anything. This table is generated from the recipes' own frontmatter; the recipe you load is
the source of truth, and it wins over this page.

| Recipe | Area skill | Read it when |
|---|---|---|
| `authoring/character-from-prompt` | `area-characters` | make me a character / creature and animate it; a generated (Meshy) or imported (glTF / FBX) model should end up walking in the level |
| `authoring/character-rig` | `area-characters` | importing a character, FPS arms, or any rigged mesh; putting a weapon, tool or prop in a character's hand |
| `authoring/cinematic-sequence` | - | asked for a video, a movie, a clip, an mp4, or to turn an animation into a video file; moving the camera along a path, or cutting between cameras |
| `authoring/contact-points` | - | the support hand on a rifle's handguard, both hands on a box, a steering wheel; hands and feet on a ladder, a hand on a door handle or lever, sitting on a chair |
| `authoring/lighting` | `area-environment`, `area-lighting-lookdev` | light a scene, or relight one that reads flat; a light you placed appears to do nothing |
| `authoring/lookdev` | `area-lighting-lookdev`, `area-reference-recreation` | the render is technically correct but looks flat, muddy or amateur; asked to make a scene look good, cinematic or hero-worthy |
| `authoring/loom-kitbash-architecture` | `area-procedural-modeling` | building architecture in the editor with no shipped generator for it; need an arch, tower, column, plinth, stair or battlement |
| `authoring/loom-subassets` | `area-procedural-modeling` | a world.script node has grown past the point where a human could tune it; the same part appears more than once in a model (a window, a wheel, a hull panel) |
| `authoring/material-graph` | `area-materials`, `area-reference-recreation` | author a PBR material as a node graph on an entity; the material renders flat near-white, or black, and nothing you wire changes it |
| `authoring/model-this` | - | model this: block out a doorway, an archway, a step, a crate or a pillar; make a mesh in the level and shape it; cut a hole in this wall |
| `authoring/pose-by-text` | `area-characters` | posing a character or creature for a still, a key, or a shot; a hand must hold a prop, touch something, or reach a point |
| `authoring/post-process` | `area-lighting-lookdev` | tuning bloom, exposure, tone mapping, vignette, sharpen or the colour grade; an effect toggle or a preset 'did not apply' |
| `authoring/procedural-cliffs` | `area-environment` | making cliffs, rock faces or escarpments from a terrain; converting a terrain mask into geometry instead of a splat texture |
| `authoring/rig-verify-fix` | `area-characters` | a bind is done and you need to know whether it is any good; the skin tears, stretches, collapses or passes through itself |
| `authoring/scene-recreation` | - | recreate a reference image or concept frame as a 3D scene; handed a photo or screenshot and asked to build it in the editor |
| `authoring/spatial-placement` | - | place props on a shelf, a table, a floor or a terrain and have them sit on it; what is at this pixel, what is under this prop, how high is this surface |
| `authoring/take-polish` | `area-characters` | a blocked or splined take moves but looks floaty, skates or runs like a chicken; feet slide, sink into the floor or a box, or hover above it |
| `authoring/terrain-erosion` | `area-environment` | making terrain look eroded or weathered; adding rivers, valleys, gullies or talus to a landscape |
| `authoring/terrain-island` | `area-environment` | build an island, atoll or archipelago landform; a shoreline at a chosen sea level with a sea floor beyond it |
| `authoring/terrain-peak` | `area-environment` | build a mountain, alpine summit or massif; the reference is a tall peak with ridges, not a hill |
| `authoring/terrain-quick-color` | - | colour my terrain; quick color a heightfield |
| `authoring/terrain-river-valley` | `area-environment` | build a river valley, a forested valley with a river, or a canyon floor with water; recreate a reference heightfield network that carves a river and erodes the result |
| `authoring/terrain-slab-lookdev` | `area-environment` | recreate a terrain reference image in the Loom graph; make a heightfield a solid block with visible cut sides |
| `authoring/terrain-worldgraph` | `area-environment` | authoring terrain through the world graph; surface layers or masks not showing on terrain |
| `authoring/texture-graph` | `area-materials`, `area-reference-recreation` | author a procedural texture or material from a reference photograph; build a tiling surface — stone, brick, cobble, plaster, wood, metal — in the texture graph |
| `authoring/vault-mantle` | - | making a character climb over a low wall or an obstacle; a vault, a mantle, a climb onto a ledge, a lunge that must end at the enemy |
| `authoring/vegetation` | `area-environment`, `area-procedural-modeling` | build a tree, conifer, shrub, bush, fern, grass clump, vine or ivy; turn a leaf texture or a foliage atlas into leaf cards |
| `authoring/vfx-from-reference` | `area-reference-recreation`, `area-vfx` | recreate this fire / flame / flamethrower / smoke / explosion from a reference; make the effect look like the reference image |
| `gameplay/abilities-and-state-trees` | `area-gameplay` | an ability needs logic beyond applying its effects (a combo, a montage hit window, a charge); waiting for an input press, a montage notify or a gameplay event inside an ability |
| `gameplay/abilities-in-rust` | - | write abilities in rust; gameplay ability system from a wasm module |
| `gameplay/ai-in-rust` | - | a behaviour-tree condition or action the shipped palette does not have (threat, leash, faction, a game rule); an EQS test, an EQS generator or a perception sense of your own, written in a module |
| `gameplay/arena` | - | make an arena shooter; player vs waves of enemies |
| `gameplay/blueprints` | `area-gameplay` | building or editing a blueprint graph over mcp; the blueprint is attached and the entity does nothing |
| `gameplay/code-tiers` | `area-gameplay` | should this be a script or code; which code tier - write it in rust |
| `gameplay/dash` | - | add a dash; dodge roll / quick step / blink forward |
| `gameplay/ea-game` | - | build the early access game; a complete game from the third person template |
| `gameplay/enemy-that-attacks` | - | an enemy that attacks me; the AI chases but never hurts the player |
| `gameplay/experiences` | - | several game modes in one project; Lyra experiences / game features |
| `gameplay/first-game` | `area-gameplay` | make a simple game; a game where you collect things to win |
| `gameplay/first-person-shooter` | - | make an fps game; first-person shooter, a shooter game, a gun I can shoot |
| `gameplay/game-hud` | `area-gameplay` | score / lives / timer display; show the player's health, ammo or score on the screen |
| `gameplay/game-shell` | - | main menu / title screen for the game; game over screen / you win screen |
| `gameplay/grid-puzzle-controller` | - | make a tetris game; make a snake game |
| `gameplay/multiplayer` | `area-gameplay` | making a multiplayer game, players who join the same match over the internet; testing a game with several players |
| `gameplay/play-step-verify` | `area-gameplay` | play testing a game deterministically over mcp; stepping the simulation an exact number of ticks |
| `gameplay/presentation-in-rust` | - | play a montage, chain a combo section or read a montage's state from a wasm module; set an anim-graph parameter, an IK goal, a layer weight, or read a socket from code |
| `gameplay/projectile-weapon` | - | shoot fireballs / rockets / arrows; a projectile weapon |
| `gameplay/rhai-scripting` | `area-gameplay` | attaching a rhai script to an entity over mcp; the script compiles and nothing happens |
| `gameplay/runtime-world-from-rust` | - | play a cutscene from code; put the player character into a sequence |
| `gameplay/rust-components-and-systems` | - | write gameplay systems in rust; attach an entity to another from code |
| `gameplay/rust-module-state` | - | add a component in rust without the engine source; a rust system that keeps per-entity state (score, cooldown, ammo) |
| `gameplay/ship-kit` | - | build an installer (Setup.exe) players double-click; Linux build / tarball / AppImage |
| `gameplay/team-modes` | - | a team deathmatch; control points / capture zones |

Start the session with `editor.context`. A `not_entitled` answer means the editor is not signed in:
the `apeiron-editor` skill has the steps. If `ngine.recipes` itself cannot be reached, ask the user
to run `/apeiron:status`.
