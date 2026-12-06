---
name: "postiz"
description: "Дефолт публикации в соцсети — self-hosted Postiz, 14 платформ. Триггеры: «опубликуй в соцсети», «кросспост», «запланируй пост». НЕ свои площадки RuTube/Tilda/канал→creator-multi-publish; эксклюзивы Publ..."
full_description: "Дефолт публикации в соцсети — self-hosted Postiz, 14 платформ. Триггеры: «опубликуй в соцсети», «кросспост», «запланируй пост». НЕ свои площадки RuTube/Tilda/канал→creator-multi-publish; НЕ эксклюзивы Publora→publora-post"
---


# Postiz — Social Media Publishing Hub

**КАНОН: Postiz — дефолтная система публикации** (self-hosted, 14 платформ, unlimited posts, REST API + MCP). Любая публикация/планирование постов в соцсети идёт сюда, если явно не нужен эксклюзив Publora.

## Разграничение с publora-post

| Задача | Куда |
|--------|------|
| Публикация/планирование постов: X, LinkedIn, Instagram, TikTok, Facebook, Threads, Reddit, Pinterest, YouTube, Bluesky, Mastodon, Slack, Discord | **postiz (дефолт)** |
| LinkedIn-аналитика: post/account stats, followers, profile summary | `publora-post` (в Postiz этого нет) |
| LinkedIn-реакции и комментарии (create_reaction, create_comment) | `publora-post` (в Postiz этого нет) |
| Telegram | `tg_client.py send` — канон для своего канала; через Publora — `publora-post` (в Postiz Telegram отсутствует) |
| Reddit, Pinterest, Slack, Discord, LinkedIn Pages | только postiz (в Publora их нет) |

Self-hosted social media scheduler on your-server server. 14 platforms, unlimited posts, REST API + MCP.

## Commands

| Command | What it does |
|---------|-------------|
| `/postiz publish <text>` | Publish now to all connected platforms |
| `/postiz publish --platforms x,linkedin <text>` | Publish to specific platforms |
| `/postiz schedule <date> <text>` | Schedule post for later (ISO 8601 date) |
| `/postiz channels` | List connected social accounts |
| `/postiz list` | List recent posts |
| `/postiz delete <id>` | Delete a scheduled/draft post |
| `/postiz upload <file>` | Upload media for use in posts |
| `/postiz setup` | Open Postiz UI to connect social accounts |

## Architecture

```
your-server Server (Docker stack /opt/postiz)
├── postiz (127.0.0.1:4007 behind nginx TLS) — Next.js + NestJS app
├── postiz-postgres — PostgreSQL 17
└── postiz-redis — Redis 7.2
```

**API Base:** `https://your-domain.invalid/api/public/v1` (port 4007 is bound to `127.0.0.1` — not reachable by raw IP from outside)
**UI:** `https://your-domain.invalid` (for OAuth setup)
**OAuth redirect URI for every provider app:** `https://your-domain.invalid/integrations/social/{provider}` (x, linkedin, linkedin-page, instagram, instagram-standalone, facebook, threads, tiktok, youtube, pinterest, reddit)
**Provider keys:** env in `/opt/postiz/docker-compose.yml`; domain lives in BOTH compose env and `/opt/postiz/postiz.env` (mounted as `/app/.env`)
**Transport:** Public REST API over HTTPS (`POSTIZ_URL` + `POSTIZ_API_KEY` from `.credentials.master.env`; legacy local MCP server was retired 2026-09-06)

## Supported Platforms

| Platform | Type | Settings |
|----------|------|----------|
| X / Twitter | `x` | who_can_reply, community, made_with_ai |
| LinkedIn | `linkedin` | carousel support |
| LinkedIn Page | `linkedin-page` | carousel, company pages |
| Instagram | `instagram` / `instagram-standalone` | post, story, reel, collaborators, **trial reel** (`is_trial_reel` + `graduation_strategy`, см. ниже) |
| TikTok | `tiktok` | privacy_level, duet, stitch, comment |
| Facebook | `facebook` | url attachment |
| Threads | `threads` | (no extra settings) |
| Reddit | `reddit` | subreddit, title, type, flair |
| Pinterest | `pinterest` | board, title, link |
| YouTube | `youtube` | title, privacy, kids, thumbnail, tags |
| Bluesky | `bluesky` | (no extra settings) |
| Mastodon | `mastodon` | (no extra settings) |
| Slack | `slack` | channel ID |
| Discord | `discord` | channel ID |

## MCP Tools (via postiz MCP server)

- `postiz-get-channels` — list connected integrations
- `postiz-upload-file` — upload media from local path
- `postiz-create-post` — create/schedule/draft posts
- `postiz-list-posts` — list posts by date range
- `postiz-update-post` — update existing post (full replace)
- `postiz-delete-post` — delete by ID

## REST API

Только HTTPS и только ключ из окружения. Старый прямой HTTP-адрес по IP и порту `:4007` не
использовать: порт 4007 привязан к `127.0.0.1` (снаружи не отвечает — проверено 2026-11-15), а
по голому HTTP заголовок `Authorization` ушёл бы открытым текстом. Ключ в команду не вписывать:
он живёт в `~/.claude/.credentials.master.env` как `POSTIZ_API_KEY` и передаётся заголовком через
stdin (`-H @-`), так что не попадает ни в историю шелла, ни в список процессов.

```bash
source ~/.claude/.credentials.master.env          # даёт $POSTIZ_URL и $POSTIZ_API_KEY; значения не печатать
API="${POSTIZ_URL:-https://your-domain.invalid}/api/public/v1"
: "${POSTIZ_API_KEY:?POSTIZ_API_KEY не задан: UI → Settings → Developers → Public API, сохранить в .credentials.master.env}"

# List channels
curl -sS "$API/integrations" -H @- <<< "Authorization: $POSTIZ_API_KEY"

# Create post (publish now)
curl -sS -X POST "$API/posts" \
  -H @- -H "Content-Type: application/json" \
  -d '{
    "type": "now",
    "posts": [{
      "integration": {"id": "INTEGRATION_ID"},
      "value": [{"content": "Post text here"}],
      "group": "post",
      "settings": {"__type": "x"}
    }]
  }' <<< "Authorization: $POSTIZ_API_KEY"

# Upload media
curl -sS -X POST "$API/upload" \
  -H @- -F "file=@/path/to/image.jpg" <<< "Authorization: $POSTIZ_API_KEY"
```

Из Python — то же правило: `os.getenv("POSTIZ_API_KEY")` без запасного значения, базовый URL
`https://your-domain.invalid/api/public/v1`, тело — `json.dumps(body, ensure_ascii=False).encode("utf-8")`
(см. гочу про 413 ниже).

> ⚠️ На 2026-11-15 переменной `POSTIZ_API_KEY` в `.credentials.master.env` НЕТ (заведены `POSTIZ_URL`,
> `POSTIZ_EMAIL`, `POSTIZ_PASSWORD` и ключи провайдеров) — шаг 5 из Setup не выполнен. Без ключа REST
> отвечает `401`; сначала получить ключ в UI и сохранить под этим именем. Проверка без ключа, что адрес
> жив: `curl -s -o /dev/null -w "%{http_code}" "$API/integrations"` → `401`.

## Instagram Trial Reels (`trial_params`)

Trial Reel — рилс, который сначала показывают только НЕподписчикам: безопасный способ A/B-проверить
хук, не засоряя ленту своей аудитории. С 3 декабря 2025 года это официальная возможность Meta Graph API
(Content Publishing, запись changelog «Supporting Trial Reels in the Content Publishing API»): в запрос
контейнера с `media_type=REELS` добавляется объект `trial_params` с единственным обязательным полем:

| `graduation_strategy` | Что происходит |
|---|---|
| `"MANUAL"` | рилс остаётся пробным, пока его не «выпустят» подписчикам вручную в приложении Instagram |
| `"SS_PERFORMANCE"` | Instagram сам выпускает рилс подписчикам, если он хорошо зашёл у неподписчиков |

В Postiz это два поля настроек Instagram (схема одна для `instagram` и `instagram-standalone`):

```json
{
  "type": "schedule",
  "date": "2026-11-16T07:00:00.000Z",
  "posts": [{
    "integration": {"id": "INSTAGRAM_INTEGRATION_ID"},
    "value": [{"content": "Подпись, прошедшая caption_lint",
               "image": [{"id": "MEDIA_ID", "path": "https://.../variant_v01.mp4"}]}],
    "group": "post",
    "settings": {"__type": "instagram", "post_type": "post",
                 "is_trial_reel": true, "graduation_strategy": "MANUAL"}
  }]
}
```

- Рилс = ОДНО видео при `post_type: "post"` (Postiz сам ставит `media_type=REELS`); на сторис, карусели
  и картинки `trial_params` не действует.
- `is_trial_reel: true` без `graduation_strategy` уходит в Meta как `MANUAL` (дефолт провайдера).
- **Проверено на нашей установке 2026-11-15** (your-server, образ `ghcr.io/gitroomhq/postiz-app:latest`):
  DTO принимает `graduation_strategy` только из `MANUAL | SS_PERFORMANCE`, провайдер дописывает
  `&trial_params={"graduation_strategy": …}` к созданию контейнера. Реальная публикация пробного рилса
  с подключённого аккаунта этим НЕ проверялась. После обновления образа перепроверить одной командой:
  `ssh your-server "docker exec postiz grep -c trial_params /app/apps/orchestrator/dist/libraries/nestjs-libraries/src/integrations/social/instagram.provider.js"`
  (ноль = поддержки в сборке нет, публиковать пробные рилсы только вручную из приложения).
- «Выпуск» (graduation) при `MANUAL` делается в приложении Instagram: API-метода для него в Postiz нет.
- Серия вариантов для теста собирается `video-montage/scripts/trial_reels_matrix.py` (её `manifest.json`
  — список файлов с `sha256`). Серия маленькая и осмысленная (потолок скрипта — 15): пачка почти
  одинаковых роликов режет дистрибуцию, 900 комбинаций не равны 900 шансам на охват.
- Квоту публикаций не зашивать по памяти — читать у аккаунта (`content_publishing_limit`): страницы
  Meta расходятся (100 и 50 публикаций за скользящие сутки).
- Оценки `hook_score.py` и `burstiness_check.py` — редакторские подсказки; публикацию они не разрешают
  и не запрещают. Публиковать — отдельное решение человека.

### Предполётная проверка подписи (обязательна для Instagram)

```bash
python ~/.gemini/config/skills/content-engine/scripts/caption_lint.py caption.txt          # код 1 = FIX: не публиковать
python ~/.gemini/config/skills/content-engine/scripts/caption_lint.py caption.txt --strict # код 1 и при предупреждениях
```

Скрипт показывает окно первых 125 символов (то, что видно до «… ещё»), считает хэштеги с кириллицей
(лимит Instagram — 5, правило декабря 2025), ловит filler-теги, некликабельные ссылки в теле и больше
одного призыва к действию. Подпись с вердиктом `FIX` в Postiz не отправлять.

## Content Pipeline Integration

Full pipeline for 'Your Channel' channel:

```
1. trend-engine → find trending AI topic
2. content-engine → one source → platform-native versions (writing + per-platform adaptation)
3. image-generation → create visual (Nano Banana / GPT Image 2.5)
4. caption_lint (content-engine/scripts) → подпись Instagram без FAIL: окно 125 символов, ≤5 хэштегов, один призыв
5. postiz → publish to X + LinkedIn + Instagram + TG + Threads
```

For Telegram: use existing `tg_client.py send` (more features than Postiz TG).

## Setup (first time)

1. Open `https://your-domain.invalid` in browser (по IP и порту 4007 снаружи не открывается)
2. Register first user account
3. Connect social accounts via OAuth buttons in dashboard
4. Get API key: Settings → Developers → Public API
5. Save to `~/.claude/.credentials.master.env` as `POSTIZ_API_KEY=...`
6. Set DISABLE_REGISTRATION=true in docker-compose

## Gotchas

- Auth header: raw API key, NO "Bearer" prefix
- Updates are NOT partial — resend full content
- `value` is array (supports threaded posts — multiple items = thread)
- `group` field should always be `"post"`
- TikTok needs HTTPS-accessible media URLs
- Rate limit: 30 req/hour (configurable via API_LIMIT env)
- Multi-platform: put all platforms in ONE API call (saves rate limit)

## Known Gotchas (Auto-Learned)

- **[2026-11-02] POST /public/v1/posts returns 413 Request Entity Too Large on long Russian articles (vc.ru) via pz_remote.call(), and raw SQL UPDATE on Post.publishDate leaves posts stuck in QUEUE without firing** → **Fix:** Serialize JSON with json.dumps(body, ensure_ascii=False).encode('utf-8') (ensure_ascii=True inflates Cyrillic 3x over Express 100kb limit), and always reschedule via POST /public/v1/posts + DELETE old id so Temporal registers a live workflow timer (Postgres role in postiz-postgres is postiz-user/postgres -> check container env POSTGRES_USER)
