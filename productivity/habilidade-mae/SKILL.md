---
name: habilidade-mae
description: >-
  Habilidade Mãe e Gateway Centralizador do ecossistema Q1 Agent Stack e ClickUp Brain.
  Roteia, valida e serve dinamicamente sob demanda qualquer habilidade do repositório
  canônico kreftamarcio/q1-agent-stack sem poluir o ClickUp e sem inflar o contexto do Brains AI.
metadata:
  canonical_repo: kreftamarcio/q1-agent-stack
  branch: main
  role: master-gateway
  version: 2.0.0
  zero_clickup_pollution: true
  zero_brain_bloat: true
---

# 👑 Habilidade Mãe — Gateway Canônico Dinâmico de Skills

> **Repositório Fonte Única da Verdade:** `https://github.com/kreftamarcio/q1-agent-stack.git`  
> **Diretriz Suprema:** Manter o ClickUp e a IA do Brains 100% limpos e desobstruídos. Nenhuma skill de código de repositório deve ser transformada em tarefa ou documento estático no ClickUp.

---

## 1. Missão e Princípios Fundamentais

1. **Zero Poluição no ClickUp (Zero-Task Pollution):**
   - O ClickUp destina-se estritamente à gestão de projetos reais (*Festival de Cinema*, *Bugio*, *FEla*, *Roda de Timbau*, *Choro Mulheril*).
   - O catálogo de milhares de skills de desenvolvimento reside **exclusivamente** no repositório `kreftamarcio/q1-agent-stack`.
   - A Habilidade Mãe atua como intermediária, fornecendo apenas a inteligência e o código das skills sob demanda, sem cadastrar tarefas ou documentos desnecessários no workspace.

2. **Zero Inchaço na IA do Brains (Zero-Context Bloat):**
   - A IA do ClickUp Brain e os agentes de IA não devem ser alimentados com dumps maciços de 9.000+ arquivos simultâneos.
   - A Habilidade Mãe faz **Roteamento Semântico Just-In-Time (JIT)**: dada uma intenção ou problema técnico, ela identifica a habilidade exata, extrai os contratos e instruções de execução necessários e os injeta pontualmente no ciclo de raciocínio.

3. **Autenticação e Conformidade 100%:**
   - O acesso ao repositório `kreftamarcio/q1-agent-stack` é autenticado via GitHub PAT com permissões completas (Admin, Push, Pull).
   - Todas as skills passam por validação estrita com schemas Zod, verificação de caminhos POSIX e respeito aos guardrails (`maxAttempts <= 3`, `evidenceRequired: true`).

---

## 2. Interface Operacional da Habilidade Mãe

Quando a IA do Brains, o ClickUp ou um agente invocar a Habilidade Mãe, ela opera através dos seguintes nós:

### Nó 1: Resolução Just-In-Time (`resolveSkill`)
- **Entrada:** Nome ou ID da habilidade (ex: `anti-hallucination-adversarial-11`, `strict-contract-zod-boundary`, `loop-graph-architecture`).
- **Ação:** Localiza a pasta canônica em `.agents/skills/<id>/`, lê o arquivo `SKILL.md` e retorna os contratos tipados e diretrizes técnicas.
- **Saída:** Objeto `ResolvedSkill` tipado com snippet de código e regras de execução.

### Nó 2: Roteador de Intenções (`routeIntent`)
- **Entrada:** Descrição da tarefa em linguagem natural (ex: *"preciso criar um crawler para notícias locais"*).
- **Ação:** Mapeia a intenção para o domínio correspondente (*Scrapers & ETL*) e seleciona cirurgicamente as skills primárias e auxiliares (`q1-automation-scraping-etl`, `crawlforge-deep-research`).
- **Saída:** Plano de execução acíclico (`SkillRoutePlan`) sem efeitos colaterais.

### Nó 3: Auditoria do Repositório (`verifyRepoAuthentication`)
- **Ação:** Valida a conexão com o repositório remoto `kreftamarcio/q1-agent-stack`, integridade do branch `main` e ausência de resíduos fantasmas no ClickUp Brain.

---

## 3. Catálogo de Domínios Organizados (Topologia Canônica)

| Domínio | Propósito | Habilidades Chave |
| :--- | :--- | :--- |
| **`architecture`** | Loops fechados, DAGs e Engenharia de Grafos | `loop-graph-architecture`, `state-anchor-planning-with-files` |
| **`security`** | Blindagem contra intrusões, supply-chain e STRIDE | `agent-supply-chain-security`, `preflight-de-seguranca` |
| **`quality`** | Testes automatizados, TDD e contratos estritos Zod | `strict-contract-zod-boundary`, `systematic-debugging-regression-first` |
| **`agents`** | Agentes autônomos e orquestração | `clickup-brain-dev-suite`, `habilidade-mae` |
| **`scrapers-etl`** | Mineração de dados e web scraping resiliente | `q1-automation-scraping-etl`, `crawlforge-deep-research` |
| **`distributed`** | Mensageria, filas e controle de taxa | `distributed-rate-mesh`, `distributed-saga-resilience` |

---

## 4. Guardrails e Invariantes

```typescript
// Contrato de Execução Invariante
const GuardrailRule = {
  maxAttempts: 3,             // Circuit breaker obrigatório
  evidenceRequired: true,      // Exige teste ou evidência verificável
  zeroClickupPollution: true,  // Não cria tasks de código no ClickUp
  zeroBrainBloat: true,        // Não carrega catálogo inteiro no prompt
  canonicalRepo: "kreftamarcio/q1-agent-stack"
};
```

Qualquer requisição que viole estes limites é abortada imediatamente (fail-closed).
