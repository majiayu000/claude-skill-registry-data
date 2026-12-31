---
name: reksio-grafika-reklamowa
description: 'Grafika reklamowa REKSIO Fight Team: logo i warianty znaku, plakaty i kreacje ze zdjęć klubowych, kolaże/montaże z większej liczby zdjęć, relacje foto z turniejów/wyjazdów/sali (retusz, wycinanie postaci, efekty duotone/halftone/grain/neon), generowanie napisów i typografii po polsku. Używaj przy logo, plakacie turnieju/naboru, grafice na FB/IG, okładce rolki i kreacjach reklamowych klubu. Also matches: logo Reksio, plakat, kolaż, montaż zdjęć, relacja z turnieju, grafika ze zdjęcia, typografia, napisy, kreacja reklamowa, poster, logo design.'
license: MIT
metadata:
  author: adrianmikigo-cloud
  version: "1.0.0"
---

# REKSIO — grafika reklamowa (logo, plakaty, napisy, efekty)

Grafika statyczna klubu: znak/logo, plakaty (turniej, nabór, grafik),
kreacje FB/IG — zawsze na **prawdziwych zdjęciach klubowych** i zweryfikowanych
danych. Większe paczki zdjęć, selekcję, kolaże/montaże z wielu ujęć oraz relacje
z turniejów/wyjazdów/sali obsługuje [`reksio-relacje-zdjeciowe`](../reksio-relacje-zdjeciowe/SKILL.md);
tutaj zostają logo, typografia i pojedynczy plakat/kreacja. Fakty i czerwone linie: [`reksio-fight-team`](../reksio-fight-team/SKILL.md);
przepisy efektów w [`references/EFEKTY-I-TYPOGRAFIA.md`](references/EFEKTY-I-TYPOGRAFIA.md).

## Logo / znak

Ważne: użytkownik dostarczył znak klubu 2026-12-19 (zapisany w FAKTY.md oraz w
`media/grafika/logo/zatwierdzone/` wraz z eksportem transparentnym); kolory,
fonty i brandbook nadal są do potwierdzenia. Nowy znak nadal najpierw
projektujemy jako **koncepty do akceptacji klubu**, a dostarczonego znaku
używamy w wersjach z `media/grafika/logo/`.

1. **Brief max 5 pytań** (nazwa, odbiorcy, 3–5 przymiotników marki,
   konkurencja/kontrprzykłady, zakazy) albo jawne założenia zapisane w pliku.
2. **Koncepty** — skill `logo-design` (kaankiziltug): 8–12 jednozdaniowych
   idei (wordmark, monogram, emblem, pictorial) → 3 najróżniejsze zbudowane
   w SVG, najpierw w czerni. Szybkie warianty/showcase: `logo-generator`.
3. **Testy przed wyborem**: znak w 16/32/64 px, w jednym kolorze, odwrotność
   na ciemnym; czytelność z daleka (plakat) i w awatarze social.
4. **Finalizacja po akceptacji klubu**: kit SVG (primary/mono/reverse/
   favicon/app-icon), tekst w znaku jako ścieżki po sprawdzeniu licencji
   fonta, nazwy plików i krótki przewodnik użycia (clearspace, min. rozmiar,
   zakazane przeróbki). Bez gwarancji dopuszczalności znaku — klub sprawdza
   zastrzeżenie znaku u rzecznika; nigdy nie deklaruj „wolny od praw".

## Plakat / kreacja ze zdjęcia

1. **Źródło**: tylko zdjęcia klubowe (z `www03`/archiwum klubu) lub
   licencjonowane; cudze kadry — przez pryzmat `tresci-z-internetu`.
2. **Retusz i przygotowanie**: `photo-retouch-master` (retusz), `photo-editing-craft`
   (edycja/korekta), wycinanie postaci i maski — osoba wycięta musi siedzieć
   naturalnie w kompozycji (światło/kierunek cienia zgodne z tłem).
3. **Kompozycja**: `canvas-design` (plakat PNG/PDF) wg EFEKTY-I-TYPOGRAFIA:
   hierarchia komunikatu (co? kto? gdzie? kiedy?) 1 główny napis, 1 CTA;
   dane wydarzenia tylko z FAKTY.
4. **Efekty reklamowe/plakatowe**: duotone, halftone, grain, gradient map,
   neon, RGB-split, sticker outline, „kanapka" typograficzna (tekst za/ przed
   wyciętą postacią) — dobierz max 2 efekty na kreację; tło generatywne przez
   `algorithmic-art` (p5.js), gdy brakuje kadru.
5. **Eksport**: social 1080×1350 i 1080×1920 (okładki rolek/story),
   plakat ekranowy A4@~150–300 dpi proporcji; do druku dolicz spad 3 mm
   i nie obiecuj CMYK, jeśli pipeline jest RGB — zaznacz w pliku.

## Większa paczka zdjęć — kiedy przejść do relacji foto

Gdy materiałem jest wiele zdjęć (relacja z turnieju/wyjazdu, paczka z sali,
ring i fotografie grupowe) albo powstaje kolaż/poster z kilku ujęć, prowadź
pracę w `reksio-relacje-zdjeciowe`: selekcja, spójna obróbka paczki, przepisy
montażu A–F, podpisy i archiwum. Logo, fonty i efekty z tego skilla nadal
obowiązują w montażu — szczególnie: test glyphów PL, max 2 efekty, dane
wydarzenia tylko z FAKTY i logo tylko potwierdzone albo jawnie jako koncept.

## Napisy / typografia (generowanie napisów)

- Hierarchy najpierw: tytuł (1–3 słowa) > informacja > CTA; reszta ma zniknąć.
- Font tylko z **polskimi znakami latin-ext**; test glyphów samplem
  „Zażółć gęślą jaźń" w każdej kreacji (brak ą/ł = błąd fontu, nie skrót).
- Mocno displayowe kroje na tytuły, czytelny sans na informacje; tracking
  nagłówków lekko ujemny, caps tylko krótkie hasła (PL caps z diakrytykami).
- Napis jako grafika: eksport PNG z przezroczystością lub SVG; w logo finalnym
  ścieżki zamiast żywego tekstu po licencji fonta.
- Animowane napisy (rolki/web) — skill `reksio-animacje-2d` + `kinetic-typography`.

## Czerwone linie

- dane na kreacji (terminy, miejsce, ceny) tylko z FAKTY.md — „do
  potwierdzenia" nie trafia na plakat jako fakt;
- prawdziwe zdjęcia klubu ≠ fotomontaż sugerujący walkę/wynik, który nie
  miał miejsca; stylizacje (anime/duotone) oznaczaj jako kreację, nie dokument;
- cudze logo federacji/organizatorów tylko informacyjnie wg zasad partnera,
  nie jako własne logo klubu;
- twarze dzieci — zgody jak w `reksio-reels` (Grupy Dziecięce).
