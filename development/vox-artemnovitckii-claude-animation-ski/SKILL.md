---
name: vox
description: Makes a Vox style paper-collage explainer shot for a reel. A real desk with a folded paper map, halftone black-and-white cut-outs with white scissor edges and soft shadows, flat yellow, red yarn, bold label strips and a serif headline that gets a highlighter swipe, all moved in stop motion. The built-in scene is "Why planes avoid Tibet", where the plateau pops up like a pop-up book and throws the plane off its route. Use when the user runs /vox or asks for a Vox-style animation, a paper collage or cut-out explainer, a map explainer with a red route, or a "why does X" editorial shot.
---

# /vox

```
┌──────────────────────┐
│ ┌──────────────────┐ │
│ │ Why planes       │ │  serif headline on a paper card
│ │ avoid ▓Tibet▓    │ │  a highlighter swipes the key word
│ └──────────────────┘ │
│      ◢◣ ( ) ◢◣       │  halftone mountains pop up, yellow sun behind
│   ◢◣◢██◣◢██◣◢◣       │
│    [avg 14,800 ft]   │  yellow label strip slaps on
│  ~~~~✈     • EAST    │  red yarn follows the plane around
│   paper map    ASIA  │
└──────────────────────┘
```

## First use
This skill's folder is the "Base directory" Claude Code shows when it loads it.
```bash
SKILL_DIR="<base directory of this skill>"
KIT=$(python3 -c 'import os,sys;print(os.path.realpath(os.path.join(sys.argv[1],"..","..","kit")))' "$SKILL_DIR")
[ -s "$KIT/vendor/gsap.min.js" ] && [ -d "$KIT/node_modules/three" ] || bash "$KIT/setup.sh"
```
Needs ffmpeg and Node. It renders with WebGL in headless Chrome.

## Steps
1. **Story.** One question with a surprising physical reason ("why planes avoid Tibet": the ground is too high). Check the number on the label against a source.
2. **Spec or scene.** For the Tibet scene, write `<name>.vox.json` (below). For any other story, write a new scene (below).
3. **Stills first.** Run `python3 "$SKILL_DIR/build.py" <spec.json> --snap 0.6,1.7,2.3,2.6,3.2,4.0` and look at them. It takes about 15 seconds.
4. **Build.** Run it again without `--snap`. A 4.4 s clip takes about 2 minutes.
5. **Check** the sheet: the headline sits inside the red frame and the plane doesn't cover a label.
6. **Hand over** the mp4 path.

## Spec
```json
{"title": ["Why planes", "avoid Tibet"], "highlight": "Tibet", "label": "avg 14,800 ft", "region": "TIBET", "from": "EUROPE", "to": "EAST ASIA"}
```
- **`title`**: 1 or 2 lines, under ~16 characters each. Longer lines shrink to fit.
- **`highlight`**: the piece of the title the marker swipes, spelled exactly as in the title. `""` for none.
- **`label`**: the number that answers the question, under ~18 characters.
- **`region`**, **`from`**, **`to`** (optional): the words on the map. Two words in `to` become two strips.
- **`accent`** (optional, default `#ffd800`, which reads as about `#f7e409` under the lamp) and **`line`** (optional, default `#e0261c`): the one loud colour, and the route.
- **`hold`** (optional): extra seconds at the end. **`out`** (optional): the output path.

Timeline: the plane flies and the route runs ahead of it (0–1.8 s), the paper swells (1.8–2.33 s), the mountains snap up and the route breaks (2.33 s), the headline stands up (2.5 s), the marker swipes (2.83–3.1 s), the label slaps on (2.92–3.17 s), and the plane keeps flying around until the end. For a reel that shows about 2 seconds, start at 1.6 s.

The facts: the Tibetan Plateau averages over 4,500 m (about 14,800 ft). If a cabin loses pressure, the crew has to get down to about 10,000 ft, and there the ground is higher than that. Some flights do cross it, so say planes "avoid" it, not that they never fly there.

## Write a new scene
`template.html` has two marked parts. Keep everything above `SCENE` (the style kit) and replace everything below it.

1. Copy `template.html` next to the spec as `my-scene.html`, and set `"template": "my-scene.html"` in the spec.
2. Under `SCENE`, put the set on the desk once, then write `draw(t)`, which places everything for the time `t`. Keep the last lines (`renderAt`, the `hf-seek` listener and `window.__built = true`) as they are.
3. `draw(t)` must give the same picture for the same `t`: no `Math.random`, no clocks, nothing added up from frame to frame. Use `hash`, `rng` and `jitter`.
4. The spec only takes the keys in `DEFAULTS` in `build.py`. Reuse those (`title`, `highlight`, `label`, ...) or write the other words straight into the scene.

A whole small scene:
```js
const key = lamp(scene, { dir: [-.95, 1.15, 1.15], color: 0xfff0dc, intensity: 3, size: .16 });
lamp(scene, { dir: [.25, 1.3, .35], color: 0xdfe8f2, intensity: 1, size: 1, map: 2048, bias: -.001 });
scene.add(new THREE.HemisphereLight(0xfff6ea, 0xb39b7c, .62), desk());
const map = await paperMap({ lat: -16, lon: -64, box: [-4, -4.4, 4, 4], creaseX: [-1.6, 1.6], creaseZ: [.4] }); scene.add(map.mesh);
const [x, z] = map.at(-16.5, -68.1), p = pin(); p.position.set(x, map.y(x, z), z); scene.add(p);
const hill = popup(range({ width: 2.6, h: 4, seed: 9, peaks: [[.3, .7, .3], [.6, 1, .34]] }), { x, z: z - .3, lean: .35 }); scene.add(hill);
const card = headline(SPEC.title, { width: 4.4, highlight: SPEC.highlight }), up = popup(card, { z: -2.2, lean: .5 });
card.position.y = .6 + card.userData.height / 2; scene.add(up);
function draw(t) {
  hill.open(poses(POP, t, 1.0)); up.open(poses(POP, t, 1.5)); card.userData.swipe(smooth(2, 2.4, onTwos(t)));
  aim({ x: 0, y: .4, z: -.4, dist: 13.4 - t * .2, el: 48, az: -4 + t }); develop(t, new V3(0, .4, -.4), .7);
}
```

### The style kit
The desk is the x/z plane, y is up, and +z is toward the camera. On a map, one unit is 1,000 km.

Time
- `onTwos(t)`, `stepOf(t)`: time in 12 steps a second. Move paper with this and the camera with plain `t`.
- `poses([...], t, t0)`: one hand-written value per step from `t0`. `POP` is a ready list for a hinge that snaps open.
- `jitter(id, t, amount)`: the tiny shift a hand leaves, new on every step.
- `keys([[t, v], ...], t)`, `smooth`, `lerp`, `clamp`, `hash`, `rng`: curves and seeded numbers.

Paper
- `desk(color)`: the surface under everything.
- `sheet(poly, {tex, box, color, back, thick, folds, fold})`: paper cut along any outline, with real thickness and folds. `rectCut(w, h, seed)` gives a hand-cut rectangle.
- `flat(mesh)`: lays a standing sheet on the desk.
- `newsprint(w, h, columns, seed)`, `gridPaper()`: canvases for loose papers. The "text" is only bars.
- `scraps(n, {at, spread, speed, colors})`: bits that burst out and land, with `.fly(age, groundY)`.

Photos and cut-outs
- `photo(setup, {w, h})` with `studio(scene)`: a black-and-white photo of any three.js model you build.
- `halftone(canvas, {pitch, gamma, lift, keep, spot})`: prints it as dots. Materials marked `userData.spot` print in the `spot` colour.
- `cutout(canvas, {width, edge, folds, fold})`: cuts it out with a white edge. `print(canvas, {width})` keeps it a rectangular photo.
- `airlinerCut(width)`, `markerCut(width)`, `range({width, h, seed, peaks, folds})`, `rangePhoto(...)`: a plane, a highlighter and mountains, ready made.

Map
- `await paperMap({lat, lon, box, creaseX, creaseZ, land, sea})`: a folded relief map of anywhere in the world. `.at(lat, lon)` gives `[x, z]`, `.y(x, z)` the paper's height. Set `.wave.dome = {x, z, rx, rz, h}` or `.wave.ring = {x, z, r, w, h}` and call `.refresh()` to make it swell or ripple. A straight line through the centre is a true great circle.
- `region(map, [[lat, lon], ...])`: an outline on that map, ready for `sheet()`.
- `pin(color)`, `thread(radius, color)` with `.lay(points, soft)`: push pins and yarn.

Type
- `headline(lines, {width, highlight})`: the serif card. `.userData.swipe(0..1)` runs the highlighter, `.userData.tip(p)` is where the marker's tip goes.
- `strip(text, {size, bg, fg})`: a bold label strip.

Set and camera
- `popup(mesh, {x, y, z, lean, yaw})`: hinges something like a pop-up book, with `.open(0..1)`. Lean it back 0.3 or more when the camera looks down.
- `lamp(scene, {dir, size, intensity})`, `moveLamp(...)`: lamps with real paper shadows, sharp at the contact and soft further away. Move them with the camera.
- `aim({x, y, z, dist, el, az})`, `develop(t, focus, blur)`: the camera, then depth of field, grain and the final picture.

## Map data
`world.json` holds coastlines and lakes from Natural Earth and relief shading from NOAA's ETOPO1, both public domain. It covers the whole world, so a new map needs no download. There are no borders in it: label regions, not countries, where a border is disputed.

## Taste
- One object, one gag. The thing the headline is about should be what moves.
- Yellow is the only loud colour and red is only for lines. Everything else is paper or black-and-white.
- No tape strips, no price tags and no logos. Paper is held by pins, folds and its own weight.
- Keep text at 44 px or more on the final frame and stop at one headline, one number and a few map words.
- Named after the style of Vox's videos; not affiliated with them. Don't copy their logo, title cards or footage.
