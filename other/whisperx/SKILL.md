---
name: "whisperx"
description: "WhisperX (m-bain/whisperX + faster-whisper на your GPU CUDA): локальная сверхточная транскрипция аудио/видео с пословными таймкодами (word-level forced alignment wav2vec2), диаризацией спикеров и экспортом караоке-субтитров SRT/VTT/JSON ($0, без облака). Триггеры: «whisperx», «пословные таймкоды», «точные субтитры локально», «выравнивание слов whisperx»"
recommended_model: "claude-opus-5-5"
---


# WhisperX (`whisperx` на your GPU) — Пословные субтитры и Forced Alignment

Локальное распознавание речи с точностью таймкодов каждого слова до миллисекунд (через фонематическое выравнивание `wav2vec2`) для караоке-титров Remotion и монтажа по слову (`transcript_word_cut.py`).

## Инфраструктура
- Бинарник: `~\AppData\Local\Programs\Python\Python313\Scripts\whisperx.EXE`
- Бэкенд: `faster_whisper 1.2.1` + `torch 2.12.1+cu126` (your GPU, `float16`).
- Кэш моделей: `~/models\whisperx` (не засорять `C:`).

## Быстрый запуск через скрипт навыка

```powershell
# Транскрибировать аудио/видео с пословными таймкодами (SRT + JSON) на GPU your GPU
python "~/.gemini/config/skills\whisperx\scripts\whisperx_run.py" "./video-jobs\input.mp4" --lang ru --out-dir "./video-jobs\subs"
```
