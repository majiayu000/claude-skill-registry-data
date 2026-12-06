---
name: "telegram-bot-toolkit"
description: "Разработка Telegram-ботов: python-telegram-bot, Telethon, raw HTTP Bot API 10. Триггеры: «напиши бота», «deploy бота»"
full_description: "Разработка Telegram-ботов: python-telegram-bot, Telethon, raw HTTP Bot API 10.1+ (Rich Messages, стриминг LLM sendMessageDraft, виджеты, Mini Apps Ed25519, Stars, опросы), деплой; антипаттерн бот-воронки из TG Ads. Триггеры: «напиши бота», «deploy бота», «rich messages telegram», «mini app telegram», «telegram stars»"
---


# Telegram Bot Toolkit

Разработка, отладка и деплой Telegram-ботов на Python (python-telegram-bot, Telethon).

> **Бот как воронка из TG Ads?** Сначала прочитай `references/tg-ads-bot-funnel.md`:
> 80% бот-воронок из TG Ads убыточны, бот лучше работает как коллектор базы, а не первичная
> конверсия. Паттерн: TG Ads → лендинг с регистрацией → бот для прогрева (бот вторичен).
> Cross-link: `telegram-ads-pro-ru`, `manychat-funnel-ru`.

## python-telegram-bot: гочи, на которых боты реально застревают

- **`~filters.COMMAND` в states ConversationHandler** — иначе `/start` ловится как обычный текст, и бот застревает в onboarding. Либо добавляй команды в `fallbacks`.
- **`per_user=True, per_chat=True`** в ConversationHandler — без этого сцены разных юзеров конфликтуют.
- **Всегда escape hatch** (`/cancel`, `/start` в fallbacks) — иначе юзеру некуда деться из сцены.
- **Порядок handler-групп:** logging `group=-1` → auth `0` → commands `1` → conversation `2` → unknown-fallback `999`. Команды в группе раньше conversation — иначе conversation их съедает.
- **`await query.answer()` первой строкой** в callback-хендлере — иначе у юзера кнопка «крутится» до таймаута.
- **Locks на критические секции** (платежи, балансы) — хендлеры async, двойной клик = двойное списание.
- **Чистить `context.user_data` по завершении conversation** — на long-polling это утекает.
- В проде — webhook (FastAPI `/webhook` + `set_webhook`), polling только для разработки.
- Webhook: порты 443, 80, 88, 8443; редиректы не поддерживаются, wildcard-сертификаты могут не работать; `secret_token` (1–256 знаков `A-Za-z0-9_-`) приходит в заголовке `X-Telegram-Bot-Api-Secret-Token`; `max_connections` 1–100 (по умолчанию 40); `getUpdates` и webhook взаимоисключающи, необработанные апдейты хранятся не дольше 24 ч.
- Версии Bot API в библиотеках (PyPI, 03.10.2026): python-telegram-bot 22.8 (12.06.2026) — Bot API 10.0; aiogram 3.31.0 (26.08.2026) — Bot API 10.3. У нас на машине PTB 21.6 и aiogram 3.24.0: стриминг-черновики, rich, ephemeral, guest/managed-боты там не покрыты — обновить либо слать сырой HTTP-запрос, как `tools/tg_bot.py`.
- Что появилось у ботов в 2026: `sendMessageDraft` (стриминг; доступен всем ботам с 9.5), Rich Messages (10.1), guest mode и bot-to-bot (10.0), managed bots (9.6), ephemeral messages (10.2/10.3), guard-боты для заявок на вступление (10.1), темы в личных чатах (9.3/9.4), кастомные эмодзи и цвета кнопок (9.4); методы Mini App работают только с родного домена приложения (с 20.07.2026, отключается в @BotFather). Подробнее — tg-bot-publish.
- Лимит ботов на аккаунт: 20, у Premium — 40 (`bots_create_limit_default`/`_premium`); managed bots (`bots.createBot`, Bot API 9.6) этот лимит НЕ обходят — тот же владелец, та же ошибка BOT_CREATE_LIMIT_EXCEEDED; переключатель Bot Management Mode живёт в мини-приложении @BotFather.

## Multi-tenant LLM-driven bot

Паттерны для публичного бота (один токен — много юзеров), которым управляет LLM-агент с tool-calling, а не статичный wizard. Полный код каждого паттерна → `references/multi-tenant-llm-bot.md`.

### 1. Per-user изоляция данных
Один корневой `data/users/<tg_user_id>/` с `profile.json`, `secrets.enc`, `history.jsonl`, `topics/<slug>/`. Никаких глобальных таблиц с user_id-колонкой: юзер целиком удаляется одной `rm -rf`, мигрирует отдельно при следующем обращении.

### 2. BYOK sidechannel — секреты в обход LLM
Токен/ключ юзера **никогда не должен попасть в контекст LLM** — иначе он утечёт в history.jsonl и во все последующие промпты. Паттерн: FSM-флаг `profile["dialog"] = {"flow": "byok_*"}` перехватывает следующее сообщение ДО агента; команда-инициатор `/byok` тоже не идёт в LLM. Секрет валидируется (`getMe` probe для tg-токена), шифруется Fernet (ключ из env `SECRET_KEY`), файл `chmod 0o600`. Ответ юзеру — `✅ сохранён` **без эха значения**.

### 3. Reply keyboard как NL-shortcuts, не callbacks
Кнопки reply-клавиатуры отправляют свой текст как обычное сообщение — их обрабатывает тот же tool-routing цикл, что и свободный ввод. `InlineKeyboardMarkup` для shortcuts не использовать: у callback_query нет text content, нужен отдельный парсинг и роутинг. Inline-кнопки — только на preview-сообщениях с действиями (✅ Опубликовать / ✏️ Edit / ❌ Reject), где callback_data привязывает действие к конкретному draft_ts. `reply_markup=persistent_menu()` передавать в каждом ответе.

### 4. Markdown → HTML для LLM-ответов
LLM генерит markdown; `parse_mode=Markdown` устарел, `MarkdownV2` требует escape всех `_*[]()~>#+-=|{}.!`, поэтому практичный режим — `HTML` + конвертер перед отправкой (MarkdownV2 тоже рабочий, но с экранированием; `Markdown` — легаси без вложенности, подчёркивания, зачёркивания, спойлера, цитат, custom_emoji и date_time):

```python
import html
import re

def md_to_html(text: str) -> str:
    text = html.escape(text, quote=False)   # &, <, > — иначе Bot API 400 «can't parse entities»
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text, flags=re.DOTALL)
    text = re.sub(r"__(.+?)__", r"<i>\1</i>", text, flags=re.DOTALL)
    text = re.sub(r"`([^`\n]+)`", r"<code>\1</code>", text)
    text = re.sub(r"~~(.+?)~~", r"<s>\1</s>", text, flags=re.DOTALL)
    return text
```

Без него юзер видит `**Темы**` буквальными звёздочками. Прогонять только при `parse_mode=HTML` — иначе двойная конверсия.

### 5. Windows Git bash: MSYS_NO_PATHCONV
При тесте slash-команд через `tg_client.py send @bot "/start"` из Git bash MSYS конвертирует `/start` → `C:/Program Files/Git/start` ДО запуска python — бот получает мусор:

```bash
MSYS_NO_PATHCONV=1 python tg_client.py send @bot "/start"
```

Альтернатива — звать Telethon из Python без bash-прослойки.

### 6. Telethon: discovery реальных каналов
Каналы/группы по ключевому слову ищутся через MTProto `SearchRequest` (contacts) — это реальные сущности, а не LLM-галлюцинации. Фильтр `chat.broadcast or chat.megagroup` ловит и каналы, и супергруппы.

### 7. FloodWait retry
`SearchRequest` и `iter_messages` под нагрузкой дают `FloodWaitError(seconds=N)`: до 20 с — sleep и retry, дольше — bail с человекочитаемой ошибкой. В system prompt агента: «Call discover_channels AT MOST 2 times per user message» — иначе LLM спамит 6 запросов за ход и flood-wait накапливается.

### 8. `iter_messages` универсален; virality учитывает оба сигнала
Отдельных веток для broadcast и megagroup нет — `iter_messages(entity)` работает одинаково. Но семантика метрик разная: у broadcast `msg.views` = охват; у megagroup `views = 0`, зато есть `msg.reactions`. Скоринг виральности:

```python
virality = views + 3 * reactions + 5 * forwards
```

### 9. Conversation memory с tool_calls
В `history.jsonl` писать не только user/assistant-реплики, но и **tool_calls трейс + tool-результаты** — без них следующий ход агента не помнит draft_ts/job_id, который вернул предыдущий tool. См. `multi-model-gateway` про orphan-tool-message filter — критично при кросс-провайдерном fallback.

### 10. Whitelist на бете
`data/whitelist.txt` с одним tg_user_id на строку, проверка перед dispatch; включение через env `WHITELIST_ON=1`.
## Bot API 10.1+ (raw HTTP без фреймворков — из `serejaris/telegram-skills@c1784f1`, MIT)

Покрывает всё, чего нет в устаревших PTB 21.6 / aiogram 3.24: **Rich Messages**, **стриминг ответов LLM (`sendMessageDraft`)**, **интерактивные HTML-виджеты (`sendWidget`)**, **опросы до 12 вариантов с описанием**, **Mini Apps (Ed25519 `initData` + UI)**, **платежи в Telegram Stars** и **стикер-паки**. Все скрипты в `scripts/bot-api-10/` без внешних зависимостей (stdlib Python 3).

| Задача | Скрипт (`scripts/bot-api-10/`) | Референс (`references/bot-api-10/`) |
|---|---|---|
| Rich Messages (таблицы, галереи, карты, коллапсы, inline-кнопки) | `rich_ui.py` | `tg-rich-messages.md`, `tg-rich-digest.md`, `tg-operator-cards.md` |
| Markdown → Rich Message JSON с медиа-биндингами | `md2rich.py` | `tg-markdown-to-rich.md` |
| Стриминг ответов LLM (`sendMessageDraft`, thinking, stop-кнопка) | `stream_demo.py` | `tg-rich-streaming.md` |
| Интерактивные HTML-виджеты (`sendWidget`) | `widget_tool.py` | `tg-widgets.md` |
| Mini App: верификация `initData` (HMAC + Ed25519) и UI | `init_data.py` | `tg-miniapp-launch-auth.md`, `tg-miniapp-ui.md` |
| Telegram Stars: инвойсы, pre-checkout, идемпотентный леджер | `stars_ledger.py` | `tg-stars-payments.md` |
| Опросы/квизы до 12 вариантов с описанием до 1024 симв. | — | `tg-polls.md` |
| Надёжный 429 / `retry_after` / webhook & polling ops | `retry_policy.py` | `tg-bot-ops.md`, `tg-capability-map.md`, `tg-classic-messages.md` |
| Стикер-паки из фото/видео (вырезка, валидация, сборка) | `sticker.py`, `cut.py`, `check_sticker.py` | `tg-sticker-pack.md`, `tg-reply-rewrite.md` |
