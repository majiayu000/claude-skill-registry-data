---
name: "promise-tracker"
description: "Аудит коммуникационного долга по Telegram, Gmail, Календарю, Spark: что обещал, кто ждёт, что просрочено. Триггеры: «что я обещал», «кто меня ждёт»"
full_description: "Аудит коммуникационного долга по Telegram, Gmail, Календарю, Spark: что обещал, кто ждёт, что просрочено. Триггеры: «что я обещал», «кто меня ждёт»"
---

> **[Antigravity Skill Runtime]**: Папка навыка и скриптов: `~/.gemini/config/skills/promise-tracker` (канон: `~/.gemini/config/skills/promise-tracker`). Для запуска скриптов с инжекцией ключей из `.credentials.master.env`: `python "~/.gemini/antigravity-bridge/bin/agy-bridge.py" exec --all-keys -- python "~/.gemini/config/skills/promise-tracker/scripts/..."`

# promise-tracker — Аудит коммуникационного долга

## Что делает

Сканирует 7 источников одновременно и отвечает на вопрос: **кто ждёт ответа, что обещано и что просрочено**.

Источники:
1. **TG черновики** — что написал, но не отправил
2. **TG папки** — непрочитанные/висящие треды по папкам
3. **Gmail inbox** — письма требующие ответа
4. **Gmail sent** — твои письма где не ответили
5. **Google Calendar** — встречи с action items по участникам
6. **Spark транскрипты** — что обещал на встречах
7. **Spark саммари** — AI-выжимки встреч с задачами

## Запуск

```bash
# Полный аудит за 30 дней (по умолчанию)
python ~/.gemini/config/skills/promise-tracker/scripts/promise_tracker.py

# Только TG + Gmail за 7 дней
python ~/.gemini/config/skills/promise-tracker/scripts/promise_tracker.py --period 7 --sources tg,gmail

# Только Spark за 14 дней, вывод в файл
python ~/.gemini/config/skills/promise-tracker/scripts/promise_tracker.py --period 14 --sources spark --output ~/.gemini/promise_audit.md

# Доступные источники: tg, gmail, calendar, spark (или all)
```

## 4 фазы алгоритма

### Фаза 1: COLLECT
Параллельный сбор данных из всех источников:
- `tg_client.py drafts` — черновики Telegram
- `tg_client.py folder-chats` + `read-chat` по активным папкам
- `gmail_fetch.fetch_inbox()` + `fetch_sent()`
- `calendar_fetch.fetch_events()`
- `spark_extract.list_meetings()` + `extract_action_items()`

### Фаза 2: EXTRACT
Паттерн-матчинг по каждому сообщению:
- `MY_PROMISE_PATTERNS` — "я сделаю/пришлю/подготовлю/закину/отправлю"
- `WAITING_FOR_ME_PATTERNS` — "ждём от Автора", "@User", follow-up давление
- `DEADLINE_PATTERNS` — даты, "до пятницы", "на следующей неделе"
- `FOLLOW_UP_INDICATORS` — "напоминаю", "подскажите когда", "возвращаюсь к вопросу"

### Фаза 3: CROSS-REFERENCE
Группировка по контакту:
- Один человек может писать в TG + email + быть в календаре
- Если встреча + нет ответа в письме = усиленный сигнал
- Считает follow-up давление (3+ = critical)

### Фаза 4: OUTPUT
Приоритизированный список с черновиками ответов:

```
## КРИТИЧНО (просрочено / 3+ follow-up)
[Алексей Смирнов | TG + Gmail]
  Обещано: прислать подписанный договор до 01.06
  Последний контакт: 28.05 (4 дня назад)
  Follow-ups: 2
  Черновик: "Алексей, договор на подписи у юриста, пришлю скан сегодня вечером"

## ВЫСОКИЙ (на этой неделе / важный контакт)
...

## СРЕДНИЙ (просто висит)
...
```

## Конфигурация источников

```python
# TG папки для сканирования (менять в scripts/promise_tracker.py)
TG_FOLDERS = ["Клиенты", "Партнёры", "Команда", "VIP"]

# Gmail: фильтрация шума
NOISE_DOMAINS = ["noreply", "no-reply", "notifications", "newsletter"]

# Spark DB path (override via SPARK_DB_DIR)
SPARK_DB = "%LOCALAPPDATA%/Spark Desktop/core-data/databases"
```

## Зависимости

```bash
pip install google-auth google-auth-oauthlib google-api-python-client beautifulsoup4
```

Уже установлены в окружении:
- `sqlite3` — встроен в Python
- `tg_client.py` — `~/.claude/tools/tg_client.py`
- Google OAuth токен — `~/.gemini/.claude/google_oauth_token.json`

## Примеры использования

```
# Через Claude:
"что я обещал за последнюю неделю?"
→ запустит с --period 7

"полный comm audit за месяц"
→ запустит с --period 30 --sources all

"кто меня ждёт в телеграме?"
→ запустит с --sources tg

"авральная неделя — что горит?"
→ запустит с --period 14, покажет только critical/high
```

## Связанные скиллы

- `brain-briefing` (режим promise-check) — обещания из Second Brain MCP (структурированная БД)
- `away-summary` — что пропустил пока отсутствовал
- `tg-carousel-outreach` — массовый outreach после аудита
