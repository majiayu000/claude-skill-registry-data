---
name: fit-uncensored-ai
description: 내 PC의 GPU VRAM·RAM·맥 통합 메모리를 확인해 사양에 맞는 로컬 AI(검열 해제) 모델 후보를 최대 3개 추천하고, Ollama 설치·기억 길이(컨텍스트) 설정·언어 시험까지 단계별로 돕는 스킬입니다. 단독 저장소 Lainholic/fit-uncensored-ai와 연결해 사용합니다.
---

# fit-uncensored-ai (내 PC 사양별 로컬 AI 추천·설치 스킬)

[**Lainholic/fit-uncensored-ai**](https://github.com/Lainholic/fit-uncensored-ai) 단독 저장소를 AI 에이전트 워크플로에 연결하는 경량 스킬입니다. 비개발자도 따라 할 수 있게 짧은 질문과 번호 선택으로 내 컴퓨터에 맞는 로컬 모델을 고르고 Ollama로 설치·테스트까지 끝냅니다.

## 연결 저장소
- **공식 저장소**: https://github.com/Lainholic/fit-uncensored-ai
- **지원 언어**: 한국어(기본), 영어, 일본어 (`--lang ko|en|ja`)
- **준비물**: Python 3 + [Ollama](https://ollama.com/download)

## 실행 절차

### 1단계: 내 PC 사양 점검
- GPU 메모리(VRAM), 시스템 RAM, 맥 통합 메모리 용량을 먼저 확인합니다.
- 메모리가 넘쳐서 PC가 멈추지 않도록 안전한 모델 파일 크기 한도(예: 8GB CPU/기본 맥 약 3.5 GB, 16GB RAM 약 8.7 GB 등)를 계산합니다.

### 2단계: 맞춤 모델 후보 최대 3개 제안 및 승인
- 모델 이름, 정확한 다운로드 ID, 용량(GB), 권장 기억 길이(컨텍스트)를 표로 정리해 **최대 3개**만 제시합니다.
- 수 GB 다운로드 전 반드시 사용자의 번호 선택·승인을 받습니다.

### 3단계: Ollama 다운로드·컨텍스트 설정·3문제 시험
- 승인된 모델을 Ollama로 내려받고, 사양에 맞는 기억 길이(`num_ctx`)를 설정한 뒤 선택한 언어로 3문제 동작 시험을 실행합니다.

## 한계 및 보고 체크리스트
- **알려진 한계**: 추천 목록은 특정 시점 스냅샷 기준이며, 실제 답변 속도는 메모리 대역폭과 동시 실행 앱에 따라 달라집니다.
- **완료 시 필수 보고**: ① 감지된 PC 사양, ② 설치한 모델 ID·용량·컨텍스트 설정값, ③ 3문제 언어 시험 통과 여부를 함께 보고합니다.
