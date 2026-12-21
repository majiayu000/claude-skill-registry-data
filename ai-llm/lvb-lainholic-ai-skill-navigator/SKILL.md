---
name: lvb
description: 한글 한 줄을 입력하면 로컬 LLM·ComfyUI·WD Tagger·I2V 영상 모델(Wan 2.2 등)을 연결해 그림체가 유지되는 짧은 로컬 영상을 만드는 4단계 파이프라인 스킬입니다. 단독 저장소 Lainholic/lvb와 연결해 내 PC 사양에 맞게 세팅·실행합니다.
---

# lvb (Local Video Blueprint — 로컬 그림→영상 파이프라인 스킬)

[**Lainholic/lvb**](https://github.com/Lainholic/lvb) 단독 저장소를 AI 에이전트 워크플로에 연결하는 경량 스킬입니다. 한글 한 줄로 시작 그림을 먼저 뽑고, 그 그림을 첫 장면으로 움직여서 끝까지 그림체가 유지되는 짧은 로컬 영상을 만듭니다.

## 연결 저장소
- **공식 저장소**: https://github.com/Lainholic/lvb
- **에이전트 세팅 명세서**: 저장소 내부 `AGENT_SETUP.md`

## 4단계 파이프라인
1. **그림 프롬프트 작성**: 로컬 LLM(PromptMill 등)이 한글 한 줄을 영어 그림 프롬프트로 변환 (`prompts/image_instruction.txt`).
2. **시작 그림 생성**: ComfyUI가 첫 장면 이미지를 생성 (`workflows/image_workflow_api.json`).
3. **이미지 읽기 및 동작 프롬프트 작성**: WD ViT Tagger v3 (`tagger/tag.py`, CPU ONNX)가 그림을 분석하고, 로컬 LLM이 자연스러운 움직임 프롬프트를 작성 (`prompts/video_instruction.txt`).
4. **이미지→영상(I2V) 생성**: ComfyUI(Wan 2.2 GGUF 등)가 2단계 그림을 첫 프레임으로 받아 짧은 MP4 영상을 생성.

## 실행 절차
- 먼저 사용자의 PC 사양(GPU VRAM·RAM)과 이미 설치된 ComfyUI·체크포인트·LoRA·영상 모델·로컬 LLM 환경을 확인합니다.
- 예시 모델명을 억지로 강제하지 말고, `AGENT_SETUP.md`에 따라 사용자 사양과 취향(2D 애니/실사/속도 우선)에 맞는 모델 조합을 추천해 `config.json`과 워크플로를 맞춥니다.
- 실행은 `python make_video.py "한글 문장"` (CLI) 또는 `launcher.pyw` (Windows GUI)로 진행합니다.

## 한계 및 보고 체크리스트
- **알려진 한계**: VRAM 8GB 그래픽카드에서는 경량화(GGUF) 영상 모델과 짧은 길이(보통 41~65프레임)를 권장하며, 클립당 수 분이 소요됩니다.
- **완료 시 필수 보고**: ① 확인된 GPU·VRAM 및 선택한 그림/영상 모델 조합, ② 연동된 ComfyUI 경로·설정 파일, ③ 생성된 결과물 경로 또는 남은 수동 설치 단계를 보고합니다.
