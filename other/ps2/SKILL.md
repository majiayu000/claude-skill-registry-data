---
name: ps2
description: Makes a PlayStation-2-era game scene for a reel, like an open-world game from 2001 to 2005 on an old TV. Soft low-resolution 3D, low-poly people and cars with painted textures, neon on wet streets, thick night fog, interlace lines and a game HUD (radar, wanted stars, a button prompt, a big gold title). The built-in scene is a police chase - a grandma in a beige sedan drifts round a corner, two police cars miss it and plough into a fruit stall, MISSION PASSED. Use when the user runs /ps2 or asks for a PS2-style, early-2000s game, sixth-generation console, "wanted level" or "mission passed" animation.
---

# /ps2

```
┌──────────────────────┐
│ HOTEL      ★ ★ ★ ☆ ☆ │  wanted stars light up one by one
│  ▓▓  MISSION PASSED  │  gold title slams in at the payoff
│  ▓▓ home before bingo│  small serif line under it
│    ▟█▙  ▁▟▤●▤▙▁      │  police behind, groceries on the roof
│   ▐◙██▌▐█(◉‿◉)█▌     │  she is at the wheel, very focused
│ (◎)  Press ✕ to drift│  radar, button prompt
│ ░░▒▒░░ wet road ░▒░░ │  neon and headlights in the puddles
└──────────────────────┘
```

## First use
This skill's folder is the "Base directory" Claude Code shows when it loads it.
```bash
SKILL_DIR="<base directory of this skill>"
KIT=$(python3 -c 'import os,sys;print(os.path.realpath(os.path.join(sys.argv[1],"..","..","kit")))' "$SKILL_DIR")
[ -s "$KIT/vendor/gsap.min.js" ] && [ -d "$KIT/node_modules/three" ] || bash "$KIT/setup.sh"
```
Needs ffmpeg and Node.

## Steps
1. **Words.** A big title that sounds like a game ("MISSION PASSED") and a small line that makes it funny ("home before bingo"). The prompt tells the viewer what is about to happen.
2. **Spec.** Write `<name>.ps2.json` (below).
3. **Build.** Run `python3 "$SKILL_DIR/build.py" <spec.json>`. It takes about 2 minutes (WebGL in headless Chrome). Add `--snap 1.7,2.5,3.4` for quick PNGs.
4. **Check** the sheet: she can be seen through the windscreen, both police cars are in the crash, and the title is inside the red frame.
5. **Hand over** the mp4 path.

## Spec
```json
{"title": "MISSION PASSED", "sub": "home before bingo", "prompt": "Press ✕ to drift", "plate": "NANA", "car": "#d8c49a", "cardigan": "#e0568c", "stars": 5}
```
- **`title`**: the gold line, up to 16 characters. **`sub`**: the line under it, up to 26.
- **`prompt`**: up to 22 characters, with one of ✕ ○ □ △ drawn as a round button. Long lines shrink to fit.
- **`plate`**: her number plate, up to 7 characters. **`car`**, **`cardigan`**: colours like `#d8c49a`.
- **`stars`**: how many wanted stars light up, 1 to 5.
- **`hold`** (optional): extra seconds at the end. **`out`** (optional): the output path.

Timeline: the chase (0–2.2 s, a police car bumps her at 1.72 s), the handbrake (2.22 s), sideways (about 2.5 s), the first police car hits the stall (2.76 s), the second (2.92 s), the title (2.97 s), the small line (3.05 s), the stars go out one by one (3.4–3.8 s). For a reel that shows only part of it, start at 1.6 s.

## Make another scene
`template.html` has two marked parts. Copy it next to the spec, set `"template": "my-scene.html"`, keep everything up to `END OF THE STYLE KIT`, replace what is under `SCENE`, and leave the closing `</script></div></body></html>` lines at the very end. Metres, +y up, people and cars face +z.

A scene is always the same few pieces:
```js
const stage = new Stage($('c')), scene = stage.scene, LAMPS = [];
mood({}); nightSky(scene);                                    // before anything that bakes light
streetLamp(scene, LAMPS, -4, 2);                              // lamps and neon first, then buildings and ground
const wet = tex(256, 256, (g) => { rect(g, 0, 0, 256, 256, '#5c5a72'); speckle(g, 0, 0, 256, 256, 4000); });
const road = new Build().quad([-40,0,20],[40,0,20],[40,0,-5],[-40,0,-5],40,14).mesh(wetMat(stage, wet), scene, { lamps: LAMPS });
stage.dry.push(road);                                         // ground never mirrors itself
const guy = person({ top: '#c0a050', moods: ['calm', 'shock'] }, scene);
function pose(t) {                                            // place everything from t alone
  lampsNear(LAMPS, 0, 0); guy.setMood(t > 2 ? 'shock' : 'calm'); POSE.idle(guy, t);
  const C = stage.cam; C.position.set(.5 * t - 1, 1.3, 5); C.lookAt(0, 1.2, 0); C.fov = 46; C.updateProjectionMatrix();
}
function renderAt(t) { stage.render(t, pose, { ghost: .24, back: 1 / 45 }); /* then the HUD */ }
window.addEventListener('hf-seek', (e) => renderAt(e.detail.time)); renderAt(window.__hfThreeTime || 0);
```

The kit. Each function has its full options in a comment above it in the template.

Time
- `kf(t, [[time, value, ease]])`: keyframes; ease is `s` smooth (default), `l` linear, `in`, `out`, `back`.
- `travel(t, [[time, speed]])`: distance covered, for anything that drives or rolls.
- `ring(t, t0, freq, damp)`: a spring that shakes after a hit at `t0`. `wob(t, a, b, c)`: hand-held shake.
- `smooth(a, b, x)`, `lerp`, `clamp`, `mod`: the usual. `hash(a, b)`: a fixed random number, safe at any time.
- `rnd()`, `rr(a, b)`, `pick(list)`: seeded random, only while building the scene.

Paint and materials
- `tex(w, h, (g) => ...)`: a canvas texture. `rect`, `speckle`, `grime`, `shade`, `blot` fill it and `words(g, text, x, y, size, colour)` writes on it.
- `KNIT`, `CLOTH`: ready textures for clothes.
- `mat({map, tint, glow, env, unlit, alpha})`: the one material, lit per vertex. `env` is chrome, `unlit` is for signs, `alpha` is `cut`, `blend` or `add`.
- `wetMat(stage, map, {metres, wet})`: ground that mirrors what stands on it.

Light
- `mood({sky, ground, key, keyDir, fog, fogRange, fill})`: the level's light and fog. Call it first; `mood({})` is this night.
- `lampsNear(lamps, x, z)`: lights the moving things from the 8 nearest lamps. Every frame.
- `flashLight(i, x, y, z, range, r, g, b)`: 6 moving lights (`i` 0 to 5), for sirens and headlights.

Models
- `new Build()`: chain `.at(x, y, z, rx, ry, rz)` and `.ink(colour)`, then `.box(w, h, d, x, y, z)`, `.quad(a, b, c, d, nu, nv)`, `.tube(r0, r1, height)`, `.ball(rx, ry, rz)`, `.beam(from, to, width)`, `.loft(rings)`, `.tri`; finish with `.mesh(material, parent, {crease, lamps})`.
- With `lamps` the light is baked in and the model can't move. Leave it out for anything that moves.
- `group(parent, x, y, z)`: an empty to move things together.

People and cars
- `person({skin, hair, style, glasses, old, top, topTex, pants, head, moods, seated}, parent)`: a person with joints. `setMood('calm')` (or `focus`, `grit`, `smug`, `shock`; list them in `moods`), `reach('L', x, y, z)` puts a hand somewhere.
- `POSE.idle`, `POSE.walk`, `POSE.cheer`, `POSE.panic` `(person, t, offset)`: whole-body moves, every frame.
- `car({paint, shine, police, plate, trim, lights, dirt}, parent)`: `spin(angle)`, `steer(angle)`, `lean(pitch, roll, lift)`; `seat.L` holds a `seated` person, `rack` is the roof.
- `carGlow(car, sprites, {flash: [red, blue], brake})`: headlight glare, brake lights, siren.

City
- `nightSky(parent)`: sky, stars, moon and a far skyline.
- `building(parent, lamps, x, z, w, d, h, wall, {s: [shop, shop]}, {faces: 's'})`: a block centred on x, z with shops on the sides you name (`n` -z, `s` +z, `e` +x, `w` -x).
- `wallTex('brick' or 'panel', base, trim)`: the upstairs wall. `shopTex(name, 'glass' or 'shutter', base, light, neon)`: a shop front.
- `neon(parent, lamps, text, x, y, z, w, h, 0xff3d6e, {face: 'z', vertical, range, power})`: a lit sign that also lights the street.
- `streetLamp(parent, lamps, x, z, turn)`: a sodium lamp. `lampGlow(lamps, sprites)`: the glow round each one, every frame.

Effects
- `new Sprites(max, parent)`: then every frame `begin()`, `put(kind, x, y, z, size, r, g, b, a, {add, vel, rot})`, `end()`. Kinds are 0 smoke, 1 glow, 2 streak, 3 speck; `add` adds light, `vel` stretches it into a spark.
- `bakeFlight([{t0, p, v, r}])`: things that fly, bounce and roll, worked out once. `.at(i, t, out)` gives the place.

Screen
- `new Stage(canvas)`: the console: small render, wet mirror, ghost, glow, interlace. `.render(t, pose, {ghost, back})`.
- `makePrompt(el, text)`: the button prompt. `fitText(el, width)`: shrinks a line to fit.
- `makeStars(el, n)`: the wanted stars. `makeTitle(el, text)`: the gold title.
- `drawRadar(canvas, {me: {x, z, yaw}, roads: [[x0, z0, x1, z1, width]], blips: [{x, z, c}], metres})`: the round map.

Two rules: every position comes from `t` alone (no running totals, no `rnd()` in `pose`), because the ghost draws each frame twice and frames render in any order. And the kit's `#hud` pieces live in the page's HTML, so leave them there and hide what you don't use.

## Taste
- An ordinary person doing something absurdly serious. One gag, one crash, one title.
- The look is soft, not pixelated: blurry textures, light in patches, fog, a faint ghost behind fast things. Hard pixels and wobbly corners are `/low-poly`.
- Keep the camera low and close, and put something bright on the wet ground.
- Draw your own city, people and shop names. Don't use a real game's title, logo, map, font or characters.
- Nobody gets hurt: fruit, boxes and hubcaps fly, people jump aside.
- Named after the look of PS2-era games; not affiliated with Sony, PlayStation or any game studio.
