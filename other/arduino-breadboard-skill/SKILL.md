---
name: arduino-breadboard-skill
description: Universal MCU breadboard prototyping assistant powered by Lainholic/arduino-breadboard-skill (14 board presets + custom boards, 100 verified circuits, deterministic SVG/HTML/Wokwi export, automatic DRC safety checks, and photo wiring verification). Use when designing, wiring, or debugging Arduino, ESP32, Pico, STM32, or Teensy breadboard circuits.
---

# arduino-breadboard-skill (Universal MCU Breadboard Assistant)

A lightweight agent skill wrapper for [**Lainholic/arduino-breadboard-skill**](https://github.com/Lainholic/arduino-breadboard-skill) — a universal microcontroller breadboard prototyping assistant that turns a plain-language project idea into verified parts, safe resistor/voltage math, a deterministic SVG/HTML wiring diagram, and step-by-step coordinate instructions (`A11 <=> G11`).

> **Never draw wiring diagrams with image-generation AI.** AI-generated breadboard images hallucinate pin coordinates and create short-circuit hazards. Always render diagrams deterministically from circuit JSON via `scripts/render_breadboard.py`.

## Companion Repository & Built-In Assets
- **Standalone Repository**: https://github.com/Lainholic/arduino-breadboard-skill
- **14 Board Presets (`boards/boards.json`)**: Arduino Uno R3 / R4 WiFi / Nano / Mega 2560 / Pro Micro, ESP32-C3 SuperMini / ESP32-S3 / ESP32 DevKit v1 / ESP8266 D1 Mini / Seeed XIAO, Raspberry Pi Pico / Pico 2, STM32 Blue Pill, Teensy 4 (plus custom boards via datasheet).
- **100 Verified Reference Circuits (`circuits/`)** + 3.3V compatibility matrix (`circuits/compat.json`).

## Workflow (Agent Procedure)

### Step 1: Clarify Goal & Select Board
- Ask what the user wants to build, whether they already own a board/parts, wireless needs (Wi-Fi/BLE), size/power constraints, and budget.
- Recommend 1–2 fitting boards from `boards/boards.json` (e.g., Uno R3 for 5V beginner builds, ESP32-C3 SuperMini / XIAO for compact Wi-Fi/BLE, Pico for low-cost PWM/MicroPython).

### Step 2: Cross-Check Parts & Electrical Safety
- Cross-check part specs (voltage, current, pinout) across multiple sources; never assume 5V sensors connect directly to 3.3V MCUs without a voltage divider or level shifter.
- Show explicit Ohm's law calculations (`V = I * R`) for LEDs and verify per-pin current limits before wiring.

### Step 3: Deliver 3-Page Wiring Guide & Deterministic SVG/HTML
- Deliver: (1) Breadboard layout view, (2) Wiring diagram, and (3) Ordered jumper coordinate list (`A11 <=> G11`, `A10 <=> GPIO2`, `G15 <=> -rail`) plus Arduino sketch (`.ino`).
- Render and run automatic Design Rule Check (DRC) with the companion renderer:
  ```bash
  python3 scripts/render_breadboard.py circuit.json -o circuit.svg --html circuit.html --wokwi diagram.json
  ```
- DRC automatically catches power-to-GND shorts, duplicate hole conflicts, 3.3V/5V rail mismatches, and strapping/input-only pin hazards.

### Step 4: Photo Wiring Verification (Before Power-On)
- Before the user plugs in USB power, inspect their breadboard photo against the coordinate list for shorts, reversed polarity (LED/diode/electrolytic cap), and 3.3V/5V mismatches.

## Honest Limitations & Verification Checklist
- **Known limits**: Real-world part pinouts can vary by breakout vendor (always verify silkscreen labels before powering on); simulator export (`--wokwi`) covers components supported by Wokwi.
- **Required output summary**: Always report (1) selected board & logic voltage (`5V`/`3.3V`), (2) DRC result and resistor math, and (3) what must be visually verified on the physical breadboard before applying power.
