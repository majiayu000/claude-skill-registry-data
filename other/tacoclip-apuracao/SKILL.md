---
name: tacoclip-apuracao
description: Apuração jornalística rigorosa de fontes primárias, detecção de notas oficiais e classificação nos canais canônicos de mídia.
---

# Q1 Skill: TACOCLIP Apuração & Checagem Factual

## 1. Objetivo
Executar a validação primária de fatos contidos em matérias jornalísticas e classificar a publicação no canal correto (EARNED, SHARED, OWNED, etc.).

## 2. Invariantes
1. Fonte primária obrigatória (`primarySourceVerified: true` apenas com URL ou documento auditado).
2. Marcação explícita de incerteza (`comprovado`, `forte-evidência`, `plausível`, `especulativo`).
3. Rejeição de press-releases maquiados como mídia espontânea sem validação independente.

## 3. Quando usar (Triggers de Ativação)
- Ative esta skill quando a tarefa exigir apuração jornalística, conferência de fatos e validação de fontes primárias.
- Gatilho canônico para checagem documental e classificação de canais de mídia em matérias publicadas.

