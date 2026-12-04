---
name: ngin
description: A complete code-first Three.js 0.187 WebGPU game engine for Roblox and Minecraft-style browser games, shipped as source. Engine loop, Jolt 1.1.0 physics with a CharacterVirtual player (walk, run, crouch, jump, swim), first and third person cameras, an R6 block character, wheeled vehicles and a towing truck, boats and buoyancy volumes, look-at interaction with carry and inventory, 16-texel procedural block textures and a material library, environment presets with a cascaded sun, day and night, rain, snow, particles, SSAO, GLB placement with colliders, and an infinite chunk-streamed voxel world. Use when a request wants a playable browser game or sandbox where walking, driving or boats already work, a blocky look, or an infinite procedural block map, with no bundler. Ships scripts/ (the engine) and scripts/examples/ (starter, sandbox, voxel-world).
---

# NGIN

Target: Three.js 0.187.0, WebGPU renderer (`three/webgpu`) and TSL (`three/tsl`), the
addons at `three/addons/`, and `jolt-physics` 1.1.0 (`wasm-compat`). `WebGPURenderer`
only; the renderer falls back to its WebGL2 backend by itself where WebGPU is missing.
Browser ES modules through an import map, no bundler, no framework, no build step. The
engine is vanilla JS in a functional style: factory functions and closures, no classes.

## What it is

An engine that already walks, drives, floats and carries, so the model builds the game
instead of a renderer and a second character controller. It ran for a year as the
reference sandbox at vault80.com and now runs the infinite block world at
https://vault80.com/3d/ngin/. Every module below is the real source, copied whole.

Use it for a walking or driving world, a Roblox or Minecraft-style level, a sandbox with
props that have colliders, day and night and weather, or an infinite voxel map. Do not
use it for photoreal rendering, for a scene that needs WebGL, or for a single material
or object; the `tsl-materials` and `procedural-geometry` skills cover those.

## Files

Copy the whole `scripts/` folder into the project as `src/` (or any name) and keep its
internal layout; the modules import each other by relative path.

| Folder | Modules |
| --- | --- |
| `scripts/engine/` | `Engine.js` (loop, services, hooks), `Renderer.js`, `SceneGraph.js`, `Clock.js`, `Config.js`, `Util.js` (`hash2`, `hash3`) |
| `scripts/input/` | `InputManager.js`, `ActionMap.js` (WASD, jump, sprint, crouch, interact E, carry F, stow G, flashlight L) |
| `scripts/physics/` | `PhysicsWorld.js` (Jolt world, CharacterVirtual, static and dynamic bodies, force fields, water, ray cast), `Water.js` (buoyancy volume + TSL surface), `Pushables.js`, `Wedge.js` |
| `scripts/camera/` | `CameraManager.js` (first person, third person orbit) |
| `scripts/player/` | `Player.js`, `CharacterModel.js` (R6 figure), `Use.js`, `Interaction.js`, `Carry.js`, `Inventory.js`, `Occupancy.js`, `Crates.js`, `Flashlight.js` |
| `scripts/vehicle/` | `Vehicle.js` (car, truck, bus, kenworth with trailer, or a GLB), `Boat.js`, `Lights.js`, `GlbVehicleModel.js` |
| `scripts/graphics/` | `Environment.js` (presets, SunLight cascades, sky dome, clouds, fog, day and night), `MaterialLibrary.js`, `ProceduralTextures.js`, `BlockTextures.js`, `WorldUVs.js`, `Instancing.js`, `Particles.js`, `ParticleEffects.js`, `Weather.js`, `AO.js` |
| `scripts/assets/` | `AssetManager.js`, `placeGltf.js` (clone, scale, static mesh or dynamic box collider) |
| `scripts/world/` | ready pieces with colliders: `Pool.js`, `VoxelHill.js`, `StalkerYard.js`, `FirePit.js`, `Fountain.js`, `Trampoline.js`, `Fan.js`, `ParticleGallery.js` |
| `scripts/examples/starter.js` | the smallest game: ground, player, resize, V to switch view |
| `scripts/examples/sandbox.js` | every module wired: pool, boats, five vehicles, crates, GLB building, weather, AO warm-up |
| `scripts/examples/voxel-world/` | the infinite block world: `noise.js`, `blocks.js`, `terrain.js`, `mesher.js`, `worker.js`, `atlas.js`, `chunks.js`, `game.js` |
| `references/page.html` | the page: import map pinned to 0.187.0 and Jolt 1.1.0, boot card, canvas |

The sandbox loads two GLB files that are not shipped (a building and a pickup). Drop
those two calls or point them at models of your own; everything else is generated.

## Page

Serve the folder over HTTP (`php -S localhost:8080`, `npx serve`, anything); `file://`
does not load modules. Start from `references/page.html`: it carries the import map,
a `#boot` card with `#boot-status` and `#boot-fill`, the `#canvas`, and a module script
that imports the game's `main.js`. Interaction needs `#prompt` and `#inventory` divs.

## Boot order

`scripts/examples/starter.js` is this, complete. Keep the order.

```js
const engine = await createEngine(canvas);                  // async WebGPU init
const input = createInputManager(canvas, engine);           // pass engine: presses flush in onLateUpdate
input.setLookMode(settings.lookMode);                       // 'drag' | 'capture' (pointer lock)
const physics = await createPhysicsWorld(engine);           // Jolt; registers 'physics' on the engine
const environment = createEnvironment(engine);
const materials = createMaterialLibrary();
const character = createCharacterModel();
environment.load('sunny');       // default-overcast | sunny | dusk | night | industrial
// build the world: every solid mesh gets a collider
const player = createPlayer(engine, physics, input, settings, character);
// after createPlayer: createUse, vehicles, boats, crates, flashlight
engine.resize(canvas.clientWidth, canvas.clientHeight);
engine.onUpdate((dt) => { /* game rules */ });
await engine.start();
```

`settings` is a plain object the player reads live every frame:

| Key | Default | Notes |
| --- | --- | --- |
| `viewMode` | `'firstPerson'` | `'thirdPerson'` shows the R6 figure |
| `lookMode` | `'drag'` | `'capture'` is pointer lock |
| `fov` | 75 | |
| `mouseSensitivity` | 0.003 | |
| `thirdPersonDistance` | 3 | scroll zooms 1.2 to 14 m |
| `thirdPersonHeight` | 0.5 | above the follow point |
| `alwaysRun`, `invertMouse` | `false` | |

Locomotion is fixed inside `Player.js`: walk 4, run 7, crouch 2 m/s, jump 8, capsule
1.8 m standing and 1.0 m crouched, radius 0.35, eyes at 1.6 and 0.9. The player steps
physics; nothing else calls `physics.step`.

## API

- `engine`: `scene`, `camera`, `renderer`, `add(obj)`, `remove(obj)`, `onUpdate(fn(dt))`,
  `onLateUpdate(fn)`, `resize(w, h)`, `setPixelRatio(n)`, `setDraw(fn)` (AO owns it),
  `start()`, `stop()`, `register(name, service)`, `get(name)`.
- `input`: `wasPressed(action)` (one frame), `isDown(action)`, `getMove()` (shared `{x, z}`),
  `consumeMouseDelta()`, `consumeTurnDelta()` (RMB), `consumeWheel()`, `setLookMode(mode)`.
- `physics`: `addStaticBox(id, {x,y,z}, [hx,hy,hz], mesh?, {x,y,z} euler?, extras?)` with
  `extras.bounce` for a trampoline; `addStaticConvexHull(id, pos, localPoints, mesh?)`;
  `addStaticMesh(id, pos, localTris, mesh?)` with a flat xyz list, 9 floats per CCW
  triangle, in body space; `removeStatic(id)`; `addDynamicBox(id, pos, half, mesh, mass,
  extras)` and `addDynamicSphere(id, pos, r, mesh, mass, extras)` with `extras.buoyancy`,
  `linearDamping`, `angularDamping`; `removeDynamic(id)`; `trackBody(entry)`;
  `addForceField({ origin, direction, reach, radius, acceleration })`;
  `addWaterVolume({ minX, maxX, minZ, maxZ, minY, maxY, surfaceY })` (the character swims
  in it; `createWaterVolume` in `Water.js` adds buoyancy for dynamic bodies and a surface);
  `castRay(ox, oy, oz, dx, dy, dz, maxDist)`; `getCharacterPosition()` (shared);
  `setCharacterPosition(x, y, z)`; `halfHeight()`; `onPreStep(fn)`; `character`
  (`position`, `velocity`, `grounded`, `height`, `radius`).
- `player`: `setViewMode(mode)`, `toggleViewMode()`, `enable()`, `disable()`,
  `setFollowTarget(fn)`, `clearFollowTarget()`, `aimOrbitBehind(yaw)`, `getPosition()`,
  `getHoldPoint(dist)`, `zoomOrbit(delta)`.
- `materials`: `get(name)` solids orange, teal, pushable, glass, glassDark, water, red,
  blue, yellow, white, darkGrey, chrome, rubber, taillight, headlight; `pack(name)` gives
  three shaded `MeshStandardNodeMaterial`s for grass, dirt, rock, stone, wood, brick,
  grassBlock, rustyMetal, concrete, asphalt, metal, plaster, corrugated, paintedMetal.
  `createGrassBlockGeometry(unit)` for grass cubes; `applyWorldUVs(geometry, tile, origin)`
  for world-tiled ground boxes.
- `environment`: `load(preset)`, `setTimeOfDay(0..1)` (0 midnight, 0.25 dawn, 0.5 noon),
  `setCycle(bool)`, `sun`. The sun is the r187 `SunLight` with two 2048 cascades over
  128 m; the sky dome follows the camera and the cloud field wraps around it, so the
  world may be unbounded. Fog is `scene.fog` plus a matching `fogNode`; set
  `scene.fog.near/far` after `load` to match a streamed view distance.
- `createWeather(engine)`: `setRain(bool)`, `setSnow(bool)`. `createAO(engine)`:
  `setEnabled(bool)`, `warm(onProgress)`; opaque-only half-resolution SSAO on ambient.
- `createUse(engine, physics, input, player, { prompt, inventory })`: look-at prompt,
  carry (F), inventory (G, 1-9 to drop). `use.interaction.add({ meshes, maxDistance,
  useAction, altAction, getText, getAltText, interact, altInteract })`. Carry is opt-in:
  `interact: () => use.carry.grab(entry)`. Pass `use.interaction` to vehicles and boats.
- `createVehicle(engine, physics, materials, player, input, { kind, id?, x, y, z,
  interaction })` with `kind` car, truck, bus, kenworth (tows a trailer), or `meshUrl` for a
  GLB with separate wheel meshes. `createBoat(..., { kind: 'fishing' | 'speedboat', ... })`
  needs a water volume. E enters and exits; L lights; Space handbrake.
- `createEffect(engine, type, { position, ... })` for smoke, fire, sparks, dust, spray,
  wake, steam and the rest listed in `scripts/graphics/ParticleEffects.js`; returns
  `{ setEnabled, setRate, setPosition, burst }`.
- Props: `createAssetManager().loadGltf(url)` then `placeGltf(engine, physics, gltf, { id,
  x, z, targetHeight, body: 'static-mesh' | 'dynamic-box' | 'none', batchStatic })`. Never
  add `gltf.scene` raw.

The long form of each area, with the measurements, is in `references/`: `walking.md`,
`interaction.md`, `vehicle.md`, `water.md`, `effects.md`, `glb.md`, `textures.md`, and
`three-r187-notes.md` for the r186/r187 adoption notes.

## The infinite voxel world

`scripts/examples/voxel-world/` is a Minecraft-style map with no edge, built on the
engine above. It is the pattern for any streamed world.

- `terrain.js`: a pure function from `(chunkX, chunkZ, seed)` to a `Uint8Array` of block
  ids, 16 x 80 x 16 plus a 1-block padding ring, so every chunk is generated alone, in any
  order, with no seams. Layered value noise (`noise.js`, rotated octaves) gives
  continents, hills, ridged mountains softened above 44 m, a sea row at 24, beaches,
  snow above 48, gravel pockets, and trees placed by a hash with a 3-block margin so a
  canopy that crosses a chunk border is complete on both sides.
- `mesher.js`: culled faces only (a face is emitted when its neighbour is air or water),
  one tile per face from a 4 x 4 atlas with a half-texel inset, baked per-vertex ambient
  occlusion from the three blocks around each corner (levels 0.5, 0.7, 0.85, 1), face
  shading top 1, sides 0.8 and 0.7, bottom 0.5, and the quad diagonal flipped toward the
  brighter pair. Water is a separate buffer of top faces lowered by 0.125.
- `worker.js`: generate and mesh one chunk per message, transfer the typed arrays back.
  Measured under Node: 1.4 to 1.9 ms per chunk, about 1,900 triangles and 180 KB.
- `chunks.js`: a ring of `viewRadius` chunks (9 by default, about 250 chunks) queued
  nearest-first to `hardwareConcurrency - 1` workers, capped at 4. Each chunk is one
  `Mesh` with `matrixAutoUpdate = false` and one `addStaticMesh` collider, but colliders
  exist only inside `physicsRadius` (2) and are removed with `removeStatic` past it, two
  per frame. Unloading disposes the geometry. `prime(x, z)` resolves once the 3 x 3 around
  the spawn stands on colliders, so the boot card hides onto solid ground.
- `atlas.js`: paints a 256 x 256 atlas at boot from the engine's 16-texel generators.
  Tile row 0 is the bottom of the canvas because `CanvasTexture` flips Y.
- `game.js`: fog near and far set to `(viewRadius - 3.5) * 16` and `(viewRadius - 0.5) * 16`,
  one sea-wide water volume at the sea row (land never dips under it, so it only acts
  where the terrain is submerged), a spiral `findSpawn` onto flat dry land, R to respawn,
  a fall net below y = -4, and `?seed=` in the URL.

## Rules

- Every solid mesh gets a matching collider. A floating mesh is a bug.
- Keep the R6 character for the player unless told otherwise.
- Game rules go in `engine.onUpdate`. Do not step physics or write locomotion.
- Few materials, few pipelines: on WebGPU the pipeline count is the load time. Reuse
  `materials`, instance repeated blocks, mesh a chunk into one geometry.
- Objects returned as shared are reused every frame; copy their fields to keep them.
- Simple geometry, 16-texel textures, Roblox and Minecraft, not photoreal.

## Measurements

| Quantity | Value |
| --- | --- |
| standing / crouched capsule | 1.8 / 1.0 m, radius 0.35 |
| walk / run / crouch | 4 / 7 / 2 m/s, jump 8 |
| step up | 0.55 m (`mWalkStairsStepUp`), max slope 45 degrees |
| gravity | -18 m/s squared |
| vehicle mass | car 1500, truck 5200, bus 9000, kenworth 7500 + 4000 kg trailer |
| boat thrust | fishing 2400, speedboat 5600 |
| sun shadows | two 2048 cascades, 128 m, intensity 0.62 |
| voxel chunk | 16 x 80 x 16, sea row 24, snow line 48 |

## Traps

- `SunLight.registerNode(SunLightNode)` must run before the first `SunLight` on r187
  (`renderer.library.addLight` is gone). `Environment.js` does it.
- Chained TSL `a.mix(b, t)` evaluates as `mix(b, t, a)`. Use the functional `mix(a, b, t)`.
- `compileAsync` is not re-entrant, and a targeted compile leaves its render target set.
- `physics.halfHeight()` is the capsule's cylinder half (0.55 m standing); the character
  position minus it is the feet. Place a character with `feetY + halfHeight()`.
- A `CanvasTexture` flips Y: UV v = 1 is the top of the canvas. Build atlases bottom-up.
- A mesh with `matrixAutoUpdate = false` needs `updateMatrix()` once after `position.set`.
- Worker results arrive after a chunk may have been unloaded; check state before adding.
- A Jolt `MeshShape` body is cheap to add but holds its triangles; remove it when the
  player leaves, or memory and the broadphase grow without bound.

## How much has been run

The engine modules are the running source of the sandbox and of the voxel game, played
for a year and headless-rendered on WebGPU (Chrome, real GPU) on 30 November 2026: boot,
walking, swimming at the coast, shadows under trees, snow at 50 m, 60 fps with 253
chunks. The examples pass a Node syntax check after the import paths were rewritten for
this folder; the voxel world's pure modules were benchmarked under Node. The sandbox was
not re-run after its two GLB loads lost their files.
