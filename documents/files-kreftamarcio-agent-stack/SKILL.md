---
name: beta-probe
description: Scans every Markdown file under docs/ for relative links whose target path does not exist in the git tree, reporting the source line of each dangling reference.
license: MIT
compatibility: Node >= 20, zero dependencies
metadata:
  family: docs-integrity
allowed-tools: Read Grep Bash(node *)
---

# beta-probe

## Quando invocar
Quando um pull request modifica arquivos `.md` em `docs/` ou o `README.md`.

## Procedimento
Executar `node beta-probe.test.mjs`; falha listando cada link cujo alvo não existe.

## Limitações
Não segue links externos (http) nem âncoras internas de cabeçalho.
