---
name: "serpapi"
description: "Google Search API через SerpAPI (SERPAPI_API_KEY): выдача, Maps, Shopping, News, YouTube. Триггеры: «спарси выдачу гугла», «цены google shopping»"
---


# SerpAPI

Реалтайм-выдача Google структурным JSON: без браузера, капчи и прокси на их стороне. Ключ — `SERPAPI_API_KEY` из `~/.claude/.credentials.master.env`.

```bash
pip install google-search-results   # пакет называется так, а импорт — from serpapi import GoogleSearch
```

## Локальная бесплатная альтернатива

Для простого парсинга живой выдачи (без carousels/Maps/Shopping/Trends — за структурой оставайся на SerpAPI) — self-hosted `karust/openserp` в Docker, `127.0.0.1:7000`, 0 кредитов. Поддерживает Google/Yandex/Bing/DuckDuckGo. DuckDuckGo/Bing работают из коробки; Google и особенно **Yandex** (которого SerpAPI не отдаёт вообще) из коробки капчатся/ратлимитятся без прокси — нужен `--proxy`/`--2captcha_key` на старте контейнера. Полные детали, эндпоинты, гочи → `~/.gemini/config/skills/seo-machine-ru/SKILL.md`, секция «Яндекс/Google SERP локально (openserp)».

## Вызов

```python
from serpapi import GoogleSearch
import os
search = GoogleSearch({"api_key": os.getenv("SERPAPI_API_KEY"), "engine": "google", "q": "..."})
results = search.get_dict()
```

Без библиотеки: `GET https://serpapi.com/search` с теми же параметрами + `output=json`.

## Engines и ключи ответа

| Задача | engine | Результаты в ключе |
|--------|--------|--------------------|
| Web search | `google` | `organic_results` (+ `knowledge_graph`, `answer_box`, `related_questions`, `related_searches`) |
| Maps/Places | `google_maps` | `local_results` (title, address, rating, reviews, phone, hours, gps_coordinates) |
| Shopping | `google_shopping` | `shopping_results` (price, `extracted_price` числом, source, rating) |
| News | `google_news` | `news_results` |
| Images | `google_images` | `images_results` (`original` = полноразмер) |
| YouTube | `youtube` | `video_results` — параметр запроса **`search_query`, не `q`** |
| Scholar | `google_scholar` | `organic_results` (cited_by в `inline_links`, pdf в `resources`) |
| Jobs | `google_jobs` | `jobs_results` (salary/posted_at в `detected_extensions`) |
| Trends | `google_trends` | `interest_over_time`, `related_queries` — нужен `data_type: "TIMESERIES"`, `date`: `"now 7-d"` / `"today 12-m"`, `geo`: код страны |
| Local businesses | `google_local` | `local_results` |
| Patents | `google_patents` | `organic_results` |

## Параметры-неочевидности

- Локализация: `gl` (страна) + `hl` (язык); Maps по координатам — `ll: "@lat,lng,15z"`.
- Пагинация: `start=10` — вторая страница; `num` до 100.
- Фильтры через `tbs`: время `qdr:d|w|m|y`; цена Shopping `mr:1,price:1,ppr_min:50` / `ppr_max:200`; картинки размер `isz:l|m|i`, тип `itp:photo|clipart|lineart`.
- Результаты кэшируются на стороне SerpAPI ~30 секунд — повторный идентичный запрос бесплатен и мгновенен.

## Цены

Free 100 поисков/мес; платные от $75/мес за 5K до $350/мес за 50K. Кредит тратится на каждый некэшированный запрос — при массовых прогонах сначала прикинуть бюджет.
