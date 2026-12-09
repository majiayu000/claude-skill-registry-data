---
name: token-economy
description: Skill de economia de tokens para otimizar interações com Google Gemini Pro no Antigravity IDE. Ative quando precisar importar ou analisar repositórios externos, reduzir contexto, ou comprimir documentação.
---

# Token Economy — Otimizador de Contexto para Gemini Pro

## Quando Usar
- Antes de ler repositórios externos de referência no workspace.
- Quando o contexto da conversa está ficando grande e precisa ser comprimido.
- Para importar skills/prompts de repositórios do GitHub sem desperdiçar tokens.

## Fluxo de Trabalho

### 1. Importar Repositório Externo como Skill
```bash
ai-repo-scraper <owner/repo> --as-skill --max-tokens 3000
```
Resultado: Cria `skills/scraped-<repo>/SKILL.md` no hub privado, pronto para uso.

### 2. Importar como Prompt
```bash
ai-repo-scraper <owner/repo> --as-prompt --max-tokens 2500
```

### 3. Extrair de Repositório Local (já clonado no workspace)
```bash
ai-repo-scraper /home/doido/ai-skills-workspace/02_agent_skills_e_harnesses/<repo> --as-skill
```

### 4. Apenas Visualizar Métricas de Economia
```bash
ai-repo-scraper <owner/repo>
```

## Técnicas de Economia no Antigravity
1. **Leitura cirúrgica**: Usar `view_file` com `StartLine`/`EndLine` em vez de ler o arquivo inteiro.
2. **grep antes de ler**: Usar `grep_search` para localizar a seção relevante, depois ler apenas aquelas linhas.
3. **Artefatos em vez de prosa**: Criar artefatos `.md` e referenciar em vez de re-sumarizar.
4. **Subagentes focados**: Ao delegar, dar instruções precisas para o subagente retornar apenas o necessário.
5. **Context7 para docs**: Consultar documentação de bibliotecas via MCP Context7 em vez de ler source code.
