---
name: reksio-reels
description: 'Rolki FB/IG (Reels, Shorts) REKSIO Fight Team: pionowe wideo 9:16 1080x1920 z prawdziwych treningów i zdjęć klubu — produkcja w Remotion/HyperFrames, montaż klipów, napisy PL, okładka, eksport i publikacja na Facebooku i Instagramie. Używaj przy każdej rolce, teaserze wydarzenia, klipie z treningu/walki lub slideshow ze zdjęć klubowych. Also matches: rolka, reels, FB reels, IG reels, short, pionowe wideo, 9:16, teaser turnieju.'
license: MIT
metadata:
  author: adrianmikigo-cloud
  version: "1.0.0"
---

# REKSIO — rolki FB/IG

Pionowe wideo klubu: prawdziwe treningi, walki i zdjęcia, montowane pod
format Reels (FB + IG, ten sam plik). Skill dziedziczy czerwone linie
[`reksio-fight-team`](../reksio-fight-team/SKILL.md) — fakty, wyniki, daty
i media tylko zweryfikowane; szczegóły formatu w
[`references/SPECS-ROLEK.md`](references/SPECS-ROLEK.md).

## Format w skrócie

- **1080×1920 (9:16)**, MP4 H.264, fps zgodne ze źródłem (25/30), napisy PL.
- Treść krytyczna (twarz, napis, logo) w **strefie bezpiecznej środka** —
  góra i dół ekranu zasłaniają UI aplikacji; przed publikacją obejrzyj
  podgląd na telefonie w **obu** aplikacjach (UI się zmienia).
- Hook w pierwszych 1–2 s: najmocniejszy klip/ujęcie od razu, bez czołówek.
- Długość robocza: klipy treningowe zwykle 15–35 s; slideshow ze zdjęć dobierz
  do tempa (2–3 s/ujęcie). Bez obietnic zasięgu — liczy się treść i napis.

## Workflow

1. **Brief** — jeden cel rolki (nabór, zajęcia, walka, gratulacje z tytułem
   tylko jeśli zweryfikowany w FAKTY) i jeden hook. Daty/miejsca/ceny tylko
   z `reksio-fight-team/references/FAKTY.md`.
2. **Materiał** — prawdziwe klipy/zdjęcia klubu (`video-edit-master` do
   selekcji i przycięcia surowców z telefonu; `media-use`/`slideshow`
   HyperFrames dla zdjęć). Zero wygenerowanych „walk" udających autentyk.
3. **Kompozycja** — programowo: **Remotion** (`remotion-create` +
   `remotion-captions` dla napisów, logo, CTA) albo **HyperFrames**
   (HTML→wideo, gdy źródłem są slajdy/grafiki). Skille: `remotion-*`,
   `hyperframes`, `hyperframes-cli`, `media-use` zainstalowane w tym repo.
4. **Napisy PL** — wypalone w filmie + plik `.srt` obok; maks. 2 linie,
   kontrast z obrysem; **font z polskimi znakami** (ą, ę, ł, ż) — sprawdź
   rendering przed eksportem. Skill `canvas-design` robi
   okładkę rolki (klatka 1080×1920 z tytułem).
5. **Dźwięk** — mowa czysta, bez przesteru (szczyty < −1 dBTP); muzyka tylko:
   biblioteka audio Meta w aplikacji, własna/licencjonowana klubu lub audio
   oryginalne z klipu. Nigdy zripowane MP3 z YouTube/SPOTIFY.
6. **Eksport i podgląd** — `remotion-render` / `hyperframes-cli render`
   wg `references/SPECS-ROLEK.md`; podgląd na telefonie: FB i IG, napisy
   czytelne, UI nie zasłania hasła ani CTA.
7. **Publikacja** — ten sam plik na FB i IG; opis PL (fakt + CTA, np. grafik/
   zapis — tylko dane z FAKTY), hashtags rzeczowe i umiarkowane, okładka
   ustawiona ręcznie, tekst alternatywny gdy aplikacja pozwala.
8. **Archiwum** — projekt (kompozycja Remotion/HyperFrames), master,
   `.srt`, okładka i opis w jednym folderze; nazwy wg SPECS.

## Zgody i wizerunek

- **Grupy Dziecięce:** rozpoznawalne twarze dzieci publikuj tylko za zgodą
  klubu/rodziców (zob. „Do potwierdzenia" w FAKTY.md). Bez zgody: ujęcia
  ze tyłu, detale (rękawice, praca nóg), rozmycie twarzy.
- Dorośli na treningu/walce: materiał klubowy publikujemy zgodnie z zasadami
  klubu; przy wątpliwości pytaj klub, nie zgaduj.
- Cudzego materiału (klipy innych klubów/organizatorów, transmisje) nie
  wycinaj do rolek bez prawa — patrz `tresci-z-internetu`.

## Czerwone linie (poza tymi z `reksio-fight-team`)

- nie wymyślaj wyników, dat turniejów, nazwisk rywali ani „tytułów" do napisu;
- nie generuj AI-walk/zdjęć jako materiału dokumentalnego z klubu;
- nie kopiuj cudzego formatu 1:1 (analiza `reverse-any-video` wolno tylko
  jako lekcja struktury — własne klipy, tekst i muzyka);
- nie używaj muzyki bez licencji ani cudzych znaków/logotypów federacji
  jako własnego brandingu rolki;
- nie publikuj twarzy dzieci bez zgody ani ryzykownych ujęć sugerujących
  niebezpieczne zachowania do naśladowania przez najmłodszych.

## Narzędzia w tym repo

| Zadanie | Skill |
| --- | --- |
| Kompozycja/remont wideo | `remotion-create`, `remotion-best-practices`, `remotion-markup`, `remotion-elements`, `remotion-studio` |
| Napisy | `remotion-captions` (+ `.srt`) |
| Render | `remotion-render`, `hyperframes-cli` |
| Slideshow ze zdjęć | `hyperframes`, `media-use`, `slideshow`, `hyperframes-registry` |
| Montaż surowców | `video-edit-master` |
| Okładka plakatu | `canvas-design` |
| Teaser GIF | `slack-gif-creator` (adaptacja pod social) |
