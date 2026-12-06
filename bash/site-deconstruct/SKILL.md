---
name: "site-deconstruct"
description: "Реверс-инжиниринг и клон живых сайтов, SaaS и 3D/WebGL/GSAP-лендингов. Триггеры: «реверсни сайт», «склонируй приложение». НЕ CLI без UI→web-to-cli"
full_description: "Реверс-инжиниринг и клон живых сайтов, SaaS и 3D/WebGL/GSAP-лендингов: DOM/CSS/шейдеры/API, imgdiff.py, parity.py. Триггеры: «реверсни сайт», «склонируй приложение», «replica». НЕ CLI без UI→web-to-cli"
---


# Site Deconstruct & SaaS Replica — Полный Реверс без Ограничений

Канонический навык полного реверс-инжиниринга и клонирования любых веб-сайтов, интерактивных 3D/WebGL/GSAP-шоукейсов и сложных SaaS-приложений. Работает **без искусственных clean-room ограничений**: мы снимаем реальные бандлы, sourcemaps, runtime GLSL-шейдеры, 3D-ассеты, закрытые за логином экраны и приватные XHR/GraphQL/WebSocket API.

## Две боевые траектории (выбирай по задаче)

| Режим | Когда применять | Что забираем и что на выходе |
|---|---|---|
| **Режим A: 1:1 Полный Реверс (`Exact Deconstruct`)** | «Разбери этот сайт», «вытащи 3D/шейдеры/анимацию», «сделай точную копию лендинга/экрана» | Живой съём DOM, computed styles, GSAP ScrollTrigger, runtime WebGL/GLSL-шейдеров, `.glb/.ktx2` ассетов, бандлов и XHR → `REVERSE.md` + `STYLE.md` + `content.md` + рабочий код 1:1 |
| **Режим B: Клон SaaS / Свой Продукт (`Full-Stack Replica`)** | «Склонируй сервис X», «сделай наш аналог X, но лучше», «какие экраны и БД у X» | Карта экранов и флоу (`recon.md`), матрица фич (`features.csv`), схема БД и API (`architecture.md`), боли юзеров оригинала (`reviews.py`), сверка геометрии (`imgdiff.py`), гейт паритета (`parity.py`) и чистка следов (`sweep.py`) |

---

## Инструментарий навыка (`scripts/` и `references/`)

Все 6 скриптов в `~/.gemini/config/skills\site-deconstruct\scripts\` написаны на чистом Python stdlib (0 внешних pip-зависимостей, 57/57 unit-тестов):

1. **[`scripts/imgdiff.py`](file:///~/.gemini/config/skills/site-deconstruct/scripts/imgdiff.py)** — структурное сравнение скриншотов через градиентные **edge maps** (Sobel). Игнорирует смену цветовой палитры при ребрендинге и оценивает именно геометрию и расположение блоков. Выдаёт PNG с подсветкой расхождений и JSON с пиксельными координатами поехавших ячеек:
   ```bash
   python "~/.gemini/config/skills\site-deconstruct\scripts\imgdiff.py" orig.png clone.png --out diff.png --json
   ```
2. **[`scripts/parity.py`](file:///~/.gemini/config/skills/site-deconstruct/scripts/parity.py)** — считает взвешенный паритет фич по `features.csv` (`must=3`, `should=2`, `could=1`, `partial=0.5`), подмешивает визуальный скор из `imgdiff.py --json` (вес 20%), сортирует слабые места и **валит сборку (exit 1)**, если не сделана хотя бы одна `must`-фича:
   ```bash
   python "~/.gemini/config/skills\site-deconstruct\scripts\parity.py" replica/features.csv --screens replica/diff/scores.json --gate 80
   ```
3. **[`scripts/reviews.py`](file:///~/.gemini/config/skills/site-deconstruct/scripts/reviews.py)** — кластеризует отзывы и жалобы пользователей оригинала (`reviews.csv`: `source,url,date,rating,text`) по словарю тем [`references/themes.json`](file:///~/.gemini/config/skills/site-deconstruct/references/themes.json), взвешивает свежие 1–3★ отзывы выше старых и выдаёт готовый план доработок («чем наш клон бьёт оригинал»):
   ```bash
   python "~/.gemini/config/skills\site-deconstruct\scripts\reviews.py" replica/reviews.csv --themes "~/.gemini/config/skills\site-deconstruct\references\themes.json" --out replica/feedback.md
   ```
4. **[`scripts/sweep.py`](file:///~/.gemini/config/skills/site-deconstruct/scripts/sweep.py)** — перед релизом ребрендированного клона вычищает из кода, имён файлов и `camelCase`/`PascalCase` идентификаторов (`CalendlyEmbed` и т.п.) любые забытые упоминания имени оригинала, его доменов и старых HEX-цветов (включая `#abc` ↔ `#aabbcc`):
   ```bash
   python "~/.gemini/config/skills\site-deconstruct\scripts\sweep.py" . --avoid "OrigName,OrigCorp" --domains orig.com --colors "#006bff"
   ```
5. **[`scripts/contrast.py`](file:///~/.gemini/config/skills/site-deconstruct/scripts/contrast.py)** — проверяет пары дизайн-токенов ([`references/tokens.json`](file:///~/.gemini/config/skills/site-deconstruct/references/tokens.json)) на контрастность WCAG AA/AAA:
   ```bash
   python "~/.gemini/config/skills\site-deconstruct\scripts\contrast.py" replica/tokens.json
   ```
6. **[`scripts/listing.py`](file:///~/.gemini/config/skills/site-deconstruct/scripts/listing.py)** — проверяет тексты релиза/сторов на лимиты символов (с честным подсчётом составных эмодзи), дубли ключей и остатки чужого бренда.

**Связка для реверса бэкенда и закрытых страниц**:
- Перехват живого трафика (XHR/fetch/GraphQL/WebSocket), заголовков авторизации, кук и JS-бандлов внутри залогиненной сессии: используй скрипт [`harvest.py`](file:///~/.gemini/config/skills/web-to-cli/scripts/harvest.py) из скилла [`web-to-cli`](file:///~/.gemini/config/skills/web-to-cli/SKILL.md).
- Обход Cloudflare / антибота на защищённых целях: используй Fortress (`~/projects\browsers\fortress\tilion-fortress\chrome.exe`) или Camoufox (`~/projects\browsers\camoufox-venv`) из [`playwright-automation`](file:///~/.gemini/config/skills/playwright-automation/SKILL.md).

---

## Этап 1. Полная Разведка: DOM, Шейдеры, Бандлы и Карта Экранов (`Recon`)

Никаких догадок по памяти — снимаем референс инструментально (Playwright / Chrome DevTools MCP / `gstack browse` / `web-to-cli`):

1. **Визуальный и кинематический съём**:
   - Открой URL на desktop (`1440×900`) и mobile (`390×844`).
   - Сними серию скриншотов в `replica/screens/` с шагом скролла `500px`, фиксируя все состояния (`empty`, `loading`, `filled`, `error`, `modal`, `hover`).
2. **Инспекция DOM, стилей и бандлов**:
   - Вытащи через `browser_evaluate` / `evaluate_script`:
     - CSS-переменные `:root`, `getComputedStyle` ключевых узлов (шрифты, `clamp()`, отступы, цвета, кривые анимаций);
     - дерево семантических секций, `canvas` / `svg` / `video` / `iframe`;
     - подключённые библиотеки и конфиги анимаций (`window.gsap`, `ScrollTrigger.getAll()`, `Lenis`, `THREE`, `PIXI`, `lottie`);
     - sourcemaps (`.js.map`), клиентский роутер и глобальный стор (Redux / Zustand / Next `__NEXT_DATA__` / Nuxt `__NUXT__`).
3. **Захват API и приватных ручек (включая разделы за логином)**:
   - Если сервис требует авторизации — подключись к живому браузеру владельца через CDP или запусти `python "~/.gemini/config/skills\web-to-cli\scripts\harvest.py" capture <domain>` и пройди по ключевым флоу.
   - Сохрани все эндпоинты, схемы запросов/ответов и заголовки.
4. **Артефакты разведки**:
   - Для лендингов / 3D-сайтов: запиши `REVERSE.md` (структура, скролл-таймлайн, шейдеры, интерактив), `STYLE.md` (токены) и `content.md`.
   - Для SaaS-приложений: заполни карту [`recon.md`](file:///~/.gemini/config/skills/site-deconstruct/references/recon-map.md) (инвентарь экранов `S01..Snn`, пользовательские флоу `F01..Fnn` с подсчётом кликов на happy path, компоненты, извлечённая модель данных) и матрицу фич [`features.csv`](file:///~/.gemini/config/skills/site-deconstruct/references/features.csv) (`must` / `should` / `could`).

---

## Этап 2. Deep-Dive: Выгрузка 3D / WebGL / GLSL Шейдеров из Runtime

Когда на сайте сложный WebGL / Three.js / GPGPU партиклы (Awwwards, Lusion, Igloo и т.п.):

1. **Перехват скомпилированных шейдеров на лету**:
   - Инжектируй хук на `HTMLCanvasElement.prototype.getContext` и `gl.shaderSource` / `gl.compileShader` ДО загрузки бандла (`Page.addScriptToEvaluateOnNewDocument` или `navigate` с init-скриптом), чтобы сдампить все your-server и Fragment шейдеры в чистом GLSL вместе с именами `uniforms` и `attributes`.
   - Если сцена уже загружена — прочитай программы через `gl.getAttachedShaders(program)` → `gl.getShaderSource(shader)` прямо из контекста WebGL2.
2. **Выгрузка 3D-ассетов и текстур**:
   - Из `performance.getEntriesByType('resource')` и Network-перехвата выкачай все `.glb`, `.gltf`, `.obj`, `.draco`, `.ktx2`, `.hdr`, `.exr`, шумовые текстуры и шрифтовые атласы (MSDF).
3. **Разбор математики в `REVERSE.md`**:
   - Зафиксируй точные формулы: FBO ping-pong симуляции, curl/simplex noise, raymarching SDF, постобработку (bloom, chromatic aberration, fluid distortion) и привязку `uScroll` / `uMouse` / `uTime` к скроллу страницы.

---

## Этап 3. Архитектура, Доработка под Боли Юзеров и Сборка

1. **Проектирование БД и API (для SaaS-клонов)**:
   - На базе `recon.md` и перехваченных JSON-пейлоадов собери [`architecture.md`](file:///~/.gemini/config/skills/site-deconstruct/references/architecture.md) и `schema.sql` (таблицы, индексы, внешние ключи, RLS/права, фоновые джобы и вебхуки).
2. **Майнинг жалоб конкурента (`Better-Than-Original`, опционально)**:
   - Собери отзывы на оригинал (App Store RSS, Google Play, G2, Trustpilot, Reddit, HN, Canny board) в `replica/reviews.csv` и прогони `scripts/reviews.py`.
   - Добавь топ-5 болей как киллер-фичи в `features.csv` (с `original=no`), чтобы клон закрывал то, за что ненавидят оригинал.
3. **Итеративная сборка по слоям**:
   - **Слой 1**: Каркас, роутинг, БД/API и дизайн-токены из `STYLE.md` / `tokens.json` (проверь контраст через `scripts/contrast.py`).
   - **Слой 2**: Ключевой вертикальный срез (`Core Loop`) и все экраны `S01..Snn` во всех состояниях (`empty`, `loading`, `filled`, `error`, `mobile`).
   - **Слой 3**: 3D/WebGL-сцена, кастомные GLSL-шейдеры, GSAP ScrollTrigger и микро-интерактив.

---

## Этап 4. Верификация: Edge-Diff (`imgdiff.py`), Паритет (`parity.py`) и Чистка (`sweep.py`)

Запрещено сдавать работу без прогона объективных оракулов:

1. **Структурный визуальный Diff (`imgdiff.py`)**:
   - Подними локальный сервер, сними скриншоты тех же экранов в тех же разрешениях (`1440×900` и `390×844`).
   - Прогони `scripts/imgdiff.py orig.png clone.png --out diff.png --json`.
   - Если `score < 75` или в `diff.png` видны съехавшие блоки — прочитай из JSON координаты проблемных ячеек (`row, col, x, y, w, h`), поправь вёрстку и пересними.
2. **Гейт паритета фич (`parity.py`)**:
   - Прогони `scripts/parity.py replica/features.csv --screens replica/diff/scores.json --gate 85`.
   - Все строки с `priority=must` обязаны быть в статусе `yes` (иначе скрипт вернёт `FAIL`).
3. **Чистка следов оригинала при ребрендинге (`sweep.py`)**:
   - Если делается ребрендинг под свой продукт — прогони `scripts/sweep.py . --avoid "<OrigName>" --domains "<orig.com>" --colors "<#hex>"` до статуса `CLEAN (exit 0)`.
4. **Живой прогон в браузере**:
   - Проверь в консоли браузера отсутствие `console.error`, битых запросов (`404`/`500`), просадок FPS на шейдерах и горизонтального оверфлоу на `390px`.

## Known Gotchas (Auto-Learned)

- **[2026-11-04] Next.js 15 App Router next build fails when a route.ts file exports non-handler constants like VISA_SUBSTITUTION_RULES even though tsc --noEmit passes** → **Fix:** Keep lookup tables and helper constants unexported (const instead of export const) inside app/api/**/route.ts or move them to a shared lib module
