---
name: tg-video-notes
description: "Use when making or sending a Telegram round video message (video note, кружок, кружочки через ИИ): a talking 3D character rendered from code, an AI or camera clip cut to a square, lip sync from TTS timestamps, square H.264/AAC MP4 up to 60 s, offline check, and sending from a bot with sendVideoNote or from a user account over MTProto as a reply."
license: MIT
---

# tg-video-notes

Telegram round video message (video note, "кружок") = square MP4, client shows it in a circle. Skill: make one from code or a clip, check offline, send from bot or user account.

Checked 2026-12-21: Bot API 10.5 `sendVideoNote`, `VideoNote`; MTProto `documentAttributeVideo`, `inputMediaUploadedDocument`; client config `round_video_encoding`. Run end to end same day: three.js 3D head saying one word → 640 px note → reply from user account via Telethon 1.46 → server copy read back: `round_message: true`, `nosound: false`, thumbs built by server.

## Format

| What | Rule | Source |
|---|---|---|
| File | MP4, H.264 `yuv420p`, AAC audio optional | Bot API: "rounded square MPEG4" |
| Shape | width = height = `length` (diameter) | Bot API `length` |
| Side | official clients encode 384 px (a client-recorded note seen at 400); keep even, ≤ 640 | config `round_video_encoding.diameter` |
| Duration | ≤ 60 s | Bot API "up to 1 minute" |
| Bitrate, bytes | clients: 1000 kbps video, 64 kbps audio, ≤ 12 582 912 B | config `round_video_encoding` |
| Caption | none | Bot API: `sendVideoNote` has no `caption` |
| Bot thumbnail | optional JPEG < 200 kB, ≤ 320 px, multipart only | Bot API `thumbnail` |
| Bot by URL | unsupported: upload or reuse `file_id` | Bot API |

## Compose for the circle

- Client masks square with inscribed circle; corners hidden. Face, mouth, any text inside central circle.
- Selfie framing: head top just inside top edge, face upper half, shoulders at bottom. Low camera, slow handheld drift.
- No baked circle, no vignette ring: client draws mask. A downloaded client note had white corners baked in: crop before reuse.
- Chat autoplays muted, loops: mouth and expression must read without sound. 2–5 s reply loops well.

## Make

### 3D character from code (ran)

1. **Page.** three.js scene with deterministic `window.bake(t)` → pose at `t`, render, `return canvas.toDataURL('image/png')`; `window.baked = true` when ready. No clock, no `requestAnimationFrame`, seeded RNG. Renderer `preserveDrawingBuffer: true`.
2. **Voice.** TTS with timestamps, e.g. ElevenLabs `POST /v1/text-to-speech/{voice_id}/with-timestamps` → `alignment.characters` + start/end seconds. Cloned voice only for its owner's account, with consent. ASR each take before render: one "Изи!" take came back "И здесь", next "Изи".
3. **Lip sync.** `python3 scripts/visemes.py tts.json --offset 0.45 > mouth.json` → `[t, open, spread]` keys: `а/a` open, `и/i/e` spread, `з/с/s/z` teeth together, `м/б/п/m/b/p` closed. Smoothstep between keys in scene. `--offset` = where audio starts in video.
4. **Bake.** `uv run --with playwright python scripts/bake.py page.html frames/ --size 1280 --fps 30 --dur 3.4`. SwiftShader, no GPU: 102 frames at 1280 px ≈ 150 s on laptop CPU. Render 2×, downscale = cheap AA for hair.
5. **Fixes that mattered:**
   - Mouth: cavity material writes stencil (`stencilRef 1`, `ReplaceStencilOp`, `depthWrite false`), teeth draw only where stencil = 1 (`EqualStencilFunc`), both after face (`renderOrder`). Else teeth poke through skin under closed lips.
   - Beard, hair: instanced tapered locks, flat across, thin along surface normal; vertex normals bent ~70% toward surface normal → volume instead of shards; root darker than tip (vertex color); gray in streaks by low-frequency noise of position.
   - Dark base shell under strands. Shell split for moving jaw: per-vertex region filter drops triangles on the split line → regions must overlap.
   - Preview 4–6 stills at 640 + mouth crops at 1280 before full bake: 6 frames ≈ 6 s.

### Clip from a generator or camera

Square crop, then Encode: `-vf "crop='min(iw,ih)':'min(iw,ih)',scale=640:640,format=yuv420p"`.

## Encode

```bash
ffmpeg -framerate 30 -i frames/%04d.png -i line.mp3 -filter_complex \
 "[0:v]scale=640:640:flags=lanczos,format=yuv420p[v];[1:a]aresample=48000,adelay=450:all=1,apad,atrim=0:3.4,alimiter=limit=0.89[a]" \
 -map "[v]" -map "[a]" -c:v libx264 -profile:v high -preset slow -crf 18 -r 30 \
 -c:a aac -b:a 96k -ar 48000 -ac 1 -movflags +faststart -t 3.4 note.mp4
```

3.4 s at 640 px → 0.5 MB.

## Check

`python3 scripts/check_video_note.py note.mp4` (stdlib + `ffprobe`), one JSON line per file, exit 1 on error.
- Errors: not MP4, not H.264, not `yuv420p`, not square, odd side or > 640, duration 0 or > 60 s, non-AAC audio, > 12 582 912 B.
- Warnings: silent clip, `moov` after `mdat`.

## Send

### Bot

```bash
curl -F chat_id=<chat> -F video_note=@note.mp4 -F length=640 -F duration=3 \
  -F 'reply_parameters={"message_id":<id>}' "https://api.telegram.org/bot$TOKEN/sendVideoNote"
```

`duration` = integer seconds. Success = `Message.video_note`; `Message.video` = sent as plain video.

### User account (Telethon)

```python
from telethon.tl.types import DocumentAttributeVideo
await client.send_file(chat, "note.mp4", video_note=True, reply_to=msg_id, attributes=[
    DocumentAttributeVideo(duration=3.4, w=640, h=640, round_message=True, supports_streaming=True)])
```

- Pass attributes explicitly: without `hachoir` Telethon guesses `w=h=1`, `duration=0`.
- Silent clip: add `nosound_video=True` → stays video, no `documentAttributeAnimated` (GIF). Clip with sound: not needed.
- No caption, no album. Reply in group: `reply_to` = message id.

## Done

Read sent message back: `document.attributes` → `DocumentAttributeVideo(round_message=True)`, expected `w`, `h`, `duration`, `nosound=False` for clip with sound; Bot API reply has `video_note`. Play once with sound in a client.

## Sources

- Bot API: https://core.telegram.org/bots/api#sendvideonote · https://core.telegram.org/bots/api#videonote
- MTProto: https://core.telegram.org/constructor/documentAttributeVideo · https://core.telegram.org/constructor/inputMediaUploadedDocument · client config https://core.telegram.org/api/config
- Telethon `send_file`: https://docs.telethon.dev/en/stable/modules/client.html#telethon.client.uploads.UploadMethods.send_file

Guide: [Telegram skills for Claude Code and Codex](https://sereja.tech/blog/telegram-skills-claude-code/)
