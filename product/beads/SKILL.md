---
name: "beads"
description: "Beads — git-трекер задач и багов для AI-агентов (команды bd). Триггеры: «заведи задачу в beads», «issue tracking», «список задач репо»"
---


# Beads Issue Tracking Skill

> **Attribution**: [Beads](https://github.com/steveyegge/beads) by [Steve Yegge](https://github.com/steveyegge)

## Description

Beads is a git-backed, AI-native issue tracking system. This skill helps AI agents work with Beads effectively.

## When to Use

- Starting a new work session (bd prime → bd ready)
- Creating, updating, or closing issues
- Managing task dependencies
- Running workflow formulas
- Coordinating multi-session work

## Установка — проверить ПЕРВЫМ делом

`bd` — внешний бинарь, вместе с навыком он не приезжает. На этой машине его нет
(проверено 22.08.2026: `command -v bd` пусто, `bd version` → `command not found`,
в `~/go/bin`, `~/.local/bin`, `~/bin`, `%LOCALAPPDATA%/Programs/beads` и в глобальном npm — нет).
Пока он не установлен, **любая команда ниже упадёт**.

```bash
bd version                                          # есть? — работай дальше
go install github.com/steveyegge/beads/cmd/bd@latest   # вариант 1 (рекомендуемый)
npm install -g @beads/bd                               # вариант 2
brew install steveyegge/tap/beads                      # вариант 3 (macOS)
```

Инициализация репозитория под Beads (конфиг, префикс задач) — команда `/beads-init`.

## Quick Reference

### Session Workflow

```bash
# START
bd prime                    # Inject context
bd ready                    # Find available work

# WORK
bd update ID --status in_progress  # Take task
# ... implement ...
bd close ID --reason "Done"        # Complete task
/push patch                        # Commit

# END (MANDATORY!)
bd sync
git push
```

### Issue Creation

```bash
# Basic
bd create "Title" -t type -p priority

# With files (auto-labels)
bd create "Fix button" --files src/components/Button.tsx

# Emergent work
bd create "Found bug" -t bug --deps discovered-from:current-id
```

### Types & Priorities

| Type | When |
|------|------|
| feature | New functionality |
| bug | Bug fix |
| chore | Tech debt, config |
| docs | Documentation |
| test | Tests |
| epic | Group of tasks |

| Priority | Meaning |
|----------|---------|
| 0 | Critical (blocks release) |
| 1 | Critical |
| 2 | High |
| 3 | Medium (default) |
| 4 | Low / backlog |

### Formulas (Workflows)

```bash
bd formula list                                    # List all
bd mol wisp exploration --vars "question=How?"    # Ephemeral
bd mol pour bigfeature --vars "feature_name=auth" # Persistent
bd mol squash WISP_ID                             # Save result
bd mol burn WISP_ID                               # Discard
```

## Resources

See `resources/` for detailed guides:
- COMMANDS_QUICKREF.md - Command cheat sheet
- DECISION_MATRIX.md - When to use what
- WORKFLOWS.md - Common workflows
- SPECKIT_BRIDGE.md - апстримный мост из Spec-kit (в этой системе Spec-kit НЕТ, см. ниже)

## Планирование перед Beads (Spec-kit здесь нет)

Команд `/speckit.specify`, `/speckit.plan`, `/speckit.tasks`, `/speckit.tobeads` в этой системе
не существует — проверено обходом `commands/` и `plugins/` (0 файлов со `speckit` в имени).
Автоматического импорта плана в Beads тоже нет.

Как делается сейчас, для крупной фичи (>1 дня):

1. Спека/PRD → skill `feature-spec` (или команда `/write-spec`).
2. План работ → `superpowers:writing-plans`; целый проект — `/gsd:new-project`.
3. Перенос в Beads — **руками**: на каждую задачу плана `bd create "Title" -t type -p priority`,
   связи через `--deps`. Формат разбивки (фазы, маркеры `[P]`, `[USn]`) и правило «после переноса
   план заморожен, новое — только через `bd create`» описаны в `resources/SPECKIT_BRIDGE.md`
   и остаются полезными.
4. `bd ready` → работа с Beads.

## Links

- [Beads GitHub](https://github.com/steveyegge/beads)
- [CLI Reference](https://github.com/steveyegge/beads/blob/main/docs/CLI_REFERENCE.md)
