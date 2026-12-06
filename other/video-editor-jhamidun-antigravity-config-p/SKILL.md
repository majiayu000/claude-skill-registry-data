---
name: video-editor
description: "Видеомонтаж FFmpeg+Python и приёмка файла: тишина, субтитры, рефрейм 9:16, цветокор, плёнка, эфир в монтаж, ремонт звука/ADR. Триггеры: «вырежи паузы», «смонтируй вебинар», «подмени реплику», «проверь р..."
type: actionable
metadata: {origin: "local FFmpeg+Python video toolkit"}
---

# Video Editor (Local FFmpeg + Python)

## Когда использовать

- **Локальный монтаж и правка своего видео-футажа через FFmpeg + Python**: вырезать тишину/паузы, смонтировать вебинар по тексту, сделать рефрейм 9:16, цветокор/LUT, подменить реплику (ADR), наложить субтитры и прогнать финальный QA-гейт рендера (`delivery_qa`).
- Триггеры: «вырежи паузы», «смонтируй вебинар», «подмени реплику», «проверь рендер», «проверь субтитры», «склей видео».

CLI для видеомонтажа. Базовые операции — stdlib-only (`video_editor.py`). **Профессиональный монтаж** (динамическая нарезка, beat-sync, виральные субтитры, переходы, цветокор, авто-рефрейм, speed ramps, sound design, motion graphics) — набор скриптов в `scripts/`, индекс и правила ремесла в **`references/montage-toolkit.md`**.

## Professional montage toolkit (scripts/)

| Скрипт | Что | Deps |
|---|---|---|
| `silence_cut.py` | вырезать тишину/jump-cut (auto-editor / ffmpeg) | auto-editor |
| `beat_sync_edit.py` | нарезка под биты музыки + xfade + loudnorm | librosa |
| `karaoke_captions.py` | виральные word-by-word субтитры (WhisperX→ASS) | whisperx+torch |
| `transitions.py` | 44 xfade + flash/glitch/whip | ffmpeg |
| `color_grade.py` | LUT (Kodak 2383) / teal-orange / film look | ffmpeg + bundled LUT |
| `film_look.py` | плёночный вид: halation, bloom, зерно, gate weave, пресеты (`references/film-look.md`) | ffmpeg |
| `reframe_9x16.py` | авто-рефрейм 16:9→9:16 (center/yolo/saliency) | ffmpeg / ultralytics |
| `speed_ramp.py` | слоумо/ускорение + motion blur + true-slowmo | ffmpeg |
| `scene_detect.py` | детекция сцен/шотов + split | scenedetect |
| `sfx.py` | Freesound SFX + place + sidechain ducking | ffmpeg (+API key) |
| `add_captions.py` | captacity-субтитры (требует moviepy<2, отд. venv) | captacity |
| `transitions_pro.py` | 8 переходов, которых во встроенном наборе НЕТ | ffmpeg |
| `music_map.py` | карта трека: темп, такты, секции, дропы → сетка склеек | librosa |
| `font_catalog.py` | каталог шрифтов + подбор под роль в кадре | fontTools |
| `fetch_fonts.py` | докачать свободные шрифты с кириллицей | fontTools |
| `ui_sfx.py` | звуки интерфейса синтезом, без сэмплов (`list` / `one` / `track`) | stdlib |
| `../video-generation/scripts/motion_graphics.py` | like-counter/progress/countdown/lower-third/pop | ffmpeg+PIL |

> `karaoke_captions.py` авто-ужимает кегль на строку (`fit_size`) — длинные RU-слова больше НЕ вылезают за экран.

### Выбор субтитров и word-level таймингов — КАНОН кластера (решай здесь)

Правило жило в трёх навыках сразу и расходилось; теперь развилка одна, у остальных — ссылка сюда.
Первый вопрос не «каким инструментом», а **нужен ли пословный тайминг вообще**: он нужен, только
когда что-то должно попасть В СЛОВО (караоке-подсветка, поп-ап карточка, кат на фразе). Сопровождающим
титрам хватает сегментного SRT, а пословный проход стоит модели, времени и лишней сверки.
Тексту любого ASR при этом не верить: и Whisper, и Deepgram ошибаются правдоподобно — вычитывать.

| Задача | Инструмент |
|---|---|
| Титры просто сопровождают речь (talking-head, 3 слова в чанке, TikTok-пейсинг) | `video-montage/scripts/gen_subs.py` (SRT → ASS) |
| Караоке-подсветка слово за словом, RU, локально и бесплатно | `scripts/karaoke_captions.py` (WhisperX → ASS) |
| Карточка/оверлей должны всплыть на конкретном слове (не сабы) | `whisper --word_timestamps True` + выравнивание СВОЕГО текста, `video-montage` §8 |
| Нужна дословность: повторы, дубли, аудит сказанного | Deepgram nova-3 (`scripts/talking-head/deepgram_transcribe.py`) — Whisper схлопывает повторы |
| Облачные шаблонные сабы + зумы, есть `SUBMAGIC_API_KEY` | skill `submagic` (RU — только после чистки скрипта, см. там) |
| Длинный эфир с караоке в Remotion (часы речи, правки с доказательством) | Deepgram nova-3 в 2 прохода + `tighten()` концов слов: `scripts/webinar/transcript/` (`references/webinar-montage.md` S3) |

### transitions_pro.py — то, чего ffmpeg не умеет сам

`zoom-punch` (удар зумом, скорости совпадают на склейке) · `shake-cut` (толчок камеры с
затуханием) · `light-leak` (смена прячется в пересвете) · `film-burn` (прожиг плёнки) ·
`blur-dissolve` (подмена в мути) · `rgb-slide` (разъезд каналов) · `luma-wipe` (вытеснение
по яркости) · `speed-ramp-cut` (разгон в склейку, торможение из неё).

```bash
python scripts/transitions_pro.py a.mp4 b.mp4 -o out.mp4 --effect zoom-punch --dur 0.2
python scripts/transitions_pro.py --list
```

Пропорции: короткий удар 0,15–0,25 с читается как акцент, длинный 0,6–1,0 с — как смена
главы. Между ними пусто: 0,4 с выглядит ошибкой темпа.

**Грабля ffmpeg.** Часть параметров (`gblur sigma`, `rgbashift rh/bh`, `colorlevels`)
выражения со временем НЕ принимает — падает на «Error applying option». Но в справке
(`ffmpeg -h filter=gblur`) у них стоит флаг `T` = параметром можно управлять командами.
Решение — расписание через `sendcmd`, **интервалы разделяются `;`**, запятая разделяет
команды внутри одного интервала (с запятой всё склеивается и время уезжает в имя цели).

### music_map.py — монтаж следует за музыкой, а не за метрономом

`beat_sync_edit.py` режет по битам равномерно: на вступлении столько же склеек, сколько
на кульминации. `music_map.py` разбирает трек на секции (вступление / нарастание / пик /
дроп / брейк / финал) и назначает каждой свою плотность склеек и класс перехода.

```bash
python scripts/music_map.py track.mp3 -o map.json --plot map.png
python scripts/music_map.py track.mp3 --cuts          # только моменты склеек
```

Сильную долю берём не счётом, а по силе онсетов (madmom под свежий Python не ставится).
Референсный и рабочий трек разбираются одинаково — чужую структуру можно снять и
приложить к своему материалу.

### Шрифты: 464 начертания, 264 с кириллицей

Название шрифта не говорит, есть ли в нём кириллица, — половина модных гротесков даёт
пустые квадраты. `font_catalog.py` проверяет по таблице символов, вес берёт из метрик, а
моноширинность — сравнением ширин глифов.

```bash
python scripts/font_catalog.py scan                    # пересобрать каталог
python scripts/font_catalog.py stats
python scripts/font_catalog.py pick caption --cyrillic # путь к файлу для ffmpeg
python scripts/fetch_fonts.py                          # докачать 70 семейств OFL
```

Роли: `display` (слово на весь экран) · `caption` (субтитры) · `body` · `numeric`
(моно, чтобы счётчик не дёргался) · `accent` (засечки для цитаты).

## Универсальный QA и ремонт звука (`media.py` · `audio_repair.py`)

Для ЛЮБОГО готового файла, без `job.json` (в отличие от `scripts/webinar/qa/*`). Общие правила: пути абсолютные, результат только в НОВУЮ папку вне `~/.claude` и вне папки исходника, существующее не перезаписывается, на каждый запуск JSON-квитанция с sha256. Ни сети, ни ключей, ни случайной музыки.

| Команда | Что делает |
|---|---|
| `media.py probe` · `qa` · `contact` · `cut` · `mux` | ffprobe+sha256 · полный декод (кадры, LUFS/true-peak, подсказки black/freeze; гейты `--expected-duration/-frames`) · контактный лист по ВСЕЙ длительности с таймкодами и последним кадром · точный рез с перекодированием · замена звука с доказательством, что пакеты видео и тайминг не тронуты |
| `audio_repair.py patch` | ADR: окно `[start,end]` заменяется куском ТОЧНО той же длины; всё вне окна бит-в-бит (до AAC), видео копируется |
| `audio_repair.py duck-score` | музыка приглушается только в окнах реплик, сухая дорожка не меняется |
| `audio_repair.py loop-bed` · `correlate-bed` | комнатный тон кольцом с кроссфейдом · поиск повторяющегося «ложа» корреляцией (выход 1 = дубль) |

```bash
python -B ~/.gemini/config/skills/video-editor/scripts/media.py qa "./job/final.mp4" --output-root "./job/qa-v1"
python -B ~/.gemini/config/skills/video-editor/scripts/media.py contact "./job/final.mp4" --samples 24 --cols 4 --output-root "./job/sheet-v1"
```

> **Русская озвучка (ElevenLabs v4):** перед финальной сборкой прогоняй двухконтурный audio QA — (1) `./video-jobs/story-talk/tools/stress_audit.py` + (2) прямое прослушивание компактного 48k mono MP3 (`22050 Hz`, `< 500 КБ` в `scratch/`) через `read_file` (см. `elevenlabs/references/v4-russian-stress-and-tempo.md`).

PASS = только пройденные технические проверки. Лица, произношение, липсинк, эмоция — отдельный просмотр и прослушивание всего файла; контактный лист просмотра не заменяет. `talking-head/qa_contact_sheet.py` берёт лишь первые C×R кадров — для длинного ролика берите `media.py contact`. Спеки, пределы и разборы — `references/audio-repair.md`; тесты — `tests/` и `scripts/test_media.py`.

## Приёмка и выдача (`scripts/delivery_qa/`)

Файл проверяют скриптами до выкладки. Каждый печатает один JSON-вердикт (`pass` / `fail` / `needs_review`) и возвращает код 0 / 1 / 2; код 3 — проверка не состоялась. Запускай с `--help` первым, команды — на файле ПОСЛЕ последнего mux или перекодирования, из корня навыка:
1. `python scripts/delivery_qa/validate_render.py FINAL.mp4 --decode [--profile templates/delivery_qa/render-profiles.json --profile-name … --strict-profile]`
2. `python scripts/delivery_qa/audio_loudness_report.py FINAL.mp4 --profile templates/delivery_qa/loudness-profiles.json --profile-name reel-house` (или `webinar-house`, `story-v3-house`)
3. `python scripts/delivery_qa/check_subtitles.py subs.srt --media FINAL.mp4` — пороги только из профиля с источником; пустой профиль строгий режим не проходит.
4. `python ../video-montage/scripts/review_cut.py FINAL.mp4 -o review/` — печатает вердикт шагов 1-2, затем контактный лист и замеры звука.

`needs_review` — не «ок»: нужен ответ человека (чаще всего у профиля нет допуска). Порядок, инвентарь гейтов и профили → `references/qa-delivery.md` (читай перед выдачей); права, согласия, раскрытие ИИ-контента → `references/rights-and-publication.md` (читай перед публикацией и перед реальными лицами, голосом, музыкой). Самопроверка скриптов после любой правки: `python scripts/delivery_qa/selftest.py`.

## Запись эфира → длинный монтаж (вебинар Zoom/стрим + диктофон)

Полный конвейер, которым смонтирован двухчасовой эфир (2 записи Zoom 4K + диктофон, чат с опросами, дека с роликами →
~2 ч, 185 тыс. кадров): выравнивание по диктофону, расшифровка с правками, разметка Gemini, чат в порядке прихода,
чистые слайды с четырьмя обработками (живой скетч / пометки / дудлы вокруг / чистый с дрейфом), композиция Remotion
`Program` на весь кадр по EDL, рендер кусками несколькими воркерами, сведение звука, контроль и выдача. Планка —
«упрощение не нужно»: скорость добирается воркерами и клипами, не отказом от анимаций.

| Что | Где |
|---|---|
| пайплайн S0–S14, команды, конфиг, архитектура E/D, замеры | **`references/webinar-montage.md`** |
| гочи «симптом → причина → лечение» (≈70, с номерами G-…) | `references/webinar-gotchas.md` |
| тексты, PDF саммари/транскрипта, обложка, публикация | `references/webinar-deliverables.md` |
| код по стадиям (`--job job.json`) | `scripts/webinar/{sources,align,transcript,vision,chat,slides,edl,render,audio,qa,deliver}/` |
| Remotion-проект Program, стиль, токены | `templates/remotion-program/` |
| конфиги джобы и сборщика EDL | `templates/job.example.json`, `templates/edl_config.example.json` |
| шаблоны PDF-материалов и обложки | `templates/pdf-materials/`, `templates/cover/` |

Смежное: сторис из хайлайтов эфира — навык `sketch-course-video`; PDF деки с кликабельными роликами — `manus-slides`;
API Remotion — плагин remotion.

## Talking-head + AI b-roll reel (блогер = основа, AI поверх)

Рилс из снятого видео блогера + AI-врезки ПОВЕРХ (не full-AI). Полный 8-шаговый пайплайн +
правила (звук ИЗ видео, Gemini ОТБИРАЕТ дубли, **верификация Deepgram а не Whisper**) →
**`references/talking-head-broll-reel.md`**. Скрипты-шаблоны в `scripts/talking-head/`:

| Скрипт | Что |
|---|---|
| `gemini_select_takes.py` | Gemini выбирает лучший чистый дубль под каждую строку скрипта |
| `build_from_selection.py` | нарезка чистой основы + snap границ к тишине (видео+звук вместе) |
| `deepgram_transcribe.py` | Deepgram Nova-3 word-тайминги (НЕ схлопывает повторы; чанки 30с) |
| `verbatim_audit.py` / `gemini_verbatim.py` | дословный аудит — ловит дубли, что ASR прячет |
| `trim_glitches.py` | хирургический рез найденных дублей/фрагментов (+ afade на стыках) |
| `gemini_plan.py` | пошаговый монтаж-план (face vs broll сегменты по смыслу) |
| `author_from_plan.py` | раскладка клипов по плану (fx/переходы/SFX) |
| `assemble_overlay.py` | основа + b-roll поверх окнами + микс + грейд + концовка |
| `qa_contact_sheet.py` · `grade_preview.py` · `audio_balance_check.py` | QA: контактка / варианты грейда / баланс музыка-голос — проверять каждую итерацию |

> **Ревизии клиента:** cheat-sheet «жалоба → крутилка» в `references/talking-head-broll-reel.md` («светлая»→grade 0.72; «музыка громко»→music_gain 0.15+duck ratio 7; «эффекты громко»→sfx ×0.2). **Двигай заметно (×2 / 25-30%) — клиент чувствует слабее цифр.**

> **Граница с `video-montage`: транскрипт-driven монтаж есть в ОБОИХ, и это не дубль.**
> Здесь — футаж **по скрипту**: строки известны заранее, блогер переснял каждую по N раз.
> Вопрос не «что оставить», а «какой из дублей ОДНОЙ строки чистый» (`gemini_select_takes`)
> плюс вычистить оговорки и повторы, которые ASR схлопывает (`verbatim_audit` → `trim_glitches`),
> и положить AI-b-roll поверх окнами.
> В `video-montage` (`pack_transcript` + `edl_render`) — футаж **без скрипта**: интервью,
> разговор, несколько спикеров; никто заранее не знает, что прозвучало, поэтому решения «какие
> смысловые куски взять» ложатся в `edl.json` планом с цитатой на каждый рез.
> Кирпичи совпадают (Deepgram nova-3 word-level → рез со snap к границам слов → lossless concat),
> но решения на входе разные, и слить их в один скрипт значит потерять по артефакту с каждой
> стороны: по скрипту пропадёт привязка резов к строкам, без скрипта — читаемый план-с-цитатами.

Полный гайд + готовые пайплайны + правила ремесла → **`references/montage-toolkit.md`**.
Ландшафт инструментов и ВСЕ рецепты → `references/montage-research-report.md`.
Разбор референс-рилса (соц-UI оверлеи) → `references/reel-teardown-example.md`.
Соц-UI оверлеи (Remotion) + цвет + motion graphics → скилл `video-generation` references.

> **2 критичные гочи (заработаны боем):** `zoompan d=N` ЗАМОРАЖИВАЕТ видео в фото → для зума на видео `d=1`; субтитры вылезали за экран → динамический кегль. Детали в montage-toolkit.md.

> Windows: ffmpeg-фильтры с путями → экранируй двоеточие (`C\:/...`); запускай через **PowerShell** (Git Bash калечит пути). См. `video-generation/references/windows.md`.

---

# Базовые операции (`video_editor.py`, stdlib-only)

`python ~/.claude/skills/video-editor/video_editor.py <команда> --help` — параметры каждой команды смотри там, а не здесь. Команды:
`concat` (склейка; `--transition none` = `-c copy`, `fade` перекодирует и при сбое сам падает на простой concat; `--music`) · `process` (яркость, контраст, насыщенность + музыка) · `trim` (`--start`/`--end`) · `probe` · `music-pool` (mp3/wav/ogg/m4a из `music/` рядом со скриптом, последние 5 не повторяются) · `ken-burns IMAGE [--duration 5] [--effect zoom_in|pan_right|zoom_out]` (статичная картинка → видео с движением камеры) · `ducking VIDEO (--timestamps regions.json | --whisper) [--speech-vol 0.12] [--gap-vol 0.25] [--buffer 0.3]` (музыка тише под речью; `--whisper` требует faster-whisper) · `thumbnail IMAGE --text "…" [--font-size 60]` (PNG-обложка с текстом).
Зависимости: FFmpeg и Python stdlib. Звуки интерфейса без сэмплов: `scripts/ui_sfx.py` (`list` · `one` · `track --events 0.0,0.62 --duration 20 -o sfx.wav`).

