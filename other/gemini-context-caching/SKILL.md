---
name: gemini-context-caching
description: Otimização extrema de tokens com Google Gemini Context Caching. Reduz custos de entrada em até 75% e latência a zero para grandes volumes de contexto (documentos, códigos e transcrições) usando google-genai SDK.
---

# 💎 Gemini Context Caching — Economia Extrema de Tokens

O **Gemini Context Caching** permite armazenar na infraestrutura da Google o contexto pesado (documentos, base de código, histórico multi-turn ou transcrições) e reutilizá-lo em múltiplas chamadas com **desconto de até 75%** no custo de tokens de entrada e tempo de resposta instantâneo.

## Requisitos de Ativação
- Modelo: `gemini-3.8-flash` ou `gemini-2.5-pro` (suportado nas contas Google AI Pro).
- Volume mínimo de contexto: 32.768 tokens (ideal para grandes repositórios, bases documentais e specs).

---

## 🛠️ Implementação com o SDK Oficial (`google-genai`)

```python
import os
from google import genai
from google.genai import types

# Inicializar cliente com credenciais do ambiente
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))
MODEL_ID = "gemini-3.8-flash"

# 1. CRIAR CONTEXT CACHE (Carrega uma única vez no cache da Google)
cache = client.caches.create(
    model=MODEL_ID,
    config={
        "contents": [
            # Inserir arquivos pesados, grandes códigos ou bases de conhecimento
            types.Content(
                role="user",
                parts=[types.Part.from_text(text=open("grande_base_codigo.md").read())]
            )
        ],
        "system_instruction": "Você é um Engenheiro Principal especializado em arquitetura de software e otimização.",
        "ttl": "3600s" # 1 hora de vida útil padrão
    }
)

print(f"Tokens em Cache: {cache.usage_metadata.total_token_count}")
print(f"Cache ID: {cache.name}")

# 2. CONSULTAR O MODELO USANDO O CONTEXTO CACHEADO (Economia de até 75%)
response = client.models.generate_content(
    model=MODEL_ID,
    contents="Identifique todas as rotas e funções críticas desta aplicação.",
    config=types.GenerateContentConfig(
        cached_content=cache.name,
        temperature=0.2
    )
)

print(response.text)

# 3. VERIFICAÇÃO EMPÍRICA DE ECONOMIA DE TOKENS
meta = response.usage_metadata
cached_tokens = meta.cached_content_token_count
prompt_tokens = meta.prompt_token_count
actual_billed = prompt_tokens - cached_tokens

print(f"\n📊 Telemetria de Tokens:")
print(f"  • Tokens do Cache (Tarifa reduzida 75%): {cached_tokens}")
print(f"  • Tokens de Entrada Reais Pagos: {actual_billed}")
print(f"  • Tokens de Saída: {meta.candidates_token_count}")

# 4. ATUALIZAR TTL (Se a sessão de trabalho for longa)
client.caches.update(
    name=cache.name,
    config=types.UpdateCachedContentConfig(ttl="7200s") # renova para 2 horas
)

# 5. PURGA / LIMPEZA DO CACHE AO FINAL DA SESSÃO
client.caches.delete(name=cache.name)
print(f"Cache {cache.name} liberado com sucesso.")
```

---

## 🔄 Modo Chat Multi-Turn com Cache

```python
# Inicializar chat amarrado ao cache estático
chat = client.chats.create(
    model=MODEL_ID,
    config={"cached_content": cache.name}
)

# Mensagens subsequentes pagam apenas os tokens da nova pergunta
res1 = chat.send_message("Resuma a arquitetura de banco de dados.")
res2 = chat.send_message("Quais são as potenciais falhas de segurança?")
```

---

## 📐 Métricas de Economia no Antigravity IDE
- **Sem Cache:** Leitura de 100k tokens 10 vezes = 1.000.000 de tokens de entrada cobrados.
- **Com Cache:** 100k tokens indexados 1 vez + 10 perguntas leves (~500 tokens cada) = **Economia efetiva de ~75% de tokens e 0 de reprocessamento**.
