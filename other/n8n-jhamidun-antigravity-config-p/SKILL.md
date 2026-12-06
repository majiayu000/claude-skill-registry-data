---
name: "n8n"
description: "n8n workflow automation: API, ноды, MCP + локальный каталог 2061 готового воркфлоу. Триггеры: «сценарий в n8n», «нода n8n», «автоматизация»"
---


# n8n

**Живой инстанс один** (проверено 28.08.2026): контейнер `account_slot` на your-server, `127.0.0.1:5679` — наружу не торчит, база пуста (0 сценариев, 0 ключей). Управляется без API-ключа:

```bash
ssh your-server "docker exec account_slot n8n list:workflow"       # import:workflow | export:workflow | execute
ssh -N -L 15679:127.0.0.1:5679 your-server                        # HTTP-UI/API через туннель
```

Мертвы и в работе не использовать: облако `creator.app.n8n.cloud` (404 «No workspace here»), порт `5678` на your-server (не отвечает), переменные `N8N_*` в credentials (ключи недействительны). Всё, что ниже про Cloud/Server URL и MCP по облачному адресу, — историческое описание схемы, а не рабочий маршрут.

## ПРАВИЛО: сначала ищи готовый воркфлоу, потом строй с нуля

Перед сборкой любого воркфлоу — проверь локальный каталог 2061 готового (ниже). Нужная интеграция (Telegram/RSS/OpenAI/CRM/Slack/...) чаще всего уже собрана: адаптировать готовый JSON (перевесить credentials, поправить 2-3 ноды) быстрее, чем рисовать граф с нуля.

## Каталог 2061 воркфлоу (Zie619)

Источник: [github.com/Zie619/n8n-workflows](https://github.com/Zie619/n8n-workflows). Бейдж репо заявляет «4,343 workflows» — это маркетинг, не обновлён после дедупа; верифицировано через Trees API и `git ls-tree` — реально **2061** JSON. Ориентируйся на 2061.

Локально: `~/.gemini/config/skills/n8n/catalog/` (~55 MB, clone --depth 1):
- `workflows/` — 2061 JSON в 188 папках по интеграции (Telegram/, Openai/, Rssfeedread/...). Имя файла кодирует интеграции и тип триггера: `1941_Telegram_Stickynote_Automate_Triggered.json`.
- `database/workflows.db` — SQLite FTS5, уже проиндексирована.
- `run.py` + `api_server.py` — локальный FastAPI-поиск; venv `.venv_search/`.
- `context/` — маппинг node-type → 15 бизнес-категорий (для grep-подхода).

### Поиск — 3 способа

**1. Локальный FastAPI + FTS5 (полнотекст, фильтры, <100мс) — требует разового создания venv:**

⚠️ Каталога `.venv_search/` в репозитории НЕТ (проверено 06.09.2026) — сперва выполнить установку из гочи Python 3.13 ниже, иначе команда падает «No such file». Если venv ставить не хочется, способ 2 (grep/find) работает сразу.

```bash
cd ~/.gemini/config/skills/n8n/catalog
./.venv_search/Scripts/python.exe run.py --port 8123 --skip-index   # БД готова; --reindex если workflows/ менялась
```

Веб-UI `http://127.0.0.1:8123/`, Swagger `/docs`. Эндпоинты: `GET /api/workflows?q=<term>` (полнотекст), `/api/workflows/category/{cat}` (15 категорий — список в `/api/categories`), `/api/workflows/{filename}` (детали), `/api/workflows/{filename}/download` (**raw JSON, готовый к импорту**), `/api/integrations`, `/api/stats`. Поиск и download проверены живьём.

**Gotcha (Python 3.13):** `requirements.txt` пинует `pydantic==2.5.3` — не собирается на 3.13 (падает в maturin: `ForwardRef._evaluate() missing 'recursive_guard'`; файл рассчитан на 3.9-3.12). Фикс — ставить без пинов, код приложения не завязан на минорный pydantic:
```bash
python -m venv .venv_search
./.venv_search/Scripts/python.exe -m pip install fastapi uvicorn pydantic PyJWT passlib httpx requests psutil email-validator python-multipart
```

**2. Grep/find по папке** — мгновенно, без сервера:

```bash
find ~/.gemini/config/skills/n8n/catalog/workflows -iname "*rss*"
grep -ril "n8n-nodes-base.openAi" ~/.gemini/config/skills/n8n/catalog/workflows
```
Grep точен по node-type, но без ранжирования и синонимов — FTS находит сильно больше (`q=openai` → 507 против 32 у grep: FTS матчит ещё имя/описание/связанные интеграции).

**3. Веб-UI онлайн** — `https://zie619.github.io/n8n-workflows`, «Direct Downloads» отдаёт JSON без клонирования. Для одноразового поиска.

### Импорт найденного в наш n8n

1. Скачать raw JSON (`/download` или Read файла из `workflows/`).
2. Импорт: UI (Workflows → Import from File) либо `POST {BASE_URL}/workflows`. Перед импортом по API убери `id`/`versionId` — n8n сгенерирует свои.
3. **Credentials-gotcha:** каталожные воркфлоу хранят только *тип* credential (`telegramApi`), без секретов. После импорта ноды падают с "credential not found", пока не перевесишь на реальные credentials ExampleCompany (уже настроены в нашем n8n).
4. Старые шаблоны используют устаревшие `typeVersion` — при открытии n8n сам предложит апгрейд.

## Готовые рецепты (performance-маркетинг)

| Рецепт | Что делает | Где |
|--------|-----------|-----|
| CAPI без кода | CRM webhook (CRM/HubSpot/CRM) → нормализация → SHA-256 → Meta Conversions API → Test Events | `references/recipe-capi-meta.md` |
| Программатическая AI-SEO фабрика | Массовая генерация SEO-страниц: n8n + Perplexity + OpenAI, «1 запрос = 1 статья = 1 страница» | скилл `ai-seo-agent-pipeline` |

Методология server-side трекинга (зачем CAPI, 7 параметров матчинга, дедупликация Event ID) — скилл `capi-no-code-setup`, здесь не дублируем.

## Глубокая справка по самому n8n

`references/upstream/` — 13 разделов, 27 тыс. строк от czlonkowski (автор n8n-mcp,
MIT). Грузятся по требованию: открывай ОДИН нужный, а не всё подряд.

| Вопрос | Куда |
|--------|------|
| «нода настроена, а не работает», параметры операций | `n8n-node-configuration/` |
| `{{ }}`, `$json`, `$node`, почему выражение молчит | `n8n-expression-syntax/` |
| Code-нода на JS / на Python (`_input.all()`, лимиты Pyodide) | `n8n-code-javascript/`, `n8n-code-python/` |
| AI Agent, Tools, память диалога | `n8n-agents/` |
| Нода как инструмент агента | `n8n-code-tool/` |
| Retry, error branch, что делать при падении | `n8n-error-handling/` |
| Файлы, бинарные данные, base64 | `n8n-binary-and-data/` |
| Вложенные воркфлоу, передача данных между ними | `n8n-subworkflows/` |
| Типовые графы (вебхук, расписание, батчи) | `n8n-workflow-patterns/` |
| Проверка воркфлоу до запуска | `n8n-validation-expert/` |
| Self-hosted на your-server: docker, апдейт, очередь | `n8n-self-hosting/` |
| Два инстанса разом, перенос между Server и Cloud | `n8n-multi-instance/` |

**Апстрим брали не целиком.** Репозиторий — плагин: он ставит восемь хуков на
`PreToolUse`/`PostToolUse` и удалённый MCP `api.n8n-mcp.com`, через который
содержимое сессии уходит на чужой хост. Взято только знание; хуки и удалённый
MCP не установлены, и относящиеся к ним разделы (`n8n-mcp-tools-expert`,
`using-n8n-mcp-skills`) не копировались. Наш MCP — свой, ниже.

Обновление: `git clone --depth 1 https://github.com/czlonkowski/n8n-skills` и
скопировать те же 13 папок поверх — структура апстрима сохранена ради этого.

## Ключи и эндпоинты

```python
import os  # значения в ~/.claude/.credentials.master.env

N8N_SERVER_URL = os.getenv('N8N_SERVER_URL')        # http://YOUR_SERVER_IP:5678/api/v1
N8N_SERVER_API_KEY = os.getenv('N8N_SERVER_API_KEY')
N8N_CLOUD_URL = os.getenv('N8N_CLOUD_URL')          # https://creator.app.n8n.cloud/api/v1
N8N_CLOUD_API_KEY = os.getenv('N8N_CLOUD_API_KEY')
N8N_MCP_SERVER_URL = os.getenv('N8N_MCP_SERVER_URL')  # https://creator.app.n8n.cloud/mcp-server/http
N8N_MCP_ACCESS_TOKEN = os.getenv('N8N_MCP_ACCESS_TOKEN')
```

Аутентификация API — заголовок `X-N8N-API-KEY` (не Bearer). Основные эндпоинты: `GET/POST /workflows`, `GET/PATCH/DELETE /workflows/{id}` (PATCH `{"active": true}` включает воркфлоу), `GET /executions?workflowId=&status=` (status: success/error/waiting), `GET /credentials`.

Вызов вебхука снаружи: `POST https://creator.app.n8n.cloud/webhook/{path}` (cloud) или `http://YOUR_SERVER_IP:5678/webhook/{path}` (server).

## MCP-интеграция

```json
{
  "mcpServers": {
    "n8n": {
      "url": "https://creator.app.n8n.cloud/mcp-server/http",
      "transport": "http",
      "headers": { "Authorization": "Bearer <N8N_MCP_ACCESS_TOKEN>" }
    }
  }
}
```

MCP-доступ должен быть включён в настройках самого воркфлоу в n8n — иначе инструменты не видны.
