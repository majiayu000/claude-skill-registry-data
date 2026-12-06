---
name: "openwiki"
description: "Агентная wiki кодбазы CLI openwiki (langchain-ai) + авто-PR доков в CI: openwiki/, AGENTS.md. Триггеры: «agent wiki для репо». НЕ чужой репо→deepwiki"
---


# OpenWiki — agent wiki для кодбазы

CLI от **langchain-ai** (`openwiki`, npm, TypeScript, ранняя v0.2.0). Генерирует и **поддерживает в свежем виде** документацию репо, заточенную под кодинг-агентов, и обновляет её PR-ами в CI. Заполняет пробел «большой репо без актуальных доков» — агент перестаёт слепо гриповать по коду.

## Когда использовать / когда НЕТ

| Задача | Инструмент |
|--------|-----------|
| Прозаическая wiki по всему репо (архитектура/workflows/domain) + свежесть через CI | **openwiki** (этот skill) |
| Граф вызовов, callers/callees, blast-radius/impact | `codegraph` (структура, не проза — комплементарен) |
| Fetch доков ЧУЖОГО GitHub-репо | `deepwiki` (gitmcp.io) |
| OpenAPI/Swagger/Postman из API-кода | `api-documentation` |

Не дублирует ничего из перечисленного: openwiki = **пишет и держит свежей** прозу+навигацию внутри своего репо; codegraph даёт структурный граф; deepwiki читает удалённое; api-documentation — только API-спеки.

## Установка

```sh
npm install -g openwiki        # или: pnpm add -g openwiki
```

Windows: ставить именно через npm/pnpm (не bun — он тянет компиляцию нативного `better-sqlite3` и требует VS Build Tools с C++ workload). Если нативная сборка `better-sqlite3` падает — поставить Desktop development with C++ и повторить, либо запускать openwiki в Linux-контейнере / CI-раннере (Node 22).

## Code mode — быстрый старт (локально)

```sh
cd /path/to/repo
openwiki --init          # первый прогон: выбор провайдера/ключа/модели, затем генерит openwiki/
openwiki --update        # инкрементальное обновление доков (создаёт openwiki/ если нет)
openwiki -p "..."        # one-shot, неинтерактивно (печатает финальный ответ)
```

Что создаётся в репо:
- `openwiki/` — quickstart.md + architecture / workflows / domain / operations / integrations / testing / source maps.
- `openwiki/INSTRUCTIONS.md` — **ручной** бриф scope/приоритетов wiki (openwiki его читает, но НЕ переписывает при обычных прогонах).
- `AGENTS.md` и `CLAUDE.md` в корне репо — openwiki правит ТОЛЬКО свой блок `<!-- OPENWIKI:START -->…<!-- OPENWIKI:END -->`, остальное содержимое не трогает (при первом разе — дописывает блок). Значит существующий рукописный CLAUDE.md проекта переживёт прогон.

Конфиг/секреты хранятся в `~/.openwiki/.env` (не в репо; коннектор-конфиги ссылаются на имена env-переменных, не на значения).

## Провайдер модели — приоритет по стоимости

openwiki требует LLM-провайдера. Порядок предпочтения для экономии per-token API:

1. **ChatGPT-подписка (`openai-chatgpt`)** — использует квоту Codex из ChatGPT-плана, а не per-token API:
   ```sh
   OPENWIKI_PROVIDER=openai-chatgpt openwiki code --init   # браузер-логин auth.openai.com
   ```
2. **Локальный OpenAI-совместимый гейтвей (`openai-compatible`)**:
   ```sh
   OPENWIKI_PROVIDER=openai-compatible
   OPENAI_COMPATIBLE_API_KEY=local
   OPENAI_COMPATIBLE_BASE_URL=http://127.0.0.1:PORT/openai/v1
   OPENWIKI_MODEL_ID=<your-model-id>
   openwiki --init
   ```
   Оговорка: `openai-compatible` ходит через chat-completions — сначала проверь tool-calling на небольшом тестовом репозитории, прежде чем прогонять на монорепозитории.
3. **CI (локальный гейтвей недоступен с раннера)** — экономичная API-модель:
   - OpenRouter + недорогая модель: `OPENWIKI_PROVIDER=openrouter`, `OPENROUTER_API_KEY`, `OPENWIKI_MODEL_ID=...`.
   - Gemini AI Studio: `OPENWIKI_PROVIDER=gemini`, `GEMINI_API_KEY`.
   - GCP Vertex ADC (без ключа): `OPENWIKI_PROVIDER=gemini-enterprise`, `GOOGLE_CLOUD_PROJECT` + workload-identity/ADC.
   - Anthropic API (`OPENWIKI_PROVIDER=anthropic`, `ANTHROPIC_API_KEY`) — по метрируемому ключу.

Custom модель задаётся через `OPENWIKI_MODEL_ID`.

## CI: авто-PR с обновлением доков

Шаблоны workflow из официального репозитория `langchain-ai/openwiki` (`examples/`):
- GitHub Actions → `.github/workflows/openwiki-update.yml`
- GitLab CI → `.gitlab-ci.yml` (или include)
- Bitbucket → `bitbucket-pipelines.yml` + расписание custom-pipeline

GitHub-шаблон (суть): по cron (напр. `0 8 * * *`) ставит Node 22 + `npm i -g openwiki`, запускает `openwiki code --update --print`, затем `peter-evans/create-pull-request` открывает PR в ветку `openwiki/update` с `add-paths: openwiki, AGENTS.md, CLAUDE.md, .github/workflows/openwiki-update.yml`. Требует `permissions: contents:write, pull-requests:write` и секрет ключа провайдера. `--init` в CI не нужен — `--update` создаёт доки при первом прогоне.

**Всегда** ставить `OPENWIKI_TELEMETRY_DISABLED: "1"` (или `DO_NOT_TRACK=1`) в env workflow.

## Порядок внедрения в крупный репозиторий

Не запускай вслепую на боевом монорепозитории (расход токенов + массовые правки/PR):
1. Проведи пилот на небольшом непроизводственном репозитории → проверь качество `openwiki/` и сохранность ручного `CLAUDE.md`/`AGENTS.md`.
2. После проверки запусти `openwiki --init` на основном проекте, сделай ревью и коммит.
3. Подключи CI-workflow с `OPENWIKI_TELEMETRY_DISABLED: "1"` и экономичным провайдером.

## Прочее

- **Формат**: Google Open Knowledge Format (OKF) v0.1 (YAML-frontmatter `type` на каждом концепт-документе; `index.md`/`log.md` — reserved).
- **Personal mode** (`openwiki personal`) — опциональный локальный «второй мозг» в `~/.openwiki/wiki` из коннекторов (Git, Notion, Gmail, X, Web Search [Tavily], HN).
- **Приватность**: телеметрия по умолчанию ON (анонимная — без контента/путей/имён репо/промптов), рекомендуется отключать через `OPENWIKI_TELEMETRY_DISABLED=1`. Перед публикацией `openwiki/` в публичный репо проверяй файлы на утечки секретов и внутренних путей.
