---
name: "rea-video"
description: "Декомпилятор и реверс видео/рилсов по кадрам и стемам (rea-video, ~/tools/rea-video). Триггеры: «rea-video», «декомпилятор рилсов»"
full_description: "Декомпилятор и реверс видео/рилсов по кадрам и стемам (rea-video, ~/tools/rea-video). Триггеры: «rea-video», «декомпилятор рилсов», «как сделан ролик»"
---


> `python "~/.gemini/antigravity-bridge/bin/agy-bridge.py" exec --keys GEMINI_API_KEY,GOOGLE_API_KEY,OPENAI_API_KEY -- python "~/.gemini/config/skills/rea-video/scripts/rea_run.py" <путь_или_URL> --vlm`

# rea-video — Технический декомпилятор и реверс-инжиниринг видео / Reels / Shorts

## Когда использовать

- **Реверс-анализ готового чужого ролика/рилса** (MP4 или ссылка) через `rea-video` (`~/tools/rea-video`): разложить видео на шоты, раскадровку, темп склеек, музыкальные/голосовые стемы и схему монтажа («как сделан этот ролик»).
- Триггеры: «rea-video», «декомпилятор рилсов», «разбери чужой рилс по кадрам», «как сделан этот ролик».

## Локальная проверка ремейка: SSIM / PSNR ($0)

После сборки сравни оригинал и результат локально; нужны только Python, `ffmpeg` и `ffprobe` в PATH.
Скрипт [scripts/reverse_video_ssim.py](scripts/reverse_video_ssim.py) не обращается к API и не устанавливает пакеты.
Копия скрипта также лежит в `~/.gemini/config/skills/rea-video/scripts/`.

```powershell
python "~/.gemini/config/skills/rea-video/scripts/reverse_video_ssim.py" --reference "ref.mp4" --candidate "cand.mp4" --out-dir "./video-jobs/ssim-check" --threshold 0.92 --fps 15
python "~/.gemini/config/skills/rea-video/scripts/reverse_video_ssim.py" --selftest
```

По умолчанию: каталог `./video-jobs/ssim-check`, порог `0.92`, выборка `15` кадров/с.
Оба потока начинаются с нуля и сравниваются в разрешении оригинала на общей частоте `--fps`;
для проверки каждого кадра укажи частоту оригинала. Кандидат масштабируется к оригиналу.
SSIM и PSNR пишут `ssim_stats.log`, `psnr_stats.log` и `ffmpeg_metrics.log`.
`ssim_report.json` содержит `ok` (расчёт завершён), `pass` (порог и длительность совпали),
`ssim_all`, `psnr_avg`, `threshold`, `ssim_timeline` по секундам, `worst_timestamps` и `iteration_hint`.
Бесконечный PSNR идентичных видео записывается строкой `"inf"`, чтобы JSON оставался стандартным.
Метрики считаются на общем интервале; несовпадение длительности больше одного кадра выборки
или исходного потока не даёт `pass`. Аудио не сравнивается.

`worst_frames_diff.jpg`: до шести строк в порядке `worst_timestamps` (от худшей SSIM);
слева оригинал, посередине кандидат, справа абсолютная RGB-разность, вычисленная до уменьшения.
Исправляй тайминг склеек, положение, шрифты, цвет и движение в этих местах, затем перерендери и повтори.
Коды выхода: `0` — прошёл порог, `1` — расчёт завершён ниже порога/с другой длительностью, `2` — ошибка.

`--selftest` создаёт два синтетических MP4 `testsrc2` длительностью 2 с в
`~/.gemini/antigravity-bridge/state/tmp/ssim-selftest`, сравнивает оригинал с собой и с изменённой версией,
проверяет SSIM > 0.99 у идентичных, снижение SSIM у изменённых и создание контактного листа.
Проверено: `identical_ssim=1.0`, `modified_ssim=0.871032`, `selftest=PASS`;
результат — `selftest_report.json`, подробные отчёты — в подпапках `identical/` и `modified/`.

Ты — реверс-инженер видеопродакшна. Пользователь даёт видеофайл или ссылку на ролик (Reels, TikTok, Shorts, YouTube, ТГ-кружок/видео), и твоя задача — доказательно разобрать по планам (шотам), **как именно сделан каждый кадр и звук**, и выдать исполнимый план сборки/ремейка.

## 1. На какие 6 вопросов отвечает разбор

1. **Как создана базовая картинка каждого плана (`10` классов)?**
   - `live_action` — живая съёмка на камеру/телефон (сенсорный шум $\sigma > 1$, временной шум $>0.8$, тряска рук, честные 60fps, метаданные устройства).
   - `ai_video` — AI-генерация (Veo 3.1, Seedance 2.5, Kling, Sora/Wan/Jimeng: 24→30 pulldown/дубли кадров, отсутствие сенсорного шума, морфинг пальцев/текста/краёв, «кипение» текстур, плавающая камера).
   - `avatar` — говорящий AI-аватар / липсинк по аудио (HeyGen, OmniHuman, Sync Lipsync: неподвижный корпус, работает только рот и лёгкий наклон головы).
   - `cg_3d` — честный 3D-рендер (Blender / C4D / Unreal: стабильная геометрия без морфинга, чистые шейдеры, точная физика ткани/волос).
   - `code_render` — программная 2D-анимация / моушн-графика / карточки (Remotion / HTML / AE-шаблоны: плоские плашки $>20\%$, палитра $<70$ цветов, пиксельно-замороженный фон при локальном движении элементов).
   - `screen_capture` — запись экрана или скролл интерфейса/сайта (мелкий UI-шрифт, курсор, скролл).
   - `still_motion` — статика с зумом/панорамированием (Ken Burns: гомография $>95\%$ inliers, остаток $<0.3\text{ px}$, без 24fps-паттерна).
   - `static_hold` — статичный кадр ($>85\%$ побайтово идентичных кадров).
   - `anim_2d` — 2D-анимация (покадровая/риг/анимация «на двойках» — определяется визуальной ревизией).
   - `stop_motion` — кукольная/предметная стоп-моушн анимация (реальный пластилин/бумага/фетр, постоянный свет, 12fps шаг — определяется визуальной ревизией).
   - Плюс **вторичная AI-обработка поверх живой съёмки (`ai_edits`)**: `face_swap`, `lip_sync`, `restyle`, `outfit_swap`, `bg_replace`, `object_edit`, `beautify` (см. [`references/taxonomy.md`](file:///~/.gemini/config/skills/rea-video/references/taxonomy.md)).
2. **Что наложено сверху (упаковка монтажа / `packaging`)?**
   - Построчные субтитры с таймкодами (экспорт в `.srt` и `.ass`), цвет, обводка, плашка, анимация появления и подсветка ключевых слов.
   - Заголовки, плашки глав, привязанные к объектам трекинг-лейблы, стикеры, эмодзи, GIF, картинка-в-картинке (`PiP`), и какие звуковые эффекты (`SFX`) привязаны к появлению текста/стикеров.
3. **Какие исходники — реальные пользовательские материалы (`real materials`), а какие — референсы?**
   - Встроенные реальные пиксели (живая съёмка, скриншоты, скринкасты, фото внутри моушн-шаблона) — для ремейка нужны исходники.
   - Товары, логотипы и персонажи внутри AI/3D-шотов — это **референс-картинки (`@image`)** для подачи в генератор (см. [`references/materials.md`](file:///~/.gemini/config/skills/rea-video/references/materials.md)).
4. **Как устроен звук (`stems` + `sound_sources`)?**
   - Автоматическое разделение микса через ONNX-модель `UVR-MDX-NET-Inst_HQ_3.onnx` (`~/models/rea-video/`) на 3 дорожки в `stems/`: `original.wav`, `vocals.wav` (чистый голос), `music.wav` (музыка + интершум).
   - Голос: живой человек или TTS/клон, тембр, список реплик с таймкодами.
   - Музыка: BPM, тональность (Krumhansl), структура секций, источник (AI-трек Suno/Udio или библиотечный трек) и попадают ли склейки в бит (`beat_synced_cuts`).
   - Звуковые эффекты (`SFX`): таймкод, тип (`whoosh`, `pop`, `ding`, `click`, `typing`, `impact`) и к какому событию в кадре привязаны (см. [`references/audio.md`](file:///~/.gemini/config/skills/rea-video/references/audio.md)).
5. **Если это живая съёмка — как снято, как выставлен свет и как покрашено (`aspects`)?**
   - Крупность, угол камеры, с рук или со штатива, число сцен и камер.
   - Схема света (из 12 типовых схем: фронтальный мягкий, рисующий + заполняющий, боковой, контровой, ночной практикал, low-key, high-key, цветной неон, предметка, улица солнце/пасмурно/контровой), контраст, жёсткость, температура и **готовый список оборудования для повторения**.
   - Цветокоррекция (натуральная, teal-orange, плёнка, Япония/air, ч/б, дарк) и ритм монтажа (джамп-каты по вдохам, punch-in зумы, перебивки).
6. **План ремейка под наш стек (`production_plan`)**:
   - Вместо абстрактного совета выдавай конкретный маршрут по нашим скиллам:
     - `ai_video` → навык `video-generation` (**Veo 3.1** `veo-3.1-generate-preview` или **Runway Seedance 2.5**, ключевые кадры через `gemini-3.1-flash-image-preview` / `gpt-image-2.5-sunburst`).
     - `code_render` → навыки `video-shotcraft`, `remotion-best-practices` или `code-cartoon` (сборка на **Remotion v4.0.506**).
     - `cg_3d` → навыки `blender-3d` (Blender 5.2 + MCP) или `threejs-vfx`.
     - `avatar` / `lip_sync` → навыки `heygen` или `course-factory` (`Sync Lipsync 2 Pro`).
     - `vocals` / `music` → навыки `elevenlabs` / `cosyvoice` (голос) и `suno` / `ace-step` (музыка по найденному BPM и тональности).

---

## 2. Стандартный рабочий процесс (Step-by-Step)

### Шаг 1. Запуск декомпиляции (`rea_run.py` или `rea-video decompose`)

Все рабочие папки и рендеры создавай на диске `D:` в `./video-jobs/rea-video/<slug>/` (диск `C:` не засорять!).

**Универсальный запуск (принимает локальный файл ИЛИ ссылку на Reels / TikTok / Shorts / YouTube):**
```powershell
python "~/.gemini/antigravity-bridge/bin/agy-bridge.py" exec --keys GEMINI_API_KEY,GOOGLE_API_KEY,OPENAI_API_KEY -- python "~/.gemini/config/skills/rea-video/scripts/rea_run.py" "<путь_к_видео_или_URL>" --out "./video-jobs/rea-video/<slug>" --vlm --lang en
```
*(Если нужно быстро прогнать чисто офлайн без VLM — убери `--vlm`; для японских субтитров добавь `--ocr-lang ja`).*

Что появляется в `./video-jobs/rea-video/<slug>/`:
- `breakdown.json` — полные измерения, классификация шотов, таймкоды, промпты и план производства;
- `report.html` и `report.md` — интерактивный HTML-отчёт с кадрами каждого шота и Markdown-версия;
- `storyboard.jpg` — общая раскадровка всех шотов;
- `audio.png` — визуальная шкала голоса, музыки, битов и точек склейки;
- `shots/shot_XXX.jpg` — контакт-листы (первый / средний / последний кадр каждого шота);
- `stems/original.wav`, `stems/vocals.wav`, `stems/music.wav` — разделённые дорожки звука;
- `packaging/` — вырезанные кандидаты в стикеры и файлы субтитров (`.srt` / `.ass`);
- `review_tasks.json` и `review_answers.json` — задания для визуальной верификации агентом.

### Шаг 2. Обязательная визуальная ревизия агентом (`review` → `read_file` → `apply-review`)

Как мультимодальный агент, ты **обязан** проверить кадры глазами (особенно на пережатых роликах из соцсетей, где компрессия стирает сенсорный шум):
1. Посмотри через `read_file` общую карту `storyboard.jpg` и `audio.png`.
2. Открой `review_tasks.json` и для всех шотов с `priority: "high"` (или где детерминированная оценка спорит с VLM / уверенность низкая) посмотри `shots/shot_XXX.jpg` через `read_file`.
   - Если нужно рассмотреть микродвижение или руки/текст плотнее:
     `rea-video tiles "<video.mp4>" --start 12.3 --end 13.5 --every 0.1 -o "./video-jobs/rea-video/<slug>/check_shot.jpg"`
3. Сверься с таблицей пар-двойников в [`references/taxonomy.md`](file:///~/.gemini/config/skills/rea-video/references/taxonomy.md) (живая съёмка vs AI-видео, 3D-мультик на AI vs честный Blender 3D, код-рендер vs скринкаст, Ken Burns vs плавный AI-пан).
4. При необходимости скорректируй `review_answers.json` и примени:
   ```powershell
   rea-video apply-review "./video-jobs/rea-video/<slug>" --by Antigravity --lang en
   rea-video summary "./video-jobs/rea-video/<slug>/breakdown.json"
   ```

### Шаг 3. Формат ответа пользователю (по-русски)

Отвечай на русском языке по структуре из [`references/output-template.md`](file:///~/.gemini/config/skills/rea-video/references/output-template.md):
1. **Вердикт одной строкой**: точная пропорция (например: *«62% AI-видео + 30% моушн-код (Remotion) + 8% реальный скринкаст; озвучка TTS + трек 110 BPM (D major), склейки под бит»*).
2. **Сюжет, персонажи и сцены**: сквозные герои/товары (`A`, `B`) и локации (`S1`), какие референс-картинки зафиксировать для консистентности.
3. **План ремейка (по производственным группам)**:
   - *Генеративные юниты (AI)*: какие шоты объединить в один промпт, какая модель (`Veo 3.1` / `Seedance 2.5`), готовые промпты (`image_prompt` для первого кадра + `video_prompt_en`).
   - *Съёмочные сетапы (Live)*: сколько сцен/ракурсов, схема света и список оборудования.
   - *Программные сцены (Code)*: ТЗ для сборки в Remotion.
4. **Пошотовая таблица**: `# | Таймкод | Как снято (%) | Оверлеи | Главные улики | Чем повторить`.
5. **Упаковка и звук**: стиль субтитров (ссылка на `.srt`/`.ass`), стикеры, разбор голоса (`vocals.wav`), музыки (`music.wav`, BPM, тональность, AI или сток) и таймкоды SFX.
6. **Исходники, которые нужны от владельца** (`real materials`), **спорные места** (`待确认` / требуют проверки) и кликабельные ссылки на [`report.html`](file:///./video-jobs/rea-video), [`storyboard.jpg`](file:///./video-jobs/rea-video) и [`audio.png`](file:///./video-jobs/rea-video).

---

## 3. Дополнительные команды CLI `rea-video`

- **Только разделить звук на голос и музыку**:
  `rea-video stems "<video.mp4>" -o "./video-jobs/rea-video/<slug>"`
- **Быстрый осмотр метаданных контейнера и AIGC-меток**:
  `rea-video probe "<video.mp4>" --tags`
- **Записать исправление от владельца в долгосрочную память (`~/.gemini/antigravity-bridge/state/rea-video/corrections.jsonl`)**:
  `rea-video correct "./video-jobs/rea-video/<slug>" --shots 3,5 --label still_motion --note "Это статика с зумом, а не AI"`
- **Собрать готовый ремейк и side-by-side сравнение (`compare.mp4`) из отрендеренных шотов**:
  `rea-video assemble "./video-jobs/rea-video/<slug>/breakdown.json" "./video-jobs/rea-video/<slug>/results.json"`

---

## 4. Справочники (`references/`)

| Файл | Когда читать |
|---|---|
| [`references/taxonomy.md`](file:///~/.gemini/config/skills/rea-video/references/taxonomy.md) | 10 классов базовой картинки, 7 типов `ai_edits`, таблица улик и разбор пар-двойников |
| [`references/review.md`](file:///~/.gemini/config/skills/rea-video/references/review.md) | Правила слияния детерминированной форензики, VLM и визуальной проверки агентом, особенности пережатых роликов TikTok/Reels |
| [`references/audio.md`](file:///~/.gemini/config/skills/rea-video/references/audio.md) | Стем-сепарация UVR MDX-Net, детекция AI-песен (Suno) vs стоковой музыки, BPM, тональность и SFX |
| [`references/materials.md`](file:///~/.gemini/config/skills/rea-video/references/materials.md) | Отличие встроенных реальных материалов (нужен исходник) от референсов для генерации |
| [`references/output-template.md`](file:///~/.gemini/config/skills/rea-video/references/output-template.md) | Шаблон финального отчёта для пользователя |
| [`references/remake.md`](file:///~/.gemini/config/skills/rea-video/references/remake.md) | Сборка ремейка и склейка `remake.mp4` + `compare.mp4` через `rea-video assemble` |
| [`references/memory.md`](file:///~/.gemini/config/skills/rea-video/references/memory.md) | Сохранение пользовательских правок (`correct`) и настроек (`prefs`) |
| [`references/setup.md`](file:///~/.gemini/config/skills/rea-video/references/setup.md) | Конфигурация окружения и переменных VLM |
