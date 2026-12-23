---
disable-model-invocation: true
name: scaffolder
description: >-
  Scaffold and extend Bun and Python CLIs with Signal: intentional output,
  aligned help, flag-first interaction, visible lifecycle logs, verbose
  diagnostics, and bounded file logging. Also covers Vite React web apps,
  full-stack Bun apps, stock shadcn components, and the Tiesen Orange theme. Use when
  starting a project, standardizing its developer experience, or adding one of
  these stacks to an existing project.
---

# Scaffolder

Choose one recipe; load only the references and assets needed for the task. For Bun work, also read [the Bun skill](../bun/SKILL.md) and its task-relevant references. Skip it for Python-only work. Do not install the union of every scaffold.

## Select a scaffold

| Request | Read | Default stack |
| --- | --- | --- |
| Bun or Python command, script, or CLI | [references/cli.md](references/cli.md), then [references/signal.md](references/signal.md) | Native parser, small local output/logger helpers; prompts only when needed |
| Existing Citty CLI or a command tree | CLI recipe plus [references/citty.md](references/citty.md) | Citty command definitions, the same Signal helpers |
| Browser-only app or UI prototype | [references/web.md](references/web.md) | Bun, Vite, React, Tailwind, stock shadcn |
| Bun server plus browser app | [references/web.md](references/web.md) | Bun server logging plus web stack and browser-log forwarding; not the CLI file sink |
| Unsure which shape fits | [references/selection-guide.md](references/selection-guide.md) | Start with the smallest shape that meets the current request |

## Canonical assets

| Asset | Use |
| --- | --- |
| [assets/cli/terminal.ts](assets/cli/terminal.ts), [terminal.py](assets/cli/terminal.py) | Signal results, aligned help, reports, tables, color and stream handling |
| [assets/cli/logger.ts](assets/cli/logger.ts), [logger.py](assets/cli/logger.py) | Visible stages, verbose details, bounded JSONL files, shared run ids |
| [assets/cli/parseargs.ts](assets/cli/parseargs.ts), [argparse_cli.py](assets/cli/argparse_cli.py) | Executable native-parser Bun and Python baselines |
| [assets/cli/signal.test.ts](assets/cli/signal.test.ts), [test_signal.py](assets/cli/test_signal.py) | Output and diagnostic contract tests |
| [assets/cli/test_argparse_cli.py](assets/cli/test_argparse_cli.py) | Python entry-point contracts |
| [assets/logging/logger.ts](assets/logging/logger.ts) | Existing server-only tslog diagnostic asset; not the CLI baseline |
| [assets/web/vite-browser-logger.ts](assets/web/vite-browser-logger.ts) | Route Vite and forwarded browser logs through the timeline logger |
| [assets/web/tiesen-orange.css](assets/web/tiesen-orange.css) | Complete light and dark shadcn theme |

Copy assets into the project instead of rewriting them from memory. Inspect an existing target before replacing anything, and never overwrite a non-empty project or stylesheet without preserving required project-specific behavior.

## Shared defaults

1. Bun owns JavaScript package installation and scripts. Python defaults to `uv run`; preserve a target's required tooling. Follow the CLI recipe's script-to-project path, not a milestone-based rewrite.
2. Prefer native `node:util.parseArgs` or Python `argparse`. Citty is optional for command trees or existing projects; output is parser-independent.
3. Follow Signal. stdout holds results; stderr holds status, progress, diagnostics, warnings, and errors. Color, layout, and interaction are separate decisions. For CLIs with subcommands, default to `tool [OPTIONS] <COMMAND>`; list commands in a separate section. Any usage alternatives MUST have no spaces around `|`. Read Signal's help examples guidance when writing command help.
4. Flags first. Prompt only for missing values, check interactivity, and handle cancellation before writes. No mandatory workflow ceremony.
5. Meaningful lifecycle events are visible by default. Verbose adds detail; file logging retains all levels independently. Long-running/background or expensive commands retain bounded diagnostics by default.
6. Browser code uses `console.warn` and `console.error` with a stable `[scope]` prefix. Vite forwards these into tslog during development.
7. Use stock shadcn components. Theme them through semantic CSS tokens rather than editing generated component files.
8. Add only dependencies and components used by the selected scaffold.
9. Keep failures visible. Record process, network, persistence, retry, and consequential branch boundaries with outcome, duration, and a shared run id. Craft human messages at the call site, not through a generic event-to-prose framework.

## Workflow

1. Inspect the target directory, package manifest, and existing conventions.
2. Select the smallest recipe that covers the request.
3. Refuse destructive replacement unless the user explicitly requested it.
4. Scaffold or extend the project using the recipe and canonical assets.
5. Run the recipe's focused checks, then its final `check` command once.
