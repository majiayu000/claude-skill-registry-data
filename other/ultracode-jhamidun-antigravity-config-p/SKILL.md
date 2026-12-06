---
name: "ultracode"
description: "UltraCode v6.8: адаптивный спавн-оркестратор роя по всем подпискам — DAG, wait-event, replan, MCP, живой граф. Триггеры: «ультракод», «/uc»"
full_description: "UltraCode v6.8 — адаптивный событийный спавн-оркестратор роя по всем подпискам ($0): один DAG на 13 провайдеров (Fable/Opus/Sonnet/Haiku, Astra/Sol, Perplexity/Grok, Gemini 4, Jev, MCP-узлы), цикл координатора start → wait-event → replan/release/cancel, структурные HANDOFF, условные ветки when, безопасный MCP (Runway и др.). Триггеры: «ultracode», «ультракод», «/ultracode», «/uc», задачи L2/L3"
---

# UltraCode v6.8 — Адаптивный Спавн-Оркестратор по Всем Подпискам и MCP

Единый событийно-управляемый DAG-оркестратор роя в Antigravity: объединяет нативный реактивный цикл `swarm` (фоновый демон, сон на **0 токенов**, правки плана на лету) и потоковый граф `ultracode` из Claude Code `2.1.325` со **всеми подключёнными подписками** и **безопасным MCP**.

## 1. Поддерживаемые провайдеры в одном DAG
- **Claude CLI (подписка или API, тёплый кэш `--resume`)**: `fable`, `opus`, `sonnet`, `haiku`.
- **OpenAI / Codex CLI**: `astra`, `sol` (автоматически выбирает доступный слот и уровень reasoning effort).
- **Поисковые провайдеры (опционально)**: `pplx` (Perplexity Pro), `grok`.
- **Gemini (`GOOGLE_API_KEY`)**: `carbon`, `argon`, `hydrogen`.
- **System One решение**: `jev` (`gemini-decision-1` → `jev-1.14`, режимы `ask`/`choose`/`score`, пишет `HANDOFF:`).
- **Детерминированный MCP-узел (`mode="workspace-write"`)**: `mcp` (`mcp_call` или `mcp_code` поверх типизированных `stdio`/`http`-стабов с allowlist ключей `--keys`).

## 1.1. Отказоустойчивость v6.9 (Anti-Cascade Timeout)
- **`max_retries`** (дефолт `1` для LLM/search, `0` для `mcp`/`jev`/`mock`): Tier-0 salvage (если `-o` уже записан на диск ≥200 Б → `node_salvaged`), Tier-1 тёплый 1-ходовый `--resume` wrap-up при таймауте с прогрессом, Tier-2 кросс-слот retry (`--exclude-slots` / переход на `default` Pro) при раннем зависании (`WORKER_IDLE_STALL`) или 429.
- **`allow_partial_deps: true`** на fan-in узлах (`merge`/`synthesize`/`review`): узел запускается, если завершились все зависимости и хотя бы 1 прошла `completed` (получая пометку `[Predecessor @X FAILED]`), вместо каскадного `skipped` всего DAG.

## 2. Замкнутый адаптивный цикл координатора (0 токенов на ожидание)

```powershell
# 1) Неблокирующий старт фонового демона (< 0.35 с, переживает завершение run_command)
python "~/.gemini/antigravity-bridge/bin/agy-bridge.py" ultracode start --spec spec.json --conv-id <CONVERSATION_ID>

# 2) Ожидание ближайшего события (сон 0 токенов): checkpoint_reached / decision_needed / node_completed / node_failed / run_completed
python "~/.gemini/antigravity-bridge/bin/agy-bridge.py" ultracode wait-event --run <run_id> --since-event <cursor> --timeout 120

# 3) Атомарная корректировка плана на лету под RunLock (spawn + update + cancel + hold + release + relay)
python "~/.gemini/antigravity-bridge/bin/agy-bridge.py" ultracode replan --run <run_id> --patch-file patch.json --note "причина"

# Точечные команды координатора:
python "~/.gemini/antigravity-bridge/bin/agy-bridge.py" ultracode release --run <run_id> --id <node_id>
python "~/.gemini/antigravity-bridge/bin/agy-bridge.py" ultracode cancel --run <run_id> --id <node_id> --reason "замена"
python "~/.gemini/antigravity-bridge/bin/agy-bridge.py" ultracode update-node --run <run_id> --id <node_id> --append-prompt "..."
python "~/.gemini/antigravity-bridge/bin/agy-bridge.py" ultracode relay --run <run_id> --to <node_id|all> --text "..."
```

## 3. Директивы воркеров (Zero-Shell) и условные ветки `when`
Любой воркер (даже `mode="text"` или `mode="read-only"` без shell) управляет графом строками в финале ответа:
- `BOARD: @peer-id сообщение` — публикация в `board.jsonl` и доставка в `inboxes/<peer>.jsonl` (с реактивным пробуждением на `--resume`).
- `HANDOFF: {"verdict": "PASS", "cost": 150}` — структурный JSON (до 8 КБ) для потомков, координатора и условий `when`.
- `NEEDS_DECISION: вопрос координатору` — зажигает событие `decision_needed` для `wait-event`.
- `SPAWN_SPEC: {"id": "helper-1", "provider": "opus", "prompt": "..."}` — рождение дочернего воркера строго в пределах потолка привилегий родителя (`mode <= parent.mode`, `mcp_servers` ⊆ родителя, до 4 детей).
- **Условные рёбра (`when`)**: `{"node": "gate-astra", "field": "verdict", "equals": "FAIL"}` (или `"field": "$status"`). Ложная ветка автоматически переходит в `pruned` на **0 токенов** (не ошибка!).
- **Чекпойнты (`"hold": true`)**: узел встаёт на паузу `held` после завершения `depends_on` и шлёт `checkpoint_reached` (авто-релиз через `hold_timeout_sec`, по умолчанию `900s`).

## 4. Безопасный MCP внутри воркеров (`mcp_servers`)
- **Потолок привилегий**: `mcp_servers` (до 3 серверов) и `provider="mcp"` разрешены **только** при `mode="workspace-write"`. Политика узла сверяется с `dag.json` по криптотокену `AGY_ULTRACODE_NODE_TOKEN`.
- **Layer A (по умолчанию для Claude, Codex и `mcp`)**: `code-run-py --stubs runway --all-keys` (`MCP_CODE_MODE_TRANSPORT=stdio`, 0 висящих процессов). Имя стаба: `mcp_stubs.<server>__<tool>(...)`.
- **Layer B (`mcp_native: true` для Claude)**: изолированный временный `--strict-mcp-config --mcp-config`.
- **Paid-Media Cost Gate**: платные генераторы (`runway_generate_*`, `runway_upscale_4k`, `studio_*_generate`) заблокированы (`COST_GATE_BLOCKED`), пока владелец явно не разрешил `paid_media_approved: true`. Бесплатные `runway_can_start` / `runway_estimate_cost` / `runway_profile` работают всегда.
- **Семафор и синглтоны**: не более `3` MCP-узлов одновременно между процессами + эксклюзивный файловый лок для UI-серверов (`playwright-live1/2`, `chrome-devtools`, `figma-console`, `miro-live`).

## 5. Визуальная схема и вызов
- **Авто-включение**: роутер `skill_router_head.py` включает UltraCode v6.8 автоматически на всех задачах `Level 2` и `Level 3` (без ключевого слова «ультракод»), а также по командам `/ultracode` и `/uc`.
- **Живая панель**: экспорт HTML-виджета `@bridge ultracode render-ui --run <run_id>`.
