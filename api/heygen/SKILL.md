---
name: "heygen"
description: "HeyGen API v3: AI-аватар видео, digital-twin, lip-sync перевод, Voice Clone. Триггеры: «аватар видео», «видео с владелец», «говорящая голова»"
full_description: "HeyGen API v3: AI-аватар видео, digital-twin, lip-sync перевод, Voice Clone. Триггеры: «аватар видео», «видео с владелец», «говорящая голова»"
---


# HeyGen API Skill

## Overview

HeyGen = AI avatar video platform. **v3 is the primary API** (`developers.heygen.com`, `api.heygen.com`). v1/v2 endpoints (`docs.heygen.com`) stay operational **until October 31, 2026** but get no new features. Studio API + Template API remain v1/v2-only (no v3 equivalent yet).

**Rendering engines:**
- **Avatar V** — cross-reference-driven animation, most natural motion + lip-sync. v3 only, opt-in `engine: {"type":"avatar_v"}`. **Same price as Avatar IV since 2026-05-12.**
- **Avatar IV** (default on v3) — natural motion, `motion_prompt` + `expressiveness` (photo avatars only).
- **Avatar III** — legacy v1/v2 only, no new integrations.

**Two prompt-driven video products (new, 2026):**
- **Cinematic Avatar** (`type:"cinematic_avatar"` on `POST /v3/videos`) — Seedance pipeline, prompt + 1–3 avatar looks + reference assets, no script/voice. Flat $7/video, 4–15 s.
- **HyperFrames** (`POST /v3/hyperframes/renders`) — render an HTML composition (.zip project, Remotion-style) into video with data variables.

**Base URL:** `https://api.heygen.com` (no version suffix; paths carry `/v3`, `/v2`, `/v1`)
**Server (OpenAPI):** `https://api.heygen.com` (Production)

**Docs:**
- v3 (current): https://developers.heygen.com — full source dump `~/_heygen_v3_docs.md`
- **OpenAPI spec (authoritative): `~/_heygen_openapi.json`** (54 paths, 145 schemas, 3.1.0) ← verified source for this skill
- llms.txt: https://developers.heygen.com/llms.txt
- Changelog: https://developers.heygen.com/changelog
- v1/v2 legacy dump: `~/_heygen_docs.md`

## Auth

```
Header: x-api-key: <your-key>          # apiKey auth (case-insensitive header name)
   OR   Authorization: Bearer <token>  # OAuth2 bearer
```

API key → billed against **API wallet**. OAuth bearer → billed against **web plan**. Same key works v1/v2/v3. Get a key at https://app.heygen.com/settings (API tab).

Test:
```bash
curl -s "https://api.heygen.com/v3/users/me" -H "x-api-key: $HEYGEN_API_KEY"
# {"data":{"billing_type":"wallet","email":"...","wallet":{"currency":"usd","remaining_balance":0.0,...}}}
```

### Keys (rotated 2026-06-05) — account `user@your-domain.invalid`

In `.credentials.master.env`:
- `HEYGEN_API_KEY` — alias for DEV key
- `HEYGEN_API_KEY_DEV` — из `.credentials.master.env` (`HEYGEN_API_KEY_DEV`) — "ключ для разработки" (full API, direct video creation)
- `HEYGEN_API_KEY_AGENT` — из `.credentials.master.env` (`HEYGEN_API_KEY_AGENT`) — "ключ для агентов" (Video Agent / agentic skills)

Both return identical `/v3/users/me` and `/v3/avatars` — same account, **shared wallet**, no permission difference observed. Use DEV for direct creation, AGENT for Video Agent / agentic flows (semantic split only).

> ⚠️ **Check your API wallet balance before batch runs. Pay-as-you-go top-up required before any billable job via the PUBLIC API. Check before generating: `GET /v3/users/me` → `wallet.remaining_balance`.

## TWO billing surfaces — pick the right one

| Surface | Base | Auth | Billed against | Use |
|---|---|---|---|---|
| **Public API** (this doc) | `api.heygen.com` | `x-api-key` | **API wallet = $0** | needs top-up; full documented v3 |
| **Web session** (internal) | `api2.heygen.com` | `x-guest-session-token` (cookie) | **Team Unlimited subscription** ✅ | 0 extra cost, billed to the paid web plan |

The account **`user@your-domain.invalid` has an active paid HeyGen Team Unlimited plan** (`tier:team`, `is_trial:false`) — active Team subscription. That value lives on the **web subscription**, NOT the empty API wallet. To generate without paying, drive the **internal web API** like the Suno/Runway skills.

→ **Full web-session reverse-engineering + headless client: `references/web-session.md`** + `scripts/heygen_web_client.py`.
Creds in `.credentials.master.env`: `HEYGEN_WEB_TOKEN` / `HEYGEN_WEB_RAW_TOKEN` / `HEYGEN_WEB_SPACE_ID` (captured 2026-06-05).

> 🔴 **Токен ИСТЁК — проверено 2026-08-22.** Любая команда ниже сейчас возвращает
> `HTTP 401 … {"code":400565,"message":"session token expire"}`. Он живёт недели, не месяцы.
> **Первым делом** (до всего остального в этом разделе) перезахвати его:
> `references/web-session.md` → «Re-capture when expired» — Playwright MCP на залогиненном
> `app.heygen.com`, снять cookie `heygen_token` (+ `heygen_space`) и записать в
> `.credentials.master.env`. Гость не годится — нужен вход под `user@your-domain.invalid`.
> Пока токен не обновлён, генерации нет ни здесь, ни через Public API (кошелёк $0).

```bash
cd ~/.gemini/config/skills/heygen/scripts
python heygen_web_client.py whoami        # confirm real account (email set, not guest)
python heygen_web_client.py quota         # tier/entitlements/usage
python heygen_web_client.py avatars       # your avatar groups (incl. владелец)
# GENERATE (all billed to Team plan, $0 wallet untouched):
python heygen_web_client.py agent "Сделай 15-сек видео-интро про ExampleCompany"     # Video Agent
python heygen_web_client.py translate "https://my.mp4" "Russian (Russia),Spanish (Spain)" --precision
python heygen_web_client.py seedance "Man in neon city talks to camera" <look_id> --res 1080p --dur 10  # Cinematic
python heygen_web_client.py avatar-iv ./photo.jpg "Привет!" <voice_id>          # Photo-to-Video (Avatar IV)
python heygen_web_client.py image "product ad scene" --refs s3://...            # image / product placement
python heygen_web_client.py seedance-list   # poll your jobs; or: status <item_id>
python heygen_web_client.py call /v1/payment/subscription   # generic internal call
```

**Status:** auth + ALL read endpoints + ALL major WRITE/generate flows reverse-engineered & **verified live** (created real Team-plan jobs + downloaded a valid mp4, 2026-06-05). Маршруты не протухают — протухает сессия: на 2026-08-22 все они отдают 401 до перезахвата токена (см. врезку выше).
| Feature | Internal endpoint | CLI |
|---|---|---|
| AI Studio (talking-head, multi-scene) | `text_draft.create`→`text_draft.save`→`text_draft.generate` | `studio "<script>" <avatar_id> <voice_id>` |
| Video Agent (prompt→video) | `POST /v1/video_agent/sessions` + `/v2/video_agent/interactive_chat` | `agent "<prompt>"` |
| Translate | `POST /v3/video_translate.create` | `translate <url> "<lang names>"` |
| Cinematic (Seedance 2) | `POST /v1/seedance2/submit` | `seedance "<prompt>" <look_id>` |
| Photo-to-Video (Avatar IV) | `get_upload_photo_url`→PUT→`POST /v1/avatar/video_generate/submit` | `avatar-iv <photo> "<text>" <voice_id>` |
| Product Placement / Image | `POST /v3/image/generate` | `image "<prompt>"` |
| AI Video Generator / B-Roll (text→video, no avatar) | `POST /v1/file.ai_generate_element` (provider seedance_2) | `ai-video "<prompt>"` |
| Upscale to 4K | `file.upload`→`POST /v1/apps/upscale-video` | `upscale <video>` |
| Face Swap | `POST /v1/face_swap_v2.video.submit` | `face-swap <video_url> <face_url>` |
| Speech Cleanup (filler removal) | `POST /v1/apps/filler-removal/preview/create` | — (`speech_cleanup_preview`) |
| Auto Clips | `instant-highlights` (upload + format/caption) | `apps instant-highlights ...` |
| PPT/PDF → Video | `POST /v1/ent_ppt_pdf_conversion/convert` → AI Studio draft | `ppt <file>` |
| Batch Mode (scripts×avatars) | `POST /v1/avatar/batch_mode/submit` | `batch_mode(...)` method |
| File upload (any) | `file.url` → PUT(SSE) → `file.upload` (3-step) | auto in methods |
| Status / download | `GET /v1/project/items/status` · `/v1/apps/<slug>/{id}/status` · `.check?workflow_id=` | `status <id>` · `download <id> <out> --wait` |

⚠️ **Each app has its OWN API namespace** (frontend slug ≠ API route — Face Swap = `/v1/face_swap_v2.*`, Speech Cleanup = `filler-removal`, B-Roll = `/v1/file.ai_generate_element`, Batch = `/v1/avatar/batch_mode/submit`, PPT = `/v1/ent_ppt_pdf_conversion/convert`). Guessing 404s — capture from a live submit. Upload is a 3-step `file.url`→PUT(`x-amz-server-side-encryption:AES256`)→`file.upload`, NOT multipart. Full payloads (AI Studio scene graph + every app body) in **`references/web-session.md`**. Only **Lipsync** (use public `/v3/lipsyncs`) and **LiveAvatar** (realtime WS) remain — niche.

Схемы запросов, карта эндпоинтов, питон-клиент и рецепты вынесены в `references/` — таблица в конце файла.

## Pricing (USD per second, 2026 self-serve)

### Avatar IV & V (same rates since 2026-05-12)
| Avatar Type | 720p/1080p | 4K |
|---|---|---|
| Photo Avatar | $0.05/s | $0.0667/s |
| **Digital Twin** | **$0.0667/s** | $0.0833/s |
| Studio Avatar | $0.0667/s | $0.0833/s |

**владелец = digital_twin → $2.00 per 30-s short (1080p), $162 per 81 shorts.** Avatar V no longer costs more than IV.

### Other
| Feature | Rate |
|---|---|
| Video Agent (prompt-to-video) | $0.0333/s (~half of Digital Twin direct) |
| **Cinematic Avatar** | **$7.00 flat per video** (4–15 s) |
| HyperFrames 4K | resolution 4k billed **1.5×** vs 1080p |
| Lipsync — speed / precision | $0.0333 / $0.0667 per s |
| Translation — audio-only / lipsync speed / precision | $0.0167 / $0.0333 / $0.0667 per s |
| TTS Starfish | $0.000667/s |
| Avatar creation (digital twin / photo) | $1.00 per call |
| Avatar III legacy (existing v1/v2 only) | $0.0167/s (720p/1080p), $0.02/s (4K) |

## Usage limits
| Resource | Limit |
|---|---|
| Concurrent video jobs | 10 (Pay-As-You-Go) → 429 + `Retry-After` |
| Script text | 5000 chars |
| Cinematic prompt / Video Agent prompt | 10,000 chars |
| Cinematic refs | ≤3 videos + ≤9 images (avatars+refs combined); 1–3 avatar looks |
| Cinematic duration | 4–15 s |
| Audio input | 600 s (10 min) |
| Multipart asset upload | 32 MB (use direct-uploads for larger) |
| Video input (lipsync/translate) | 100 MB, <2K, MP4/WebM |
| Image input | 50 MB, <2K, JPG/PNG |
| Audio input file | 50 MB, WAV/MP3 |
| Video Agent attachments | ≤20 (image/video/audio/PDF) |
| Output (avatar videos) | 25 fps, 128–4096 px/axis, ≤50 scenes, ≤30 min |
| Aspect ratio (avatar/image) | 16:9, 9:16, 4:5, 5:4, 1:1, auto (default 16:9) |
| Aspect ratio (cinematic/hyperframes) | 16:9, 9:16, 1:1 |
| TTS | 1–5000 chars, speed 0.5–2.0× |

## Idempotency-Key (all POST mutations)
Header `Idempotency-Key: <1–255 chars [A-Za-z0-9_:.-]>` (UUID = safe default).
- Same key within 24h → replays original response.
- Same key while original in flight → 409 `request_in_progress`.
- Scope: per-endpoint + per-resource.

## Error codes (v3 standard format)
```jsonc
{ "error": { "code": "...", "message": "...", "param": "field", "doc_url": "https://developers.heygen.com/docs/error-codes#..." } }
```
Codes: `invalid_parameter`, `authentication_failed`, `unauthorized`, `rate_limit_exceeded`, `resource_limit_reached`, `request_in_progress`, `not_found`, `internal_error`, `download_failed` (URL fetch failed), `gateway_timeout` (external fetch timed out), `ai_vendor_access_restricted` (workspace AI policy), `unlimited_mode_disabled`, `voice_unavailable` (clone failed/expired), `ephemeral_upload_disabled`, `avatar_group_not_found`, `webhook_not_found`.

| HTTP | Meaning |
|---|---|
| 200 | OK |
| 400 | invalid_parameter / validation / download_failed |
| 401 | unauthorized |
| 404 | not_found / avatar_group_not_found / webhook_not_found |
| 409 | request_in_progress (idempotency in flight) / webhook registration conflict |
| 429 | rate_limit_exceeded (+ Retry-After) |
| 500 | internal_error |

Pagination: cursor-based (`has_more`, `next_token`/`next_cursor`) → `?cursor=...&limit=20`.

## Gotchas (verified 2026-06-05)

- **Auth header `x-api-key`** (case-insensitive). NOT Bearer (unless OAuth). NOT `X-Api-Key` required-case.
- **Wallet $0.00** — top up before billable jobs; check `GET /v3/users/me`.
- **`POST /v3/videos` is a 3-way union** on `type`: `avatar` / `image` / `cinematic_avatar`.
- **Cinematic `avatar_id` is an ARRAY** of 1–3 look IDs; no script/voice; flat $7.
- **Translation: `output_languages` = language NAMES not codes** (`'Spanish (Spain)'`), field is `video` not `video_url`. Get names from `GET /v3/video-translations/languages`.
- **Lipsync uses `video`+`audio` asset unions**, not `video_url`/`audio_url` top-level.
- **TTS field is `text`** (not `input`). **Voice clone fields are `audio`+`voice_name`** (not `audio_url`+`name`). **Voice design is `POST /v3/voices`** with `prompt`.
- **Avatar V opt-in:** `engine: {"type":"avatar_v"}` (object). `motion_prompt`/`expressiveness` rejected with it. Eligibility per **look**. `image` type can't use Avatar V.
- **Avatar V = same price as IV** (since 2026-05-12).
- **aspect_ratio default 16:9** — for Shorts always pass `"9:16"`. Cinematic/HyperFrames support only 16:9/9:16/1:1.
- **`voice_settings.speed` is 0.5–1.5** (TTS endpoint speed is 0.5–2.0).
- **Webhook `signing_secret` shown once**; `PATCH` to change url/events, `rotate-secret` for new secret.
- **`fps_mode` strict enum:** `vfr|cfr|passthrough`.
- **Large assets:** use `direct-uploads` (init → PUT → complete), not 32 MB multipart.
- **Send Video Agent message = `POST /v3/video-agents/{session_id}`** (the session itself), not `/messages`.
- **Output URLs expire** — download or re-poll.
- **Studio API (multi-scene) + Template API** remain v2-only.
- **`callback_id`** echoed verbatim in webhook `event_data.callback_id`.

## владелец setup reference
your-server `/root/video-production/config/settings.yaml` (legacy v2):
```yaml
avatar_id: YOUR_AVATAR_ID    # ✅ валидный v3 look_id (проверено 2026-08-22)
voice_id: YOUR_VOICE_ID
dimension: {width: 720, height: 1280}          # → aspect_ratio "9:16" in v3
```
**Проверено 2026-08-22** — `GET /v3/avatars/looks/YOUR_AVATAR_ID` → 200:
`avatar_type: digital_twin`, `name: Жемад_Вертикаль_Сидячий`, `status: completed`,
`supported_api_engines: ["avatar_v","avatar_iv","avatar_iii"]`, `default_voice_id: YOUR_VOICE_ID`.
То есть конфиг владелец годен для v3 как есть; `avatar_v` поддерживается. Заново не перепроверять.

## MCP server (no API key)
HeyGen Remote MCP — Claude Web/Code, Cursor, Gemini CLI, OpenAI, Manus, Superhuman. OAuth, no local server. https://developers.heygen.com/mcp/overview. Tools: `create_video_from_avatar`, `create_video_from_image`, `list_videos`, `get_video`, `delete_video`, `create_digital_twin`, `create_photo_avatar`, `create_prompt_avatar`, `create_avatar_consent`, `list_avatar_looks`, `get_avatar_look`, `update_avatar_look`, `create_lipsync`, `create_video_translation`, `design_voice`.

## CLI (heygen v0.0.4) — НА ЭТОЙ МАШИНЕ НЕ УСТАНОВЛЕН

`which heygen` → пусто (проверено 2026-08-22), откуда его брать — в скилле не сказано,
и поставить неоткуда: в npm пакет `heygen` **unpublished** (в реестре ноль версий),
`@heygen/cli` и `heygen-cli` — 404, на PyPI дистрибутива нет.
Не тратить ход на `heygen video create …` и остальные восемь команд вендорского CLI.
Рабочие входы вместо него: `scripts/heygen_web_client.py` (Team-план, см. выше) и
прямые вызовы Public API из `references/` (curl / python по `x-api-key`).

## Справочники (читай ТОЛЬКО нужный)

| Файл | Когда читать |
|---|---|
| `references/endpoints-v3.md` | ищешь эндпоинт или проверяешь, есть ли он в v3 |
| `references/api-payloads.md` | формируешь тело запроса: видео, HyperFrames, аватары, голоса, липсинк, перевод, ассеты, вебхуки |
| `references/python-client-and-recipes.md` | пишешь код под HeyGen, нужен клиент с поллингом и рецепты |
| `references/liveavatar.md` | реалтайм-аватар (отдельный сервис, отдельная тарификация) |
| `references/web-session.md` | нужен доступ через веб-сессию, а не по API-ключу |

Скрипт `scripts/heygen_web_client.py` **запускается**, а не читается.

## Local references
- **OpenAPI spec (authoritative): `~/_heygen_openapi.json`** (54 paths, 145 schemas)
- v3 docs dump: `~/_heygen_v3_docs.md`
- v1/v2 legacy dump: `~/_heygen_docs.md`
- Skill backup: `SKILL.md.bak-2026-08-19` (единственный уцелевший; `SKILL.md.bak.v3-pre-20260605`, `SKILL.md.bak.v2` и безымянный `SKILL.md.bak` удалены — историю v2/v3 здесь не поднять)
- Creds: `~/.claude/.credentials.master.env` → `HEYGEN_API_KEY` / `_DEV` / `_AGENT`
- your-server pipeline (legacy v2): `ssh your-server` → `/root/video-production/services/heygen.py`
- Changelog: https://developers.heygen.com/changelog · OpenAPI online: https://developers.heygen.com/openapi/external-api.json

## Use cases → endpoints
| Goal | Endpoint(s) |
|---|---|
| Highest-quality talking head | check look eligibility → `POST /v3/videos` + `engine:{"type":"avatar_v"}` |
| Default avatar video | `POST /v3/videos` type=avatar (omit engine) |
| Cinematic prompt video (Seedance) | `POST /v3/videos` type=cinematic_avatar |
| Animate arbitrary image | `POST /v3/videos` type=image |
| Render HTML motion graphics | `POST /v3/hyperframes/renders` |
| Lip-sync ElevenLabs audio | upload asset → `POST /v3/videos` audio_asset_id |
| Dub existing video | `POST /v3/lipsyncs` (precision) |
| Multilingual webinar | `POST /v3/video-translations` (output_languages names) |
| Edit subtitles before render | proofreads → srt PUT → generate |
| Prompt-to-video AI | `POST /v3/video-agents` |
| Voice from description | `POST /v3/voices` (design) |
| Clone a voice | `POST /v3/voices/clone` |
| TTS only | `POST /v3/voices/speech` (Starfish) |
| Background music | `GET /v3/audio/sounds` |
| Brand-consistent video | `POST /v3/video-agents` + brand_kit_id |
| Custom term translation | brand_glossary_id (`GET /v3/brand-glossaries`) |
| Large file upload | `/v3/assets/direct-uploads` → complete |
| Transparent BG video | output_format=webm + remove_background=true |
| Safe POST retries | Idempotency-Key header |
| Async tracking | callback_url + callback_id OR managed webhook |
| Multi-scene / templates | v2 Studio API / Template API only |

## Known Gotchas (Auto-Learned)

- **[2026-11-02] OAuth слоты подписок HeyGen (account_slot, account_slot) и рендеры Digital Twin лежат вне папки скилла heygen** → **Fix:** Проверять слоты OAuth в ~/.gemini/antigravity-bridge\mcp-oauth\heygen_<slot>.json и веб-сессии в ~/.gemini/antigravity-bridge\heygen\slots\<slot>.json, а мастер-скрипты и look_id обученных Digital Twins — в ./video-jobs\2026-10-29-heygen-avatar-almadina\heygen\
- **[2026-11-21] HeyGen OAuth refresh_token returns 400 invalid_grant (revoked after ~25d) and POST /v1/oauth/token returns 403 Forbidden via default Python urllib User-Agent; concurrent Digital Twin submits without lock race on rotating refresh tokens, and account_slot Creator plan hits AVATAR_VIDEO_GENERATION_OUT_OF_CREDIT after ~10 videos** → **Fix:** Re-auth via Playwright magic link (clear cookies on app/auth/api2/.heygen.com -> email magic link from Gmail HTML part -> local PKCE authorize with User-Agent: mcp-oauth-pool/1.0), wrap token refresh in threading.Lock, and spill over remaining renders to second paid Pro slot account_slot (6000 credits, look_id 8dfb54c64bf93337fee950625d1fd19d)
