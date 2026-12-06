---
name: "video-generation"
description: "AI-видео хаб: Veo, Seedance 2.5, Runway, Kling; журнал. Триггеры: «сгенерь видео», «оживи картинку». НЕ монтаж→video-editor; промо→video-shotcraft"
full_description: "AI-видео хаб: Veo, Seedance 2.5, Runway, Kling; журнал фильма (паспорта героев, бюджет, квитанции). Триггеры: «сгенерь видео», «оживи картинку», «виральность», «паспорт героя». НЕ: монтаж→video-editor; промо→video-shotcraft; картинки gpt-image-2.5→openai-dalle"
---


# Video Generation — единый хаб для AI-видео

## КУДА ИДТИ: маршрут по всему видео-кластеру (читать ПЕРВЫМ)

На «сделай ролик» претендуют несколько входов, и они делают РАЗНОЕ. Выбор идёт по одному
вопросу: **откуда берётся картинка** — её рисует модель, она уже снята, её рисует браузер.
Ошибка выбора стоит не промаха в стиле, а всего пайплайна: конвейер ролями и turnkey-run.py
не совместимы по артефактам, переиграть на середине нельзя.

| Что просят | Куда идти |
|---|---|
| «сгенерь видео / оживи картинку / сцена по описанию» — кадры рисует ИИ (Veo, Seedance 2.5, Runway, Kling) | **этот навык**, ниже по тексту |
| «замени героя / лицо / объект / фон в ГОТОВОМ ролике по фото», «скопируй тренд со своим героем», «ремейк как @VeoSeeBot / Higgsfield Genjutsu» — исходный ролик есть, текст писать не нужно | [`video-remake`](../video-remake/SKILL.md): `detect` → `characters_sheet.png` (слоты `char_N`) → `remake --swap char_N=фото`; движки `ffmpeg-preview` ($0) / `seedance` / `veo` / `comfy` (Wan2.1-VACE) |
| «нужна раскадровка на 6–18 шотов (30–90 с), чтобы клипы Veo 3.1 / Seedance 2.5 выглядели как один фильм, а не 6 разных видео» | [`scripts/storyboard_generator.py`](scripts/storyboard_generator.py) + [`references/multi-shot-storyboard-canon.md`](references/multi-shot-storyboard-canon.md) (глобальный `Shared Visual Theme` + промпты по 40–80 слов + вынос кириллицы в пост-продакшн) |
| «ведём многошотовый фильм / микродраму»: паспорта героев и голосов, контракт шота, бюджет по пулам, квитанции генераций, возобновление после обрыва — это УЧЁТ, не генерация (кадры рисует этот хаб) | `scripts/production.py` + `references/production-ledger.md` |
| «вырежи паузы / склей / наложи субтитры / цветокор / сделай вертикалку» — футаж УЖЕ снят | `video-editor` |
| «собери рилс с нуля» 9:16 — бриф → сценарий → музыка → раскадровка → монтаж → приёмка, стадиями | `video-montage` (конвейер `video-montage/workflows/reel-factory.json`; промпты стадий — `video-factory-pipeline`) |
| «промо продукта / видео из лендинга / шоурил» — кадры рисует браузер, Remotion + рецепты кадров | `video-shotcraft` |
| «выгрузи эту HTML-анимацию в MP4/GIF» — покадровый рендер готовой страницы | `video-export` |
| «мультик кодом / рисованный или глянцевый 3D-мультик с героем и голосом» — кадры рисует свой JS-движок (canvas, Three.js), рендер свой покадровый | `code-cartoon` |
| «нарежь шортсы из вебинара / шорт с владелец» — SRT → HeyGen Avatar V → SubMagic → канал | `shorts-pipeline-creator` |
| «сделай полный ролик про X и выложи на YouTube» — тренд → сценарий → аватар → b-roll → загрузка | Agent `video-factory` |
| «сгенерь кейфрейм gpt-image-2.5 / отредактируй кадр по референсам / транскрипция / TTS у OpenAI» — нужна картинка или звук, не клип | `openai-dalle` |
| «проверь готовый ролик: рендер, громкость, субтитры, права» — файл уже есть, нужен гейт перед выкладкой | `video-editor` → `video-editor/references/qa-delivery.md` |

⚠️ **Sora 2 больше нет:** OpenAI выключил `sora-2*` и `/v1/videos` 24.09.2026, замены нет; `openai-dalle` теперь только картинки (`gpt-image-2.5`) и звук. Ветка Sora в `direct_video.py` и §8 `references/veo-direct.md` мертвы: `sora_gate()` отказывает явно; прежняя граница с `openai-dalle` — `references/provider-status.md`.

⚠️ **Имя `video-factory` носят ДВЕ вещи:** Agent `video-factory` (+ `/video-factory`) — конвейер тренд → YouTube с аватаром HeyGen; конвейер ролями из `video-montage` теперь `video-montage/workflows/reel-factory.json`. Промпты стадий обоих — Skill `video-factory-pipeline` (`video-factory-pipeline/references/stage-1-brief.md` … `stage-8-qc.md`, `youtube-pipeline.md`; агентов `vf-*` больше нет).

---

## Когда использовать

Любая фраза про видео (ролик, шортс, reels, буктрейлер, image-to-video, Veo / Seedance / Runway / Kling, 9:16 / 21:9) — сюда, кроме: чистый TTS → `elevenlabs`; чистая картинка → `nano-banana-pro` / `image-generation`; удалить объект из готового видео → `void-video`; заменить героя, объект или фон в готовом видео по фото без промпта (ремейк тренда) → `video-remake`; скачать чужое видео → `video-downloader`; остальные соседи — в таблице выше.

## ROUTING-MAP — какую часть хаба грузить (читай только нужную ветку, остальное lazy)

> **ПРИНЦИП ЭКОНОМИИ (главный):** генерируем МАКСимально через СВОИ прямые API / подписки / скиллы (дёшево или $0),
> а bundled `hf.exe` (кредиты Higgsfield) дёргаем ТОЛЬКО для того, что напрямую невозможно (HF-эксклюзивы).
> `engines/higgsfield/scripts/router.py`: `route(jst)` → direct где можно, hf.exe только для 🔴.

1. **Прямая генерация (DEFAULT)** — Veo (`GOOGLE_API_KEY`) · Seedance 2.5 + Kling (Runway; ⚠️ **не $0**) · HeyGen Avatar · keyframes (Nano/GPT-Image) · аудио (ElevenLabs/Lyria/Suno) · монтаж (ffmpeg) → этот SKILL.md + `references/*`.
2. **Структурный флоу Higgsfield** (cinematic-5, motion-design, UGC/unboxing/tutorial/try-on, TV-ad, podcast, cartoon): промпт строит `engines/higgsfield/ENGINE.md` режим (A), генерируют СВОИ провайдеры через `router.py` (НЕ hf).
3. **HF-эксклюзив** (Soul Cast/Location/ID, Marketing Studio/DTC, Virality Predictor, Cinema Studio, ai_stylist, reframe, draw_to_video) — единственное, что тратит hf.exe: `ENGINE.md` режим (B). Перед первым вызовом (из `engines/higgsfield`) `./bin/hf.exe account status`; при «Not authenticated» — `./bin/hf.exe auth login` (Clerk device-flow в браузере; `HIGGSFIELD_ACCESS_TOKEN` из окружения бинарь не читает).

**Кого звать сегодня** (даты и причины — `references/provider-status.md`; читай при выборе провайдера и когда Runway/hf.exe отказывают): Veo (`GOOGLE_API_KEY`) — единственная ветка, живая без ручных действий, дефолт. Runway/Seedance — только после `runway_client.py token-status`, затем `profile` с ПЛАТНЫМ планом: валидный токен ≠ доступная генерация, free plan отказывает. hf.exe — после ручного `auth login`, фолбэком на автомате не является.

## TURNKEY — одна команда под ключ (`scripts/run.py`)

Бриф → весь пайплайн сам (intake → flow → промпт → route DIRECT-first → fan-out keyframes+clips → аудио → ffmpeg → экспорт под платформу) с **approval-гейтом** перед дорогой стадией клипов.

```bash
# DRY-RUN по умолчанию: строит ПЛАН (out/plan.json), ничего не тратит
python scripts/run.py --flow cinematic --story "сюжет" --aspect 21:9 --platform youtube --duration 24
python scripts/run.py --brief brief.json            # полный бриф
# ЗАПУСК ПЛАТНЫЙ, сперва references/gotchas.md (keyframes → GATE → clips → audio → assemble; --yes снимает гейт)
python scripts/run.py --brief brief.json --execute
```
Бриф (JSON): `{flow, brief, aspect, platform, duration, palette[], voiceover_text, voice, music_prompt, scenes[], out_dir}`; flow ∈ cinematic / highMD / productMD / typographyMD / infographicMD / classicMD / simple. Для сложного и творческого оркеструй фазы сам по ROUTING-MAP.

⚠️ **Ловушка имени в плане (деньги за кадр).** `Keyframes : DIRECT via google-genai (nano_banana_2)` в `plan.json` и выводе `run.py` — это Nano Banana **Pro** (дорого), а не дешёвая NB2: алиасы `router.py` не совпадают с каноном `config/models.md` (`nano_banana_2` = Pro, `nano_banana_flash` = «Nano Banana 2», дефолт канона, дёшево; ID — там же). Сверяйся с этой парой, а не с именем.

## Provider selection — decision tree

| Задача | Провайдер | Почему |
|---|---|---|
| Default «просто оживи» | **Seedance 2.5** (Runway), если токен и план проверены; иначе **Veo** | Лучший motion i2v; на free недоступен |
| Кириллица на кадре | **никакая модель** — оверлеем на монтаже (PIL/drawtext; рецепт — battle-notes в `references/workflow-templates.md`) | Veo корёжит кириллицу |
| Cinematic 21:9 trailer, native аудио | **Veo 3.1 Full** | Native audio, лучшая raw composition |
| Быстрый короткий motion для соцсетей (4/6/8 с) | **Veo 3.1 Fast** | Дешевле Full, для шортсов хватает |
| Image-to-video с lock'ом face/glyph | **Seedance + end_frame=first_frame** | Интерполяция между identical-кадрами |
| Talking head владелец | **HeyGen Avatar V** (`heygen` skill) | Готовые avatar_id + voice_id |
| B-roll из картинки без AI | **Ken Burns zoompan** (ffmpeg) | Бесплатно, мгновенно |
| Multi-shot cinematic narrative | **Seedance 2.5 i2v + Nano Banana Pro keyframes** | Lock персонажей через reference (1-2 лица); сцены ИЗ ОДНОЙ генерации |
| 3–4 РЕАЛЬНЫХ лица в кадре | **GPT-Image-2.5 multi-ref → Seedance** | Nano плывёт на 3-4; GPT `/v1/images/edits` — до 16 референсов (`references/keyframes-multiface.md`) |
| Брендкит / UI-only без API | **Playwright MCP browser fallback** | `references/runway-seedance.md` §8 |

Цены и ID моделей — только `config/models.md` (Veo — ещё `references/veo-direct.md` §10, HeyGen — skill `heygen`). Бесплатны лишь PIL/drawtext и Ken Burns.

Конфликт keyframing'а решён явно: **Veo** интерполирует motion → нужны РАЗНЫЕ first/end frame. **Seedance** мутирует мелкие детали → `end_frame=first_frame` LOCK (anti-mutation для tattoos/глифов/лиц); приём снят на **2.0**, в 2.5 кадры задаёт режим **Keyframe**, работает ли там трюк с ОДИНАКОВЫМИ кадрами — **не проверено**.

**Seedance 2.5 против 2.0** (режимы Reference / Keyframe / Edit / Extend, лимиты референсов, ставки, ловушки Edit/Extend) — `references/runway-seedance.md`, раздел «Seedance 2.5 против 2.0» в конце файла; читай ПЕРЕД первым вызовом 2.5. `seedance_2_5` — не официальный API-идентификатор: версию определяет `runway_client.py` через `/v1/profile/features`.

## Auth & credentials

Ключи — `~/.claude/.credentials.master.env`; таблица переменных и сроков — `references/provider-status.md`, «Ключи и сроки токенов» (читай, когда вызов падает на авторизации). Правила на всю работу: `GEMINI_API_KEY` конфликтует с `GOOGLE_API_KEY` — `os.environ.pop('GEMINI_API_KEY', None)` ПЕРЕД `import genai`; `RUNWAY_JWT` живёт 30 дней, обновление только руками (#12).

Проверка JWT — **два шага, порядок важен** (free plan отказывает даже с валидным токеном):

```bash
# 1) срок токена офлайн, без сети и без 401 в логах:
python ~/.gemini/config/skills/video-generation/scripts/runway_client.py token-status
# 2) живой профиль И ПЛАН:
python ~/.gemini/config/skills/video-generation/scripts/runway_client.py profile
```

## Pipeline overview — 6 фаз

```
1. Intake          → бриф, длительность, аспект, платформа, бюджет, голос
2. Storyboard      → текстовый сценарий по shot'ам, длительность каждого
3. Visual style    → lock film vocabulary (`references/pipeline-phases.md`, Phase 3), generate keyframes
4. Clip planning   → выбор провайдера на каждый shot, prompts с motion+camera
5. Generation      → parallel fan-out (Veo×3 / Seedance batch / TTS / Music)
6. Assembly        → ffmpeg concat+xfade, amix+ducking, loudnorm, compression tier; перед выдачей — video-editor/references/qa-delivery.md
```

Эталон 77 с 9:16: keyframes 45–60 с (Nano Banana Pro, до 4 параллельно), генерация параллельно ~120 с (Veo ×3 + голос + музыка), сборка 30–50 с (concat -c copy ×65 realtime + финальный loudnorm), всего ~4 минуты. Детали фаз 3–5b — `references/pipeline-phases.md`, открывай на нужной фазе.

## Known gotchas

**Читай `references/gotchas.md` ПЕРЕД первым платным вызовом любого провайдера** (41 пункт). Здесь только то, что стоит денег или необратимо:

| # | Gotcha | Provider | Где детали |
|---|---|---|---|
| 12 | Runway JWT 30-day TTL, day 31 = 401 | Runway | `references/runway-seedance.md` |
| 17 | Unlimited subscription credits ≠ API billing pool | Runway | `references/runway-seedance.md` |
| 34 | Runway кредит списывается при ОТПРАВКЕ, не скачивании; стоп раннера не «жжёт кадры»; SUCCEEDED добирается по task_id | Runway | `references/runway-seedance.md` §12 |
| 35 | НЕ останавливать чужую идущую генерацию без спроса (user-trust); НЕ resubmit на client-timeout (THROTTLED≠failed) | Runway | `references/runway-seedance.md` §12 |

## Reference files (lazy-loaded)

- `references/gotchas.md` — ПЕРЕД первым платным вызовом и при странной ошибке провайдера
- `references/provider-status.md` — выбор провайдера «на сегодня»: статус Runway/Higgsfield, ключи и сроки токенов, история veo-3.1-generate-preview
- `references/pipeline-phases.md` — фазы 3–5b: стиль, кейфреймы, генерация по провайдерам, апрув, аудио, FFmpeg
- `references/runway-seedance.md` — любой вызов Runway/Seedance: JWT API, промпты, 2.5 против 2.0, UI-фолбэк
- `references/veo-direct.md` — любой вызов Veo; §10 цены, §8 (veo-3.1-generate-preview) мёртв
- `references/audio.md` — музыка и озвучка: Lyria 2, ElevenLabs, Suno climax-cut, RU-ударения
- `references/keyframes-multiface.md` — несколько РЕАЛЬНЫХ лиц в кадре
- [`references/multi-shot-storyboard-canon.md`](references/multi-shot-storyboard-canon.md) — многошотовая раскадровка (6–18 шотов, 15–90 с): фиксация 6 осей `Shared Visual Theme` (`color_palette`, `lighting_style`, `lens_character`, `film_stock`, `motion_language`, `character_anchors`) и генерация промптов 40–80 слов под **Veo 3.1** и **Seedance 2.5** через [`scripts/storyboard_generator.py`](scripts/storyboard_generator.py)
- `references/director-rules.md` — пишешь промпт под кадр: 7 слотов, anti-cliché, self-check раскадровки
- `references/assembly.md` — сборка финала: FFmpeg (amix, concat, xfade, loudnorm)
- `references/windows.md` — падает subprocess, кириллица в путях и drawtext, Yandex multipart
- `references/workflow-templates.md` — шаблон потока или таймлайн проекта; battle-notes в конце: перед выбором Veo ID, при фолбэке Runway→Veo (429≠401), для текста и чисел в хуке, для путей Git Bash в ffmpeg
- `references/case-studies.md` — дословные конфиги кейсов Terra, Amber, TechPred, Limansky
- `references/capability-map.md` — три уровня вызова (пайплайн / флоу / атом), флоу Higgsfield, соседние навыки
- `references/higgsfield-flows.md`, `engines/higgsfield/ENGINE.md` — ветки 2–3 ROUTING-MAP: выжимка техник / полный движок
- `references/i2v-cost-lipsync-notes.md` — стоимость i2v, липсинк, ограничения провайдеров
- `references/color-grading.md`, `references/remotion-overlays.md`, `references/motion-graphics.md` — цветокор, соц-UI оверлей или motion graphics поверх клипа
- `references/production-ledger.md` — читай, когда ведёшь многошотовый фильм: журнал производства (паспорта, контракт шота, бюджет, квитанции, возобновление) для `scripts/production.py`; опции: `native-image-receipts.md`, `voice-auditions.md`, `runway-ui-submission.md`; уроки кейсов — `video-montage/references/cinema-editing.md`

## Scripts

Полный состав `scripts/` — 17 файлов, все перечислены ниже. Запускай (`--help` первым), не читай.

`run.py` — turnkey · `direct_video.py` — генерация напрямую у первоисточника (`models` / `gen` / `frame` / `plan`), начинай с него · `runway_client.py` — `RunwayClient`, `token-status` · `runway_mcp.py` — MCP-обёртка (8 runway_* tools), гейт просроченного токена · `veo_runner.py` / `veo_image_to_video.py` — Veo t2v / i2v · `nano_banana_keyframes.py` — батч keyframes · `broll_runner.py` — B-roll пачкой · `elevenlabs_voiceover.py` / `elevenlabs_music.py` / `lyria_music.py` — озвучка, музыка · `captions_ass.py` — субтитры ASS · `motion_graphics.py` · `ffmpeg_assemble.py` — финальная сборка · `climax_cut.py` — climax-aware нарезка длинного аудио (Suno/Lyria) под короткий ролик · `extract_chat_session.py` — знания из прошлых JSONL-сессий · `production.py` — офлайн-журнал производства (`init`/`validate`/`compile`/`record`/`resume`): ничего не генерирует, без сети и ключей; считает бюджет по пулам, сверку «таймаут ≠ провал» и план запросов; тесты — `tests/` (`python -B -m unittest discover -s tests`).
