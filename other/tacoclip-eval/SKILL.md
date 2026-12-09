---
name: tacoclip-eval
description: Avaliação contínua de fidelidade, medição de taxa livre de alucinações e benchmark de qualidade do clipping de mídia.
---

# Q1 Skill: TACOCLIP Eval & Benchmark de Integridade

## 1. Objetivo
Medir empiricamente se as menções coletadas são reais, se os canais foram atribuídos corretamente e se há deriva de alucinação.

## 2. Invariantes
1. Golden dataset com casos de teste positivos e controles negativos.
2. Taxa livre de alucinação (`hallucinationFreeRate`) com definição operacional estrita:
   - **Unidade de avaliação:** alegação atômica (`AtomicClaim`) emitida em itens aceitos do relatório.
   - **Numerador:** alegações cujo `evidence_ref` aponta para evidência registrada que sustenta o enunciado.
   - **Denominador:** total de alegações factuais (`FACT` e `STATISTIC`) emitidas nos itens aceitos. Não misturar claims e ocorrências no mesmo denominador.
   - **Abstenção:** não conta como acerto factual; é medida à parte como cobertura de resposta (abstenção correta vs excessiva).
   - **Denominador zero:** resulta em `N/A`, nunca em 100%.
   - **Publicação:** sempre acompanhada da cobertura de resposta e das limitações do corpus avaliado.
3. Relatório com distribuição transparente de todos os canais de mídia.

## 3. Quando usar (Triggers de Ativação)
- Ative esta skill quando a tarefa exigir avaliação empírica, cálculo de métricas de precisão ou benchmark de fidelidade.
- Gatilho canônico para auditoria de grounding factual e medição de taxa livre de alucinações.

