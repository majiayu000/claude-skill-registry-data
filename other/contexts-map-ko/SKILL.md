---
name: contexts-map-ko
description: "2단계에서 세분화된 Bounded Context 명세(terminology-manual/bounded-contexts.md)와 3단계에서 컨텍스트별로 독립 고정된 유비쿼터스 언어(terminology-manual/ubiquitous_language.md)를 바탕으로, 모든 노드 간 의존 방향(U/D)을 연결하고 9가지 Context Mapping 격리·계약 패턴(OHS/PL, ACL 등)을 촘촘하게 배치해 terminology-manual/contexts-map.md를 생성·갱신할 때 사용. [워크플로우 4단계: 이벤트 스토밍 → bounded-contexts-ko → ubiquitous-language-ko → contexts-map-ko] 사용자가 한국어로 요청할 때 사용한다."
license: MIT
metadata:
  author: "Jinhan Han (pathcraft - Path Creator)"
  version: "1.2.0"
  language: "ko"
---

# Context Map 생성기 (`terminology-manual/contexts-map.md`)

## 목적 및 워크플로우 위치
전체 DDD 파이프라인(**1. 이벤트 스토밍 → 2. 바운디드 컨텍스트 식별 → 3. 유비쿼터스 언어 정제 → 4. 컨텍스트 맵 작성(본 스킬)**) 중 **최종 4단계**를 담당한다.

2단계(`bounded-contexts-ko`)에서 공격적으로 세분화된 다수의 Bounded Context 노드와 3단계(`ubiquitous-language-ko`)에서 컨텍스트별로 100% 독립 고정된 용어 사전을 입력받아, **급증한 노드 간 연결선(Edge)에 의존 방향(Upstream/Downstream), 비동기 이벤트 발행(`Published Language`), 부패 방지 계층(`ACL`), 공개 호스트 서비스(`OHS`) 등 9가지 Context Mapping 패턴을 누락 없이 배치**한 살아 있는 아키텍처 문서 **`terminology-manual/contexts-map.md`**를 생성·유지한다.

### 왜 컨텍스트 맵을 마지막 4단계에서 전면 적용하는가? (개발 시 얻는 3대 결과)
- 2단계에서 경계를 공격적으로 쪼개면 노드 수와 노드 간 연결선(Edge)이 급증한다.
- 모든 노드와 각 내부의 독립 언어(Aggregate, Command, Event, Enum)가 확정된 마지막 단계에서 맵을 그려야, **어느 경계에서 모델 번역(`ACL`)이 필요하고 어느 구간을 비동기 이벤트(`OHS + PL`)로 끊어낼지** 단 하나의 누락도 없이 설계할 수 있다.
- **프로젝트 개발 시 직결되는 결과**:
  1. **번역 계층(`ACL`) 및 통신 인터페이스 즉시 구현**: 각 연결선마다 필요한 `Adapter`, `Mapper/Translator`, `Event Publisher/Consumer` 코드의 골격이 그대로 도출된다.
  2. **변경 파급력(Blast Radius) 원천 차단**: 외부 시스템이나 상류(`Upstream`) 모델이 바뀌어도 `ACL` 내부 매핑 코드만 수정하면 하류 도메인 로직은 안전하게 보호된다.
  3. **계약 기반 병렬 구현 및 독립 테스트**: API·이벤트 페이로드 스키마(`Published Language`)가 먼저 동결(Freeze)되므로, 상류 구현 완료 전에도 하류 컨텍스트를 `Mock` / `Contract Test`로 병렬 개발할 수 있다.

### 살아 있는 문서(Living Documentation) 동작 원칙
- **기본 저장 경로**: 별도 지정이 없으면 루트 바로 아래 `terminology-manual/contexts-map.md`에 저장한다. (파일 저장 도구가 없는 환경이면 바로 복사·저장 가능한 완성본 마크다운으로 출력한다.)
- **신규 생성 vs 갱신 모드**: `terminology-manual/contexts-map.md`가 없으면 새로 생성한다. 이미 있으면 기존 확정된 연결선과 계약을 보존한 채 패턴 전환·신규 Edge 추가·폐기 반영을 하단 **변경 이력**에 기록한다.
- **선행 문서 100% 정합성 강제**:
  - 작업 폴더에 `terminology-manual/bounded-contexts.md`가 있으면 **모든 확정 Context 노드와 Inbound/Outbound 계약**을 1차 입력으로 읽는다.
  - 작업 폴더에 `terminology-manual/ubiquitous_language.md`가 있으면 **컨텍스트별 독립 용어·동음이의어·7번 표의 도메인 이벤트명**을 읽어, 본 문서의 이벤트·번역(`ACL`) 규칙과 **100% 일치**시킨다.
  - 반대로 연결선 설계 중 과도한 양방향 결합이나 누락된 이벤트가 발견되면 `bounded-contexts.md` 및 `ubiquitous_language.md`의 역방향 동기화 항목을 함께 제안한다.
- **임의 확정 및 억지 생성 금지**: 근거 없는 조직 역학이나 연동 조건은 `(가정)`을 붙이고 **4. 미확정 통합·계약 논의 안건**에 올린다. 해당 없는 섹션(예: 레거시 없음, To-Be 전환 없음)은 지어내지 않고 `확인함, 해당 없음`으로 표기한다.
- **예시 오염 금지**: 이 스킬의 참고 예시(`Sales`, `Shipping`, `Billing`, `PCI`, `HIPAA` 등)는 실제 산출물에 절대 섞지 않는다.

---

## 0단계. 선행 산출물 조회 및 연결선(Edge) 전수 추출
Context Mapping 패턴을 고르기 전에 **모든 노드와 연결선(Edge)을 빠짐없이 목록화**한다.

- **A. 선행 산출물 존재 시 (표준 경로)**:
  1. `terminology-manual/bounded-contexts.md`에서 확정된 모든 Bounded Context 노드, 전략 분류(`Core`/`Supporting`/`Generic`), Inbound/Outbound 이벤트·API, 외부 시스템을 추출한다.
  2. `terminology-manual/ubiquitous_language.md`에서 컨텍스트별 동음이의어(5번 표)와 공식 도메인 이벤트명(7번 표)을 대조한다.
  3. 추가 질문 없이 즉시 모든 연결선(Edge)을 전수 도출해 초안을 생성하고, 선행 문서의 `(가정)`·`모름`·`?`·통합 이슈를 **4. 미확정 안건**으로 이관한다.
- **B. 선행 산출물 없이 자유 설명·코드베이스만 입력된 경우**:
  - 먼저 `bounded-contexts-ko` → `ubiquitous-language-ko` 선행을 권장하되, 사용자가 즉시 맵 작성을 원하면 아래 4가지 누락 항목만 한 번에 물어본 뒤 진행한다.
    1. 확정된 Context 목록과 각 영역의 핵심 경쟁력(`Core`/`Supporting`/`Generic`)
    2. 개발·운영 팀 구조(다수 팀 vs 1인/단일 소규모 팀) 및 외부 시스템·레거시(`Big Ball of Mud`) 유무
    3. 각 Context 간 데이터 쓰기 소유권(Upstream)과 소비·구독 방향(Downstream) — 역방향 덮어쓰기 흐름 포함
    4. 현재 연동 고통 지점(동기 호출 연쇄 장애, 용어 오염, 스키마 깨짐 등)

---

## 1단계. Context Mapping 9가지 패턴 분별 (4단계 + 검증 매트릭스)

Context Mapping의 9가지 패턴을 가르는 핵심 기준은 기술 스택이 아니라 **① 팀 간 권력 비대칭(협상력) ② 소통·조율 비용 ③ 핵심 도메인(Core Domain) 오염 위험**이다.  
*(단, 1인 개발자·단일 소규모 팀 프로젝트에서는 팀 수 대신 **소비하는 Context 수와 변경 결합도**로 상류 전략을 판별하고, 외부 시스템·레거시 경계에 권력 비대칭 기준을 적용한다.)*

**세분화 아키텍처 4대 격리·계약 원칙 (모든 연결선에 필수 적용)**:
1. **통신 방식 및 일관성 전략 구분 (배포 토폴로지 맞춤 적용)**: 즉시 응답·강한 일관성이 필수인 구간만 **동기 호출(`REST` / `gRPC` / 내부 인터페이스)**을 허용하고, 그 외 상태 전파는 비동기 도메인 이벤트(최종 일관성)로 시간적·장애적 결합을 끊는다. 이때 시스템 배포 형태에 맞춰 **분산 MSA는 `외부 Message Broker + Transactional Outbox`**, **단일 프로세스/모듈러 모놀리스(로컬 단일 DB 포함)는 `In-Process 비동기 Event Bus + 로컬 Outbox 테이블`**로 구분해 과설계를 방지한다.
2. **데이터 계약(`Contract`) 및 약한 ID 참조(`Weak ID Reference`)**: 주고받는 DTO/이벤트 페이로드 핵심 스키마를 명시하며, 타 컨텍스트 대상을 참조할 때는 **물리적 DB 외래키(`FK`)나 객체 직접 참조 대신 반드시 약한 ID 참조(식별자 값 객체, 예: `OrderId`) 또는 읽기용 스냅샷**만 사용한다.
3. **실패·보상 전략 (`Resilience & Compensation` — 배포 토폴로지 맞춤 적용)**: 하류(`Downstream`) 또는 외부 시스템 장애 시 처리 방식을 연결선마다 명시한다. **분산 MSA는 `지수 백오프 Retry + DLQ + 분산 보상 Saga`**, **모듈러 모놀리스/로컬 DB는 `로컬 재시도 + 로컬 실패 이벤트(DLQ) 테이블 + DB Savepoint 롤백(또는 보상 이벤트)`**을 적용한다.
4. **독립 언어 방어(`ACL`) 및 경계 침범 금지 가드레일**: 독립 언어가 갈리는 경계(특히 `Core` 도메인 입구·외부/레거시 경계)에 `ACL`을 전면 배치하고, **"컨텍스트 간 DB 테이블 직접 JOIN 금지"**, **"타 컨텍스트 내부 엔티티 직접 `import` 금지"**를 못 박는다.

반드시 아래 **Step 1 → Step 4 순서**로 모든 연결선(Edge)을 판별하며, 선택한 패턴마다 **필수 명시 항목 2가지**와 **금지 규칙(Guardrail)**을 빠짐없이 문서에 기록한다.

### Step 1. 연동 타당성 및 레거시 상태 진단 (불필요한 연동·레거시 먼저 걸러내기)
- **`Separate Ways` (각자의 길)** — *표기: 다이어그램 연결선 없음(또는 점선 단절 표기) + 5번 표에 `A ✕ B (단절)`로 기록*
  - **선택 조건**: 회의·보안·배포 조율 비용이 각자 중복 구현하는 비용보다 크고, 해당 기능이 양쪽 모두의 Core가 아닐 때(또는 현재 단계에서 의도적으로 런타임 연동을 보류할 때).
  - **필수 명시 항목**:
    1. **통합 포기 사유**: 연동 비용이 중복 구현 비용보다 크다는 비용 대비 효익 근거.
    2. **완전 단절 원칙**: 두 Context 간 API 호출, 이벤트 구독, DB 공유, 공통 라이브러리 참조 일체 금지.
- **`Big Ball of Mud` (거대한 진흙 덩어리)** — *표기: `[Big Ball of Mud]` 라벨 격리*
  - **선택 조건**: 경계 없이 모델이 뒤엉킨 기존 레거시 시스템과 맞닿아 있을 때.
  - **필수 명시 항목**:
    1. **격리 경계 및 접근 차단**: 레거시 영역의 물리적·논리적 경계 명시 + 신규 Context의 레거시 DB 직접 JOIN·무단 참조 금지.
    2. **ACL 동반 배치 강제**: 이 영역과 통신하는 모든 신규 Context 입구에는 반드시 `ACL`을 함께 배치.

### Step 2. 팀 간 관계 및 데이터 쓰기 소유권 판별 (대등한 협력 vs 상하류 확정)
#### 1) 대등한 양방향 관계 (소통 비용 매우 낮음, Upstream/Downstream 없음)
- **`Partnership` (파트너십)** — *표기: `Context A <--[Partnership]--> Context B`*
  - **선택 조건**: 두 Context가 도메인상 강하게 맞물려 양 팀이 기능을 공동 기획하고 Release를 동기화해야 하며, 어느 한쪽도 주도권을 독점하지 않을 때.
  - **필수 명시 항목**:
    1. **대등한 양방향 표기**: 상하류(U/D) 방향 없이 양방향 협력 관계로 표기.
    2. **공동 릴리스 및 종료 조건**: 동기화된 배포 일정·공동 E2E 테스트 기준 + 경계 안정 후 `OHS/PL`이나 `Customer-Supplier`로 전환할 종료 조건.
- **`Shared Kernel` (`SK`, 공유 커널)** — *표기: `Context A <--[SK]--> Context B`*
  - **선택 조건**: 두 팀이 긴밀히 협의 가능하고, 양쪽에서 의미와 불변 규칙이 100% 일치하는 Value Object·기본 타입만 공유할 때(번역 비용 > 공동 관리 비용). 상태가 변하는 Entity·Aggregate는 절대 공유하지 않는다(`Customer-Supplier` 또는 `OHS + PL`로 전환).
  - **필수 명시 항목**:
    1. **최소 범위 한정**: 공유할 특정 파일·패키지·Value Object·스키마 범위를 명시적으로 제한(Entity·Aggregate 제외 확인).
    2. **공동 승인 절차**: 수정 시 양 팀 사전 합의, 공동 승인 규칙(예: `CODEOWNERS`), 양쪽 통합 테스트 통과 필수 조건.

#### 2) 비대칭 관계 (대부분의 실무) — *표기: `Upstream(U) --> Downstream(D)`*
- 데이터 **쓰기(Write) 권한을 독점**하고 먼저 정보·이벤트를 제공하는 쪽을 **`Upstream(U)`**, 이를 조회·구독해 소비하며 상류 없이는 흐름을 완수할 수 없는 쪽을 **`Downstream(D)`**으로 확정한다.
- 같은 두 Context 사이에서도 내보내기(수집)와 복원(덮어쓰기)처럼 **쓰기 주도권(U/D)이 뒤바뀌는 별도 흐름**이 있으면, 한 방향으로 압축하지 않고 다이어그램 화살표와 5번 계약 표의 행을 각각 분리해 기재한다.
- **두 `Core` Context 간 양방향 순환 결합 해소 규칙**: 공격적 분리로 인해 두 `Core` Context 사이에 양방향 의존이 발견되면 **상호 동기 호출(순환 블로킹)을 절대 금지**하고, 한쪽이 판정 결과 이벤트를 비동기 발행해 상대의 로컬 읽기 스냅샷 필드를 갱신하는 비동기 사슬 구조로 풀어낸다.
- 방향이 정해지면 **Step 3(상류 전략)**과 **Step 4(하류 전략)**를 각각 선택해 조합한다.

### Step 3. 상류(Upstream) 팀의 제공 전략 분별
- **`Customer-Supplier` (`C/S`, 고객-공급자)**
  - **선택 조건**: 소비자가 **1~2개 사내 팀(또는 Context)**이고, Upstream이 Downstream의 요구를 백로그에 반영·협상할 수 있을 때.
  - **필수 명시 항목**:
    1. **상하류 방향 고정**: 공급자(`Upstream`)와 고객(`Downstream`)을 명확히 표기.
    2. **계약 검증 수단**: 변경으로 고객 기능이 깨지지 않도록 자동화된 검증 장치(예: 소비자 주도 계약 테스트, `Contract Test`)와 요구사항 백로그 반영 절차.
- **`Open Host Service` (`OHS`, 공개 호스트 서비스)**
  - **선택 조건**: 소비자가 **3개 팀(또는 Context) 이상**이거나 외부 소비자까지 포함해 1:1 맞춤형 대응이 불가능할 때(공격적 분리로 다수 소비자가 생긴 경우 우선 적용).
  - **필수 명시 항목**:
    1. **표준 프로토콜 및 버전 정책**: 특정 하류 팀에 종속되지 않는 단일 공개 인터페이스(REST, gRPC, 비동기 이벤트 버스 등)와 버전 관리·하위 호환성·폐기 정책(`Deprecation Policy`).
    2. **`Published Language` 결합 권장**: 다수 소비자의 해석 오류를 막기 위해 가급적 `PL`과 쌍으로 명시.
- **`Published Language` (`PL`, 공표된 언어)**
  - **선택 조건**: 여러 Context가 비동기 이벤트나 표준 페이로드 포맷으로 데이터·사건을 교환해야 할 때(주로 `OHS`와 쌍으로 배치).
  - **필수 명시 항목**:
    1. **중립적 명세 포맷 지정**: 특정 언어에 종속되지 않고 기계 검증 가능한 공식 스키마 포맷(Protobuf, Avro, OpenAPI, JSON Schema 등)과 버전.
    2. **내부 모델 노출 금지**: 상류의 내부 DB 테이블 구조를 그대로 노출하지 않고 외부 교환 전용 스키마로 분리한다는 규칙.

### Step 4. 하류(Downstream) 팀의 방어 전략 분별
- **`Anti-Corruption Layer` (`ACL`, 부패 방지 계층)**
  - **선택 조건**: Downstream이 **`Core` 도메인**이거나, 3단계에서 컨텍스트별 독립 언어가 달라 번역이 필요하거나, Upstream이 오염원(레거시, 외부 PG, 통제 불가 시스템)이어서 상류 용어·구조가 내부로 침투하면 모델이 훼손될 때.
  - **필수 명시 항목**:
    1. **번역 및 폐기 규칙**: 3단계 `ubiquitous_language.md`에 독립 고정된 상류 용어·상태값(Enum)이 하류 내부 유비쿼터스 언어로 어떻게 매핑되는지, 그리고 경계에서 무시·폐기할 외부 필드가 무엇인지 정의.
    2. **배치 위치 강제**: 반드시 하류 Context 경계 내부(인프라·어댑터 계층: `Adapter + Translator + Facade`)에 위치시켜 내부 도메인 모델의 순수성을 보호.
- **`Conformist` (`CF`, 순응자)**
  - **선택 조건**: 상류와 협상할 수 없고(외부 기관·대형 플랫폼 등), 번역 계층을 유지할 실익이 없을 때.
  - **필수 명시 항목**:
    1. **번역 포기 및 수용 리스크**: 상류 모델의 용어·스키마를 번역 없이 그대로 수용하며, 상류 변경 시 하류가 수정 책임을 전적으로 감수한다는 리스크 기록.
    2. **비핵심 도메인 전제 확인**: 순응하는 하류 Context가 `Core`가 아닌 `Supporting` 또는 `Generic` 도메인임을 명시적으로 확인.

### 빠른 패턴 분별 매트릭스 (9개 패턴 · 8개 분기 최종 검증용)
| 분별 질문 | 판단 결과 | 적용 패턴 |
|---|---|---|
| 통합하는 것보다 따로 만드는 게 싼가? | 예 | `Separate Ways` |
| 내부 구조가 망가져 격리가 필요한 레거시인가? | 예 | `Big Ball of Mud` (+ 소비 측 `ACL`) |
| 두 팀이 대등하게 공동 배포·진화해야 하는가? | 예 | `Partnership` |
| 두 팀이 아주 가깝고 불변 핵심 코드 공유가 필수인가? | 예 | `Shared Kernel (SK)` |
| 상류가 다수(3개 이상)의 하류 팀·Context에 제공해야 하는가? | 예 | `OHS` + `Published Language (PL)` |
| 상류가 하류의 요구를 백로그에 반영해 줄 수 있는가? | 예 | `Customer-Supplier (C/S)` |
| 상류와 협상 불가 + 우리 핵심 도메인(`Core`) 또는 독립 언어를 지켜야 하는가? | 예 | `Anti-Corruption Layer (ACL)` |
| 상류와 협상 불가 + 번역 비용을 아껴야 하는가? (`Supporting`/`Generic`) | 예 | `Conformist (CF)` |

---

## 2단계. `terminology-manual/contexts-map.md` 생성 및 갱신 (표준 출력 템플릿)
아래 템플릿과 자리표시자 형식을 지켜 `terminology-manual/contexts-map.md` 파일을 작성한다.
실제로 해당 사항이 없는 섹션(예: 신규 프로젝트라 As-Is와 To-Be가 동일하거나 레거시가 없음)은 지어내지 않고 `확인함, 해당 없음`으로 표기한다.

````markdown
# <프로젝트명> Context Map & 통합 계약 명세서

> 최종 갱신일: <YYYY-MM-DD> | 문서 목적: 세분화된 Bounded Context 간 의존 방향·격리 패턴·금지 규칙 단일 기준서  
> 워크플로우 위치: 1. 이벤트 스토밍 → 2. Bounded Contexts → 3. Ubiquitous Language → **4. Context Map (본 문서)**  
> 기반 입력: `terminology-manual/bounded-contexts.md`, `terminology-manual/ubiquitous_language.md`

---

## Part A. 전체 의존성 및 Context Map (PM · 도메인 전문가 · 개발자 공통)

### 1. 연결선(Edge) 전체 인벤토리 및 통신·일관성 요약
| # | Upstream (제공/쓰기) | Downstream (소비/구독) | 통신 및 일관성 전략 (동기 REST·gRPC·Interface / 비동기 Broker·Outbox) | 교환 데이터 계약 (이벤트·DTO 및 핵심 페이로드, 용어집 7번 일치) | 적용 패턴 (As-Is → To-Be) |
|---|---|---|---|---|---|
| 1 | `<Context A>` | `<Context B>` | `<비동기 이벤트 (Outbox · 최종 일관성) / 동기 API>` | `<PastTenseEvent { id, ... }>` | `<U: OHS/PL → D: ACL>` |

### 2. As-Is Context Map (현재의 정직한 진단)
> 현재 조직 역학, 레거시(`Big Ball of Mud`), 의도적 단절(`Separate Ways`), 어쩔 수 없는 `Conformist`를 미화 없이 표현한다.  
> **Mermaid 작성 규칙**: 파싱 호환성을 위해 **`A & B --> C` 같은 `&` 다중 노드 축약 문법은 절대 사용하지 않고 개별 화살표로 작성**한다. 연결선이 12개를 초과하거나 전 영역 공통 백업·감사 노드가 그래프를 뒤덮으면 `subgraph`로 도메인 군을 구획하거나 공통 백업/감사 흐름을 별도 보조 `mermaid` 블록으로 분리해 가독성을 확보한다.

```mermaid
flowchart LR
  A["<Context A (Core · 소유팀)>"] -->|"U: OHS/PL → D: ACL"| B["<Context B (Supporting · 소유팀)>"]
```

### 3. To-Be Context Map (목표 아키텍처 로드맵)
> 팀 성장·도메인 진화에 따라 `Partnership`/`SK`/`Big Ball of Mud`/`C/S`를 느슨한 비동기 결합(`OHS+PL`, `ACL`)으로 전환하는 목표 구조. (현재와 동일하면 `확인함, 해당 없음`)  
> As-Is에 존재하던 모든 Context·외부 시스템 노드는 폐기 결정이 없는 한 To-Be에도 유지하며, 제거·통합된 노드는 다이어그램 아래에 사유를 1줄로 명시한다.

```mermaid
flowchart LR
  A["<Context A>"] -->|"U: OHS/PL → D: ACL"| B["<Context B>"]
```

### 4. 미확정 통합 · 계약 논의 안건 (Open Questions)
| 우선순위 | 관련 Context | 모호하거나 충돌하는 지점 | 결정 주체 | 확인 질문 |
|---|---|---|---|---|
| `<[높음]/[중간]/[낮음]>` | `<Context A ↔ B>` | `<(가정) 항목 또는 계약·동기화 충돌>` | `<PM / 아키텍트 / 팀 리드>` | `<예·아니요 또는 선택형 질문>` |

---

## Part B. 연결선별 상세 통합 계약 및 금지 규칙 (개발자 · 아키텍트용)

### 5. Context Mapping 연결선 상세 계약 · 실패 보상 · 금지 규칙
| 연결선 (`U --> D`) | 적용 패턴 및 선택 이유 (협상력·소통·오염 위험) | 패턴별 필수 명시 항목 (2가지) | 데이터 계약 · 참조 규칙 (`Weak ID` / 스냅샷) | 실패 · 보상 전략 (MSA: `Retry·DLQ·Saga` / 로컬·모놀리스: `In-Process·로컬DLQ·Savepoint`) | 경계 침범 금지 규칙 (Guardrail) |
|---|---|---|---|---|---|
| `<A --> B>` | `<패턴명>` — `<근거 1줄>` | 1) `<필수 항목 1>`<br>2) `<필수 항목 2>` | `<DTO/Event 스키마 + FK 금지·Weak ID 또는 스냅샷 규칙>` | `<배포 형태에 맞는 재시도·실패 격리·보상 방식>` | `<예: 타 Context DB 직접 JOIN 금지, 내부 엔티티 직접 import 금지>` |

### 6. 선행 문서 역방향 동기화 제안 (해당 시)
> 연결선 설계 중 발견된 누락 이벤트, 과도한 양방향 결합, 동음이의어 번역 포인트를 정리한다. (변경 사항이 없으면 `확인함, 해당 없음`)
- `terminology-manual/bounded-contexts.md`: `<추가·수정 필요 항목 또는 해당 없음>`
- `terminology-manual/ubiquitous_language.md`: `<추가·수정 필요 이벤트·용어 또는 해당 없음>`

### 7. 통합 계약 진화 및 변경 이력 (Living Changelog)
| 일자 | 변경 유형 | 변경 전 | 변경 후 | 변경 사유 (발생한 신호) | 영향받는 계약·팀 |
|---|---|---|---|---|---|
| `<YYYY-MM-DD>` | `<초안 생성 / Edge 추가 / 패턴 전환 / 단절 해제>` | `<이전 연결·패턴>` | `<새 연결·패턴>` | `<변경 이유>` | `<영향 범위>` |
````

---

## 3단계. 패턴 진화(갱신 모드) 규칙
기존 `terminology-manual/contexts-map.md`를 갱신할 때는 아래 신호가 확인되면 즉시 변경을 제안·반영하고 **7. 변경 이력**에 기록한다.
- **패턴 전환 (Pattern Shift)**: 소비자가 3개 이상으로 늘면 `C/S` → `OHS + PL`로, `Partnership` 종료 조건이 충족되면 `OHS + PL` 또는 `C/S`로 전환한다.
- **방어 강화 (Defense Upgrade)**: 비즈니스 전략 변화로 `Generic`/`Supporting`이 `Core`로 승격되면 `Conformist`를 `ACL`로 교체하는 To-Be 전환을 추가한다.
- **동기 → 비동기 격리 전환**: 세분화된 Context 간 동기 API 연쇄 장애가 발생하면 `OHS + PL` 기반 비동기 이벤트 구독으로 끊어낸다.
- **선행 문서 역방향 동기화**: 새 이벤트가 추가되거나 두 Context 간 결합이 과도해 경계 재조정이 필요하면 `terminology-manual/bounded-contexts.md`와 `terminology-manual/ubiquitous_language.md`의 동기화 항목을 **6번 섹션**에 함께 제안한다.

---

## 4단계. 출력 전 자체 점검 체크리스트
`terminology-manual/contexts-map.md`를 저장하거나 출력하기 전에 아래 항목을 모두 통과했는지 확인한다.

- [ ] **저장 경로 및 선행 문서 100% 정합성**: 별도 지정이 없으면 `terminology-manual/contexts-map.md`에 저장했고, `bounded-contexts.md`의 모든 확정 Context 노드·외부 시스템과 `ubiquitous_language.md` 7번 표의 **도메인 이벤트명**을 100% 일치시켰다.
- [ ] **연결선 전수 누락 없음**: 공격적으로 세분화된 모든 Context 간 의존 방향(내보내기↔복원 등 쓰기 주도권이 뒤바뀌는 역방향 흐름 포함)이 1번 인벤토리, 2~3번 다이어그램, 5번 계약 표에 빠짐없이 분리 기재되었다.
- [ ] **비동기·방어 패턴 및 토폴로지 정합성**: 두 Core 간 상호 동기 순환 호출을 차단했고, 프로젝트 배포 형태(분산 MSA vs 모듈러 모놀리스/로컬 DB)에 맞는 비동기·실패 보상 메커니즘을 처방했으며, Mermaid 다이어그램에 `&` 축약 문법 없이(12개 초과 시 `subgraph` 또는 보조 다이어그램 분리) 깔끔하게 렌더링된다.
- [ ] **패턴별 필수 항목 · 참조 규칙 · 실패 보상 완결**: 5번 표의 모든 연결선에 ① 패턴별 필수 명시 2항목 ② 데이터 계약 및 `FK` 대신 약한 ID 참조(`Weak ID`)/스냅샷 규칙 ③ 실패·보상 전략(`Retry`/`DLQ`/`Saga`) ④ 경계 침범 금지 가드레일(직접 `JOIN`·내부 엔티티 `import` 금지)이 빠짐없이 적혀 있다.
- [ ] **시점 분리 · 노드 연속성 · 억지 생성 방지**: `As-Is`와 `To-Be`를 구분하고 As-Is 노드가 사유 없이 To-Be에서 누락되지 않게 유지했으며, 근거 없는 내용은 `(가정)` 표기 후 4번 안건에 올렸고 해당 없는 섹션은 `확인함, 해당 없음`으로 적었다.
- [ ] **예시 오염 없음**: 이 스킬의 참고 예시(`Sales`, `Shipping`, `Billing`, `PCI`, `HIPAA` 등)가 입력 프로젝트와 무관한데도 산출물에 섞이지 않았다.
