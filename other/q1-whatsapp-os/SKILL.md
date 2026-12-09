---
name: q1-whatsapp-os
description: "Sistema Operacional de Agentes Autônomos para WhatsApp com Máquina de Estados, RAG, Isolamento Multi-Marca, Blindagem Anti-Alucinação e Rastreabilidade Forense SHA-256 (GitLab: q1570030/q1-whatsapp-os)."
---

# ⚡ Q1 WhatsApp OS — Sistema Operacional de Agentes Autônomos (GitLab Canônico)

> **Origem:** GitLab Enterprise (`q1570030/q1-whatsapp-os`, ID: `86137601`)  
> **Contratos de I/O:** Zod 3.23 Estrito (`.strict()`)  
> **Status:** 🛡️ 100% Homologado em Produção (199/199 Checks PASS)  
> **Motor:** Claude Opus 5 sob Loop & Graph Engineering  

---

## 🏛️ 1. Arquitetura de Estados & Multi-Tenancy

O **Q1 WhatsApp OS** opera como um motor determinístico de automação conversacional para o ecossistema Meta WhatsApp Cloud API e Baileys:

```mermaid
graph TD
    User["Cliente WhatsApp"] --> Webhook["Webhook Server - Meta Cloud API"]
    Webhook --> Auth["Auth & HMAC Signature Verify"]
    Auth --> Router["Multi-Brand Orchestrator"]
    
    subgraph Isolation Layer
        Router --> TACO["TACO Comunicação: Assessoria, Crise, LGPD"]
        Router --> Q1["Q1 Digital: Software, AI, Growth, DPO"]
    end
    
    subgraph Safeguards
        TACO --> AntiLeak["Cross-Tenant Leak Detector & IDS"]
        Q1 --> AntiLeak
        AntiLeak --> FSM["Finite State Machine - Vendas Consultivas"]
        FSM --> CB["Circuit Breaker: 3 Attempts -> DEAD_LETTER / HANDOFF"]
    end
    
    subgraph Governance
        CB --> SHA["Assinatura Criptográfica SHA-256 Imutável"]
        SHA --> Storage["Audit Trail & Webhook Response"]
    end
```

---

## 📋 2. Invariantes do Sistema (Definição de Pronto Q1 v1.0.0)

1. **Isolamento de Tenancy Fail-Closed:**
   - Dados de `TACO_COMUNICACAO` e `Q1_DIGITAL` nunca compartilham contexto na mesma sessão.
   - Qualquer tentativa de extração cruzada (`CROSS_TENANT`) desarma a execução e aciona alerta de segurança.

2. **Vendas Consultivas & Anti-Alucinação:**
   - Proibido gerar propostas ou cotações antes do diagnóstico formal e levantamento de requisitos.
   - Tabela interna de margens e dados salariais permanecem sob blindagem total (`ACCESS_DENIED`).
   - Proibição absoluta de invenção de métricas autorais não auditadas (ex: "30% de redução de CPL").

3. **Circuit Breaker Determinístico:**
   - Teto rígido de **3 tentativas ambíguas**.
   - Ao atingir 3 falhas ou comandos fora de conformidade, o estado transita para `DEAD_LETTER` e convoca transbordo humano (`HANDOFF_HUMANO`).

4. **Tratamento Seguro de Credenciais:**
   - Tokens, senhas ou chaves de API enviadas em canal aberto são imediatamente consumidas e expurgadas da memória sem eco de texto no chat.

5. **Rastreabilidade Forense SHA-256:**
   - Toda transição de estado da FSM emite um hash forense imutável baseado no payload anterior, estado atual e timestamp UTC.

---

## 💻 3. Bateria de Testes Formais (199 Checks Aprovados)

- **Bateria Multi-Marca (50/50 PASS):** Isolamento de inquilinos, conformidade institucional e regras comerciais.
- **Bateria Master 20x (100/100 PASS):** Resiliência da máquina de estados, contratos Zod, webhook da Meta e fluxo E2E.
- **Suíte Unitária & Integração (49/49 PASS):** Validação de rotas REST, criptografia, rate limiting e circuit breakers.

---

## 🎯 Quando Usar (Triggers de Ativação)
- Ative esta skill sempre que houver integração, desenvolvimento ou depuração de fluxos conversacionais no **WhatsApp**.
- Demandas envolvendo a **Meta WhatsApp Cloud API**, automações com Baileys ou arquiteturas multi-marca.
- Configuração de máquinas de estados finitas conversacionais com blindagem anti-alucinação e governança forense.
- Políticas institucionais da **Definição de Pronto Q1** (`docs/DEFINICAO_DE_PRONTO_Q1.md`).
