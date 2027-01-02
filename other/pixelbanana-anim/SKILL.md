---
name: pixelbanana-anim
description: Turn one character (an image, or just a description) into an 8-direction pixel art sprite sheet with idle and walk animations, using Nano Banana (Gemini image generation) in Chrome; returns the sheet, frames and a GIF. Also makes single side-view actions (run, attack, jump). Use for requests like "/pixelbanana-anim hero.png", "make an 8-direction walk sheet of a goblin merchant" or "attack animation of this character". Needs the pixelbanana skill.
---

# pixelbanana-anim: 8-direction idle + walk sheets

Builds on the `pixelbanana` skill (installed next to this one): same checkerboard canvas, same Gemini steps, same grid reader. Each canvas holds gray **mannequins** posed for every frame; Gemini redraws the canvas with the character in every pose, and the result is read cell by cell.

**Goal: whatever the input (an image of any kind, or only a description), the result is the character in 8 directions with an idle loop (2 frames) and a walk cycle (4 frames).** S, SE, E, NE, N are drawn by Gemini; SW, W, NW are their mirrors.

Four rules hold in every stage:
1. **A reference image is used only as the original.** It is never shrunk to pixel art: it is attached after every canvas, and Gemini draws the pixel art character from it in the turn.
2. **Both hands are checked for held items.** Whatever is in each hand gets a rod marker and is kept in every frame.
3. **The face never changes** in idle or walk. Every turn, walk and fix prompt says so.
4. **Every Gemini image must come back at the canvas resolution, or it is not used.** Split cells, `OFF GRID`, on-grid edges below 0.9 (even when the reader says `ON GRID (noisy cells)`), cells of another size than the canvas, or (for `ref`) a character taller than asked: the tool exits with `REJECTED` and makes nothing. Never shrink, enlarge, re-read on another grid or otherwise adjust such an image, and never pass it on to the next stage: resend the same canvas in a new tab and chat until it comes back at the canvas resolution, then go on. This holds for the first (reference) image as much as for turn, walk and fix.

Flow:

```
(no reference)  new ─ Gemini ─ ref (1x pixel art, top frame) ┐
(reference)     ref (original kept as is) ───────────────────┴─ prep ─ Gemini [turn] ─ read turn ─ Gemini [walkA ...] ─ read walk… ─ build (sheet, GIF)
```

`ANIM` = this skill's `lab`, `PB` = the pixelbanana skill's `lab` (e.g. `~/.claude/skills/pixelbanana-anim/lab`, `~/.claude/skills/pixelbanana/lab`). Tool: `python "$ANIM/tools/eight.py"`. Run outputs go to `$ANIM/Test/` (git-ignored):

| Path under `$ANIM/Test/` | What |
|---|---|
| `ref/<name>_orig.png`, `ref/<name>.json` | case A: the original image (tiny images enlarged with nearest neighbour), target height |
| `ref/<name>.png` | case B: 1x pixel art reference from `new` |
| `templates/gemini/<name>_turn.png`, `<name>_walkA.png` … (+ `_1x.png`, `.json`) | canvases to upload, 1x previews, specs |
| `prompts/canvas/_<name>_<stage>.txt` | one-line prompts |
| `gen/gemini/<name>_<stage>.png` | Gemini images |
| `out/eight/<name>/` | `<name>_sheet.png` (1x, transparent), `<name>_sheet_x<k>.png`, `<name>_check.png` (labeled grid), `<name>.gif`, `frames/<name>_<dir>_<anim>.png`, `sheet.json`, `job.json`, per-stage reads |

Sample mannequin sheet (what the canvases show, 8 directions × idle1, idle2, walk1–4): `$ANIM/samples/mannequin_8dir_h32_preview.png`; with a held-item rod: `mannequin_8dir_h32_propright_preview.png`. Regenerate with `eight.py mannequins [--height H] [--prop right|left]`.

## Pre-checks

Do the pixelbanana pre-checks (Python packages, Claude in Chrome, **Gemini sign-in and plan → `OUT_PX`**, 1024 or 2048); skip any that already passed in this conversation. Pass `--out-px <OUT_PX>` to `new`, `prep` and `anim.py prep`: it decides the canvas sizes. Result cells of 8 px or more stay on the grid, 4 px is a fallback that often drifts:

| character height | 1024 px account | 2048 px account |
|---|---|---|
| 32 | turn and walk on 128 cells (8 px); 2 walk canvases | turn on 128 cells (16 px); 1 walk canvas of 256 cells (8 px) |
| 48–64 | turn/walk on 256 cells (**4 px**, drifts); 64 tall with a held item does not fit the turn | 256 cells (8 px); when 5 directions do not fit one 256-cell canvas, the turn is split in two (`turn`: S SE E, `turnB`: NE N) and the walk uses block canvases (per direction the character + 4 walk mannequins in 2×2; `walkA` S+SE, `walkB` E+NE, `walkC` N) |

512-cell canvases (4 px cells on 2048 px) came back off the grid in every test (64-tall knight, mage, cleric, Dec 2026), so `prep` and `read turn` never plan them when an 8 px split exists. Draw every printed stage (`turnB` too, each in its own tab); `read` of the last turn stage plans the walk.

So for characters taller than about 40 cells, use a 2048 px account if the user has one, or make a smaller character (`new --height 32`, or `ref "<image>" --height 32` as the target height in case A). A drawn image is never shrunk to fit (rule 4). If `$PB/tools/gcanvas.py` is missing, stop: the pixelbanana skill must be installed next to this one.

## 0. Inputs

| Item | Value | Default |
|---|---|---|
| reference | an image path (pixel art, illustration, photo of a figure) | none → case B |
| subject | short English description (outfit, colors, weapon) | describe what you see in the reference |
| held items | what is in the character's **right** hand and what is in its **left** hand (`--held-right`, `--held-left`) | check both hands in the reference; an empty hand → leave its option out |
| name | lowercase letters, digits, underscores; do not reuse one | `<character>` |
| height | character height in cells | 32 (taller characters need bigger canvases and drift more) |

## 1. Reference

**Case A, a reference image: keep the original, never shrink it to pixel art.**
```bash
python "$ANIM/tools/eight.py" ref <name> "<image>" [--height 32]
```
The image is saved as `Test/ref/<name>_orig.png`; images under 512 px are enlarged with nearest neighbour only so Gemini can read them. No 1x pixel art reference is made. `--height` is only the **target** height in cells: 32 by default, or the image's own height for small 1x pixel art of 16–40 cells. In the turn, Gemini gets the original as the second image and draws the pixel art character from it; the turn canvas has no top reference frame. The front idle1 Gemini draws becomes the pixel art reference for the later stages, and the original stays attached to every stage. The image may face any direction, but it must show the **whole body**. For a bust or a cropped image, use case B with a description instead.

**Case B, no reference (description only):** make a front-view character with the pixelbanana axe canvas, then read it as the reference:
```bash
python "$ANIM/tools/eight.py" new <name> "<subject>" [--height 32] --out-px <OUT_PX>
```
Draw it in Gemini (step 3 with the canvas and prompt printed: the canvas is in `$PB/Test/templates/gemini/`), then
```bash
python "$ANIM/tools/eight.py" ref <name> [--pb-image <downloaded PNG>]
```
`ref` keeps the drawing exactly as Gemini drew it on the canvas grid (1x, cropped only, never resized). It refuses (`REJECTED`, no reference made) an image with split cells, off the grid, or with a character taller than `--height`: resend the same canvas in a new tab and chat and run `ref` again with the new download, as often as it takes (rule 4). A character a little shorter than asked is kept at its own size. Open `Test/ref/<name>_x*.png` with Read: one whole character, front view, no leftover axe. Otherwise resend the same canvas.

## 2. Turn canvas

```bash
python "$ANIM/tools/eight.py" prep <name> --subject "<subject>" --out-px <OUT_PX> [--held-right "<item>" --grip-right <grip>] [--held-left "<item>" --grip-left <grip>] [--height H]
```
Canvas: 5 columns (S, SE, E, NE, N) × 2 rows of mannequins. idle1 is standing; idle2 is the breathing dip (head, shoulders, arms and torso one cell lower, legs unchanged). Case B also has the 1x reference in a top frame. When `prep` prints a `second image` (case A: the original, always), upload it **after** the canvas. The same goes for the walk and fix stages.

- **Held items: check BOTH hands, every time.** Look at the character's right hand and its left hand separately. For each hand that holds something (sword, staff, lantern, shield…), pass that hand's option: `--held-right "<item, short English>"` and/or `--held-left "<item>"`. Sword and shield means both. The hand is the character's own: in a front view, an item on the viewer's right is in the character's **left** hand. Each holding hand gets a rod on every mannequin (**brown = right, blue = left**). Every prompt names both items, tells Gemini to check both hands in every frame, and forbids dropping, hiding or swapping items between hands. Without the rods, held items vanish in many walk frames. Nothing held: leave both out. (`--held "<item>" --hand right|left` still works for one item.)
- **Grip: read it from the first frame (the front reference), every time.** Look at how each held item points in the reference and pass `--grip-right` / `--grip-left` (`prep` refuses a held item without one):

  | grip | the item in the first frame | e.g. |
  |---|---|---|
  | `down` | along the side, blade or tip straight to the ground | sword hanging at the side |
  | `down-out` | low, tip down and angled away from the body | saber held out to the side |
  | `staff` | upright, foot on the ground, top above the head | staff, monk's staff, spear planted |
  | `upright` | vertical, held by its middle | bow, banner pole held mid |
  | `up` | raised, pointing up | raised sword, torch |
  | `forward` | level, pointing the way the character faces | leveled spear |

  The rod is drawn as that same direction in body space, so it points the same way in all 8 directions and every walk pose; every prompt names the grip and forbids flipping, raising or lowering the item. Before this (a rod always pointing up), Gemini raised swords that hung down in the reference in most walk frames and held staffs like canes in some directions. Check the rods with `eight.py mannequins --job <name>` (preview in `$ANIM/samples/`).
- **Size: the mannequins are drawn at the character's size, every time.** `prep` fits them to the reference (e.g. 20x32): evenly scaled (never stretched), the body widened or narrowed to the character's build (not the head), the lowest foot of every pose on the character's floor, and the head starting below the rows the character has above its head (horns, hat), so every pose, walk included, spans exactly the reference height (the plain mannequin was 34-35 cells tall). Every prompt asks for exactly that height, never larger than the mannequin. `read` and `build` list frames taller than the reference with the `redo` command for them; `read` refuses an image Gemini redrew at another scale (cells far from the canvas size) and asks for a resend.
- **Face:** every prompt (turn idle, walk, fix) tells Gemini to keep exactly the same face (eyes, eyebrows, nose, mouth, expression, face shape, skin color, hairstyle) and names the face colors found in the reference (skin, eyes). The code also keeps it: the face is the largest patch of the skin color in the head; `build` sets dark face pixels (eyes, brows) back to the reference eye colors and copies each direction's idle1 face onto its other frames (S, SE, E; skipped for a frame whose face differs in size by more than a cell, and printed). Only the body moves.
- **Idle:** Gemini draws both idle frames (never make idle2 in code). The prompt asks for idle2 as a copy of idle1 with only the one-cell dip, the face included.
- **One palette per character:** `read turn` fixes the character's palette (`out/eight/<name>/palette.png`: the reference colors, plus colors Gemini clearly needed for other sides, e.g. the back of a cape). Every prompt asks Gemini to use only the character's colors; the direction pictures put on the walk canvases are mapped onto the palette, and `build` maps every frame onto it, so the whole sheet uses that one palette.

## 3. Draw it in Gemini

Do **step 2 of the pixelbanana SKILL.md** (open a tab, file input, upload, paste, insert the prompt, wait, download) with this stage's canvas, optional second image, and prompt. All its rules apply: one tab per image, up to 4 tabs at once, image limits, retries. Several characters can run side by side (one tab per stage). What worked in this skill's runs:

- **Copy the uploads into the session scratchpad** (canvas, second image, and the prompt as `<stage>.prompt.txt`); `file_upload` may refuse the skill folder. In case A, every stage (turn, walk, fix) prints the original as `second image`: always upload it after the canvas.
- **Upload the prompt file with the images** and send in one call: images are pasted in order, the text file becomes the prompt (no long prompt inside the JS):
  ```js
  const w=ms=>new Promise(r=>setTimeout(r,ms));const fs=[...document.getElementById('lab-file-input').files];const ed=document.querySelector('div.ql-editor[contenteditable="true"]')||document.querySelector('[contenteditable="true"]');
  const imgs=fs.filter(f=>f.type.startsWith('image/'));const txt=fs.find(f=>f.name.endsWith('.txt'));
  for(const f of imgs){const dt=new DataTransfer();dt.items.add(f);ed.focus();ed.dispatchEvent(new ClipboardEvent('paste',{clipboardData:dt,bubbles:true,cancelable:true}));await w(5000);}
  document.getElementById('lab-file-input').style.display='none';const P=(await txt.text()).trim();ed.focus();document.execCommand('selectAll');document.execCommand('insertText',false,P);await w(800);
  const t=ed.innerText.trim();const ok=(t.split('attached image is a pixel art canvas').length-1)===1&&t.endsWith('no gradients.');
  if(ok){[...document.querySelectorAll('button')].find(b=>/보내기|Send message/.test(b.getAttribute('aria-label')||'')).click()}(ok?'sent ':'check ')+imgs.map(f=>f.name).join(',')
  ```
- **Download** (Gemini UI of Dec 2026: in Korean, the image's first `옵션 더보기` button, then the menu item `다운로드`, or `이미지 다운로드` on Google AI plan accounts; in English, the image's own `Download full size image` button; the script handles all of them):
  ```js
  const w=ms=>new Promise(r=>setTimeout(r,ms));[...document.querySelectorAll('button')].find(b=>/^(나중에|Not now|Maybe later|Later)$/.test(b.innerText.trim()))?.click();
  const imgs=[...document.querySelectorAll('model-response img')].filter(i=>i.naturalWidth>300);imgs.pop().scrollIntoView({block:'center'});await w(600);
  const full=[...document.querySelectorAll('model-response button')].filter(b=>(b.getAttribute('aria-label')||'')==='Download full size image').pop();
  if(full){full.click();'clicked'}else{[...document.querySelectorAll('model-response button')].filter(b=>/^(옵션 더보기|Show more options)$/.test(b.getAttribute('aria-label')||''))[0].click();await w(1200);
  const it=[...document.querySelectorAll('button,[role=menuitem]')].filter(e=>e.offsetParent&&/^\s*\S*\s*(다운로드|Download\b.*)\s*$/.test(e.innerText));it.length?(it[0].click(),'clicked'):'no item'}
  ```
  `no item`: take a screenshot and click the menu by hand. `clicked` does not always mean a download started: wait, and check that the newest file in Downloads is newer than the click before reading it (`read --image` refuses a file older than the stage's canvas). No new file after ~10 s → screenshot, open the image's `옵션 더보기` menu and click `다운로드` by hand (English: `Download full size image`).
- **Do not close tabs while work remains**: closing even one tab of the group dissolved the whole group, and the tabs left outside it could no longer be used or closed. Open new tabs for each batch; at the very end close them (if the group dissolves, tell the user which tabs to close).
- "I can create more images as soon as your limit resets": the account's daily image limit is used up (seen after about 60 images in one day on a 2048 px account, Dec 2026). Stop sending, keep the tabs, and tell the user which stages are still to draw; `eight.py show <name> <stage>` prints each again when the limit resets.
- A new tab lands on `google.com/sorry/...` (Google's unusual-traffic check, seen after many tabs in a row, Dec 2026): never solve or bypass it. Stop opening tabs, tell the user to pass the check in that tab themselves, and continue when they say it is done.
- "can't generate … interests of third-party content providers": Gemini's filter. Resend once in a new tab; refused twice → stop and tell the user (in tests one character's walk canvas was refused twice while its turn canvas passed).

## 4. Read each stage

```bash
python "$ANIM/tools/eight.py" read <name> <stage> [--image <downloaded PNG>]
```
- Without `--image` it imports the newest Gemini download (within 3 minutes). With parallel tabs, download and read one image at a time, or pass `--image`.
- `read <name> turn` checks the grid and every frame, saves each direction's character, and prepares the walk canvas(es) (`walkA`, `walkB` …: per row the direction's character + 4 walk mannequins). It prints them; draw them (step 3), in parallel if more than one.
- `read <name> walkA` …: after the last walk stage it builds the result automatically (`build <name>` reruns it).
- A failed stage (off grid, split cells, another cell size, empty frame) exits with `REJECTED` and the resend command: `eight.py show <name> <stage>` prints that stage's canvas and prompt again. Resend in a new tab and chat until the stage is read; never work around a rejection (rule 4).
- **Direction check and frame check (held items), automatic in every `read`.** For every mannequin frame, `read` looks where the rod was: the rod part outside the mannequin's body must be drawn over (45%), and the whole rod, over the body too, must have the item's own colors nearby (60%; the colors are learned in the turn from frames whose rod is clearly drawn over). The rod is first moved as a whole (never bent or turned) by up to 6 cells for a 64-cell character to meet the drawn item, since the character's hand is not exactly where the mannequin's is: an item lying a little off its rod passes, an item pointing another way (raised instead of hanging, a staff held across the body) does not. A frame below either is `REJECTED`:
  - **turn** (`turn`, `turnB`): a rejected direction is drawn again, both idle frames: `read` makes `turnR<N>` (the main reference + that direction's idle1/idle2 mannequins) and prints it with the other turn stages still to draw. The walk is planned only when every turn stage, `turnR` included, is read and passed.
  - **walk** (`walkA` …) and **fix**: a rejected frame is drawn again: `read` makes `fix<N>` with only those frames and prints it; the sheet is built when every stage, `fix` included, is done.
  - Draw every stage `read` prints, in a new tab each, and read it. A frame rejected 3 times is accepted with a note `CHECK IT BY EYE`: open the check image and redo it by hand if it is wrong.
  - Frames whose rod is hidden by the body and whose item colors are not known yet are listed as `not checkable`; look at them in the check image. Items colored like the clothes (a brown bow on brown leather) are checked weakly: look at them too.

## 5. Check and report

- Open `<name>_check.png` with Read: rows S, SE, E, NE, N, NW*, W*, SW* (* mirrored) × idle1, idle2, walk1–4. Look for:
  - the same character in every frame (outfit, colors);
  - **the same face** in idle1, idle2 and every walk frame of a row (eyes, mouth, hair);
  - **both hands**: each held item present in its own hand in every frame;
  - each row facing its direction (S face visible, N back visible, E profile right);
  - legs alternating in the walk;
  - nothing cut off, no mannequin gray.
- **Face changed in a frame → redraw that frame** with `redo`, as below.
- Printed numbers: `ON GRID` for every stage (canvases with 8 px result cells land on the grid; 4 px result cells, e.g. 256 cells on a 1024 px or 512 cells on a 2048 px account, often come back `OFF GRID`: `read` rejects them, resend; rule 4). If `read` notes that the image came back at another size than planned, it plans the walk canvases for the real size; for a later `prep`, use that size as `--out-px`; "silhouette" of the redrawn reference in the turn (below 60% = Gemini restyled the character); notes about frames much shorter or taller than the reference.
- **A held item missing or in the other hand in some frames (check each hand) → redraw those frames** (always, do not report them as a weak spot):
  ```bash
  python "$ANIM/tools/eight.py" redo <name> NE:walk3 N:walk2 ...   # DIR:pose; a mirrored row (SW, W, NW) redoes its source SE, E, NE
  ```
  It makes a `fix<N>` canvas (per direction: the character + one mannequin per frame) and prompt; draw it (step 3), then `read <name> fix<N>`: the frames are replaced and the sheet is rebuilt. Check again; redo a frame at most twice, then report it. Use `redo` the same way for any other single bad frame (wrong direction, broken pose).
- A wrong direction or drifted character in a whole stage → resend that stage (`show`). If walk rows go wrong because the turn picture of that direction is wrong, resend the turn first.
- Tell the user, in their language: sheet path and layout (8 rows × 6 columns, frame size in cells), GIF path (idle front, then walk in all 8 directions), and show the check image. On failure, say which step stopped and why.

`sheet.json` lists rows (directions), columns (idle 0–1, walk 2–5), frame size, mirrored rows and frame times for game engines.

## Other actions (side view, one direction)

`anim.py` makes single-direction sheets: `walk`, `run`, `attack`, `jump`, `idle`, `walk-front`, `walk-back`, or custom `--poses`:
```bash
python "$ANIM/tools/anim.py" ref  <name> "<image>" [--height H]
python "$ANIM/tools/anim.py" prep <name> "$ANIM/Test/ref/<ref>.png" --action <action> [--frames n] --subject "<subject>" --out-px <OUT_PX>
python "$ANIM/tools/anim.py" read <name> [--image <PNG>] [--left] [--cols c] [--ms m]
```
Same Gemini step; check `<name>_check.png`. Walk 4/6/8, run 4–8, idle 2–4 frames; the others are 4.

## Notes

- Mannequins are a simple 3D figure turned to each direction and seen from slightly above (20°): eyes mark the face, a bump the nose, lighter limbs are nearer, the back of the head is darker. The walk uses 4 poses (contact, passing, contact, passing).
- Frames are aligned in `build`: lowest pixel on one ground row, head centered; every pixel is mapped onto the character's palette (`sheet.json` lists it).
- Gemini requests: case A 2 (turn + walk), case B 3; a walk canvas splits in two when the frames do not fit one canvas (32-cell characters: 2 walk canvases of 128 cells on a 1024 px account, 1 of 256 cells on a 2048 px account).
- Tested (Dec 2026, 64-cell knight, all 8 directions × idle + walk on one 256-cell canvas): a 1024 px account gave 4.2 px cells, `OFF GRID`, the drawing about 5% too large and the watermark over the last frame; a 2048 px account gave 8.0 px cells, `ON GRID`, 17 colors.
- Tested (Dec 2026, female viking 20x32, 2048 px): fitted mannequins gave every turn frame exactly 32 cells; with the first fitted mannequins (stretched sideways, the stepping foot below the floor) walk frames came 1-3 cells taller; after drawing them evenly scaled, the body (not the head) fitted to the build, the lowest foot on the character's floor and the head below its horns, every walk frame was exactly 32 cells (frame 23x34 after alignment). A first turn came back at 1.8x scale and is now refused by `read`. Gemini's download stopped saving files after many downloads: the user allowed downloads for gemini.google.com in Chrome, then they worked again.
- Changed after these tests (Dec 2026): case A no longer shrinks the reference to pixel art, but uses the original only (no top frame on the turn canvas); held items are set per hand (both hands checked); every prompt keeps the face. These changes are not yet tested against Gemini. An item in each hand widens the frames: a 32-cell character then needs a 256-cell turn canvas, which gives 4 px cells on a 1024 px account.
- Tested (Dec 2026, 32-cell characters): from a description (knight, mage) and from images (a 128-cell pixel art swordsman shrunk to 32 cells with the original attached; a 104-cell dog ninja): all four kept the character in every direction and the walk legs alternate. Without `--held`, hand-held items (sword, staff) vanished in several walk frames; with `--held` (rod marker + named item) most frames kept them, and the few that did not (one sword frame, three staff frames in the wrong hand) were fixed with one `redo` each. Mirrored rows (SW, W, NW) put the item in the other hand. A back view (N) may hide an item held in front of the body. A goblin merchant's walk canvas was refused by Gemini's filter twice.
- The tools print in English; Gemini UI labels in pixelbanana step 2 are Korean.

- **Fixed cell (e.g. 32x32 for a game grid), tested Dec 2026 with a male chef:** draw the reference with the axe canvas at the character height you want, e.g. `new <name> "<subject>" --height 28` (Gemini fills the frame it is given: a 28-cell frame gave a 14x28 chef, a 32-cell frame 32 tall), then `prep <name> ... --frame 32`: `build` puts every frame in a 32x32 cell, lowest pixel 2 rows above the bottom, head centred, and names frames that do not fit. `new --frame 32 --height 28` (a mannequin in the frame instead of the axe) did not hold the size in 5 tries: Gemini filled the 32-cell frame (18x32) twice, drew past a 30-cell frame (17x38) once and ignored the canvas twice; do not use it.