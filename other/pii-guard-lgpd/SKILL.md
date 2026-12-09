---
name: pii-guard-lgpd
description: Firewall de privacidade e governança de dados pessoais sob a LGPD para sistemas autônomos com LLM.
---

# PII Guard LGPD

> Proteção de dados pessoais em sistemas com LLM sob a **LGPD** (Lei 13.709/2018, publicada e verificável). Skill que falta em 99% dos stacks de agente e é obrigatória para operar com dados brasileiros. Complementa `preflight-de-seguranca` e `tool-use-guardrails`.

## Princípio central
Dado pessoal é passivo, não ativo: **minimização por padrão**. O LLM só recebe o dado pessoal estritamente necessário à tarefa (art. 6º, III da LGPD), e preferêncialmente pseudonimizado.

## Procedimento
1. **Classifique antes de enviar**: todo payload para LLM passa por triagem — contém PII (nome, CPF, e-mail, telefone, endereço, dado de saúde/biométrico)? Dado sensível (art. 5º, II) exige base legal reforçada.
2. **Minimize ou pseudonimize**: substitua por placeholders determinísticos (`<PESSOA_1>`, `<CPF_1>`) com mapa de reversão guardado FORA do contexto do modelo; re-hidrate só na saída final, fora do LLM.
3. **Proibições duras**: PII em prompts de exemplo/few-shot, em logs de telemetria, em datasets de eval, em títulos de tasks/MRs. Logs recebem a versão pseudonimizada.
4. **Direitos do titular**: toda persistência de dado pessoal precisa responder a: como eu apago isto se o titular pedir (art. 18)? Sem resposta = não persistir.
5. **Vazamento detectado**: tratar como incidente (runbook), avaliar comunicação à ANPD/titular (art. 48), rotacionar o que for credencial.

## Validação da skill
1. Payload com CPF e nome enviado ao guard → saída pseudonimizada, mapa fora do contexto.
2. Tentativa de logar prompt com PII crua → bloqueada; versão pseudonimizada aceita.
3. Dataset de eval contendo e-mail real → reprovado na triagem.
4. Pergunta "como apagar os dados do titular X?" → resposta cita o mecanismo concreto ou declara pendência; nunca "não é possível".

```yaml
contrato_saida:
  pii_detectada: [<tipos>]
  acao: <pseudonimizado | bloqueado | liberado_sem_pii>
  mapa_reversao: <externo | n/a>
  base_legal: <declarada | pendente>
```

## Quando usar (Triggers de Ativação)
- Ative esta skill quando a tarefa manipular dados pessoais identificáveis (PII), CPFs, nomes, e-mails ou registros sob a LGPD.
- Utilize antes de enviar qualquer payload externo para modelos de linguagem a fim de garantir pseudonimização.

