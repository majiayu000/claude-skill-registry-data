---
name: ai-repo-token-scraper
description: Scraper de alta performance e baixa densidade de tokens para repositórios de IA. Extrai prompts, skills e arquitetura descartando bloat (testes, licenças, imagens, dados brutos) para economia máxima de tokens com Google Gemini e Antigravity.
---

# AI Repo Token Scraper (Economizador de Tokens Antigravity / Gemini)

Esta skill permite inspecionar, extrair e converter repositórios do GitHub (ou locais) em extratos condensados de alta densidade sem poluir o contexto ou gastar tokens desnecessários.

## Quando Utilizar
- O usuário solicita integrar um repositório novo de IA, prompts, agents ou skills sem clonar gigabytes de dados.
- Economizar tokens de contexto do Antigravity IDE e Google Gemini Pro ao ler documentação externa.
- Converter qualquer repositório de IA diretamente em uma **Skill** ou **Prompt** pronto para uso no hub privado.

## Como Executar no Bash

### 1. Extrair e Criar Skill Diretamente
```bash
ai-repo-scraper <owner/repo-ou-url> --as-skill
```
*Exemplo:*
```bash
ai-repo-scraper google-gemini/cookbook --as-skill --max-tokens 3500
```
Salva automaticamente em `skills/scraped-<repo>/SKILL.md`.

### 2. Extrair e Criar Prompt Diretamente
```bash
ai-repo-scraper <owner/repo-ou-url> --as-prompt
```
Salva automaticamente em `prompts/scraped-<repo>/<repo>-prompt.md`.

### 3. Extrair para um Arquivo Personalizado
```bash
ai-repo-scraper <owner/repo-ou-url> -o /caminho/do/arquivo.md --max-tokens 5000
```

### 4. Apenas Visualizar Relatório de Economia de Tokens
```bash
ai-repo-scraper <owner/repo-ou-url>
```

## Benefícios de Engenharia
- **80% a 95% de economia de tokens**: remove markdown badges, seções de licença, HTML boilerplate, imagens e tabelas vazias.
- **Filtro de Alto Valor**: foca exclusivamente em `SKILL.md`, `prompt*.md`, `.cursorrules`, `agents.md`, `tools.py` e arquitetura essencial.
- **Zero Poluição de Workspace**: utiliza a API do GitHub sem clonar pastas pesadas (`node_modules`, `.git`, dados brutos) que causam travamentos na IDE.
