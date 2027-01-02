---
name: pixelbanana
description: Generate N×N pixel art (8–256 or 512 cells) with Nano Banana (Gemini image generation) in Chrome, and return a clean 1x PNG. Use for requests like "/pixelbanana 64 wandering merchant" or "make a 128px pixel art treasure chest".
---

# pixelbanana: N×N pixel art with Gemini

Gemini ignores sizes written in text ("64×64 pixel art" comes back at about 100 cells whatever N is). So this skill attaches a **checkerboard canvas** whose cells are the art pixels, with a sample drawing (an axe) in the spot to draw on, and asks Gemini to redraw the canvas with the new subject in that spot. The result is read back cell by cell, so there is no downscaling loss.

Flow: **pre-checks** (incl. the Gemini plan → result size) → **prep** (canvas + prompt) → **Gemini web** (draw, download) → **read** (1x PNG). 512 cells: get 256 first, then redraw it in tiles.

`LAB` below means this skill folder's `lab` (for example `~/.claude/skills/pixelbanana/lab`). The scripts resolve their own paths, so the working directory does not matter. Every run output goes to `$LAB/Test/` (git-ignored):

| Path under `$LAB/Test/` | What |
|---|---|
| `templates/gemini/<name>.png` (+ `_1x.png`, `.json`) | canvas to upload, its 1x preview and spec |
| `prompts/canvas/_<name>.txt` | one-line prompt |
| `gen/gemini/<name>.png` | Gemini image imported from the Downloads folder |
| `out/gemini/pixel/<name>/` | results: `<name>_<N>x<N>.png` (1x, transparent), `<name>_x<k>.png` (preview), `info.json`, `result.json`; for 512 also `<name>_512x512.png`, `_x2.png` |

## Pre-checks

Do these in order. Skip any that already passed in this conversation. Stop if one fails.

1. **Python 3.11+ with numpy, pillow, scipy:**
   ```bash
   python -c "import sys,numpy,PIL,scipy;print('ok',sys.version.split()[0])"
   ```
   If a package is missing, **ask** before running `python -m pip install -r "$LAB/requirements.txt"`. If Python itself is missing, tell the user to install Python 3.11+ (see README). Never install without asking.
2. **Claude in Chrome:** load the browser tools (step 2) and call `tabs_context_mcp` (createIfEmpty). If the tools are missing or no browser is connected, stop: the user must install the Claude in Chrome extension and connect it.
3. **Gemini sign-in and plan → `OUT_PX`.** The plan decides how big Gemini's images come back, and so which canvas to make. Open the first tab as in step 2.1 (sign-in check included; keep the tab for the first image), then run:
   ```js
   const ls=[...document.querySelectorAll('a,button')].map(e=>e.getAttribute('aria-label')||'');const acct=ls.find(l=>/Google 계정|Google Account/.test(l))||'';
   const up=[...document.querySelectorAll('a,button')].some(e=>e.offsetParent&&/^\s*(업그레이드|Upgrade)\s*$/.test(e.innerText));
   (/멤버십|membership/i.test(acct)?'OUT_PX=2048':up?'OUT_PX=1024':'OUT_PX=unknown')+' | upgrade button: '+up+' | path: '+location.pathname
   ```
   | Result | Seen (Dec 2026) | `--out-px` |
   |---|---|---|
   | `2048` | the account label ends in "Google 멤버십" (Google AI plan); no 업그레이드 button | 2048 |
   | `1024` | free account: 업그레이드 button at the top, "Google AI 요금제 이용하기" in the account menu | 1024 |
   | `unknown` | neither | 1024 (safe), then use the real size `read` reports |

   To use another signed-in account, the user picks it in Gemini's account menu (the URL becomes `/u/<N>/…`; open later tabs at that URL). Check again if the account changes. `read` warns when an image comes back at another size than planned: plan the following canvases with that size.

Result cell size = OUT_PX / canvas cells: **8 px or more stays on the grid; 4 px often drifts a little off it** (256 cells on a 1024 px account came back at 4.2 px per cell, `OFF GRID`); 2 px or less is ignored or blurred. Uploads are always 2048 px.

## 0. Inputs

Fill in from the arguments. Use sensible defaults; ask only when something truly cannot be decided.

| Item | Value | Default |
|---|---|---|
| N | cells per side of the result: 8–256, or 512 | (required) |
| subject | short English description of the look, e.g. `a wandering merchant with a straw hat and a backpack` | (required) |
| `--kind` | `character` (side view facing right) · `front` (front-view character) · `object` (prop / icon) · `free` (no guide) | people and animals → character, things → object |
| `--exemplar` | `auto` · `proven` · `none` · a finished 1x PNG in the same style | `auto` |
| name | lowercase letters, digits, underscores; used in file names; do not reuse one | `gp_<subject>_<N>` |
| `--out-px` | the plan's image size from pre-check 3: `1024` or `2048` | 1024 |

What `auto` picks for N (result cell px for a 1024 / 2048 px result):

| N | canvas | result cell | sample placed in the drawing spot | Gemini requests |
|---|---|---|---|---|
| 8–10 | 32 cells | 32 / 64 px | the largest axe ≤ N (`exemplars/axe_8/16/32/64/128.png`) | 1 |
| 11–24 | 64 cells | 16 / 32 px | 〃 | 1 |
| 25–128 | 128 cells | 8 / 16 px | 〃 | 1 |
| 129–256 | 256 cells | **4** / 8 px | the detailed 256-cell axe (`exemplars/detail/axe_detail_256.png`; center crop below 256) | 1 |
| 512 | 256 first, then 256-cell windows | **4** / 8 px | as above; each tile also attaches `sample_axe_detail.png` as a second image | 1 + 2–4 tiles (5+ if drawn large) |

129+ cells on a 1024 px account: prep prints a note; expect `OFF GRID` more often (then `fix`, 3b). On a 2048 px account the same canvas has 8 px result cells. If the user has both kinds of account, prefer the 2048 one for N > 128.

- If N is smaller than the canvas, an N×N gray frame is drawn in the middle. 257–511 is not supported.
- `proven` (chick, hen, shield, swordsman; N = 8–83) and your own PNG are placed **beside** the drawing spot (`--place beside`). To keep a character's look across poses, pass a finished result as `--exemplar`.
- When the subject itself is an axe, the prompt calls the sample "sample drawing" so that "the axe does not appear in the result" does not contradict the request.

## 1. Make the canvas and prompt

```bash
python "$LAB/tools/gemini_pixel.py" prep <name> <N> "<subject>" --kind <kind> --out-px <OUT_PX> [--exemplar proven|none|<1x PNG>] [--place swap|beside]
```
Prints the canvas (with its result cell size for `OUT_PX`, and a note under 8 px) and prompt paths and the prompt. For N = 512 the name becomes `<name>_256`. Open the `_1x.png` canvas with Read once to check the frame and the sample.

## 2. Draw it in Gemini (Claude in Chrome)

Follow the `claude-in-chrome` skill. Load the tools in one call:
`ToolSearch select:mcp__claude-in-chrome__tabs_context_mcp,mcp__claude-in-chrome__tabs_create_mcp,mcp__claude-in-chrome__navigate,mcp__claude-in-chrome__computer,mcp__claude-in-chrome__find,mcp__claude-in-chrome__javascript_tool,mcp__claude-in-chrome__file_upload,mcp__claude-in-chrome__browser_batch,mcp__claude-in-chrome__tabs_close_mcp`

**The scripts below match the Gemini UI labels in Korean and in English** (업로드 및 도구 / Upload & tools, 이미지 만들기 / Create image, 보내기 / Send message, 다운로드 / Download, 나중에 / Not now). If Gemini is shown in another language, do the same steps by screenshot and click, or open it in English with `?hl=en` at the end of the URL.

**Tabs.** One image = one tab: Chrome silently blocks a second download from the same tab. Up to 4 tabs can run at once. Close tabs only after **all** downloads are done; closing one midway can dissolve the tab group (if it does, reopen each chat's `location.href` in a new tab).

1. Open a new tab at `https://gemini.google.com/image` (the image-creation page; image mode is already on; for another signed-in account `https://gemini.google.com/u/<N>/image`), wait 10 s, take a screenshot. If a sign-in button or Google sign-in page shows, stop and **ask the user to sign in in that tab**. Never type passwords or codes. The default model (auto mode) is fine.
2. Add a file input:
   ```js
   const inp=document.createElement('input');inp.type='file';inp.multiple=true;inp.id='lab-file-input';inp.setAttribute('aria-label','lab template file input');inp.style.cssText='position:fixed;left:4px;top:4px;z-index:99999';document.body.appendChild(inp);location.href
   ```
   If `/image` redirects elsewhere, open `https://gemini.google.com/app` instead and first turn on image creation:
   ```js
   const w=ms=>new Promise(r=>setTimeout(r,ms));
   [...document.querySelectorAll('button')].find(b=>/업로드 및 도구|Upload & tools/.test(b.getAttribute('aria-label')||'')).click();await w(1500);
   const b=[...document.querySelectorAll('button,[role=menuitem],[role=menuitemcheckbox]')].find(e=>/이미지 만들기|Create image/.test(e.innerText)&&e.offsetParent);b&&b.click();await w(1500);b?b.innerText:'no button'
   ```
   `no button` means this account cannot create images: tell the user.
3. `find` "lab template file input", then `file_upload` the canvas (for 512 tiles and `fix`: the first and second images the tool printed, in that order). If `file_upload` refuses the skill folder, copy the canvas into a folder the session can read (the project or the session scratchpad), or ask the user to add `lab/Test` with `/add-dir`. Then paste the files into the prompt box:
   ```js
   const fs=[...document.getElementById('lab-file-input').files];const ed=document.querySelector('div.ql-editor[contenteditable="true"]')||document.querySelector('[contenteditable="true"]');
   for(const f of fs){const dt=new DataTransfer();dt.items.add(f);ed.focus();ed.dispatchEvent(new ClipboardEvent('paste',{clipboardData:dt,bubbles:true,cancelable:true}));await new Promise(r=>setTimeout(r,5000));}
   document.getElementById('lab-file-input').style.display='none';fs.map(f=>f.name).join(', ')
   ```
4. Insert the prompt as one line (a newline would send it early), check it, then send:
   ```js
   const P=<prompt text>;const ed=document.querySelector('div.ql-editor[contenteditable="true"]')||document.querySelector('[contenteditable="true"]');
   ed.focus();document.execCommand('selectAll');document.execCommand('insertText',false,P);await new Promise(r=>setTimeout(r,800));
   const t=ed.innerText.trim();const ok=(t.split('attached image is a pixel art canvas').length-1)===1&&t.endsWith('no gradients.');
   if(ok){[...document.querySelectorAll('button')].find(b=>/보내기|Send message/.test(b.getAttribute('aria-label')||'')).click()}ok?'sent':'check the prompt box'
   ```
5. Wait: usually 1–4 minutes, up to 10. Keep one `browser_batch` under 100 s of waiting and **each `javascript_tool` call under 40 s** (45 s hits a CDP timeout). Status check:
   ```js
   const imgs=[...document.querySelectorAll('model-response img')].filter(i=>i.naturalWidth>300);const lt=([...document.querySelectorAll('model-response')].pop()||{}).innerText||'';
   imgs.length?'IMG':/limit resets|다시 생성할 수 있습니다/.test(lt)?'QUOTA: '+lt.slice(0,200):/encountered an error|오류가 발생|hard time|signed out|can.t create/i.test(lt)?'ERR: '+lt.slice(0,200):'busy: '+lt.slice(0,80)
   ```
   - Error: send the same canvas once more **in a new tab and new chat**. If it fails twice, stop and tell the user. For N ≤ 83, offer `--exemplar proven`.
   - "signed out", or the chat list is empty: do not retry; ask the user to sign in.
   - Text only, no image: send "Please generate the image." once.
   - **Image limit** ("…as soon as your limit resets", or "한도에 도달함 · ○시 ○분에 초기화됩니다" above the prompt box): image creation is locked for every model. Do not resend; tell the user when it resets.
6. Download only the generated image (`Gemini_Generated_Image_*.png`, to the Downloads folder):
   - If an upgrade dialog ("… 잠금 해제") covers the page, close it: `[...document.querySelectorAll('button')].find(b=>/^(나중에|Not now|Maybe later|Later)$/.test(b.innerText.trim()))?.click()`
   - Click the **`⋯`** button at the image's top-right corner, take a screenshot, then click **다운로드** where it actually is (the page often scrolls; on Google AI plan accounts the item reads **이미지 다운로드**). In English the image has its own **Download full size image** button. If the full-screen viewer opens instead, use its own top-right `⋯` → 다운로드 / Download.
   - No new file within 30 s: that tab is blocked. Open the chat URL in a **new tab** and download there.
   - Run step 3 **within 3 minutes**, one image at a time, and check the imported file is newer than your click; otherwise pass the right file with `--image`.
7. When every image is downloaded, close the tabs you opened.

## 3a. Read the result (N ≤ 256)

```bash
python "$LAB/tools/gemini_pixel.py" read <name> [--image <downloaded PNG>]
```
Without `--image` it imports the newest Gemini image from the Downloads folder.

**An image that is not at the canvas resolution is never used.** If Gemini split the cells, drew off the grid (or on-grid edges below 0.9), or clumped pixels 2×2, `read` exits with `REJECTED`. Do not shrink, enlarge, re-read on another grid or otherwise adjust that image, and do not hand it to anything else (`pixelbanana-anim` included): resend the same canvas in a new tab and chat until it comes back at the canvas resolution (129–256 cells off grid: or redraw it with `fix`, 3b, which is also a new Gemini request).

## 3b. 129–256 cells off the grid (also step 1 of 512): fix

```bash
python "$LAB/tools/tile512.py" fix <name>      # for 512, the name without _256
```
Puts the off-grid drawing on a 256-cell canvas as a draft and asks Gemini to redraw it cleanly. Do step 2 again with the first and second images, then run the command the tool prints. Do not use it on drawings whose pixels are clumped 2×2 (Gemini copies the clumps); resend the same canvas instead.

## 3c. 512 cells: repeat next until done

```bash
python "$LAB/tools/tile512.py" next <name>     # after the 256 image, then after each tile
```
- Reads, checks and merges the image just downloaded, then prints the next tile's first image, second image and prompt. Repeat step 2 in a new chat each time, one tile at a time.
- If a check fails (grid, 2×2 clumping, 98% outline match with the draft), it stops without merging. Resend the same tile with `show <name>`. If the same tile fails twice, tell the user.
- Tell the user up front: 3–5 Gemini requests, about 20–40 minutes.

## 4. Check and report

- Open the preview with Read: did it leave the frame, is it the requested size, is any background or sample left, and for 512, are seams visible (zoom into thin parts like hands and staffs)?
- `ON GRID` with on-grid edges ≥ 0.9 → success. For 129+ cells also check "pixel clumping": about 50% is normal; both above 62% means it is really a half-size drawing.
- Cells split in half, clumping, or `OFF GRID` at ≤ 128 → `REJECTED`: resend the same canvas until it comes back at the canvas resolution (tell the user if it keeps failing). Off grid at 129+ → resend or `fix` (3b). Cut off at the frame → resend.
- Tell the user, in their language: the 1x PNG path, size in cells, color count, grid verdict, and the preview. On failure, say which step stopped and why.

## Notes

- Gemini tends to draw a bit larger than asked (13 → 16 cells) and may fill the frame.
- Image size by plan (Dec 2026, same canvas, 256 cells): a free account returned 1024 px (4.2 px cells, `OFF GRID`, a watermark ✦ in the bottom-right corner over the last cells); a Google AI plan account returned 2048 px (8.0 px cells, `ON GRID`, 17 colors). Keep drawings out of the bottom-right corner on 1024 px accounts.
- Without any sample, Gemini often splits cells below 48 cells; keep `auto` or pass `--exemplar`.
- 256 cells needs a detailed sample: a plain large one makes Gemini clump pixels 2×2 or drift off the grid. The sample's ornament and colors carry over into the result.
