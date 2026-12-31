---
name: reksio-video-animacja
description: 'Animowane wideo i rolki REKSIO end-to-end: storyboard i shotlista, animatic, techniki 2D (kinetic typography, whiteboard/diagram, logo sting, beat-sync, Ken Burns ze zdjęć), voiceover i SFX, napisy automatyczne PL, eksport 9:16. Używaj przy animowanej rolce, explainerze naboru, motion-plakacie, intro/outro i każdym filmie z animacją zamiast tylko surowych klipów. Also matches: animowane wideo, explainer, whiteboard, beat sync, storyboard, voiceover rolki, motion video, animated reel.'
license: MIT
metadata:
  author: adrianmikigo-cloud
  version: "1.0.0"
---

# REKSIO — animowane wideo i rolki (produkcja)

Pełny łańcuch filmu animowanego klubu: od storyboardu po eksport.
Format i publikację dyktuje [`reksio-reels`](../reksio-reels/SKILL.md)
(SPECS 9:16), fakty — [`reksio-fight-team`](../reksio-fight-team/SKILL.md),
techniki klatek — [`reksio-animacje-2d`](../reksio-animacje-2d/SKILL.md).
Techniki i szablon shotlisty: [`references/TECHNIKI-I-SHOTLISTA.md`](references/TECHNIKI-I-SHOTLISTA.md).

## Pipeline (w tej kolejności)

1. **Storyboard + shotlista** (`storyboard-timeline-director`): kadry,
   timecode'y, tekst na ekranie, ścieżka audio — wg szablonu z references.
   Hook w 1–2 s; jeden przekaz na film.
2. **Animatic** — szkic na surowo (ramki/telefon + temp głos/muzyka),
   sprawdź rytm i zrozumiałość bez dopieszczania. Dopiero potem produkcja.
3. **Sceny technikami** (dobór per ujęcie):
   - zdjęcia klubu → Ken Burns/slideshow (`slideshow`, `media-use`);
   - napisy/tytuły → `kinetic-typography` + Remotion captions;
   - wyjaśnienie (technika, nabór krok po kroku) → `explainer-video`,
     `whiteboard-animation` (rysowanie po kolei), diagram taktyki;
   - historia z foto opowiadana ruchem → `javascript-animation` (canvas);
   - znak → `logo-animation` / SVG draw-on (`reksio-animacje-2d`);
   - cięcia pod rytm → `beat-sync-editing`; kadrowanie → `shot-composition`;
   - miękkie „żywe" ruchy napisów/elementów → `physics-spring-choreography`
     (keyframe'y liczone sprężyną, nie zgadywane), morph/Lottie → `svg-lottie-morph`,
     `text-to-lottie`, `lottie-animations`.
4. **Głos i dźwięk**: voiceover TTS (`text-to-speech`, ElevenLabs — wymaga
   konta/klucza API; bez niego nagranie własne) → czyszczenie/mastering
   (`podcast-audio-master`); SFX whoosh/hit (`sound-effects` lub biblioteki);
   muzyka tylko licencjonowana/biblioteka Meta (jak `reksio-reels`), ducking
   muzyki pod mowę. Ocena referencyjnej rolki konkurencji: `reverse-any-video`
   + `style-sampling` — tylko struktura i rytm, nigdy cudze klipy/muzyka/tekst.
5. **Napisy**: transkrypcja `speech-to-text` → korekta człowieka (nazwiska,
   nazwy klubów/turniejów wg FAKTY.md; automat PL chybia w nazwiskach!) →
   wypalone + `.srt` (jak `reksio-reels`).
6. **Render + QA**: `remotion-render`/`hyperframes-cli`, kontrola
   `broadcast-export-qa` + checklist z SPECS-ROLEK (telefon FB i IG,
   strefy UI, okładka). Wersja 16:9 na web/YouTube tylko z tych samych scen
   (center-safe), nie osobna produkcja.
7. **Archiwum projektu**: storyboard/shotlista, animatic, źródła scen
   (kompozycje Remotion/HyperFrames/JS), master, `.srt`, opis publikacji.

## Zasady rytmu

- Cięcia na beacie muzyki/voiceovera; zmiana kadru nie szybciej niż oko
  czyta napis (min. ~0,8–1 s na kartę tekstu, dłużej przy danych naboru).
- Animacja służy hierarchii: wejście hook → dowód (klipy/zdjęcia) → CTA.
  Dekoracyjny ruch na całym filmie = brak hierarchy — tnij.
- Jedna spójna „gramatyka ruchu" na film: te same easingi, kierunki
  wejść napisów i logo sting zamykający każdy film (rozpoznawalność serii).

## Czerwone linie

- Dane w napisach/voiceoverze tylko z FAKTY.md; AI-głos nie czyta
  wymyślonych wyników, dat ani obietnic efektów treningu.
- Twarze dzieci i zgody — jak w `reksio-reels`; SFX/uderzenia nie zachęcają
  do naśladowania niebezpiecznych zagrań poza salą.
- Referencje cudzych rolek: analiza rytmu/struktury dozwolona, kopiowanie
  klipów, muzyki, napisów 1:1 albo podszywanie się pod styl żyjącego twórcy
  z cudzym materiałem — nie. Muzyka/SFX: licencje jak w `reksio-reels`.
- ElevenLabs/firmowe API: klucze tylko w env/sekretach, nigdy w repo ani
  w opisach scen; wygenerowany głos oznacz w archiwum projektu.
