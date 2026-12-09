---
name: brain-ai
description: ClickUp Brain AI para Antigravity IDE e Gemini. Ativa os modelos Claude 3 Opus, Claude 3.5 Sonnet e GPT-4o via proxy soberano autenticado (porta 8123). Use para raciocínio cognitivo profundo, arquitetura de sistemas e busca no workspace. Acionado pelo comando de barra /brain-ai ou /brain.
---

# ClickUp Brain AI (Antigravity & Gemini Turbo Integration)

Esta skill conecta o Antigravity IDE e o Google Gemini ao ecossistema do **ClickUp Brain AI**, permitindo consultar modelos de fronteira (**Claude 3 Opus**, **Claude 3.5 Sonnet**, **GPT-4o**) e o banco de conhecimento corporativo do ClickUp diretamente na interface do agente.

## Quando Utilizar
- Resolver problemas de alta complexidade que exigem raciocínio em primeiros princípios (**Claude 3 Opus**).
- Geração de código de alta densidade e tipagem estrita com **Claude 3.5 Sonnet**.
- Análise computacional pesada e conformidade técnica com **GPT-4o Enterprise**.
- Pesquisar tarefas, documentações, discussões e anexos do workspace ClickUp via IA.

## Modos de Execução

### 1. Via Comando de Terminal CLI (Ultrarrápido)
Você pode invocar o Brain AI diretamente no terminal integrado:

```bash
# Modo Claude 3 Opus (Raciocínio Profundo)
brain-ai "Explique a diferença entre RadixAttention e PagedAttention" --opus

# Modo Claude 3.5 Sonnet (Código SOTA)
brain-ai "Escreva um decorador assíncrono de retry com exponential backoff e jitter" --sonnet

# Modo GPT-4o Enterprise (Alta Densidade)
brain-ai "Analise a complexidade assintótica e memory footprint deste trecho" --gpt

# Modo Busca no Workspace (Docs e Tarefas)
brain-ai "Liste as tarefas ativas do projeto" --workspace
```

### 2. Via Chamada HTTP ao Proxy Local (Porta 8123)
O proxy local compatível com a API da OpenAI roda continuamente em `http://127.0.0.1:8123`:

```bash
curl -s -X POST "http://127.0.0.1:8123/v1/chat/completions" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "clickup-brain-opus",
    "messages": [
      {"role": "user", "content": "Sua pergunta técnica aqui"}
    ],
    "stream": false
  }'
```

### 3. Modelos Disponíveis no Endpoint
- `clickup-brain-opus`: Claude 3 Opus (Arquitetura formal e raciocínio profundo)
- `clickup-brain-sonnet`: Claude 3.5 Sonnet (Engenharia de software SOTA)
- `clickup-brain-haiku`: Claude 3.5 Haiku (Respostas instantâneas e micro-ajustes)
- `clickup-brain-gpt-4o`: GPT-4o (Lógica computacional pesada e conformidade)
- `clickup-brain-gpt-4o-mini`: GPT-4o Mini (Síntese rápida)
- `clickup-brain-coder`: Staff Coder & Systems Architect
- `clickup-brain-workspace`: Inteligência semântica de tarefas e docs
- `clickup-brain-sota`: Roteador universal automático

## Garantia Anti-Alucinação (Evidence-First)
Todo retorno do Brain AI deve ser submetido a testes determinísticos locais (`pytest`, `mypy`, `ruff`) antes de ser aceito em arquivos finais de produção.

