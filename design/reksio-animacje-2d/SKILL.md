---
name: reksio-animacje-2d
description: 'Proste animacje 2D z keyframe dla REKSIO: CSS/GSAP na web, Lottie i SVG (draw-on, morph), animowane napisy/kinetic typography, logo sting i lower-thirds do rolek. Używaj przy animacjach wejść sekcji, ikon, napisów na rolkach, intro/outro znaku i mikrointerakcjach strony. Also matches: animacja 2D, keyframes, lottie, svg animation, kinetic text, logo sting, animowane napisy, motion 2D.'
license: MIT
metadata:
  author: adrianmikigo-cloud
  version: "1.0.0"
---

# REKSIO — proste animacje 2D (keyframe)

Małe, celowe animacje 2D: wejścia sekcji i napisów, ikony, lower-thirds,
logo sting na rolkach. Podstawa: klatki kluczowe (start–mid–end), easing
i stagger. Przepisy krok po kroku: [`references/KEYFRAME-PRZEPISY.md`](references/KEYFRAME-PRZEPISY.md).
Współpracuje z `motion-design`, `reksio-reels` i `reksio-grafika-reklamowa`.

## Dobór narzędzia do wyjścia

| Wyjście | Narzędzie | Dlaczego |
| --- | --- | --- |
| Mikroanimacja na stronie (hover, wejścia) | CSS `@keyframes` / GSAP | lekko, bez plików zewnętrznych |
| Ikona/loader wielokrotnego użycia, plik do App/web | **Lottie** (`lottie-animations`) | jeden JSON, mały rozmiar, odtwarzalny wszędzie |
| Logo draw-on, ścieżki, morph kształtu | **SVG** (`svg-animations`) | skalowalny wektor, animacja `stroke-dashoffset` |
| Scrollowe sekcje strony www31 | GSAP + ScrollTrigger (`gsap-scrolltrigger`, `animate`, `choreograph`) | synchronizacja ze scrollem |
| Napisy kinetyczne w rolce | Remotion (`remotion-captions`, `kinetic-typography`) | frame-accurate, render do MP4 9:16 |
| Logo sting 1–2 s (intro/outro rolki) | SVG draw-on lub Remotion | prosty znak sam się rysuje → pop |

## Workflow keyframe

1. **Storyboard klatek**: wypisz pozy klucze (start / mid / end) i czasy —
   np. sting 48 klatek @24 fps: 0–18 rysowanie, 18–30 pop, 30–48 settle + napis.
2. **Easing nie jest ozdobą**: wejścia — ease-out (szybki start, miękkie
   lądowanie), ruch w przestrzeni — ease-in-out, akcent — lekki overshoot
   (spring/pop). Unikaj liniowego tempa i „bounce" na poważnych napisach.
3. **Stagger z sensem**: litery/słowa 30–80 ms; elementy sekcji tak, by oko
   szło za hierarchią (tytuł → info → CTA), nie równoległy deszcz.
4. **Transformacje, nie layout**: animuj `transform`/`opacity` (i stroke
   w SVG); unikaj animowania width/top powodujących layout thrash.
5. **Pętle**: punkt zapętlenia = klatka końcowa wraca do startu bez skoku
   (te same pozycje/wartości na styku); ikony loaderów pętlij od pierwszej klatki.
6. **Weryfikacja klatkami**: eksport klatek start/mid/end (screenshoty/
   contact sheet) i podgląd w docelowym rozmiarze — animacja ma działać
   też jako zatrzymany kadr (plakat ≠ przypadek).
7. **`prefers-reduced-motion` zawsze**: wersja bez ruchu (stan końcowy
   od razu) dla web; w rolce ogranicz flash i gwałtowne skoki napisów.

## Typowe przepisy Reksia

- **Logo sting (rolki)**: znak rysuje się draw-on (SVG) lub scale-pop
  (Remotion spring) 0,8–1,5 s na czarnym/duotone tle → napis klubu fade-up.
  Plik źródłowy w repo produkcyjnym; eksport MP4 wg `reksio-reels` SPECS.
- **Lower third**: belka wjeżdża od lewej (translateX + clip), imię/nazwisko
  fade-up, rola mniejszym krojem delayed o 120 ms; znika reverse, nie znika
  nagle. Dane tylko z FAKTY.md.
- **Kinetic captions**: słowo po słowie, highlight bieżącego słowa (kolor),
  maks. 2 linie; font latin-ext (zobacz `reksio-grafika-reklamowa`).
- **Ikony dyscyplin**: prosta pętla 1,4–2 s (uderzenie = krótki pop skali
  1→1,08→1 z rotacją ±2°), wywoływana hover/focus na web.

## Czerwone linie

- zero stroboskopu: szybkie flashowanie i migotanie pełnoekranowe odpada
  (zdrowie odbiorców / reduced-motion);
- animacja nie udaje autentyku: zwolnione tempo techniki oznacz w rolce
  jako slow-motion; nie przyspieszaj klipów tak, by technika wyglądała inaczej, niż była;
- napisy/dane w animacji — te same zasady co w FAKTY (wyniki, terminy), nazwy
  własne bez błędów;
- cudze animacje/Lottie z sieci tylko na licencji; własny JSON/SVG trzymaj
  w repo z nazwą źródła, gdy inspirowane cudzym przepisem.
