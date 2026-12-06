---
name: "website-creation"
description: "Создание современных лендингов и сайтов — от vanilla HTML до React+Tailwind (Lovable-style). Триггеры: «создай сайт», «landing page», «website»"
full_description: "Создание современных лендингов и сайтов — от vanilla HTML до React+Tailwind (Lovable-style). Триггеры: «создай сайт», «landing page», «website»"
---


# Website Creation

**Не начинай вёрстку сразу** — сначала выбери режим и предложи его пользователю (1-2 предложения почему + стиль/шрифты/палитра из таблиц ниже).

## Выбор режима

- **Mode A (Vanilla HTML)** — один файл, простая промо-страница, «быстро сверстай», без роутинга и компонентной архитектуры.
- **Mode B (React + Tailwind, Lovable-style)** — многостраничник, shadcn/ui-компоненты, роутинг/состояние/API, «как в Lovable», «продакшн».
- **Mode C (deck-service, server-side)** — генерация на сервере (app-engine, бот, массовая генерация лендингов).

Пользователь не уточнил: один файл → A (`modern`); «сделай красиво» / «как в Lovable» → B.

### Автоподбор стиля

| Тип задачи | Mode | Стиль/Палитра | Шрифты |
|------------|------|--------------|--------|
| Лендинг стартапа/SaaS | A/B | Bright (purple + white) | Nunito + Inter |
| Портфолио/резюме | B | Dark moody (gold + black) | Cormorant Garamond + Inter |
| Travel/lifestyle | B | Warm (terracotta + beige) | Playfair Display + Inter |
| Корпоративный B2B | A | Corporate (navy + white) | Space Grotesk + Inter |
| Образование/дети | B | Bright + gradients | Nunito + Inter |
| Промо/event | A | Bold (контрасты, крупный текст) | Unbounded + Manrope |
| Luxury/fashion | B | Dark + minimal | Cormorant Garamond + Inter |
| Tech/developer | A | Dark-tech (neon accents) | JetBrains Mono + Inter |
| Магазин/каталог | B | Clean light | Inter + Inter |
| Автоматизация/бот | C | modern/minimal | Inter (CDN) |

## Mode B: Lovable-конвенции

Стек: React 18 + TS + Vite, Tailwind + `tailwindcss-animate`, shadcn/ui (Radix), React Router, React Query, **Lucide React** (не Font Awesome). Анимации: IntersectionObserver-reveal или Framer Motion.

Всегда 2 шрифта — display (заголовки) + body: `fontFamily: { display: ['"Playfair Display"', 'Georgia', 'serif'], body: ['"Inter"', 'sans-serif'] }`.

Цвета — shadcn-конвенция, всё через HSL CSS vars. Три обкатанные палитры:

```css
/* Warm (travel, food):      --background: 35 25% 96%; --foreground: 20 15% 12%; --primary: 14 55% 53%; --card: 30 20% 94%; */
/* Dark Moody (portfolio):   --background: 0 0% 4%;    --foreground: 40 10% 85%; --primary: 38 92% 55%;  --card: 0 0% 7%;   */
/* Bright Youth (edu, SaaS): --background: 250 20% 98%; --foreground: 250 30% 12%; --primary: 262 83% 58%; --card: 0 0% 100%; */
```

Анатомия лендинга (8-12 секций): Header (fixed, blur, transparent→solid) → Hero (fullscreen, gradient overlay, CTA) → Stats с counter → How It Works (3 шага) → Products/Services (hover-карточки) → About → Testimonials ×3 → Email/CTA форма → FAQ (Accordion) → Final CTA → Footer.

Ритм: секции `py-24 md:py-32 px-6`; типографика Hero `text-4xl…lg:text-7xl`, H2 `text-3xl md:text-4xl`, labels `text-xs tracking-[0.35em] uppercase text-primary`.

**Код-сниппеты паттернов** (hero, header, card hover, 3 подхода к анимациям, counter, timeline, декор, гриды) → `references/lovable-patterns.md`.

## Mode A: Vanilla HTML

- Библиотека эффектов: `~/.gemini/config/skills/landing-page-effects/SKILL.md` (50+ эффектов, 15 шрифтов, палитра) — открывай её, когда нужен эффект, шрифт или палитра, а не изобретай своё.
- Чеклист: 2-3 шрифта + CSS-переменные · scroll reveal (IntersectionObserver) · hover на кнопках/карточках · grain overlay / animated gradient · mobile-first responsive · опц. preloader и custom cursor.
- Vanilla-инструменты: GSAP + ScrollTrigger (сложные анимации), Three.js (3D), Lenis (smooth scroll).

## Mode C: server-side single-file генерация

Для массовой/бот-генерации лендингов на сервере подходит single-file HTML-шаблон:

```
POST /api/generate/website
Body: { "prompt": "...", "style": "modern" }   → { "html", "htmlPath", "previewUrl" }
```

Стили: `modern` (градиенты, glassmorphism — SaaS), `minimal` (whitespace, 1 акцент — портфолио/luxury), `bold` (крупная типографика — events), `corporate` (navy/white, trust badges — B2B).

Требования для single-file промпта: один HTML-файл (всё inline), Inter с CDN, mobile-first 320–2560px, секции Hero/Features/About/Pricing/Footer, IntersectionObserver fade-in, semantic HTML5, fixed nav со smooth-scroll, язык = язык промпта, вывод строго `<!DOCTYPE html>…`.

Выбор между подходами: single-file HTML = быстрый прототип; Lovable (Mode B) = продакшн React-сайт.

## Кинематографичные лендинги, Liquid Glass и 3D-сцены (Wave 5 Canon)

- **Рецепты кинематографичных лендингов (`Motionsites-AI`)**: при триггерах «кинематографичный лендинг», «motionsites», «liquid glass», «видео-фон на лендинге» или создании премиум промо-страниц используй `references/motionsites-cinematic-recipes.md` — 58 техник в 7 категориях (Hero Layouts, Video Integration & HLS, Liquid Glass SVG filters, GSAP 3.13 + Lenis 1.3 Scroll Choreography, Three.js / WebGL & Shaders, Interactive Components, Typography & Color) + готовая полка CloudFront/Mux фоновых видео и цикл визуальной приёмки в Playwright.
- **Процедурный Three.js по картинке (`img2threejs` + `threejs-game-skills`)**: если на лендинге нужен интерактивный 3D-объект или 3D-hero без внешних `.glb`-моделей — используй 8-этапный конвейер в `~/.gemini/config/skills/code-cartoon/references/procedural-threejs-img2threejs.md`.
- **Реверс UI/3D-компонента по видео-референсу + каталог 267 микро-анимаций (`video_to_ui.py`)**: если дали `.mp4`-ролик кнопки/карточки/3D-эффекта (из X, ТГ, Dribbble) без живого URL или нужно подобрать микро-интерактив — ищи в локальном индексе `python "~/.gemini/config/skills/website-creation/scripts/video_to_ui.py" search "<query>" [-c Motion|Web|Product|3D]` (`references/ui-motion-gallery-267.json`) и декомпилируй фазы пружины (`rest → trigger → peak → settle` + `contact_sheet.jpg` + палитра + `spec_prompt.md` в `./work\video2ui\`) командой `extract "<#id|slug|url|path>"`, после чего обязательно смотри `contact_sheet.jpg` через `read_file`.

## Known Gotchas (Auto-Learned)

- **[2026-11-02] Playwright goto(wait_until='networkidle') на страницах Tilda с внешним S3-бандлом таймаутится из не-РФ IP из-за сброса TCP к static.tildacdn.com** → **Fix:** Использовать `wait_until='domcontentloaded'` + `wait_for_selector('#web-root.ready')` и фильтровать сторонние ошибки CDN в console-аудите
