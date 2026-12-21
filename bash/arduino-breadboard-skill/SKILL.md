---
name: arduino-breadboard-skill
description: 사용자가 만들고 싶은 회로를 물어보고 목적에 맞는 MCU 보드(Arduino·ESP32·Pico·STM32·Teensy 등 14종 프리셋 + 커스텀)와 부품을 추천·검증한 뒤, 자동 안전 검사(DRC)와 결정론적 SVG/HTML 빵판 배선도 및 좌표 목록(A11 <=> G11)을 제공하는 공용 빵판 어시스턴트 스킬입니다. 단독 저장소 Lainholic/arduino-breadboard-skill과 연결해 사용합니다.
---

# arduino-breadboard-skill (공용 MCU 빵판 어시스턴트 스킬)

[**Lainholic/arduino-breadboard-skill**](https://github.com/Lainholic/arduino-breadboard-skill) 단독 저장소를 AI 에이전트 워크플로에 연결하는 경량 스킬입니다. 만들고 싶은 아이디어를 말하면 보드 추천 → 부품 스펙 교차검증 → 전압·저항 계산 → 자동 안전 검사(DRC) → **SVG/HTML 빵판 배선도 및 좌표 목록(`A11 <=> G11`)**까지 순서대로 안내합니다.

> **이미지 생성 AI로 배선도를 그리지 마세요.** 이미지 생성 AI는 핀 번호와 구멍 좌표를 틀리게 그려 합선·부품 파손 위험이 큽니다. 반드시 `scripts/render_breadboard.py`로 JSON 회로 데이터에서 결정론적으로 SVG/HTML을 렌더링합니다.

## 연결 저장소 및 내장 자료
- **공식 저장소**: https://github.com/Lainholic/arduino-breadboard-skill
- **14종 보드 프리셋 (`boards/boards.json`)**: Arduino Uno R3 / R4 WiFi / Nano / Mega 2560 / Pro Micro, ESP32-C3 SuperMini / ESP32-S3 / ESP32 DevKit v1 / ESP8266 D1 Mini / Seeed XIAO, Raspberry Pi Pico / Pico 2, STM32 Blue Pill, Teensy 4 (프리셋 외 보드도 데이터시트 기반 커스텀 지원).
- **검증된 기본 회로 100종 (`circuits/`)** + 3.3V 보드 호환 등급표(`circuits/compat.json`).

## 실행 절차

### 1단계: 목표 파악 및 보드 추천
- 무엇을 만들고 싶은지, 보유 중인 보드·부품 여부, 무선(Wi-Fi/BLE), 크기·전원 제약, 예산을 먼저 확인합니다.
- `boards/boards.json` 기준으로 목적에 가장 맞는 보드 1~2개를 추천하고 선택 이유(로직 전압, 핀 수, 무선 여부)를 설명합니다.

### 2단계: 부품 교차검증 및 전기 안전 계산
- 부품 전압·전류·핀 배치를 2곳 이상에서 대조합니다. **3.3V 보드(ESP32·Pico·STM32 등)에 5V 출력 센서를 직결하지 않고** 저항 분압기나 레벨 시프터를 반드시 넣습니다.
- LED 직렬 저항과 핀 전류 한계를 옴의 법칙(`V = I × R`) 계산 과정과 함께 제시합니다.

### 3단계: 세 장 출력 및 자동 안전 검사(DRC) 렌더링
- ① 빵판 보기, ② 배선도, ③ 순서별 좌표 목록(`A11 <=> G11`, `A10 <=> GPIO2`, `G15 <=> −레일`)과 아두이노 스케치(`.ino`)를 함께 제공합니다.
- 동반 렌더러로 SVG/HTML/Wokwi 파일을 생성하고 자동 DRC 검사를 실행합니다:
  ```bash
  python3 scripts/render_breadboard.py circuit.json -o circuit.svg --html circuit.html --wokwi diagram.json
  ```
- DRC가 전원-GND 합선, 같은 구멍 중복 꽂기, 3.3V/5V 레일 불일치, 스트래핑/입력전용 핀 경고를 자동 탐지합니다.

### 4단계: 전원 인가 전 실물 사진 검수
- 사용자가 USB 전원을 꽂기 전에 빵판 사진을 올리면 좌표 목록과 대조해 합선, LED·다이오드·콘덴서 극성 반전, 3.3V/5V 혼용 여부를 최종 점검합니다.

## 한계 및 보고 체크리스트
- **알려진 한계**: 같은 센서라도 모듈 제조사마다 핀 순서가 다를 수 있으므로 전원 인가 전 기판 실크스크린 표기를 반드시 대조해야 합니다. Wokwi 내보내기(`--wokwi`)는 Wokwi가 지원하는 부품에 한해 시뮬레이션됩니다.
- **완료 시 필수 보고**: ① 선택 보드와 로직 전압(`5V`/`3.3V`), ② DRC 검사 결과 및 저항 계산식, ③ 전원 연결 전 실물 빵판에서 직접 눈으로 확인해야 할 항목을 함께 명시합니다.
