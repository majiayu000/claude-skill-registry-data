---
name: tg-stories
description: "Use when preparing, checking, or publishing a Telegram Story (photo or video story, сторис) from a user account over MTProto (stories.sendStory — personal account, channel, or boosted supergroup) or from a managed business bot (postStory): 720x1280 H.265 (hvc1) encoding, 1-second keyframes, the 10 MiB Telethon InputFileBig limit vs 30 MB server cap, <= 60 s splitting, link areas (MediaAreaUrl), offline check, and live read-back verification."
license: MIT
---

# tg-stories

Telegram Stories = vertical 9:16 photo or video clips (up to 60 s) posted to a personal account, channel, or boosted supergroup. Skill: encode to Telegram's exact video spec, split clips over 60 s on clean scene/speech pauses, check offline, publish over MTProto or Business Bot API, and verify live.

Checked 2026-12-30: Bot API 10.5 `postStory`, `InputStoryContentVideo`, `InputStoryContentPhoto`, `StoryAreaTypeLink`; MTProto `stories.sendStory`, `stories.canSendStory`, `stories.getPeerStories`; Telethon 1.46 live upload verified end to end on a personal account (two 720x1280 HEVC parts, 54.6 s / 8.08 MiB and 48.0 s / 7.14 MiB, read back with `video_codec='hevc'`).

## Bot API vs MTProto

| Target | Bot API | User account (MTProto) |
|---|---|---|
| Personal account (`me`) | `postStory` only for a managed Business account (`can_manage_stories`) | `stories.sendStory` (`peer=InputPeerSelf()` or own user entity; Telegram Premium gives daily quota) |
| Channel / supergroup | No (`postStory` does not publish to channels or groups) | `stories.sendStory` (`peer=InputPeerChannel`); needs admin right `post_stories` and active boosts (`stories.canSendStory`) |

Check quota before uploading: call `stories.canSendStory(peer=...)` first. When running an account session over MTProto, follow [`tg-mtproto-ops`](../tg-mtproto-ops/SKILL.md) for exclusive `.session` locking, `InputPeer` caching, and `420` / `FROZEN_METHOD_INVALID` / `AUTH_KEY_DUPLICATED` safety.

## Video format (verified live)

| Field | Rule | Why / trap |
|---|---|---|
| Container | MP4 with `moov` before `mdat` (`-movflags +faststart`) | Required for instant story playback |
| Resolution | **720x1280** (`setsar=1`) | **1080x1920 H.264 fails with `400 MEDIA_FILE_INVALID`** on `stories.sendStory` |
| Video codec | **H.265 / HEVC** (`libx265`, tag `hvc1`, `yuv420p`, `bt709`) | Matches Telegram `InputStoryContentVideo` and server transcode spec |
| Frame rate & GOP | **30 fps**, keyframe every **1 s** | `libx265` ignores `-g 30`; must pass `-x265-params keyint=30:min-keyint=30:scenecut=0` |
| Audio | AAC, 48 kHz stereo (128–160 kbps) | Optional for silent clips |
| Duration | **<= 60.0 s** per story | Split longer vertical videos on scene boundaries or pauses between sentences, never mid-word |
| File size (MTProto / Telethon) | **< 10 MiB (`10 485 760 B`)** recommended; target 5–9 MB | Telethon `upload_file` switches from `InputFile` to `InputFileBig` above 10 MiB; **`stories.sendStory` rejects >10 MiB HEVC files with `400 MEDIA_FILE_INVALID`** (observed live: `10 771 772 B` rejected, `8 475 204 B` accepted) |
| File size (Bot API) | <= 30 MB (`31 457 280 B`) | Bot API `InputStoryContentVideo` documented cap |
| Caption | <= 2048 chars (Premium / Bot API `postStory`) | Supports entities / HTML formatting |
| Link areas | Up to 3 `MediaAreaUrl` rects (`0..100` normalized `x, y, w, h`) | Keep links outside bottom caption and top profile bar |

## Safe framing (9:16 vertical)

Keep faces, subtitles, price tags, and stickers inside the universal 9:16 safe box on a 1080x1920 master (`x: 100..955` upper, `x: 100..870` lower-right, `y: 285..1515`) so top progress/profile bars and bottom story captions never cover text.

## Encode

Single story (or slice with `-ss` / `-t` at a scene cut; add 0.15 s audio fades at split edges):

```bash
ffmpeg -v error -y -ss 0 -t 54.567 -i master_1080x1920.mp4 \
  -vf "fps=30,scale=720:1280:flags=lanczos,setsar=1,format=yuv420p" \
  -af "afade=t=out:st=54.417:d=0.15,aresample=48000,aformat=channel_layouts=stereo" \
  -c:v libx265 -tag:v hvc1 -preset medium -crf 26 \
  -x265-params "keyint=30:min-keyint=30:scenecut=0:log-level=error" -r 30 \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
  -c:a aac -b:a 128k -ar 48000 -movflags +faststart story_1.mp4
```

If `story_1.mp4` exceeds 10 MiB (`10 485 760 B`), raise `-crf` to `27` or `28` so it stays at 6–9 MB.

## Check offline

```bash
python3 scripts/check_story.py story_1.mp4 [story_2.mp4 ...]
# Use --bot-api to allow up to 30 MB instead of the 10 MiB Telethon cap
```

Stdlib + `ffprobe`, prints one JSON line per file, exits `1` on any error:
- Errors: non-MP4 container, non-HEVC codec, tag != `hvc1`, resolution != `720x1280`, non-`yuv420p`, duration <= 0 or > 60 s, non-AAC audio, > 10 MiB (default MTProto mode) or > 30 MB (`--bot-api`).
- Warnings: `moov` after `mdat`, non-30 fps, missing `sar=1:1` (`setsar=1`), silent clip.

## Publish

### User account (Telethon / MTProto)

1. Check quota: `await client(functions.stories.CanSendStoryRequest(peer=peer))`.
2. Upload each part sequentially (`part 1` finishes before `part 2` starts so story order matches):

```python
from telethon import functions, types

uploaded = await client.upload_file("story_1.mp4")
media = types.InputMediaUploadedDocument(
    file=uploaded,
    mime_type="video/mp4",
    attributes=[types.DocumentAttributeVideo(duration=54.57, w=720, h=1280, supports_streaming=True)],
)
updates = await client(functions.stories.SendStoryRequest(
    peer=peer,
    media=media,
    privacy_rules=[types.InputPrivacyValueAllowAll()],
    caption="1/2 ...",
    period=86400,
))
```

### Business bot (Bot API 10.5)

```bash
curl -F business_connection_id="$BIZ_CONN_ID" \
  -F 'content={"type":"video","video":"attach://story","duration":54.57}' \
  -F story=@story_1.mp4 \
  -F active_period=86400 \
  "https://api.telegram.org/bot$TOKEN/postStory"
```

## Verify and recover

- On timeout or missing `story_id`: never retry blindly. Call `stories.getPeerStories(peer=...)` first to see whether the story already went live.
- Done when read-back returns each `story.id`, expected `duration`, `w=720`, `h=1280`, `caption`, and `expire_date`.

## Sources

- MTProto Stories: https://core.telegram.org/api/stories · https://core.telegram.org/method/stories.sendStory · https://core.telegram.org/method/stories.canSendStory · https://core.telegram.org/method/stories.getPeerStories
- Bot API Stories: https://core.telegram.org/bots/api#poststory · https://core.telegram.org/bots/api#inputstorycontentvideo · https://core.telegram.org/bots/api#storyareatypelink
- Boosts: https://core.telegram.org/api/boost

Guide: [Telegram skills for Claude Code and Codex](https://sereja.tech/blog/telegram-skills-claude-code/)
