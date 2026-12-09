---
name: tacoclip
description: Motor de inteligência editorial e clipping de mídia automatizado com classificação por canais canônicos (EARNED, SHARED, OWNED, AGENDA, BROADCAST, RELATED, UNMEASURED) e validação de fontes primárias.
---

# Q1 Skill: TACOCLIP Master Engine (v0.1.0)

## 1. Quando usar (Triggers de Ativação Positivo & Negativo)
- **Gatilho de Acionamento Positivo (Quando invocar):**
  - `taskType`: `monitor_mentions` ou `locate_publications`.
  - Payloads com `clippingBriefing: true` ou `tacoclip: true`.
  - Classificação de canais de mídia (`EARNED`, `SHARED`, `OWNED`, `AGENDA`, `BROADCAST`, `RELATED`, `UNMEASURED`).
  - Verificação de inclusão temporal com precisão e fonte auditada.
  - Auditoria de alegações do tipo `FACT` vinculadas a `evidence_ref`.
- **Acionamento Negativo (Lacuna Declarada no Catálogo):**
  - Redação de press-releases.
  - Pitching e envio para jornalistas.
  - Publicação externa de matérias.
  - Gestão de crise de imagem.
  > *Nota de Roteamento Negativo:* Não há skill no catálogo para essas intenções. O `SkillsBridge` não adiciona o TACOCLIP ao conjunto roteado e registra o motivo em `inputPayload._negativeRoutingReason`. O retorno `routed: true` indica apenas que o roteamento foi executado; ele não aprova política nem inclui a skill recusada.

## 2. Contratos de Entrada & Saída (Zod / TypeScript)
- **Entrada:** `BriefingSchema` contendo `ScopeSchema` (`territory`, `channels`, `startDate`, `endDate`, `keywords`, `client_id`), `targetEntities`, `exclusionKeywords` e `guardrails`.
- **Saída:** `ClippingReportSchema` com `totalItems`, `acceptedCount`, `reviewCount`, `rejectedCount`, array de `CandidateSchema` (união discriminada `candidate` | `validated`) e array de `MatchDecisionSchema`.

## 3. Invariantes & Políticas de Segurança
1. **SSRF Guard (`assertSafeFetchTarget`):** Bloqueio estrito de `localhost`, IPs privados RFC1918, links locais e metadados de cloud (`169.254.169.254`).
2. **Grounding Factual Estrito:** Nenhuma alegação `FACT` é aceita sem `evidence_ref`.
3. **Validação de Prova de Identidade:** Candidatos com status `validated` exigem `identity_proof` em todas as evidências.
4. **Isolamento de Inquilino:** `client_id` do briefing, candidatos e evidências devem ser rigorosamente idênticos.
5. **Reconciliação Matemática:** `acceptedCount + reviewCount + rejectedCount === totalItems`.

## 4. Módulos Especializados Sob Demanda
- `modules/territorio.md`: Delimitação geográfica e regras de veículos locais.
- `modules/apuracao.md`: Apuração factual e checagem de fontes primárias.
- `modules/editor.md`: Curadoria editorial, briefings e tom de voz.
- `modules/avaliacao.md`: Avaliação contínua contra golden sets e medição de alucinação.

## 5. Definition of Done (DoD)
- Tipagem estrita TypeScript (`npm run typecheck` sem erros).
- Cobertura de testes unitários em `src/tacoclip/*.test.ts` (100% verde).
- Fixtures sintéticas particionadas em `evals/tacoclip/fixtures/`.
- Registro formal no `skills/registry.json` com `status: "structurally-verified"` e `behaviorProven: false`.
