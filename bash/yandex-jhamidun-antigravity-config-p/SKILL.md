---
name: "yandex"
description: "API Яндекса по OAuth: Метрика, Директ, Диск, Вебмастер, Wordstat, умный дом. Триггеры: «яндекс метрика», «вордстат». НЕ формы→yandex-forms"
full_description: "API Яндекса по OAuth: Метрика, Директ, Диск, Вебмастер, Wordstat, умный дом. Триггеры: «яндекс метрика», «вордстат». НЕ формы→yandex-forms"
---


# Yandex Services Manager

20 сервисов Яндекса через один OAuth-токен. Полный справочник эндпоинтов всех сервисов (параметры, rate limits, коды ошибок) → `references/api-endpoints.md` — тело держит только доступы, CLI и грабли.

## Когда применять

- «яндекс метрика»
- «вордстат»

## Credentials

Из `~/.claude/.credentials.master.env`: `YANDEX_OAUTH_TOKEN`, `YANDEX_METRIKA_COUNTER_ID`, `YANDEX_EMAIL`, `YANDEX_PASSWORD`. Заголовок для большинства API: `Authorization: OAuth {token}`.

Токен протух (401) → открыть в браузере `https://oauth.yandex.ru/authorize?response_type=token&client_id={YANDEX_OAUTH_CLIENT_ID}` и обновить `YANDEX_OAUTH_TOKEN` в env-файле.

Зависимости: `pip install requests python-dotenv caldav vobject`.

## Карта сервисов

| Сервис | Base URL |
|--------|----------|
| Metrika | `https://api-metrika.yandex.net` |
| Direct | `https://api.direct.yandex.com/json/v5/` |
| Mail | IMAP `imap.yandex.ru:993` / SMTP `smtp.yandex.ru:465` |
| Disk | `https://cloud-api.yandex.net/v1/disk` |
| Webmaster | `https://api.webmaster.yandex.net/v4` |
| Audience | `https://api-audience.yandex.ru/v1` |
| Calendar | CalDAV `https://caldav.yandex.ru` |
| Tracker | `https://api.tracker.yandex.net/v2` |
| Forms | `https://api.forms.yandex.net/v1` |
| IoT | `https://api.iot.yandex.net/v1.0` |
| Telemost | `https://cloud-api.yandex.net/v1/telemost` |
| Wordstat | `https://api.direct.yandex.com/v4/json/` (legacy v4!) |

Остальные (Sprav, PromoPages, AdFox, MediaMetrika, AppMetrica, Pay, BSAPI, Partner) → `references/api-endpoints.md`.

## CLI

`scripts/yandex_api.py` — субкоманды: `metrika · disk · webmaster · iot · direct · audience · telemost · calendar · wordstat`.

```bash
python ~/.gemini/config/skills/yandex/scripts/yandex_api.py metrika report --metrics "ym:s:visits,ym:s:pageviews" --date1 "7daysAgo" --date2 "today"
python ~/.gemini/config/skills/yandex/scripts/yandex_api.py disk ls /
python ~/.gemini/config/skills/yandex/scripts/yandex_api.py iot devices
python ~/.gemini/config/skills/yandex/scripts/yandex_api.py webmaster sites
```

Прямой вызов — обычный `requests` с заголовком `OAuth {token}`; справочники метрик/дименсий Метрики (`ym:s:*`, `ym:pv:*`, UTM) — в `references/api-endpoints.md`.

## Грабли по сервисам (проверено на практике)

**Disk — upload двухшаговый и PUT только RAW BODY:**
```python
# GET /resources/upload?path=/file.txt&overwrite=true → href
# ❌ requests.put(href, files={'file': f})  — создаёт ПУСТОЙ файл (size:0, mime:text/plain), но возвращает 201 OK
# ✅ with open(path,'rb') as f: requests.put(href, data=f.read(), timeout=600)
# после заливки проверить: GET /resources?path=...&fields=size,mime_type — size:0 → перезалить raw PUT
```

**Metrika:**
- E-commerce-метрики → 400, если модуль не включён на счётчике.
- Page speed (`ym:pv:avgPageLoadTime`) в API не работает.
- Максимум ~20 метрик на запрос — цели батчить по 20 (`ym:s:goal{id}reaches`).
- `ym:pv:` — уровень страниц, `ym:s:` — сессий; не смешивать в одном запросе.
- Windows: `PYTHONIOENCODING=utf-8` + `sys.stdout.reconfigure(encoding='utf-8')`.
- Дименсия `ym:s:referer` вскрывает B2B-порталы партнёров — ценный срез для отчётов.
- Глубокий отчёт по 9 срезам (daily, источники, UTM, демография, гео, устройства, цели, поисковые фразы, рефереры) → рецепт целиком в `references/metrika-deep-analytics.md`.

**Direct:** авторизация `Bearer {token}` (не OAuth!), все запросы POST с JSON-телом, заголовки `Accept-Language: ru` и опционально `Client-Login`.

**Mail:** OAuth в IMAP — через XOAUTH2: `auth_string = f"user={EMAIL}\x01auth=Bearer {TOKEN}\x01\x01"; imap.authenticate("XOAUTH2", lambda x: auth_string.encode())`. SMTP-логин — паролем (`YANDEX_PASSWORD`).

**Calendar:** библиотека `caldav`, username=email, password=OAuth-токен.

**Webmaster:** сначала `GET /user` → `user_id`, все остальные пути от него.

**Tracker:** обязательный заголовок `X-Org-ID` (или `X-Cloud-Org-ID`).

**Wordstat:** живёт в legacy Direct API v4 — методы `CreateNewWordstatReport` → `GetWordstatReportList` (ждать готовности) → `GetWordstatReport` → `DeleteWordstatReport`.

## Ошибки

401 — обновить токен (см. выше) · 403 — не хватает OAuth-скоупов · 429 — backoff и retry · 503 — повторить через 30 с.

## Performance-маркетинг: цели и офлайн-конверсии

API-аспекты настройки целей и офлайн-конверсий Метрики. За **методологией** (автостратегии, обучение, масштабирование) → скилл `yandex-direct-pro-ru`.

| Reference | Что внутри | Когда читать |
|-----------|-----------|--------------|
| `references/offline-conversions.md` | 6-шаговая передача квал-лидов из CRM в Метрику через Client ID: `getClientID` → хранение в CRM/Б24 → `POST .../offline_conversions/upload` (пример CSV) → цель «квалифицированный лид» → автостратегия Директа | «передать Client ID», «офлайн-конверсии», оптимизация на квал-лиды |
| `references/metrika-goals-setup.md` | Автоцели vs JS-события; микро/макроконверсии (60с/90с/скролл ≥70%); составная цель (форма ИЛИ квиз ИЛИ «Спасибо» ИЛИ клик по телефону); создание целей через API | «настроить цель Метрики», «составная цель», «микроконверсии» |

Связанные скиллы: `yandex-direct-pro-ru` (методология Директа) · `capi-no-code-setup` (server-side конверсии без кода) · `vk-ads-pro-ru` — там же и обработка семантики Wordstat под ключи VK (`references/wordstat-for-vk.md`): чистка операторов, ВЧ-мусор, мягкая минусовка. Здесь только выгрузка фраз, дальше фразы живут в чужом кабинете.

## Known Gotchas (Auto-Learned)

- **[2026-11-02] Загрузка больших файлов (>50 МБ) на Яндекс.Диск с VPS зависает при дефолтном IPv6 маршруте на 2a02:6b8::** → **Fix:** Принудительно включать IPv4 через `urllib3.util.connection.allowed_gai_family = lambda: socket.AF_INET` перед `requests.put` на `uploader*.disk.yandex.net`
- **[2026-11-16] Local HTTP OAuth token receiver times out if started before opening the OAuth redirect tab in a separate turn** → **Fix:** Navigate to oauth.yandex.ru first so the redirect hash is already in the tab, then start the local receiver and invoke evaluate_script in the same parallel tool batch
- **[2026-11-16] HTTPS evaluate_script fetch() to http://127.0.0.1 fails with TypeError Failed to fetch due to Mixed Content / Private Network Access** → **Fix:** Use top-level navigation (location.href = 'http://127.0.0.1:PORT/?t=...') just like standard OAuth loopback callbacks instead of subresource fetch()
- **[2026-11-18] Immediate GET /v1/disk/resources right after PUT upload returns stale/404 size before Yandex Disk commits metadata** → **Fix:** Poll GET /v1/disk/resources up to 10x with 0.8s sleep until status_code==200 and size matches local_size
- **[2026-11-19] Прямой PUT файлов >100 МБ на Яндекс.Диск с удалённого канала (высокий RTT) идёт медленно или падает по ssl write timeout** → **Fix:** Использовать серверный pull `POST /v1/disk/resources/upload?url=https://<your-static-host>/_tmp_<random-token>` со своего временного HTTPS-файла с 256-битным токеном и удалять временный файл в блоке `finally`
