---
name: "self-reflect"
description: "Разбор недавних ошибок и паттернов, генерация правок для rules/skills. Триггеры: «проанализируй себя», «какие ошибки повторяются»"
full_description: "Разбор недавних ошибок и паттернов, генерация правок для rules/skills. Триггеры: «проанализируй себя», «какие ошибки повторяются»"
---


# Self-Reflect: Continuous Improvement

Analyze past sessions and errors to generate actionable improvements.

## Process

### Phase 1: Gather Data

> Пустой ответ источника — это НЕ «ошибок не было». Если источник вернул ноль строк
> или его данные старше запрошенного периода, пиши в отчёт строку
> `источник недоступен: <источник> — <причина>` и не заполняй по нему раздел.
> Перед выборкой из локального векторного хранилища или логов всегда проверяй дату
> последнего обновления, чтобы не принять устаревшие записи за текущие.

1. **Recent errors from memory**:
```bash
python ~/.gemini/antigravity-bridge/bin/agy-bridge.py recall "ошибка баг что чинили"
```

2. **Recent decisions**:
```bash
python ~/.gemini/antigravity-bridge/bin/agy-bridge.py recall "решение почему выбрали"
```

3. **Recent learnings**:
```bash
python ~/.gemini/antigravity-bridge/bin/agy-bridge.py recall "паттерн грабли научился"
```

4. **Subagent usage patterns**:
```bash
# Сначала проверь дату обновления лога; если файл устарел — пиши «источник недоступен».
powershell -c "(Get-Item ~/.gemini/antigravity-bridge/state/decisions.jsonl).LastWriteTime"
powershell -c "Get-Content ~/.gemini/antigravity-bridge/state/decisions.jsonl -Tail 50"
```

### Phase 2: Analyze Patterns

For each error/issue found:
1. Has this type of error occurred before?
2. What was the root cause?
3. Could a rule/skill/hook have prevented it?
4. What's the fix pattern?

### Phase 3: Generate Improvements

Categories:
- **New rule** -> add to `~/.gemini/config/` (or `~/.claude/rules/` in Claude Code)
- **Updated routing** -> modify `routing.md` / `skill_aliases.json`
- **New skill** -> add to `~/.gemini/config/skills/`
- **Hook adjustment** -> modify `hooks.json`
- **Memory entry** -> заметка в `~/.gemini/memory/` + указатель в `MEMORY.md` (через `memory-agent`)

### Phase 4: Apply & Save

For each improvement, record the learning in workspace memory (`~/.gemini/memory/` or via your memory tool).

## Report Format

```markdown
# Self-Reflection Report

## Errors Analyzed
1. [Error] -> [Root cause] -> [Fix applied]

## Recurring Patterns
- Pattern: [description]
  - Frequency: N times
  - Improvement: [what to change]

## Improvements Generated
- [ ] [Rule/skill/hook change description]

## Metrics
- Errors analyzed: N
- Patterns found: N
- Improvements proposed: N

## Источники
- <источник>: N записей за период | источник недоступен: <причина>
```

## Rules
- Be honest about mistakes
- Focus on systemic fixes, not one-off patches
- Prioritize by frequency x impact
- Save findings to memory (заметка в `~/.gemini/memory/`)
- Пустой источник называй пустым: «источник недоступен», а не «паттернов не найдено»

## Known Gotchas

- **PowerShell double-quote escaping breaks inline `python -c` and `ssh psql` queries containing square brackets or SQL quotes** → **Fix:** Use single-quoted `python -c '...'` or temporary script files in PowerShell.
