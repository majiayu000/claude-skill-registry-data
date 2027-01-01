---
name: live-voice
description: Operate Hermes Live Voice on the Gemini route or the local no-Gemini pipeline (beta).
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [telegram, voice, live-voice, asr, tts, assistant]
    category: messaging
    related_skills: [telegram-sessions, telegram-client, telegram-bots]
---

# Live Voice Skill

Live Voice puts Hermes in a Telegram voice chat (VC). Hermes is the
body and brain; the voice route is only ears and mouth. There are two
routes, selected by config. Do not mix them in one call, and do not
claim a route works until it has been heard working in a real call.

## The two routes

- **`gemini` (existing route).** Gemini Live provides ears and mouth
  inside the VC. This is the route already in use. It needs the
  Gemini key/token setup described in the Live Voice docs
  (`voice_live.gemini_api_key` / `voice_live.token_url`, or the host
  `GOOGLE_API_KEY` / `GEMINI_API_KEY` it reuses). Gemini gets a small
  prompt, never the full Hermes prompt.
- **`local` (beta route).** No Gemini. A separate local pipeline does
  speech-to-text (sherpa-onnx ASR service) and text-to-speech (Piper
  TTS service); Hermes itself produces every reply. This route is
  beta: it is not proven in a live call until the owner has heard it
  there. Say so plainly when asked about its state.

## Config

All keys live under `voice_live` in the global root config.

```yaml
voice_live:
  pipeline: gemini        # gemini | local — which route a call uses
  local:
    enabled: false        # local route refuses to start while false
    asr_url: ""           # base URL of the ASR service, e.g. http://127.0.0.1:PORT
    tts_url: ""           # base URL of the TTS service, e.g. http://127.0.0.1:PORT
    silence_ms: 700       # trailing silence that ends a spoken turn
    owner_only: true      # only the owner's speech is answered
```

Rules:

- `pipeline: local` with `local.enabled: false`, or with an empty
  `asr_url` / `tts_url`, must fail plainly at join time and name the
  missing key. It must not silently fall back to Gemini, and must not
  join the VC mute.
- Changing `pipeline` takes effect on the next call, not mid-call.
- `silence_ms` is the turn-taking knob: lower answers sooner but cuts
  speakers off mid-thought; higher waits longer. Change it only when
  asked, and report the old and new value.
- `owner_only: true` is the default posture for the local route: the
  pipeline hears the whole VC mix (see Limits), so answering everyone
  is an explicit choice, not a default.

## How a local-route call runs

1. **The assistant joins once.** The saved assistant user session
   joins the VC a single time and stays for the call. The pipeline
   plays and listens through that one join; code injects and captures
   audio. Do not rejoin per turn, and do not join a second account to
   work around a failure — report the failure instead.
2. **Continuous listening, silence decides the turn.** Audio is
   captured continuously while the call runs. A turn ends when speech
   is followed by `silence_ms` of silence; only then is the captured
   audio sent to ASR. There is no push-to-talk and no wake word in
   this design.
3. **Mic-mute closes.** When the owner mutes the mic (or leaves), the
   call closes: capture stops, the assistant leaves, and no partial
   turn is answered. Mute is the off switch; respect it immediately,
   do not finish "one last reply" after it.
4. **Fast auxiliary turn, then the real reply.** On a finished turn,
   ASR text goes to a fast auxiliary model turn that produces the
   spoken reply, informed by a short memory brief (who is speaking,
   what was just said, standing facts that matter in a call). Keep
   spoken replies short; a VC is not a document.
5. **Big work becomes a task plus a holding line.** If a spoken
   request needs real work (searching, building, long tool chains),
   start it as a task and speak one short holding line saying it has
   started. Do not keep the caller waiting in silence while tools run,
   and do not read tool output aloud as it streams. Report the result
   when it lands, in speech if the call is still open, otherwise in
   the chat.
6. **Translate is lowest priority and optional.** Translation of
   speech is an optional extra below answering itself. If translation
   is off, slow, or failing, the call continues without it; never let
   it block or delay a reply.

## Choosing models and services: free first, paid at the bottom

When picking what powers any part of the pipeline (ASR model, TTS
voice, auxiliary model), order candidates free / low-rate-limit
first and paid options last. A paid option is used only when the free
ones above it cannot do the job, and that reason is stated, not
assumed. Never move a working free part to a paid one for polish.

## Fallback only where unsure

Fallback exists only at points of genuine uncertainty:

- ASR returns empty or garbled text for a turn: say so in one short
  line and ask the speaker to repeat. Do not guess what was said.
- The auxiliary turn is unsure it understood: ask one clarifying
  question instead of acting on a guess.
- ASR or TTS service is unreachable: end the call plainly and report
  which service failed. Do not switch routes mid-call, and do not
  pretend the other route is the same call continuing.

Where the pipeline is sure — clear transcript, clear request, service
healthy — it acts directly, with no fallback detour and no asking
permission for ordinary replies.

## Genuine limits — state these, do not paper over them

- **ASR quality is unmeasured.** Hindi/Hinglish accuracy of the local
  ASR on real VC audio has not been measured yet. Until the
  measurement script has been run on the box and a live call heard,
  do not quote an accuracy figure or promise understanding.
- **Echo.** The assistant hears the VC mix, which can include its own
  TTS output coming back through other participants' mics. Echo
  handling is not proven; self-triggering is a known risk.
- **Mixed stream.** Capture is one mixed stream, not per-speaker
  tracks. The pipeline cannot reliably tell who said what when people
  overlap; `owner_only` narrows who gets answered, it does not
  separate voices.
- **LLM latency is unknown.** ASR and TTS can be benchmarked, but the
  auxiliary model's reply time on the box is unmeasured, so total
  turn latency cannot be quoted until measured end to end.
- **Telegram rate limits and logout.** The assistant user session can
  be rate-limited or logged out by Telegram. When that happens the
  call ends and re-login is the owner's step; do not retry joins in a
  loop against a limit.
- **The services must run separately.** ASR and TTS are separate
  services that must be started and kept running outside Hermes
  (see the deployment notes in the voice pipeline docs). If they are
  not running, the local route does not work, and Hermes does not
  start them itself.

## Reporting state

When asked about Live Voice, report: which route `pipeline` selects,
whether `local.enabled` is on, whether both service URLs are set, and
what has actually been heard working in a live call versus only
configured. Configured is not working; say which one it is.
