---
name: q1-agents-software-eng
description: Hub de habilidades de desenvolvimento de software, arquitetura de sistemas, engenharia de código full-stack e refatoração.
---

# 💻 Q1 Software Engineering & Architecture Hub

## 1. Quando usar (Triggers de Ativação)
- Ative para desenvolvimento full-stack, refatoração de código, padrões de projeto e microsserviços.
- Total de habilidades especializadas indexadas neste Hub: **280 skills**.
- Execução orientada a contratos Zod, garantindo determinismo, idempotência e ausência de efeitos colaterais.

## 2. Visão Geral e Arquitetura
```mermaid
graph LR
    User([Chamada de Agente]) --> Hub[Q1-AGENTS-SOFTWARE-ENG]
    Hub --> Router[Roteador Semântico / Intent Matcher]
    Router --> Catalog[Catálogo de 280 Habilidades]
    Catalog --> Executor[Execução Idempotente com Circuit Breaker <= 3]
```

## 3. Catálogo de Habilidades (280 Skills Auditadas e Validadas)

| ID da Skill | Nome Canônico | Domínio | Status |
| :--- | :--- | :---: | :---: |
| `repo-intake-and-plan` | repo-intake-and-plan | `agents` | `validated` |
| `retro` | retro | `agents` | `validated` |
| `review-63c0c4fffd98` | review | `agents` | `validated` |
| `review-93a55e958b8d` | review | `agents` | `validated` |
| `review-agent` | review-agent | `agents` | `validated` |
| `review-agent-fd8e93cfdef6` | review-agent | `agents` | `validated` |
| `review-duplication-4de8fded5ef6` | review-duplication | `agents` | `validated` |
| `sample-plugin-31630210a4ca` | sample-plugin | `agents` | `validated` |
| `screenshot-49a491b21676` | screenshot | `agents` | `validated` |
| `security-best-practices-24f5297fd6b8` | security-best-practices | `agents` | `validated` |
| `security-ownership-map-ab9b113ab32f` | security-ownership-map | `agents` | `validated` |
| `security-threat-model-547b882e990e` | security-threat-model | `agents` | `validated` |
| `sentry-301c65d7aee2` | sentry | `agents` | `validated` |
| `session-report` | session-report | `agents` | `validated` |
| `session-report-7e0967fcfbb6` | session-report | `agents` | `validated` |
| `setup-matt-pocock-skills` | setup-matt-pocock-skills | `agents` | `validated` |
| `shadcn-ui-fadaa95a25ba` | shadcn-ui | `agents` | `validated` |
| `simplify-158bed44bb00` | simplify | `agents` | `validated` |
| `site-md-431d24f08216` | site-md | `agents` | `validated` |
| `skill-creator-089aded722a9` | skill-creator | `agents` | `validated` |
| `skill-creator-10726ebc2de0` | skill-creator | `agents` | `validated` |
| `skill-creator-920f617c2427` | skill-creator | `agents` | `validated` |
| `skill-creator-a67df168c529` | skill-creator | `agents` | `validated` |
| `skill-creator-e26a5bfbef3d` | skill-creator | `agents` | `validated` |
| `skill-development` | Skill Development | `agents` | `validated` |
| `skill-development-1f1e6cda8983` | Skill Development | `agents` | `validated` |
| `skill-development-3c0bdc35055c` | skill-development | `agents` | `validated` |
| `skill-installer-99ba4329b014` | skill-installer | `agents` | `validated` |
| `skill-installer-9d0f3c4d5bac` | skill-installer | `agents` | `validated` |
| `slack-gif-creator-78a0685feb19` | slack-gif-creator | `agents` | `validated` |
| `speech` | speech | `agents` | `validated` |
| `speech-55119c360924` | speech | `agents` | `validated` |
| `standard-agentic-commerce-engine` | standard-agentic-commerce-engine | `agents` | `validated` |
| `stitch-code-to-design-fa63dcd8b5e2` | stitch::code-to-design | `agents` | `validated` |
| `stitch-extract-design-md-51d5ce165ece` | stitch::extract-design-md | `agents` | `validated` |
| `stitch-extract-static-html-789b80f5f276` | stitch::extract-static-html | `agents` | `validated` |
| `stitch-generate-design-0e43c265889b` | stitch::generate-design | `agents` | `validated` |
| `stitch-manage-design-system-936227e56fc3` | stitch::manage-design-system | `agents` | `validated` |
| `stitch-react-components-0809bca47f4d` | stitch::react-components | `agents` | `validated` |
| `stitch-react-native-cadd48fb3e99` | stitch::react-native | `agents` | `validated` |
| `stitch-upload-to-stitch-d2b5c5546889` | stitch::upload-to-stitch | `agents` | `validated` |
| `string-reviewer` | string-reviewer | `agents` | `validated` |
| `string-reviewer-85aa52a9210d` | string-reviewer | `agents` | `validated` |
| `structured-debugging-9f9f71272a65` | structured-debugging | `agents` | `validated` |
| `stuck` | stuck | `agents` | `validated` |
| `stuck-bd6477d2dddf` | stuck | `agents` | `validated` |
| `sub-skill-f9d7eaa726de` | sub-skill | `agents` | `validated` |
| `subagent-driven-development` | subagent-driven-development | `agents` | `validated` |
| `sync-changelog-73c56d395c1d` | sync-changelog | `agents` | `validated` |
| `synonyms` | synonyms | `agents` | `validated` |
| `synonyms-03d1405fe248` | synonyms | `agents` | `validated` |
| `synonyms-17c31271ba2f` | synonyms | `agents` | `validated` |
| `taste-design-a3498d9d76a2` | taste-design | `agents` | `validated` |
| `template` | template-skill | `agents` | `validated` |
| `template-skill-76036da7c5f9` | template-skill | `agents` | `validated` |
| `terminal-capture-f38dad6acc3d` | terminal-capture | `agents` | `validated` |
| `test-tui` | test-tui | `agents` | `validated` |
| `test-tui-cafd28a65547` | test-tui | `agents` | `validated` |
| `theme-factory-0fce23e2dbfd` | theme-factory | `agents` | `validated` |
| `threat-model-b6179fdeb43b` | threat-model | `agents` | `validated` |
| `tmux-real-user-testing-470eebbe40b5` | tmux-real-user-testing | `agents` | `validated` |
| `tools-b93efc150031` | tools | `agents` | `validated` |
| `transcribe` | transcribe | `agents` | `validated` |
| `transcribe-ce640b8d1790` | transcribe | `agents` | `validated` |
| `translate-docs-6b10518de6db` | translate-docs | `agents` | `validated` |
| `translate-docs-6ea3e7d80330` | translate-docs | `agents` | `validated` |
| `triage-426492d9be53` | triage | `agents` | `validated` |
| `triage-9efba8fdcc28` | triage | `agents` | `validated` |
| `tui-tester` | tui-tester | `agents` | `validated` |
| `tui-tester-541c60d7a924` | tui-tester | `agents` | `validated` |
| `turnstile-spin` | turnstile-spin | `agents` | `validated` |
| `update-v8-version-665008bddc26` | update-v8-version | `agents` | `validated` |
| `using-superpowers` | using-superpowers | `agents` | `validated` |
| `vercel-deploy-aa4a9f681bba` | vercel-deploy | `agents` | `validated` |
| `verify-97f14cbaa87d` | verify | `agents` | `validated` |
| `verify-pr-210e8a45b547` | verify-pr | `agents` | `validated` |
| `vuln-scan-5926b07a2ce6` | vuln-scan | `agents` | `validated` |
| `wait-what` | wait-what | `agents` | `validated` |
| `wayfinder` | wayfinder | `agents` | `validated` |
| `web-artifacts-builder-ca5b538de30f` | web-artifacts-builder | `agents` | `validated` |
| `webapp-testing-726e862b1a49` | webapp-testing | `agents` | `validated` |
| `weixin-channel-setup-a2606f4ed15d` | weixin-channel-setup | `agents` | `validated` |
| `winui-app-561b90203176` | winui-app | `agents` | `validated` |
| `workflow-creator` | workflow-creator | `agents` | `validated` |
| `workflow-creator-484d924c026e` | workflow-creator | `agents` | `validated` |
| `worktree-status-1ab742186ce5` | worktree-status | `agents` | `validated` |
| `wrap-up-b705b8b7bed0` | wrap-up | `agents` | `validated` |
| `write-tui-30cbf4d9126c` | write-tui | `agents` | `validated` |
| `writing-for-agents` | writing-for-agents | `agents` | `validated` |
| `writing-hookify-rules-a8e23d95b1c9` | writing-hookify-rules | `agents` | `validated` |
| `writing-hookify-rules-c691f8e58784` | Writing Hookify Rules | `agents` | `validated` |
| `xlsx-6987e55d1860` | xlsx | `agents` | `validated` |
| `xlsx-df05bebcf47f` | xlsx | `agents` | `validated` |
| `yeet-92715c102a65` | yeet | `agents` | `validated` |
| `youtube-transcript-extractor-3e0f360553cd` | YouTube Transcript Extractor | `agents` | `validated` |
| `zvec-grep-install` | zvec-grep-install | `agents` | `validated` |
| `zvec-grep-install-ea19deca56fa` | zvec-grep-install | `agents` | `validated` |
| `10-andruia-skill-smith` | 10-andruia-skill-smith | `agents` | `validated` |
| `acreadiness-assess` | acreadiness-assess | `agents` | `validated` |
| `acreadiness-generate-instructions` | acreadiness-generate-instructions | `agents` | `validated` |
| `acreadiness-policy` | acreadiness-policy | `agents` | `validated` |
| `agent-creator` | agent-creator | `agents` | `validated` |
| `agent-governance` | agent-governance | `agents` | `validated` |
| `agent-manager-skill` | agent-manager-skill | `agents` | `validated` |
| `agent-orchestration-improve-agent` | agent-orchestration-improve-agent | `agents` | `validated` |
| `agent-owasp-compliance` | agent-owasp-compliance | `agents` | `validated` |
| `agent-qa-authoring` | agent-qa-authoring | `agents` | `validated` |
| `agent-qa-debug-fix` | agent-qa-debug-fix | `agents` | `validated` |
| `agent-qa-result-triage` | agent-qa-result-triage | `agents` | `validated` |
| `agent-self-scheduling` | agent-self-scheduling | `agents` | `validated` |
| `agent-squad` | agent-squad | `agents` | `validated` |
| `agent-supply-chain` | agent-supply-chain | `agents` | `validated` |
| `agent-tool-builder` | agent-tool-builder | `agents` | `validated` |
| `agentcore` | agentcore | `agents` | `validated` |
| `agentflow` | agentflow | `agents` | `validated` |
| `agentfolio` | agentfolio | `agents` | `validated` |
| `agentphone` | agentphone | `agents` | `validated` |
| `agents-generator` | agents-generator | `agents` | `validated` |
| `agents-md` | agents-md | `agents` | `validated` |
| `ai-agent-development` | ai-agent-development | `agents` | `validated` |
| `ai-agents-architect` | ai-agents-architect | `agents` | `validated` |
| `ai-dev-jobs-mcp` | ai-dev-jobs-mcp | `agents` | `validated` |
| `ai-engineer` | ai-engineer | `agents` | `validated` |
| `ai-engineering-toolkit` | ai-engineering-toolkit | `agents` | `validated` |
| `ai-md` | ai-md | `agents` | `validated` |
| `ai-ml` | ai-ml | `agents` | `validated` |
| `ai-native-cli` | ai-native-cli | `agents` | `validated` |
| `ai-product` | ai-product | `agents` | `validated` |
| `ai-prompt-engineering-safety-review` | ai-prompt-engineering-safety-review | `agents` | `validated` |
| `ai-wrapper-product` | ai-wrapper-product | `agents` | `validated` |
| `aider-delegate` | aider-delegate | `agents` | `validated` |
| `airtable-automation` | airtable-automation | `agents` | `validated` |
| `amazon-alexa` | amazon-alexa | `agents` | `validated` |
| `amplitude-automation` | amplitude-automation | `agents` | `validated` |
| `anti-sycophancy` | anti-sycophancy | `agents` | `validated` |
| `antigravity-agent-manager` | antigravity-agent-manager | `agents` | `validated` |
| `aomi-transact` | aomi-transact | `agents` | `validated` |
| `api-security-best-practices` | api-security-best-practices | `agents` | `validated` |
| `apify-audience-analysis` | apify-audience-analysis | `agents` | `validated` |
| `apify-competitor-intelligence` | apify-competitor-intelligence | `agents` | `validated` |
| `apify-influencer-discovery` | apify-influencer-discovery | `agents` | `validated` |
| `apify-lead-generation` | apify-lead-generation | `agents` | `validated` |
| `apify-market-research` | apify-market-research | `agents` | `validated` |
| `apify-trend-analysis` | apify-trend-analysis | `agents` | `validated` |
| `apple-notes-search` | apple-notes-search | `agents` | `validated` |
| `application-performance-performance-optimization` | application-performance-performance-optimization | `agents` | `validated` |
| `arch-linux-triage` | arch-linux-triage | `agents` | `validated` |
| `arize-ai-provider-integration` | arize-ai-provider-integration | `agents` | `validated` |
| `arize-instrumentation` | arize-instrumentation | `agents` | `validated` |
| `arize-prompt-optimization` | arize-prompt-optimization | `agents` | `validated` |
| `arrowspace` | arrowspace | `agents` | `validated` |
| `asana-automation` | asana-automation | `agents` | `validated` |
| `auri-core` | auri-core | `agents` | `validated` |
| `auto-research` | auto-research | `agents` | `validated` |
| `automated-triage` | automated-triage | `agents` | `validated` |
| `autonomous-agent-patterns` | autonomous-agent-patterns | `agents` | `validated` |
| `autonomous-agents` | autonomous-agents | `agents` | `validated` |
| `awareness-stage-mapper` | awareness-stage-mapper | `agents` | `validated` |
| `azure-ai-agents-persistent-dotnet` | azure-ai-agents-persistent-dotnet | `agents` | `validated` |
| `azure-ai-projects-dotnet` | azure-ai-projects-dotnet | `agents` | `validated` |
| `azure-ai-projects-ts` | azure-ai-projects-ts | `agents` | `validated` |
| `bamboohr-automation` | bamboohr-automation | `agents` | `validated` |
| `basecamp-automation` | basecamp-automation | `agents` | `validated` |
| `bdistill-behavioral-xray` | bdistill-behavioral-xray | `agents` | `validated` |
| `bdistill-knowledge-extraction` | bdistill-knowledge-extraction | `agents` | `validated` |
| `bilig-workpaper` | bilig-workpaper | `agents` | `validated` |
| `bill-gates` | bill-gates | `agents` | `validated` |
| `binary-diff` | binary-diff | `agents` | `validated` |
| `blockrun` | blockrun | `agents` | `validated` |
| `boost-prompt` | boost-prompt | `agents` | `validated` |
| `box-automation` | box-automation | `agents` | `validated` |
| `brave-man` | brave-man | `agents` | `validated` |
| `browser-harness` | browser-harness | `agents` | `validated` |
| `browser-testing-with-devtools` | browser-testing-with-devtools | `agents` | `validated` |
| `bug-hunt-swarm` | bug-hunt-swarm | `agents` | `validated` |
| `buywhere-product-catalog` | buywhere-product-catalog | `agents` | `validated` |
| `c4-architecture-c4-architecture` | c4-architecture-c4-architecture | `agents` | `validated` |
| `c4-component` | c4-component | `agents` | `validated` |
| `c4-context` | c4-context | `agents` | `validated` |
| `cal-com-automation` | cal-com-automation | `agents` | `validated` |
| `calendly-automation` | calendly-automation | `agents` | `validated` |
| `caveman-discover` | caveman-discover | `agents` | `validated` |
| `caveman-learn` | caveman-learn | `agents` | `validated` |
| `caveman-manage` | caveman-manage | `agents` | `validated` |
| `caveman-setup` | caveman-setup | `agents` | `validated` |
| `centos-linux-triage` | centos-linux-triage | `agents` | `validated` |
| `chrome-devtools` | chrome-devtools | `agents` | `validated` |
| `clarity-gate` | clarity-gate | `agents` | `validated` |
| `clarvia-aeo-check` | clarvia-aeo-check | `agents` | `validated` |
| `claude-code-expert` | claude-code-expert | `agents` | `validated` |
| `claude-code-guide` | claude-code-guide | `agents` | `validated` |
| `claude-delegate` | claude-delegate | `agents` | `validated` |
| `claude-in-chrome-troubleshooting` | claude-in-chrome-troubleshooting | `agents` | `validated` |
| `claude-monitor` | claude-monitor | `agents` | `validated` |
| `claude-scientific-skills` | claude-scientific-skills | `agents` | `validated` |
| `claude-speed-reader` | claude-speed-reader | `agents` | `validated` |
| `claude-win11-speckit-update-skill` | claude-win11-speckit-update-skill | `agents` | `validated` |
| `clean-code-guard` | clean-code-guard | `agents` | `validated` |
| `close-automation` | close-automation | `agents` | `validated` |
| `coda-automation` | coda-automation | `agents` | `validated` |
| `codex-delegate` | codex-delegate | `agents` | `validated` |
| `codex-fable5` | codex-fable5 | `agents` | `validated` |
| `codex-pet` | codex-pet | `agents` | `validated` |
| `codex-profiles` | codex-profiles | `agents` | `validated` |
| `codex-subagent` | codex-subagent | `agents` | `validated` |
| `commandcode-delegate` | commandcode-delegate | `agents` | `validated` |
| `computer-use-agents` | computer-use-agents | `agents` | `validated` |
| `computer-use-hybrid` | computer-use-hybrid | `agents` | `validated` |
| `confluence-automation` | confluence-automation | `agents` | `validated` |
| `context-agent` | context-agent | `agents` | `validated` |
| `context-engineering` | context-engineering | `agents` | `validated` |
| `context-guardian` | context-guardian | `agents` | `validated` |
| `context-kit` | context-kit | `agents` | `validated` |
| `context-management-context-save` | context-management-context-save | `agents` | `validated` |
| `context-manager` | context-manager | `agents` | `validated` |
| `context-window-management` | context-window-management | `agents` | `validated` |
| `continual-learning` | continual-learning | `agents` | `validated` |
| `convex` | convex | `agents` | `validated` |
| `convex-agent` | convex-agent | `agents` | `validated` |
| `convex-improve-convex-plugin` | convex-improve-convex-plugin | `agents` | `validated` |
| `convex-suggest` | convex-suggest | `agents` | `validated` |
| `core` | core | `agents` | `validated` |
| `core-components` | core-components | `agents` | `validated` |
| `cpp` | cpp | `agents` | `validated` |
| `create-llms` | create-llms | `agents` | `validated` |
| `crewai` | crewai | `agents` | `validated` |
| `crypto-bd-agent` | crypto-bd-agent | `agents` | `validated` |
| `csharp-async` | csharp-async | `agents` | `validated` |
| `cursor-delegate` | cursor-delegate | `agents` | `validated` |
| `daily` | daily | `agents` | `validated` |
| `daily-news-report` | daily-news-report | `agents` | `validated` |
| `data-engineering-data-driven-feature` | data-engineering-data-driven-feature | `agents` | `validated` |
| `datadog-automation` | datadog-automation | `agents` | `validated` |
| `debian-linux-triage` | debian-linux-triage | `agents` | `validated` |
| `declarative-agent-developer` | declarative-agent-developer | `agents` | `validated` |
| `declarative-agents` | declarative-agents | `agents` | `validated` |
| `defi-protocol-templates` | defi-protocol-templates | `agents` | `validated` |
| `delegating-to-agents` | delegating-to-agents | `agents` | `validated` |
| `diagnose` | diagnose | `agents` | `validated` |
| `diagnosis` | qdrant-search-quality-diagnosis | `agents` | `validated` |
| `discord-automation` | discord-automation | `agents` | `validated` |
| `dispatch` | dispatch | `agents` | `validated` |
| `dispatching-parallel-agents` | dispatching-parallel-agents | `agents` | `validated` |
| `distribute-skill-to-all-agents` | distribute-skill-to-all-agents | `agents` | `validated` |
| `ditto` | ditto | `agents` | `validated` |
| `doc2math` | doc2math | `agents` | `validated` |
| `dogfood` | dogfood | `agents` | `validated` |
| `dotnet-mcp-builder` | dotnet-mcp-builder | `agents` | `validated` |
| `doubt-driven-development` | doubt-driven-development | `agents` | `validated` |
| `dropbox-automation` | dropbox-automation | `agents` | `validated` |
| `dsh-deepread` | dsh-deepread | `agents` | `validated` |
| `ecl-harness-engineer` | ecl-harness-engineer | `agents` | `validated` |
| `effective-agent-skills` | effective-agent-skills | `agents` | `validated` |
| `ejentum-reasoning-harness` | ejentum-reasoning-harness | `agents` | `validated` |
| `electron` | electron | `agents` | `validated` |
| `elon-musk` | elon-musk | `agents` | `validated` |
| `em-dash` | em-dash | `agents` | `validated` |
| `embedding-strategies` | embedding-strategies | `agents` | `validated` |
| `emblemai-crypto-wallet` | emblemai-crypto-wallet | `agents` | `validated` |
| `entra-agent-user` | entra-agent-user | `agents` | `validated` |
| `entropy-box` | entropy-box | `agents` | `validated` |
| `error-debugging-multi-agent-review` | error-debugging-multi-agent-review | `agents` | `validated` |
| `event-staffing-ordering` | event-staffing-ordering | `agents` | `validated` |
| `executing-plans` | executing-plans | `agents` | `validated` |
| `expo-data-fetching` | expo-data-fetching | `agents` | `validated` |
| `fable-safe-prompt` | fable-safe-prompt | `agents` | `validated` |
| `faf-expert` | faf-expert | `agents` | `validated` |
| `falsify` | falsify | `agents` | `validated` |
| `famulor-skill` | famulor-skill | `agents` | `validated` |
| `fedora-linux-triage` | fedora-linux-triage | `agents` | `validated` |
| `ffuf-claude-skill` | ffuf-claude-skill | `agents` | `validated` |
| `finalize-agent-prompt` | finalize-agent-prompt | `agents` | `validated` |
| `find-complementary-founders` | find-complementary-founders | `agents` | `validated` |
| `finetuning` | finetuning | `agents` | `validated` |
| `finnish-humanizer` | finnish-humanizer | `agents` | `validated` |
| `firebase-basics` | firebase-basics | `agents` | `validated` |
| `firecrawl-agent` | firecrawl-agent | `agents` | `validated` |
| `firecrawl-knowledge-base` | firecrawl-knowledge-base | `agents` | `validated` |
| `flowstudio-power-automate-debug` | flowstudio-power-automate-debug | `agents` | `validated` |
| `flowstudio-power-automate-monitoring` | flowstudio-power-automate-monitoring | `agents` | `validated` |

## 4. Invariantes de Execução
1. **Contratos Zod Estritos:** Validação de entradas e saídas antes e após a execução.
2. **Isolamento de Efeitos:** Execução idempotente sem poluição do estado global.
3. **Resiliência e Fallback:** Circuit breaker configurado com teto de 3 retentativas.
