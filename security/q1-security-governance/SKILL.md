---
name: q1-security-governance
description: Hub de segurança de aplicações, modelagem de ameaças STRIDE, conformidade LGPD/GDPR, firewall de supply-chain e auditoria.
---

# 🔒 Q1 Security, Governance & DevSecOps Hub

## 1. Quando usar (Triggers de Ativação)
- Ative para análise de segurança, sanitização de PII, proteção contra injeção e conformidade normativa.
- Total de habilidades especializadas indexadas neste Hub: **176 skills**.
- Execução orientada a contratos Zod, garantindo determinismo, idempotência e ausência de efeitos colaterais.

## 2. Visão Geral e Arquitetura
```mermaid
graph LR
    User([Chamada de Agente]) --> Hub[Q1-SECURITY-GOVERNANCE]
    Hub --> Router[Roteador Semântico / Intent Matcher]
    Router --> Catalog[Catálogo de 176 Habilidades]
    Catalog --> Executor[Execução Idempotente com Circuit Breaker <= 3]
```

## 3. Catálogo de Habilidades (176 Skills Auditadas e Validadas)

| ID da Skill | Nome Canônico | Domínio | Status |
| :--- | :--- | :---: | :---: |
| `adversarial-redteam-probe` | adversarial-redteam-probe | `security` | `validated` |
| `agent-supply-chain-security` | agent-supply-chain-security | `security` | `validated` |
| `ai-code-review` | ai-code-review | `security` | `validated` |
| `formal-verification-state-guard` | formal-verification-state-guard | `security` | `validated` |
| `git-guardrails-claude-code` | git-guardrails-claude-code | `security` | `validated` |
| `golang-security` | golang-security | `security` | `validated` |
| `inventario-ai-bom` | inventario-ai-bom | `security` | `validated` |
| `notebooklm` | notebooklm | `security` | `validated` |
| `path-types` | path-types | `security` | `validated` |
| `pii-guard-lgpd` | pii-guard-lgpd | `security` | `validated` |
| `preflight-de-seguranca` | preflight-de-seguranca | `security` | `validated` |
| `proactive-agent` | proactive-agent | `security` | `validated` |
| `prompt-injection-defense` | prompt-injection-defense | `security` | `validated` |
| `review` | review | `security` | `validated` |
| `security-best-practices` | security-best-practices | `security` | `validated` |
| `security-threat-model` | security-threat-model | `security` | `validated` |
| `supabase-postgres-best-practices` | supabase-postgres-best-practices | `security` | `validated` |
| `threat-model` | threat-model | `security` | `validated` |
| `tool-use-guardrails` | tool-use-guardrails | `security` | `validated` |
| `vuln-scan` | vuln-scan | `security` | `validated` |
| `wizard` | wizard | `security` | `validated` |
| `writing-beats` | writing-beats | `security` | `validated` |
| `writing-shape` | writing-shape | `security` | `validated` |
| `007` | 007 | `security` | `validated` |
| `accesslint-scan` | accesslint-scan | `security` | `validated` |
| `accint-frames` | accint-frames | `security` | `validated` |
| `akf-trust-metadata` | akf-trust-metadata | `security` | `validated` |
| `anti-deception` | anti-deception | `security` | `validated` |
| `anti-reversing-techniques` | anti-reversing-techniques | `security` | `validated` |
| `apple-appstore-reviewer` | apple-appstore-reviewer | `security` | `validated` |
| `atlas-ledger` | atlas-ledger | `security` | `validated` |
| `attack-chain` | attack-chain | `security` | `validated` |
| `attack-tree-construction` | attack-tree-construction | `security` | `validated` |
| `auth-implementation-patterns` | auth-implementation-patterns | `security` | `validated` |
| `avoid-ai-writing` | avoid-ai-writing | `security` | `validated` |
| `aws-compliance-checker` | aws-compliance-checker | `security` | `validated` |
| `aws-secrets-rotation` | aws-secrets-rotation | `security` | `validated` |
| `axiom` | axiom | `security` | `validated` |
| `azure-keyvault-secrets-ts` | azure-keyvault-secrets-ts | `security` | `validated` |
| `azure-security-keyvault-secrets-java` | azure-security-keyvault-secrets-java | `security` | `validated` |
| `backend-security-coder` | backend-security-coder | `security` | `validated` |
| `breakdown-epic-pm` | breakdown-epic-pm | `security` | `validated` |
| `breakdown-feature-prd` | breakdown-feature-prd | `security` | `validated` |
| `browser-extension-reverse` | browser-extension-reverse | `security` | `validated` |
| `bugs-are-annoying` | bugs-are-annoying | `security` | `validated` |
| `carrier-relationship-management` | carrier-relationship-management | `security` | `validated` |
| `cc-skill-security-review` | cc-skill-security-review | `security` | `validated` |
| `code-review-checklist` | code-review-checklist | `security` | `validated` |
| `comprehensive-review-full-review` | comprehensive-review-full-review | `security` | `validated` |
| `container-security-hardening` | container-security-hardening | `security` | `validated` |
| `convex-authz` | convex-authz | `security` | `validated` |
| `convex-env` | convex-env | `security` | `validated` |
| `convex-explain-app` | convex-explain-app | `security` | `validated` |
| `convex-optimize` | convex-optimize | `security` | `validated` |
| `convex-reviewer` | convex-reviewer | `security` | `validated` |
| `convex-seed` | convex-seed | `security` | `validated` |
| `cred-omega` | cred-omega | `security` | `validated` |
| `crossframe-public` | crossframe-public | `security` | `validated` |
| `customs-trade-compliance` | customs-trade-compliance | `security` | `validated` |
| `cyber-audit` | cyber-audit | `security` | `validated` |
| `database-security` | database-security | `security` | `validated` |
| `dependency-management-deps-audit` | dependency-management-deps-audit | `security` | `validated` |
| `developer-churn` | developer-churn | `security` | `validated` |
| `django-access-review` | django-access-review | `security` | `validated` |
| `email-security` | email-security | `security` | `validated` |
| `ethical-hacking-methodology` | ethical-hacking-methodology | `security` | `validated` |
| `event-staffing-compliance` | event-staffing-compliance | `security` | `validated` |
| `fda-food-safety-auditor` | fda-food-safety-auditor | `security` | `validated` |
| `fda-medtech-compliance-auditor` | fda-medtech-compliance-auditor | `security` | `validated` |
| `file-path-traversal` | file-path-traversal | `security` | `validated` |
| `find-bugs` | find-bugs | `security` | `validated` |
| `firebase` | firebase | `security` | `validated` |
| `firebase-security-rules-auditor` | firebase-security-rules-auditor | `security` | `validated` |
| `firmware-analyst` | firmware-analyst | `security` | `validated` |
| `fix-review` | fix-review | `security` | `validated` |
| `flowstudio-power-automate-governance` | flowstudio-power-automate-governance | `security` | `validated` |
| `frontend-mobile-security-xss-scan` | frontend-mobile-security-xss-scan | `security` | `validated` |
| `frontend-security-coder` | frontend-security-coder | `security` | `validated` |
| `fsi-compliance-checker` | fsi-compliance-checker | `security` | `validated` |
| `gdpr-data-handling` | gdpr-data-handling | `security` | `validated` |
| `gha-security-review` | gha-security-review | `security` | `validated` |
| `hardware-security` | hardware-security | `security` | `validated` |
| `html-injection-testing` | html-injection-testing | `security` | `validated` |
| `idor-testing` | idor-testing | `security` | `validated` |
| `impediment-prioritization` | impediment-prioritization | `security` | `validated` |
| `indexing-issue-auditor` | indexing-issue-auditor | `security` | `validated` |
| `ios-developer` | ios-developer | `security` | `validated` |
| `k8s-security-policies` | k8s-security-policies | `security` | `validated` |
| `kotler-macro-analyzer` | kotler-macro-analyzer | `security` | `validated` |
| `landing-page-conversion-audit` | landing-page-conversion-audit | `security` | `validated` |
| `laravel-security-audit` | laravel-security-audit | `security` | `validated` |
| `leiloeiro-edital` | leiloeiro-edital | `security` | `validated` |
| `linux-privilege-escalation` | linux-privilege-escalation | `security` | `validated` |
| `longbridge-market-data` | longbridge-market-data | `security` | `validated` |
| `loopy` | loopy | `security` | `validated` |
| `luna` | luna | `security` | `validated` |
| `mathguard` | mathguard | `security` | `validated` |
| `metasploit-framework` | metasploit-framework | `security` | `validated` |
| `mobile-security-coder` | mobile-security-coder | `security` | `validated` |
| `mock-hunter` | mock-hunter | `security` | `validated` |
| `mtls-configuration` | mtls-configuration | `security` | `validated` |
| `multiplayer` | multiplayer | `security` | `validated` |
| `odoo-module-developer` | odoo-module-developer | `security` | `validated` |
| `odoo-security-rules` | odoo-security-rules | `security` | `validated` |
| `ot-ics` | ot-ics | `security` | `validated` |
| `pagespeed-enhancer` | pagespeed-enhancer | `security` | `validated` |
| `patch-diff-exploit` | patch-diff-exploit | `security` | `validated` |
| `payment-integration` | payment-integration | `security` | `validated` |
| `pc-games` | pc-games | `security` | `validated` |
| `pentest-checklist` | pentest-checklist | `security` | `validated` |
| `pentest-commands` | pentest-commands | `security` | `validated` |
| `persona-it-admin` | persona-it-admin | `security` | `validated` |
| `plaid-fintech` | plaid-fintech | `security` | `validated` |
| `privacy-by-design` | privacy-by-design | `security` | `validated` |
| `privacy-mask` | privacy-mask | `security` | `validated` |
| `production-audit` | production-audit | `security` | `validated` |
| `production-code-audit` | production-code-audit | `security` | `validated` |
| `protocol-reverse` | protocol-reverse | `security` | `validated` |
| `protocol-reverse-engineering` | protocol-reverse-engineering | `security` | `validated` |
| `radio-sdr` | radio-sdr | `security` | `validated` |
| `red-team-tactics` | red-team-tactics | `security` | `validated` |
| `sast-configuration` | sast-configuration | `security` | `validated` |
| `scanning-tools` | scanning-tools | `security` | `validated` |
| `secret-scanning` | secret-scanning | `security` | `validated` |
| `secrets-management` | secrets-management | `security` | `validated` |
| `security-and-hardening` | security-and-hardening | `security` | `validated` |
| `security-auditor` | security-auditor | `security` | `validated` |
| `security-bluebook-builder` | security-bluebook-builder | `security` | `validated` |
| `security-checklist` | security-checklist | `security` | `validated` |
| `security-compliance-compliance-check` | security-compliance-compliance-check | `security` | `validated` |
| `security-requirement-extraction` | security-requirement-extraction | `security` | `validated` |
| `security-review` | security-review | `security` | `validated` |
| `security-scanning-security-dependencies` | security-scanning-security-dependencies | `security` | `validated` |
| `security-scanning-security-hardening` | security-scanning-security-hardening | `security` | `validated` |
| `security-scanning-security-sast` | security-scanning-security-sast | `security` | `validated` |
| `server-management` | server-management | `security` | `validated` |
| `setup` | qdrant-monitoring-setup | `security` | `validated` |
| `setup-help` | setup-help | `security` | `validated` |
| `sharp-edges` | sharp-edges | `security` | `validated` |
| `shodan-reconnaissance` | shodan-reconnaissance | `security` | `validated` |
| `skill-audit` | skill-audit | `security` | `validated` |
| `skill-security-audit` | skill-security-audit | `security` | `validated` |
| `skill-sentinel` | skill-sentinel | `security` | `validated` |
| `slo-implementation` | slo-implementation | `security` | `validated` |
| `solidity-security` | solidity-security | `security` | `validated` |
| `spec-to-code-compliance` | spec-to-code-compliance | `security` | `validated` |
| `sql-injection-testing` | sql-injection-testing | `security` | `validated` |
| `ssh-penetration-testing` | ssh-penetration-testing | `security` | `validated` |
| `stride-analysis-patterns` | stride-analysis-patterns | `security` | `validated` |
| `supply-chain-risk-auditor` | supply-chain-risk-auditor | `security` | `validated` |
| `tenant-scaling` | qdrant-tenant-scaling | `security` | `validated` |
| `the-honoured-one` | the-honoured-one | `security` | `validated` |
| `thick-client` | thick-client | `security` | `validated` |
| `threat-mitigation-mapping` | threat-mitigation-mapping | `security` | `validated` |
| `threat-model-analyst` | threat-model-analyst | `security` | `validated` |
| `threat-modeling-expert` | threat-modeling-expert | `security` | `validated` |
| `tm7-threat-model` | tm7-threat-model | `security` | `validated` |
| `top-web-vulnerabilities` | top-web-vulnerabilities | `security` | `validated` |
| `variant-analysis` | variant-analysis | `security` | `validated` |
| `varlock` | varlock | `security` | `validated` |
| `varlock-claude-skill` | varlock-claude-skill | `security` | `validated` |
| `vibe-code-auditor` | vibe-code-auditor | `security` | `validated` |
| `vulnerability-scanner` | vulnerability-scanner | `security` | `validated` |
| `warehouse` | warehouse | `security` | `validated` |
| `wcag-audit-patterns` | wcag-audit-patterns | `security` | `validated` |
| `wifi-wireless` | wifi-wireless | `security` | `validated` |
| `windows-ad` | windows-ad | `security` | `validated` |
| `windows-privilege-escalation` | windows-privilege-escalation | `security` | `validated` |
| `wireshark-analysis` | wireshark-analysis | `security` | `validated` |
| `wordpress` | wordpress | `security` | `validated` |
| `wordpress-penetration-testing` | wordpress-penetration-testing | `security` | `validated` |
| `workflow-automation` | workflow-automation | `security` | `validated` |
| `wp-guard` | wp-guard | `security` | `validated` |
| `writing-guidelines` | writing-guidelines | `security` | `validated` |
| `xss-html-injection` | xss-html-injection | `security` | `validated` |
| `zeroize-audit` | zeroize-audit | `security` | `validated` |

## 4. Invariantes de Execução
1. **Contratos Zod Estritos:** Validação de entradas e saídas antes e após a execução.
2. **Isolamento de Efeitos:** Execução idempotente sem poluição do estado global.
3. **Resiliência e Fallback:** Circuit breaker configurado com teto de 3 retentativas.
