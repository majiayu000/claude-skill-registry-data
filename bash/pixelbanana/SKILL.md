---
name: pixelbanana
description: Generate N×N pixel art (8–256 or 512 cells) with Nano Banana (Gemini image generation) on gemini.google.com through the ChatGPT Chrome extension, and return a clean 1x PNG. Use for requests like "$pixelbanana 64 wandering merchant" or "make a 128px pixel art treasure chest". Never draw with ChatGPT's own image generation.
---

# pixelbanana (Codex + Chrome): N×N pixel art with Gemini

Gemini ignores sizes written in text ("64×64 pixel art" comes back at about 100 cells whatever N is). So this skill attaches a **checkerboard canvas** whose cells are the art pixels, with a sample drawing (an axe) in the spot to draw on, and asks Gemini to redraw the canvas with the new subject in that spot. The result is read back cell by cell, so there is no downscaling loss.

**The image is always drawn by Gemini on gemini.google.com in the user's Chrome.** Never use ChatGPT's own image generation, and never draw or edit the pixel art yourself. If Gemini cannot be reached, stop and tell the user.

Flow: **pre-checks** → **prep** (canvas + prompt, shell) → **Gemini in Chrome** (attach, send, download) → **read** (1x PNG, shell) → **report**. 512 cells: get 256 first, then redraw it in tiles.

`LAB` below is this skill folder's `lab` (for example `~/.agents/skills/pixelbanana/lab`). The scripts resolve their own paths. Run outputs go to `$LAB/Test/`:

| Path under `$LAB/Test/` | What |
|---|---|
| `templates/gemini/<name>.png` (+ `_1x.png`, `.json`) | canvas to attach, its 1x preview and spec |
| `prompts/canvas/_<name>.txt` | one-line prompt |
| `gen/gemini/<name>.png` | Gemini image imported from the Downloads folder |
| `out/gemini/pixel/<name>/` | `<name>_<N>x<N>.png` (1x, transparent), `<name>_x<k>.png` (preview), `info.json`, `result.json`; for 512 also `<name>_512x512.png`, `_x2.png` |

## Pre-checks

Do these in order; skip any that already passed in this conversation; stop if one fails.

1. **Python 3.11+ with numpy, pillow, scipy:** `python -c "import sys,numpy,PIL,scipy;print('ok',sys.version.split()[0])"`. If a package is missing, **ask** before `python -m pip install -r "$LAB/requirements.txt"`.
2. **Chrome:** this needs the ChatGPT desktop app with **Computer Use → Chrome** and the ChatGPT Chrome extension installed (the built-in browser cannot attach files). If you cannot control Chrome, stop and tell the user to set it up. In the extension's Details page, **Allow access to file URLs** should be on so it can attach local files.
3. **Gemini sign-in and plan → `OUT_PX`:** open the first tab as in step 2.1 (keep it for the first image) and look at the page: a Google AI plan account (the account menu / avatar label says "Google 멤버십", no 업그레이드 button) returns **2048 px** images; a free account (업그레이드 button at the top) returns **1024 px**. Unsure → 1024. Pass it as `--out-px` in step 1. Result cells = OUT_PX / canvas cells: 8 px or more stays on the grid, 4 px (256 cells on a 1024 px account) often drifts off it. `read` warns when an image comes back at another size: use that size from then on.

## 0. Inputs

| Item | Value | Default |
|---|---|---|
| N | cells per side: 8–256, or 512 | (required) |
| subject | short **English** description, e.g. `a wandering merchant with a straw hat and a backpack` | (required; translate if needed) |
| `--kind` | `character` (side view facing right) · `front` · `object` · `free` | people and animals → character, things → object |
| `--exemplar` | `auto` · `proven` · `none` · a finished 1x PNG | `auto` |
| name | lowercase letters, digits, underscores; never reuse | `gp_<subject>_<N>` |
| `--out-px` | `1024` or `2048`, from pre-check 3 | 1024 |

Ask only when something truly cannot be decided. 257–511 is not supported. `proven` and your own PNG are placed beside the drawing spot; to keep a character's look across poses, pass a finished result as `--exemplar`.

## 1. Make the canvas and prompt

```bash
python "$LAB/tools/gemini_pixel.py" prep <name> <N> "<subject>" --kind <kind> --out-px <OUT_PX> [--exemplar proven|none|<1x PNG>] [--place swap|beside]
```

Prints the canvas and prompt paths and the prompt. For N = 512 the name becomes `<name>_256`. Look at the `_1x.png` canvas once to check the frame and the sample.

## 2. Draw it in Gemini (Chrome)

Work by screenshot, click and typing. Gemini may be in Korean or English: 업로드 및 도구 / 파일 업로드 = Upload & tools / Upload files, 이미지 만들기 = Create image, 보내기 = Send message, 다운로드 = Download (English: the image's own Download full size image button), 나중에 = Not now.

**One image = one tab:** Chrome can silently block a second download from the same tab. Close tabs only after all downloads are done.

1. Open a **new tab** at `https://gemini.google.com/image` and wait about 10 s. If a sign-in button or Google sign-in page shows, **stop and ask the user to sign in** in that tab. Never type passwords or codes. If `/image` redirects, open `https://gemini.google.com/app` and turn on **Create image** in the + / tools menu; if there is no such option, tell the user this account cannot create images.
2. **Attach the canvas** (for `fix` and 512 tiles: the first image, then the second image the tool printed, in that order). Use the first way that works, and check a thumbnail appears in the prompt box before going on:
   1. Your file upload action on Gemini's upload (+ → Upload files) with the canvas path.
   2. Clipboard: `python "$LAB/tools/clip.py" image <canvas.png>`, click Gemini's prompt box, press Ctrl+V (Cmd+V on macOS), wait 5 s. Repeat for a second image.
   3. Ask the user to drag the canvas file (give the full path) into Gemini's prompt box, and wait for them to say it is done.
3. **Prompt, as one line** (Enter sends early): click the prompt box and type the printed prompt exactly, or put it on the clipboard with `python "$LAB/tools/clip.py" text "$LAB/Test/prompts/canvas/_<name>.txt"` and paste. Check by screenshot that it starts with "The attached image is a pixel art canvas", ends with "no gradients." and the attachment is still there, then click **Send**.
4. Wait: usually 1–4 minutes, up to 10. Take a screenshot every 30–60 s.
   - Error message: send the same canvas once more **in a new tab and a new chat**. If it fails twice, stop and tell the user. For N ≤ 83, offer `--exemplar proven`.
   - Signed out, or the chat list is empty: do not retry; ask the user to sign in.
   - Text only, no image: send "Please generate the image." once.
   - **Image limit** ("…as soon as your limit resets", or in Korean "한도에 도달함 · ○시 ○분에 초기화됩니다"): do not resend; tell the user when it resets.
5. Download only the generated image (`Gemini_Generated_Image_*.png`, to the Downloads folder): close an upgrade dialog if one covers the page (**Later** / 나중에), click the **⋯** at the image's top-right, take a screenshot, then click **Download** where it actually is. If the full-screen viewer opens instead, use its own top-right ⋯ → Download. No new file within 30 s: open the chat URL in a new tab and download there.
6. Run step 3 **within 3 minutes**, one image at a time. If Chrome saves somewhere other than `~/Downloads`, set `PIXELBANANA_DOWNLOADS` to that folder, or pass the file with `--image`.

## 3a. Read the result (N ≤ 256)

```bash
python "$LAB/tools/gemini_pixel.py" read <name> [--image <downloaded PNG>]
```

Without `--image` it imports the newest Gemini image from the Downloads folder (and removes Gemini's corner mark).

## 3b. 129–256 cells off the grid (also step 1 of 512): fix

```bash
python "$LAB/tools/tile512.py" fix <name>      # for 512, the name without _256
```

Do step 2 again with the first and second images it prints, then run the command it prints. Not for drawings whose pixels are clumped 2×2; resend the same canvas instead.

## 3c. 512 cells: repeat next until done

```bash
python "$LAB/tools/tile512.py" next <name>     # after the 256 image, then after each tile
```

Reads, checks and merges the image just downloaded, then prints the next tile's first image, second image and prompt. Repeat step 2 in a new chat each time, one tile at a time. If a check fails it stops without merging: resend the same tile (`show <name>`); if the same tile fails twice, tell the user. Tell the user up front: 3–5 Gemini requests, about 20–40 minutes.

## 4. Check and report

- Look at the preview: did it leave the frame, is it the requested size, is any background or sample left, and for 512, are seams visible (zoom into thin parts like hands and staffs)?
- `ON GRID` with on-grid edges ≥ 0.9 → success. For 129+ cells, "pixel clumping" around 50% is normal; both above 62% means a half-size drawing.
- Cells split in half, clumping, or `OFF GRID` at ≤ 128 → `read` exits with `REJECTED`: never shrink or adjust that image; resend the same canvas until it comes back at the canvas resolution (tell the user if it keeps failing). Off grid at 129+ → resend or `fix` (3b). Cut off at the frame → resend.
- Tell the user, in their language: the 1x PNG path, size in cells, color count, grid verdict, and the preview. On failure, say which step stopped and why.
- Close the tabs you opened once every download is done.

## Notes

- Gemini tends to draw a bit larger than asked and may fill the frame.
- Without any sample, Gemini often splits cells below 48 cells; keep `auto` or pass `--exemplar`.
- 256 cells needs a detailed sample; the sample's ornament and colors carry over into the result.
