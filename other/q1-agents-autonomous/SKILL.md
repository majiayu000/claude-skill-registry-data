---
name: q1-agents-autonomous
description: Hub de agentes autônomos, personas cognitivas, engenharia de prompts avançada e algoritmos de decisão ReAct/Swarm.
---

# 🤖 Q1 Autonomous Agents & Swarms Hub (Parte 1)

## 1. Quando usar (Triggers de Ativação)
- Ative para agentes autônomos, personas de planejamento, swarm coordination e deliberação cognitiva.
- Total de habilidades especializadas indexadas neste Hub: **280 skills**.
- Execução orientada a contratos Zod, garantindo determinismo, idempotência e ausência de efeitos colaterais.

## 2. Visão Geral e Arquitetura
```mermaid
graph LR
    User([Chamada de Agente]) --> Hub[Q1-AGENTS-AUTONOMOUS]
    Hub --> Router[Roteador Semântico / Intent Matcher]
    Router --> Catalog[Catálogo de 280 Habilidades]
    Catalog --> Executor[Execução Idempotente com Circuit Breaker <= 3]
```

## 3. Catálogo de Habilidades (280 Skills Auditadas e Validadas)

| ID da Skill | Nome Canônico | Domínio | Status |
| :--- | :--- | :---: | :---: |
| `academy-guide` | academy-guide | `agents` | `validated` |
| `academy-guide-f983d71b5794` | academy-guide | `agents` | `validated` |
| `access` | access | `agents` | `validated` |
| `access-b45d9f9eb148` | access | `agents` | `validated` |
| `access-d0242d9bda0c` | access | `agents` | `validated` |
| `access-fb8bc37d3023` | access | `agents` | `validated` |
| `agent-chronicle` | agent-chronicle | `agents` | `validated` |
| `agent-development-357638e658f4` | Agent Development | `agents` | `validated` |
| `agent-development-d5150de27588` | agent-development | `agents` | `validated` |
| `agent-reproduce-align` | agent-reproduce-align | `agents` | `validated` |
| `agent-reproduce-align-67b29dda403a` | agent-reproduce-align | `agents` | `validated` |
| `agent-reproduce-feature` | agent-reproduce-feature | `agents` | `validated` |
| `agent-reproduce-feature-f069999bc1a2` | agent-reproduce-feature | `agents` | `validated` |
| `agent-skill-stack` | agent-skill-stack | `agents` | `validated` |
| `agent-tui` | agent-tui | `agents` | `validated` |
| `agent-tui-14331413a21f` | agent-tui | `agents` | `validated` |
| `agentic-compass` | agentic-compass | `agents` | `validated` |
| `agents-cli-langchain` | agents-cli-langchain | `agents` | `validated` |
| `agents-cli-langchain-8dbdfc783f51` | agents-cli-langchain | `agents` | `validated` |
| `agents-manager` | agents-manager | `agents` | `validated` |
| `ai-seo` | ai-seo | `agents` | `validated` |
| `algorithmic-art-acfb6d1cd4b8` | algorithmic-art | `agents` | `validated` |
| `aspnet-core-a9c33d45b803` | aspnet-core | `agents` | `validated` |
| `async-pr-review-18e3eb856ac4` | async-pr-review | `agents` | `validated` |
| `auto-pr-7c5842029343` | auto-pr | `agents` | `validated` |
| `autofix-5c4c2c46b955` | autofix | `agents` | `validated` |
| `babysit-pr-687258cff0cb` | babysit-pr | `agents` | `validated` |
| `batch` | batch | `agents` | `validated` |
| `batch-734f2a522de6` | batch | `agents` | `validated` |
| `brain-ensemble-maximizer` | brain-ensemble-maximizer | `agents` | `validated` |
| `brand-guidelines-23db869bd00f` | brand-guidelines | `agents` | `validated` |
| `browser-use-5850980fdec6` | browser-use | `agents` | `validated` |
| `bugfix-408abf098b77` | bugfix | `agents` | `validated` |
| `build-mcp-app` | build-mcp-app | `agents` | `validated` |
| `build-mcp-app-0843c32981ad` | build-mcp-app | `agents` | `validated` |
| `build-mcp-server` | build-mcp-server | `agents` | `validated` |
| `build-mcp-server-f7f8031fd58c` | build-mcp-server | `agents` | `validated` |
| `build-mcpb` | build-mcpb | `agents` | `validated` |
| `build-mcpb-d09a17ebab92` | build-mcpb | `agents` | `validated` |
| `canvas-design-805a7502a315` | canvas-design | `agents` | `validated` |
| `cardputer-buddy-19ff48b9203e` | cardputer-buddy | `agents` | `validated` |
| `cavecrew` | cavecrew | `agents` | `validated` |
| `caveman` | caveman | `agents` | `validated` |
| `caveman-stats` | caveman-stats | `agents` | `validated` |
| `chatgpt-apps` | chatgpt-apps | `agents` | `validated` |
| `chatgpt-apps-d06709aa7e85` | chatgpt-apps | `agents` | `validated` |
| `ci-49b0cfe15514` | ci-49b0cfe15514-skill | `agents` | `validated` |
| `ci-flaky-patrol-e623f429a9cc` | ci-flaky-patrol | `agents` | `validated` |
| `claude-api-098ed11c2ebe` | claude-api | `agents` | `validated` |
| `claude-automation-recommender` | claude-automation-recommender | `agents` | `validated` |
| `claude-automation-recommender-06d3a4bdd9cb` | claude-automation-recommender | `agents` | `validated` |
| `claude-handoff` | claude-handoff | `agents` | `validated` |
| `claude-md-improver` | claude-md-improver | `agents` | `validated` |
| `claude-md-improver-469fc1eb6065` | claude-md-improver | `agents` | `validated` |
| `claude-opus-4-5-migration` | claude-opus-4-5-migration | `agents` | `validated` |
| `claude-opus-4-5-migration-a4be78f5f343` | claude-opus-4-5-migration | `agents` | `validated` |
| `claude-security` | claude-security | `agents` | `validated` |
| `claude-security-7785149351fd` | claude-security | `agents` | `validated` |
| `cli-creator-1a67bfe1e397` | cli-creator | `agents` | `validated` |
| `cloudflare-deploy-efa37ef55320` | cloudflare-deploy | `agents` | `validated` |
| `code-breaking-changes-2071d72add97` | code-breaking-changes | `agents` | `validated` |
| `code-review-58883cfbad7f` | code-review | `agents` | `validated` |
| `code-review-change-size` | code-review-change-size | `agents` | `validated` |
| `code-review-change-size-28c099afff8e` | code-review-change-size | `agents` | `validated` |
| `code-review-context` | code-review-context | `agents` | `validated` |
| `code-review-context-e7fe3b2efe15` | code-review-context | `agents` | `validated` |
| `code-review-testing-518b04207c62` | code-review-testing | `agents` | `validated` |
| `code-reviewer-c534aa58e263` | code-reviewer | `agents` | `validated` |
| `codegraph-8af05e3f7344` | codegraph | `agents` | `validated` |
| `codegraph-qa-84d3a0de75ee` | codegraph-qa | `agents` | `validated` |
| `codex-pr-body-1a85568b4bb5` | codex-pr-body | `agents` | `validated` |
| `codex-worker` | codex-worker | `agents` | `validated` |
| `codex-worker-1f31761459c5` | codex-worker | `agents` | `validated` |
| `coding-agent` | coding-agent | `agents` | `validated` |
| `cognitive-verifier-tree` | cognitive-verifier-tree | `agents` | `validated` |
| `command-development-1e21d17c0ba4` | command-development | `agents` | `validated` |
| `command-development-3faa1ed55a9e` | Command Development | `agents` | `validated` |
| `computer-use-271f4fef0684` | computer-use | `agents` | `validated` |
| `computer-use-feff63c6fb91` | computer-use | `agents` | `validated` |
| `computer-use-hybrid-1c78ec73a9ec` | computer-use-hybrid | `agents` | `validated` |
| `configure` | configure | `agents` | `validated` |
| `configure-3dff06cfb258` | configure | `agents` | `validated` |
| `configure-46fe8c631e8a` | configure | `agents` | `validated` |
| `configure-7514e5fff516` | configure | `agents` | `validated` |
| `consolidate-187cbae35be0` | consolidate | `agents` | `validated` |
| `coordinate` | coordinate | `agents` | `validated` |
| `coordinate-6471ec76b6df` | coordinate | `agents` | `validated` |
| `create-issue-ce0804181eb5` | create-issue | `agents` | `validated` |
| `cua-driver` | cua-driver | `agents` | `validated` |
| `cua-driver-7b1eaa34384f` | cua-driver | `agents` | `validated` |
| `cursor-agent` | cursor-agent | `agents` | `validated` |
| `customize-0f2a7c9fa341` | customize | `agents` | `validated` |
| `dashboard-builder-e1809ce3bdcc` | dashboard-builder | `agents` | `validated` |
| `dataviz-f24ddc4c3983` | dataviz | `agents` | `validated` |
| `decision-algorithms-founders` | decision-algorithms-founders | `agents` | `validated` |
| `define-goal-6c5d5d48a858` | define-goal | `agents` | `validated` |
| `deflake-cdfc775c0bb6` | deflake | `agents` | `validated` |
| `design-md-01644a2deb41` | design-md | `agents` | `validated` |
| `desktop-brand-builder-bad8993d3039` | desktop-brand-builder | `agents` | `validated` |
| `discernment-nudge-a0ad59b2f906` | discernment-nudge | `agents` | `validated` |
| `dnr-hunt-8c76651be11d` | dnr-hunt | `agents` | `validated` |
| `dnr-respond-4739f8d3cd24` | dnr-respond | `agents` | `validated` |
| `doc-coauthoring-33d657a4b928` | doc-coauthoring | `agents` | `validated` |
| `docs-changelog-376cd5c82b45` | docs-changelog | `agents` | `validated` |
| `docs-update-from-diff-4777e0db24cd` | docs-update-from-diff | `agents` | `validated` |
| `docs-writer-9cbbe706b21a` | docs-writer | `agents` | `validated` |
| `docx-151931566599` | docx | `agents` | `validated` |
| `e2e-testing` | e2e-testing | `agents` | `validated` |
| `e2e-testing-fff7ae9536bd` | e2e-testing | `agents` | `validated` |
| `enhance-prompt-788b67689149` | enhance-prompt | `agents` | `validated` |
| `entra-agent-id` | entra-agent-id | `agents` | `validated` |
| `example-command-6f7cb693c605` | example-command | `agents` | `validated` |
| `example-skill` | example-skill | `agents` | `validated` |
| `example-skill-c3a7792c349b` | example-skill | `agents` | `validated` |
| `extension-creator` | extension-creator | `agents` | `validated` |
| `extension-creator-66c1811e60b5` | extension-creator | `agents` | `validated` |
| `feat-dev-3fbe0b06bec4` | feat-dev | `agents` | `validated` |
| `feature-smoke-test` | feature-smoke-test | `agents` | `validated` |
| `feature-smoke-test-baade86d9377` | feature-smoke-test | `agents` | `validated` |
| `figma-4cd8ce8b0fc5` | figma | `agents` | `validated` |
| `figma-code-connect-components-0ed32e570f75` | figma-code-connect-components | `agents` | `validated` |
| `figma-create-design-system-rules-93d99f947a37` | figma-create-design-system-rules | `agents` | `validated` |
| `figma-create-new-file-973965c47d66` | figma-create-new-file | `agents` | `validated` |
| `figma-generate-design-8ffa45fffaed` | figma-generate-design | `agents` | `validated` |
| `figma-generate-library-73856e5ee21f` | figma-generate-library | `agents` | `validated` |
| `figma-implement-design-60d991e7e60e` | figma-implement-design | `agents` | `validated` |
| `figma-use-0c628a30f098` | figma-use | `agents` | `validated` |
| `find-simplifications-5e2c5d8e5919` | find-simplifications | `agents` | `validated` |
| `frontend-design-63e2ec7aabc7` | frontend-design | `agents` | `validated` |
| `frontend-design-71646f79134b` | frontend-design | `agents` | `validated` |
| `frontend-design-dc9c9546f25f` | frontend-design | `agents` | `validated` |
| `gemini-api-dev` | gemini-api-dev | `agents` | `validated` |
| `gemini-api-dev-fd3b74dfab18` | gemini-api-dev | `agents` | `validated` |
| `gemini-live-api-dev-7a0ce9d665b3` | gemini-live-api-dev | `agents` | `validated` |
| `gemini-omni-flash-api-4abc4e55cbb8` | gemini-omni-flash-api | `agents` | `validated` |
| `gen-changelog-86b297bc0990` | gen-changelog | `agents` | `validated` |
| `gen-changesets-ef3100a1625d` | gen-changesets | `agents` | `validated` |
| `gen-docs-75fd98254881` | gen-docs | `agents` | `validated` |
| `gen-docs-80604fc47847` | gen-docs | `agents` | `validated` |
| `gen-rust-2f6c2868d015` | gen-rust | `agents` | `validated` |
| `gh-address-comments-a137eabadc01` | gh-address-comments | `agents` | `validated` |
| `gh-fix-ci-2b63407ca8fd` | gh-fix-ci | `agents` | `validated` |
| `github-issue-creator-0ea740dbe117` | github-issue-creator | `agents` | `validated` |
| `glm-image-gen-0c27f900a760` | glm-image-gen | `agents` | `validated` |
| `glm-master-skill-56139f0753ce` | glm-master-skill | `agents` | `validated` |
| `glmocr-04855e033ec4` | glmocr | `agents` | `validated` |
| `glmocr-formula-00d9de1e958c` | glmocr-formula | `agents` | `validated` |
| `glmocr-handwriting-3f0b686e5737` | glmocr-handwriting | `agents` | `validated` |
| `glmocr-sdk-e4153fb95926` | glmocr-sdk | `agents` | `validated` |
| `glmocr-table-c236927221d4` | glmocr-table | `agents` | `validated` |
| `glmv-caption-c978de7c73b0` | glmv-caption | `agents` | `validated` |
| `glmv-doc-based-writing-422c639f4bf2` | glmv-doc-based-writing | `agents` | `validated` |
| `glmv-grounding-ff1d75861997` | glmv-grounding | `agents` | `validated` |
| `glmv-pdf-to-ppt-b0952f4d43e4` | glmv-pdf-to-ppt | `agents` | `validated` |
| `glmv-pdf-to-web-650feb0b935a` | glmv-pdf-to-web | `agents` | `validated` |
| `glmv-prd-to-app-c86b57963688` | glmv-prd-to-app | `agents` | `validated` |
| `glmv-prompt-gen-75832152ae4c` | glmv-prompt-gen | `agents` | `validated` |
| `glmv-resume-screen-8a857d41356c` | glmv-resume-screen | `agents` | `validated` |
| `glmv-stock-analyst-f25981aae1bb` | glmv-stock-analyst | `agents` | `validated` |
| `glmv-web-replication-ca12d07573bb` | glmv-web-replication | `agents` | `validated` |
| `goal-draft-63c137247e91` | goal-draft | `agents` | `validated` |
| `google-agents-cli-adk-code` | google-agents-cli-adk-code | `agents` | `validated` |
| `google-agents-cli-adk-code-19bd258832a4` | google-agents-cli-adk-code | `agents` | `validated` |
| `google-agents-cli-adk-code-300ff70f0c27` | google-agents-cli-adk-code | `agents` | `validated` |
| `google-agents-cli-deploy-4732e8f16a8f` | google-agents-cli-deploy | `agents` | `validated` |
| `google-agents-cli-deploy-fd619a523fc1` | google-agents-cli-deploy | `agents` | `validated` |
| `google-agents-cli-observability` | google-agents-cli-observability | `agents` | `validated` |
| `google-agents-cli-observability-291f4e63df9f` | google-agents-cli-observability | `agents` | `validated` |
| `google-agents-cli-observability-4d26ba8ea004` | google-agents-cli-observability | `agents` | `validated` |
| `google-agents-cli-publish` | google-agents-cli-publish | `agents` | `validated` |
| `google-agents-cli-publish-00050e6d5cfe` | google-agents-cli-publish | `agents` | `validated` |
| `google-agents-cli-publish-167b74dee158` | google-agents-cli-publish | `agents` | `validated` |
| `google-agents-cli-scaffold-1087d19146d8` | google-agents-cli-scaffold | `agents` | `validated` |
| `google-agents-cli-scaffold-3000d5e28638` | google-agents-cli-scaffold | `agents` | `validated` |
| `google-agents-cli-workflow` | google-agents-cli-workflow | `agents` | `validated` |
| `google-agents-cli-workflow-b38de6d5f5f2` | google-agents-cli-workflow | `agents` | `validated` |
| `google-agents-cli-workflow-dfe126143ea2` | google-agents-cli-workflow | `agents` | `validated` |
| `handoff` | handoff | `agents` | `validated` |
| `hatch-pet-f33d3a3d7717` | hatch-pet | `agents` | `validated` |
| `hook-development` | Hook Development | `agents` | `validated` |
| `hook-development-322e2099c69e` | Hook Development | `agents` | `validated` |
| `hook-development-6e337de2f477` | hook-development | `agents` | `validated` |
| `hosted-agents` | hosted-agents | `agents` | `validated` |
| `image-generation-29868142b0ae` | image-generation | `agents` | `validated` |
| `imagegen-d2537fb95c8b` | imagegen | `agents` | `validated` |
| `imagegen-e5240d0425c4` | imagegen | `agents` | `validated` |
| `implement-spec` | implement-spec | `agents` | `validated` |
| `internal-comms-7154e824d3dc` | internal-comms | `agents` | `validated` |
| `jupyter-notebook-e991e4002526` | jupyter-notebook | `agents` | `validated` |
| `k12-check-for-understanding-197b6faca414` | k12-check-for-understanding | `agents` | `validated` |
| `k12-lesson-differentiation-7b31f4ccadfb` | k12-lesson-differentiation | `agents` | `validated` |
| `k12-lesson-plan-creation-36735ac8a3ea` | k12-lesson-plan-creation | `agents` | `validated` |
| `k12-lesson-prep-650aca9329f5` | k12-lesson-prep | `agents` | `validated` |
| `karpathy-guidelines` | karpathy-guidelines | `agents` | `validated` |
| `kimi-cli-help` | kimi-cli-help | `agents` | `validated` |
| `kimi-cli-help-60db3f0abd87` | kimi-cli-help | `agents` | `validated` |
| `kimi-datasource` | kimi-datasource | `agents` | `validated` |
| `kimi-datasource-267eecf76995` | kimi-datasource | `agents` | `validated` |
| `kimi-webbridge` | kimi-webbridge | `agents` | `validated` |
| `kimi-webbridge-9e705e7e3d72` | kimi-webbridge | `agents` | `validated` |
| `langsmith-fetch` | langsmith-fetch | `agents` | `validated` |
| `lark-minutes` | lark-minutes | `agents` | `validated` |
| `lark-note` | lark-note | `agents` | `validated` |
| `lark-vc` | lark-vc | `agents` | `validated` |
| `lark-vc-agent` | lark-vc-agent | `agents` | `validated` |
| `launch-your-agent-e0c1ae9b5c7b` | launch-your-agent | `agents` | `validated` |
| `linear` | linear | `agents` | `validated` |
| `linear-2a98b950c78a` | linear | `agents` | `validated` |
| `m5-onboard` | m5-onboard | `agents` | `validated` |
| `m5-onboard-e247b5024b1b` | m5-onboard | `agents` | `validated` |
| `math-olympiad` | math-olympiad | `agents` | `validated` |
| `math-olympiad-c2ecfb34b7c2` | math-olympiad | `agents` | `validated` |
| `mcp-builder-12ace7957760` | mcp-builder | `agents` | `validated` |
| `mcp-integration` | MCP Integration | `agents` | `validated` |
| `mcp-integration-761095638e78` | MCP Integration | `agents` | `validated` |
| `mcp-integration-d6890b3e9efc` | mcp-integration | `agents` | `validated` |
| `memory-leak-debug-1ff2081a1598` | memory-leak-debug | `agents` | `validated` |
| `microsoft-foundry` | microsoft-foundry | `agents` | `validated` |
| `migrate-to-codex` | migrate-to-codex | `agents` | `validated` |
| `migrate-to-codex-bcfe8455e0c7` | migrate-to-codex | `agents` | `validated` |
| `motion-doctrine` | motion-doctrine | `agents` | `validated` |
| `neon-f71ba2876456` | neon | `agents` | `validated` |
| `neon-postgres-7058ff189c19` | neon-postgres | `agents` | `validated` |
| `neon-postgres-branches-a5dfafcd9d7a` | neon-postgres-branches | `agents` | `validated` |
| `netlify-deploy-5a7b5a679e78` | netlify-deploy | `agents` | `validated` |
| `new-app-ce71a96e0d56` | new-app | `agents` | `validated` |
| `notion-knowledge-capture` | notion-knowledge-capture | `agents` | `validated` |
| `notion-knowledge-capture-6fdd132cb40b` | notion-knowledge-capture | `agents` | `validated` |
| `notion-meeting-intelligence` | notion-meeting-intelligence | `agents` | `validated` |
| `notion-meeting-intelligence-9b366c61d343` | notion-meeting-intelligence | `agents` | `validated` |
| `notion-research-documentation` | notion-research-documentation | `agents` | `validated` |
| `notion-research-documentation-b3855ef20ac2` | notion-research-documentation | `agents` | `validated` |
| `notion-spec-to-implementation` | notion-spec-to-implementation | `agents` | `validated` |
| `notion-spec-to-implementation-139258b983ba` | notion-spec-to-implementation | `agents` | `validated` |
| `openai-docs` | openai-docs | `agents` | `validated` |
| `openai-docs-6d97898c893c` | openai-docs | `agents` | `validated` |
| `openai-docs-c2dfd8eee3d5` | openai-docs | `agents` | `validated` |
| `openai-docs-f2dc14978db5` | openai-docs | `agents` | `validated` |
| `orchestration` | orchestration | `agents` | `validated` |
| `oss-styles-9659ab1a1b24` | oss-styles | `agents` | `validated` |
| `output-skill` | full-output-enforcement | `agents` | `validated` |
| `patch-6f2ebbe05536` | patch | `agents` | `validated` |
| `path-types-cd93a490e135` | path-types | `agents` | `validated` |
| `paywalls` | paywalls | `agents` | `validated` |
| `pdf-e46ca24e0e11` | pdf | `agents` | `validated` |
| `pdf-ef55fda09455` | pdf | `agents` | `validated` |
| `playground` | playground | `agents` | `validated` |
| `playground-ae0964cddd08` | playground | `agents` | `validated` |
| `playwright-41624bc98627` | playwright | `agents` | `validated` |
| `playwright-interactive-5a5f3aa545ff` | playwright-interactive | `agents` | `validated` |
| `plugin-creator` | plugin-creator | `agents` | `validated` |
| `plugin-creator-eb93e9e52215` | plugin-creator | `agents` | `validated` |
| `plugin-creator-ee9fb48ddbc2` | plugin-creator | `agents` | `validated` |
| `plugin-settings` | Plugin Settings | `agents` | `validated` |
| `plugin-settings-8cfc4e3adf66` | plugin-settings | `agents` | `validated` |
| `plugin-settings-fadc203c00a4` | Plugin Settings | `agents` | `validated` |
| `plugin-structure` | Plugin Structure | `agents` | `validated` |
| `plugin-structure-0235eabb7f0d` | plugin-structure | `agents` | `validated` |
| `plugin-structure-23ef12884cfc` | Plugin Structure | `agents` | `validated` |
| `pptx-4bbb03473754` | pptx | `agents` | `validated` |
| `pr-address-comments-aec9c380e8e8` | pr-address-comments | `agents` | `validated` |
| `pr-creator-b800a4131a92` | pr-creator | `agents` | `validated` |
| `pre-changelog-b21ad078fb95` | pre-changelog | `agents` | `validated` |
| `prepare-pr-db2241273168` | prepare-pr | `agents` | `validated` |
| `project-artifact-cbe7b90a0d63` | project-artifact | `agents` | `validated` |
| `project-management-skills` | project-management-skills | `agents` | `validated` |
| `pull-request-377607f28170` | pull-request | `agents` | `validated` |
| `qc-helper` | qc-helper | `agents` | `validated` |
| `qc-helper-c20cb37a9fd5` | qc-helper | `agents` | `validated` |
| `quickstart-06cdd6309d52` | quickstart | `agents` | `validated` |
| `qwen-code-claw` | qwen-code-claw | `agents` | `validated` |
| `qwen-code-claw-b5d0cf48cce8` | qwen-code-claw | `agents` | `validated` |
| `react-vite-dashboard-70fdf3502c6c` | react-vite-dashboard | `agents` | `validated` |
| `receipts-ac5895b71ea0` | receipts | `agents` | `validated` |
| `recursive-subgoal-decomposer` | recursive-subgoal-decomposer | `agents` | `validated` |
| `release-77de2d26a32a` | release | `agents` | `validated` |
| `remote-tests-51764d66dc53` | remote-tests | `agents` | `validated` |
| `remotion-6415a108c14b` | remotion | `agents` | `validated` |
| `render-deploy-a13110d7e55d` | render-deploy | `agents` | `validated` |
| `repo-hygiene-e3113dc6b52f` | repo-hygiene | `agents` | `validated` |

## 4. Invariantes de Execução
1. **Contratos Zod Estritos:** Validação de entradas e saídas antes e após a execução.
2. **Isolamento de Efeitos:** Execução idempotente sem poluição do estado global.
3. **Resiliência e Fallback:** Circuit breaker configurado com teto de 3 retentativas.
