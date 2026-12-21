---
name: prompt-cache-check
description: 공통 문서를 유지하고 질문만 바꿨을 때 LLM API가 입력 토큰을 얼마나 캐시로 재사용하는지, 응답 시간과 예상 비용을 측정하는 스킬입니다. 단독 도구 Lainholic/prompt-cache-check(오프라인 데모 + DeepSeek 실측기)와 연결해 사용합니다.
---

# prompt-cache-check (프롬프트 캐시 히트·비용 점검 스킬)

[**Lainholic/prompt-cache-check**](https://github.com/Lainholic/prompt-cache-check) 단독 도구를 AI 에이전트 워크플로에 연결하는 경량 스킬입니다. 공통 자료를 고정한 채 질문만 바꿨을 때 실제 API 입력 토큰 캐시 적중률과 비용 절감 효과를 수치로 검증합니다.

## 연결 저장소
- **공식 저장소 (Python 3.10+ CLI)**: https://github.com/Lainholic/prompt-cache-check
- **실측 기록**: DeepSeek Flash 6/6 호출 (`repeat_input_hit_pct` 약 99.26%, `overall_input_hit_pct` 약 82.72%).

## 실행 절차

### 1단계: 오프라인 데모로 먼저 구조 확인 (API 과금 0원)
- API 키 없이 내장 실측 기록으로 출력 형식을 먼저 확인합니다:
  ```bash
  python scripts/cache_check.py demo
  ```
- `summary`의 `repeat_input_hit_pct`, `overall_input_hit_pct`, `estimated_cost.usd`를 확인합니다.

### 2단계: 실제 API 캐시 실측 (사전 승인 필수)
- 환경 변수 `DEEPSEEK_API_KEY`가 설정되어 있는지 확인합니다(키는 절대 로그나 채팅에 출력하지 않습니다).
- 과금 발생 가능성을 사용자에게 안내·승인받은 뒤 실행합니다:
  ```bash
  python scripts/cache_check.py deepseek --common shared.txt --tasks tasks.json --delay 10
  ```
- `--usd-per-million HIT MISS OUTPUT` 옵션으로 최신 단가 기준 비용을 함께 계산할 수 있습니다.

### 3단계: 결과 보고
- 공통 앞부분(prefix)이 너무 짧으면 제공사 최소 캐시 기준 미달로 0%가 나올 수 있음을 명시합니다.
- 완료 시 ① 공통 자료 길이, ② 반복/전체 캐시 적중률, ③ 예상 비용, ④ 오프라인 데모인지 실제 API 호출인지 구분해 보고합니다.
