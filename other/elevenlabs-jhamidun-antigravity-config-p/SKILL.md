---
name: "elevenlabs"
description: "ElevenLabs: TTS, клонирование голоса, звуковые эффекты; голос. Триггеры: «озвучь», «наговори текст». НЕ расшифровка речи→deepgram; говорящее фото→did"
full_description: "ElevenLabs: TTS, клонирование голоса, звуковые эффекты; голос владелец, ударения и темп в Eleven v4, тайминги слов под субтитры. Триггеры: «озвучь», «наговори текст», «ударение неправильное», «чуть быстрее», «тайминги слов». НЕ расшифровка речи→deepgram; говорящее фото→did"
---


# ElevenLabs API Skill

## Overview

Expert skill for text-to-speech, voice cloning, sound effects, and audio AI using ElevenLabs - the most advanced voice AI platform.

## API Key

```bash
# API ключи: ~/.claude/.credentials.master.env
# Переменная: ELEVENLABS_API_KEY
ELEVENLABS_API_KEY=os.getenv('ELEVENLABS_API_KEY')
```

## Голос владелец (ElevenLabs)

| Название | Voice ID | Категория |
|----------|----------|-----------|
| **creator RU (professional)** | `YOUR_VOICE_ID` | professional (PVC) — канон |
| ~~DefaultVoice~~ | ~~`YOUR_VOICE_ID`~~ | удалён: API отвечает 400 `voice_not_found` (проверено 29.09.2026) |

PVC дообучен (`fine_tuning.state`) под `eleven_multilingual_v2`, `eleven_flash_v2_5`, `eleven_turbo_v2_5`.
**Eleven v4** (`eleven_v4`, «fastest and most emotive», 90+ языков, до 10 000 знаков; `eleven_v4_turbo` — вдвое
дешевле) дообучения не поддерживает (`can_be_finetuned=false`): голос строится по образцам PVC, запрос с этим
voice_id проходит (200). У v4 нет `style`, `use_speaker_boost` и SSML — слать только `stability` (0.5) и
`similarity_boost`. **`speed` v4 молча игнорирует** (замер 01.10: 3,68 с против 3,60 с) — темп меняется после синтеза
через `ffmpeg atempo`. Сравнение v4 и v2 на одном тексте — `./video-jobs/sample-voice-test/` (29.09).

### Русские ударения и темп в v4 — читать перед любой озвучкой владелец

Без подсказок v4 путает омографы и переносит ударение на «о» («Клод Код у меня стОит»). Заглавная буква
и знак U+0301 помогают в одном дубле из трёх, IPA в слэшах ставит ударение, но портит звуки. Надёжно
работает фонетическая запись со знаком ударения: «стаи́т», «палтара́» (3 из 3). **Антипаттерн избыточного
аканья (инцидент 20.11.2026):** не переписывать безударную «о» → «а» в устойчивых словах/словосочетаниях
(«командной строки́»), где v4 и так ставит ударение верно — на несловарной форме (`страки́`) v4 игнорирует
U+0301 и ударяет «стрАки», а `stress_audit.py` пропускает слово без «о». Текст для экрана и текст для голоса
держать раздельно, делать до трёх дублей с разными `seed`. **Двухконтурный гейт до рендера и выкладки:**
(1) фонемный аудит `stress_audit.py` (ловит перенос на «о/ё» + предупреждает о OOV-аканье); (2) прямое
прослушивание итогового аудио через мультимодальный `read_file` по компактному моно-MP3 (`48k`, `22050 Hz`,
`< 500 КБ` в `scratch/`: `ffmpeg -y -i <in> -vn -ac 1 -ar 22050 -b:a 48k <scratch/listen.mp3>`) — ловит
любые сдвиги на а/е/и/у/я и проглоченные звуки. Темп «чуть быстрее» = `atempo=1.06`, тайминги слов делить
на тот же коэффициент. Всё с замерами, ложными срабатываниями проверки и командами — `references/v4-russian-stress-and-tempo.md`;
готовая реализация — `./video-jobs/story-talk/tools/voice.py` (+ `stress_audit.py`, `phones.py`).

### Озвучка с таймингами слов: защищённый конвейер (`scripts/`)

Когда нужны один платный вызов, тайминги слов под субтитры и проверяемый результат (озвучка под видео, дописанный хвост/CTA).
Скрипты запускать, не читать (`--help`); только stdlib и `ffmpeg`, ключ — из окружения или `--env-file`. Контракты API, форматы и границы
доказательств — `references/provider-contract.md`. Пары `{показать|сказать}` те же, что в `voice.py` выше.

```bash
S=~/.gemini/config/skills/elevenlabs/scripts; J=./video-jobs/<job>; K=~/.claude/.credentials.master.env
python $S/alignment_audio.py prepare --script $J/script.txt --output-root $J/prepared-01        # spoken.txt (в голос) + display.txt (в субтитры)
python $S/provider.py preflight --voice-id <ID> --model-id <модель> --env-file $K --output $J/preflight.json   # только GET, кредиты не тратятся
python $S/provider.py tts --preflight $J/preflight.json --text $J/prepared-01/spoken.txt --output-root $J/native-01 --env-file $K --paid-generation-authorized [--seed N]
python $S/alignment_audio.py finish --input $J/native-01/native.mp3 --script $J/script.txt --alignment $J/native-01/alignment.json --tempo 1.06 --segments a,b,c --output-root $J/finished-01
```

- Голос и модель задаются явно, по умолчанию их нет; после сбоя голос и модель молча не менять.
- `--paid-generation-authorized` ставить, когда владелец попросил озвучить; в кроне, рое и ботах — только с его разрешения.
- Про-голос владелец на v4 API не подтверждает (дообучения под v4 нет, запрос при этом проходит): `preflight --confirm-pvc-compatible`, решение пишется в квитанцию.
- Папки вывода одноразовые, `attempt.json` пишется до запроса. Таймаут или обрыв = исход неизвестен: смотреть историю аккаунта, платный вызов вслепую не повторять.
- Темп применяется один раз (`--tempo`), тайминги слов делятся на тот же коэффициент; `speed` провайдера и локальное ускорение вместе не использовать. Текст режется на куски по фразам, не по числу знаков.
- Хвост/CTA: `stitch` дописывает его к утверждённой основе (48 кГц стерео PCM16), не меняя ни одного сэмпла основы; пик от 0,96 или перелив речи — ошибка, а не обрезка.
- Музыка: `provider.py music --spec` (модель и длина явные, prompt XOR composition_plan). Лимит длины по контракту — в `provider-contract.md`; «~30 с» в разделе Music Generation ниже — наблюдение для music_v1.
- Тайминги и распознавание речи слух не заменяют: имена, аббревиатуры и тембр проверяются прослушиванием.
- Правка одного слова: послушать участок вокруг него по таймингам, переозвучить фразу целиком в контексте тем же голосом и моделью (новый платный вызов — с авторизацией), вставить коротким кроссфейдом, сверить остальные сэмплы и длительность видео. Длина вставки подбирается под слово, готового числа нет.
- Клон голоса из вебинара: `scripts/isolate_speaker.py` (оставить основного говорящего) → `scripts/voice_dataset.py` (тишина, громкость, нарезка).

> **Локальная альтернатива (экономия кредитов):** для массовой/черновой RU-озвучки, длинных аудиокниг, dictation и офлайн — см. `references/local-voicebox-eval.md` (Voicebox / Chatterbox / Qwen3-TTS на your GPU, 0 кредитов). ElevenLabs остаётся каноном для флагманской озвучки владелец, SFX и music.

## When to Use ElevenLabs

**Best for:**
- Text-to-speech (TTS) generation
- Voice cloning (instant & professional)
- Sound effects generation
- Speech-to-speech voice conversion
- Dubbing & localization
- Real-time voice agents

**Advantages:**
- Most natural-sounding voices
- 70+ languages support
- Ultra-low latency (75ms with Flash)
- Voice cloning from 1 minute of audio
- Emotional expression control

## Dependencies

```bash
pip install elevenlabs
```

## Models

| Model | ID | Latency | Best For |
|-------|-----|---------|----------|
| Eleven v4 | eleven_v4 | Medium | Самая живая подача, PVC владелец без дообучения; только stability/similarity |
| Eleven v4 Turbo | eleven_v4_turbo | Lower | Вдвое дешевле v4 |
| Eleven v3 | eleven_v3 | Higher | Highest quality, emotions |
| Multilingual v2 | eleven_multilingual_v2 | Medium | 29 languages, expressive |
| Flash v2.5 | eleven_flash_v2_5 | ~75ms | Real-time apps |
| Turbo v2.5 | eleven_turbo_v2_5 | ~250ms | Balance quality/speed |

## Basic Usage

### Setup Client

```python
from elevenlabs import ElevenLabs
import os

client = ElevenLabs(api_key=os.getenv('ELEVENLABS_API_KEY'))
```

### Text-to-Speech

```python
def text_to_speech(text: str, voice_id: str = "JBFqnCBsd6RMkjVDRZzb",
                   model: str = "eleven_multilingual_v2"):
    """Generate speech from text."""

    audio = client.text_to_speech.convert(
        text=text,
        voice_id=voice_id,
        model_id=model,
        output_format="mp3_44100_128",
        voice_settings={
            "stability": 0.5,
            "similarity_boost": 0.75,
            "style": 0,
            "use_speaker_boost": True
        }
    )

    # Save to file
    with open("output.mp3", "wb") as f:
        for chunk in audio:
            f.write(chunk)

    return "output.mp3"
```

### Streaming TTS (Real-time)

```python
def stream_speech(text: str, voice_id: str):
    """Stream speech for real-time playback."""

    audio_stream = client.text_to_speech.stream(
        text=text,
        voice_id=voice_id,
        model_id="eleven_flash_v2_5",  # Best for streaming
        output_format="mp3_44100_128"
    )

    # Play directly
    from elevenlabs.play import play
    play(audio_stream)
```

## Music Generation (`client.music.compose`)

ENDPOINT: `client.music.compose(prompt, music_length_ms, force_instrumental, model_id)` — добавлено 2026-05-31, params исправлены 2026-06-06 (production-used).

### Quickstart

```python
from elevenlabs import ElevenLabs
import os

client = ElevenLabs(api_key=os.environ['ELEVENLABS_API_KEY'])

result = client.music.compose(
    prompt='Tense underscore, sub-bass pulse, sparse percussion, no vocals',
    music_length_ms=30000,     # ← НЕ length_ms! (см. ниже)
    force_instrumental=True,    # инструментал без вокала
    model_id='music_v1',
)

with open('bgm.mp3', 'wb') as f:
    for chunk in result:
        f.write(chunk)
```

### Hard limits + param names

- **CRITICAL — имя параметра длины = `music_length_ms`, НЕ `length_ms`.** `length_ms=...` → `TypeError: MusicClient.compose() got an unexpected keyword argument 'length_ms'` (проверено в проде, июнь 2026).
- Инструментал — через `force_instrumental=True` (надёжнее, чем «no vocals» в тексте промпта).
- `model_id='music_v1'`.
- **~30 seconds на одну генерацию** (длиннее режь на сегменты с narrative handoff, см. video-generation `skills/video-generation/references/audio.md`).
- Output: MP3 stream. Generation time: 10-30 sec wall-clock.

### CRITICAL: Named-artist policy

Любой prompt со ссылкой на named artist → `content_policy_violation`. Это **всегда** падает:

- `'in the style of [Named Artist]'`
- `'[Artist]-style vocal'`
- `'sounds like [Track] by [Artist]'`
- `'[Composer] cinematic'`

**Workaround = ТОЛЬКО descriptor substitution.** Никаких имён.

| Запрещено | Заменить на дескрипторы |
|---|---|
| `Hans Zimmer cinematic` | `Massive orchestral underscore, sub-bass pulse, brass swells, heroic` |
| `in the style of Vangelis` | `Synthesized 80s sci-fi, analog warm pads, slow arpeggios` |
| `Lo-fi hip-hop like Nujabes` | `Jazzy lo-fi, soft vinyl crackle, lazy drum samples, mellow piano` |
| `Sounds like Lord of the Rings score` | `Celtic strings, choir swells, epic fantasy underscore, heroic horn motif` |
| `John Williams adventure` | `Sweeping orchestral adventure, brass fanfare, rolling strings` |

### Длинные треки (>30s)

Генерируй 2 сегмента по 30s с narrative handoff в prompt'е, концатенируй **БЕЗ crossfade** (jarring на музыке):

```python
seg1 = client.music.compose(prompt='Dark mystery cinematic underscore, low strings, builds slowly', music_length_ms=30000, force_instrumental=True, model_id='music_v1')
seg2 = client.music.compose(prompt='Continues from dark mystery, transitions into battle, percussion enters, brass swells', music_length_ms=30000, force_instrumental=True, model_id='music_v1')
# ffmpeg -i seg1.mp3 -i seg2.mp3 -filter_complex "[0:a][1:a]concat=n=2:v=0:a=1[out]" -map "[out]" full.mp3
```

### Когда что использовать

| Задача | Решение |
|---|---|
| Quick BGM под шортс | **ElevenLabs Music** — быстрее, не нужен service account |
| Commercial-safe license для коммерческого ролика | **Lyria 2** (Vertex AI, см. `video-generation/references/audio.md`) |
| Кинематографический score для книжного трейлера | **Lyria 2** 2×30s + acrossfade |

## Production voice IDs

### владелец voice (clone) — точные production settings

```python
audio = client.text_to_speech.convert(
    voice_id='YOUR_VOICE_ID',   # creator PVC (replace with your PVC voice_id)
    text='Сегодня разберём, как…',
    model_id='eleven_multilingual_v2',
    voice_settings={
        'stability': 0.55,
        'similarity_boost': 0.80,
        'style': 0.15,
        'use_speaker_boost': True,
    },
)
```

**Отклонения от этих параметров → voice cracks, потеря тембра, over-acting.** Не править без причины.

### EN voices on RU — эмпирически лучше native RU

Английские voice IDs через `eleven_multilingual_v2` на русском тексте дают тембр заметно лучше native RU voices. Подтверждено в production (владелец shortform pattern).

| Voice | voice_id | Use |
|---|---|---|
| Matthew Villain | `bwCXcoVxWNYMlC6Esa8u` | mystical / character / book trailer narrator (RU и EN) |
| Brian | (см. ElevenLabs catalog) | confident male, корпоративные шортсы |

### Voice settings ranges (общие)

| Параметр | Range | Эффект |
|---|---|---|
| `stability` | 0.20–0.35 | expressive, актёрская подача |
| `stability` | >0.60 | robotic, монотонный |
| `similarity_boost` | 0.80–0.90 | character lock, держит тембр |
| `style` | 0.2 | intimate, разговорный |
| `style` | 0.8 | dramatic, театральный |
| `use_speaker_boost` | True | всегда True для production |

Тестируй 5-10 voice IDs с identical text прежде чем commit к final.

### Instant Voice Cloning

```python
from io import BytesIO

def clone_voice(name: str, audio_files: list):
    """
    Clone voice from audio samples.

    Requirements:
        - Minimum 1 minute of clean audio
        - Best results with 2-3 minutes
    """
    files = [BytesIO(open(f, "rb").read()) for f in audio_files]

    voice = client.voices.ivc.create(
        name=name,
        files=files,
        remove_background_noise=True
    )

    return voice.voice_id
```

### Sound Effects Generation

```python
def generate_sound_effect(description: str, duration: int = 10):
    """
    Generate sound effect from text description.

    Max duration: 22 seconds
    """
    audio = client.text_to_sound_effects.convert(
        text=description,
        duration_seconds=duration,
        prompt_influence=0.5
    )

    with open("effect.mp3", "wb") as f:
        for chunk in audio:
            f.write(chunk)

    return "effect.mp3"

# Examples:
# "Cinematic braam for movie trailer"
# "Forest ambience with birds chirping"
# "Spaceship engine humming"
```

### Speech-to-Speech (Voice Changer)

```python
def change_voice(audio_path: str, target_voice_id: str):
    """Convert voice in audio to target voice."""

    with open(audio_path, "rb") as audio_file:
        result = client.speech_to_speech.convert(
            voice_id=target_voice_id,
            audio=audio_file,
            model_id="eleven_multilingual_sts_v2",
            remove_background_noise=True
        )

    with open("voice_changed.mp3", "wb") as f:
        for chunk in result:
            f.write(chunk)

    return "voice_changed.mp3"
```

### List Available Voices

```python
def get_voices():
    """Get all available voices."""

    voices = client.voices.search(page_size=100)

    for voice in voices.voices:
        print(f"{voice.name}: {voice.voice_id}")

    return voices.voices
```

## Voice Settings

| Parameter | Range | Description |
|-----------|-------|-------------|
| stability | 0-1 | Voice consistency (0.5 recommended) |
| similarity_boost | 0-1 | Voice matching (0.75 recommended) |
| style | 0-1 | Style exaggeration (0 recommended) |
| use_speaker_boost | bool | Enhance voice similarity |

## Output Formats

- `mp3_22050_32` - Low quality
- `mp3_44100_128` - Standard (default)
- `mp3_44100_192` - High quality (Creator+)
- `pcm_16000`, `pcm_44100` - Raw PCM
- `opus_48000_64` - Opus codec

## API Pricing

| Plan | Cost | Credits |
|------|------|---------|
| Free | $0/mo | 10,000 chars |
| Starter | $5/mo | 30,000 chars |
| Creator | $22/mo | 100,000 chars |
| Pro | $99/mo | 500,000 chars |

## Quick Reference

| Task | Code |
|------|------|
| TTS | `client.text_to_speech.convert(text, voice_id)` |
| Stream | `client.text_to_speech.stream(text, voice_id)` |
| Clone voice | `client.voices.ivc.create(name, files)` |
| Sound effects | `client.text_to_sound_effects.convert(text)` |
| Voice change | `client.speech_to_speech.convert(voice_id, audio)` |

## Tips

1. **eleven_flash_v2_5** - лучший для real-time (75ms latency)
2. **eleven_multilingual_v2** - лучшее качество для записей
3. Для voice cloning нужно минимум 1 минута чистого аудио
4. `stability=0.5` - оптимальный баланс эмоций
5. Sound effects до 22 секунд максимум
6. Поддержка 70+ языков

## Known Gotchas (Auto-Learned)

- **[2026-11-25] ElevenLabs v4 TTS helper sending style and use_speaker_boost in voice_settings triggers HTTP 400 fallback to v2, and muted speaker video in hybrid reels skips TTS unless has_audio is probed** → **Fix:** Send only stability and similarity_boost when model_id starts with eleven_v4, save alignment.json beside voice WAV for stress_audit.py, and probe speaker_clip has_audio before assuming live voice
