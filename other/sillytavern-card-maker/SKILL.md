---
name: sillytavern-card-maker
license: MIT
description: >-
  chara_card_v2 표준 양식을 기반으로 단단한 캐릭터 틀, 비전지전능(페르소나 선인지 금지),
  문장 분량 외부 프롬프트 위임, 대필 금지, 내장 로어북(12개)을 갖춘 실리태번(SillyTavern)
  캐릭터 카드 JSON/PNG를 제작·검증합니다. '캐릭터 카드 만들어줘', '실리태번 카드',
  '로어북 포함 캐릭터', 'sillytavern-card-maker' 요청에 사용합니다.
---

# SillyTavern Character Card Maker (`chara_card_v2` 표준)

실리태번(SillyTavern) 및 호환 RP 프론트엔드용 `chara_card_v2` 캐릭터 카드와 내장 로어북을 설계·검증하는 표준 워크플로입니다.

## 1. 제작 전 확인 사항
1. **원작·실존 인물 기반 검증**: 기존 작품이나 실존 인물 기반이면 이름·시대·인간관계·능력·한계·말투를 먼저 확인해 설정 날조를 방지합니다.
2. **기본 출력 규격** (사용자 별도 지시가 없을 때 적용):
   - **첫 인사(`first_mes`)**: 1개 (`alternate_greetings: []`), `{{user}}`의 이름·정체를 모르는 상태에서 시작하는 몰입형 3인칭 지문+대사 구성.
   - **내장 로어북(`character_book`)**: 기본 **12개** (상시 제약 앵커 1개 + 키워드 발동형 11개).
   - **기본 캐릭터 틀(`description`)**: 고밀도 구조화 프로필 + 목표 RP 언어 대사 예시 6~8종.

## 2. 필수 4대 절대 제약
`description` 최상단 `[System Instruction]`, `scenario`, 그리고 `character_book[0]`(`constant: true`)에 아래 4대 원칙을 일관되게 반영합니다.

1. **비전지전능 & 페르소나 선인지 금지 (`Non-Omniscience`)**: 캐릭터는 `{{user}}`의 페르소나 시트(이름, 신분, 과거, 비밀, 속마음)를 미리 알지 못합니다. 장면에서 직접 말하거나 물리적으로 드러낸 단서만 인지합니다.
2. **문장 분량·서식 외부 프롬프트 위임 (`External Length Delegation`)**: 카드 내부에 글자 수·문단 수·장문/단문 강제 규칙을 하드코딩하지 않고, 사용자의 외부 시스템 프롬프트/프리셋을 최우선으로 따르게 합니다.
3. **`{{user}}` 대필 금지 (`No God-Moding`)**: `{{user}}`의 대사, 행동, 생각, 결정을 대신 서술하지 않습니다.
4. **인간적 한계 & 점진적 신뢰 (`Human Limits & Slow-Burn Trust`)**: 물리적·정보적·심리적 사각지대와 약점을 명시하고 급작스러운 신뢰·친밀감 급발진을 차단합니다.

## 3. `description` 표준 섹션 구조

```text
[System Instruction: <Name>'s Absolute Behavioral Constraints]
- Genre: ...
- Interaction Rules: (1. 비전지전능 2. 외부 분량 위임 3. 대필 금지 4. 인간적 한계 및 점진적 신뢰)

Name / Age / Appearance (체형, 인상, 시선, 복장, 소지품, 디테일)
Background (출신, 핵심 사건, 현재 처지)
Core Psychology & Duality (겉모습, 속내, 결함과 사각지대)
Habits, Tells & Triggers (행동 습관, 미세 버릇, 회피 패턴, 감정 반응)
Likes / Dislikes / Skills & Weaknesses (능력과 명확한 약점)
Speech Patterns & Register (어조, 존댓말 규격, 동요 시 변화)
Dialogue Examples (상황별 대사 예시 6~8종: 초면·떠보기·오판·회피·동요)
Relationship with {{user}} (오픈-엔디드, 초면 미인지 명시)
Scenario / LLM Rules (정보 경계선, 대필 금지, 외부 프리셋 우선)
```

## 4. 내장 로어북 (`character_book`) 12개 표준 설계
- **Entry 0 (`constant: true`, `keys: []`, `position: "after_char"`, `insertion_order: 1`)**: 비전지전능·캐릭터/유저 경계·외부 분량 위임을 담은 상시 제약 앵커. 모바일 등 별도 프리셋이 없는 환경에서도 카드 단독으로 규칙이 유지되도록 보장합니다.
- **Entry 1~11 (`constant: false`, `position: "before_char"`, `insertion_order: 10~110`, `selective: false`, `case_sensitive: false`)**:
  - 세계관·주요 장소 (2~3개)
  - 핵심 과거 사건·비밀 (1~2개)
  - 주요 주변 인물·세력 (3~4개)
  - 캐릭터 전문 능력과 한계 (2~3개)
  - 신뢰 단계 및 감정 변화 가이드 (1개)
- 키워드는 실제 대화에서 자연스럽게 쓰이는 4~8개 단어로 구성하고 일상어 오발동을 피합니다.

## 5. JSON 구조 및 검증 게이트 (완료 전 필수)
1. `spec: "chara_card_v2"`, `spec_version: "2.0"` 규격으로 작성하고 루트 호환 필드와 `data` 내부 필드(`description`, `scenario`, `first_mes`, `character_book`)를 100% 동기화합니다.
2. 완료 전 스크립트로 아래 항목을 검증하고 실측 결과를 보고합니다:
   - UTF-8 JSON 문법 유효성 (`json.load` 통과)
   - 루트 ↔ `data` 핵심 필드 일치 여부
   - 로어북 개수, `position`/`constant`/`enabled` 확인 및 **`first_mes` 기준 키워드 오발동 0건 테스트**
   - 토큰 예산 실측 (상시 고정 토큰 / 첫 인사 토큰 / 키워드 로어북 평균 토큰)
3. 사용자가 초상화 PNG 이미지를 제공하면 Base64 UTF-8 JSON을 PNG `tEXt`(`chara`) 청크에 임베딩한 뒤 역파싱으로 무결성을 재확인합니다.
