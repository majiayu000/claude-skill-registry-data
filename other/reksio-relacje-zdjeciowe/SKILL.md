---
name: reksio-relacje-zdjeciowe
description: 'Relacje zdjęciowe REKSIO Fight Team: selekcja i obróbka prawdziwych zdjęć klubowych, kolaże i montaże plakatowe z większej liczby zdjęć, galerie/karuzele z turniejów, wyjazdów i treningów z sali, kadry z ringu i zdjęcia grupowe, podpisy FB/IG oraz archiwum paczki. Używaj przy relacji z turnieju/wyjazdu, paczce zdjęć z sali, kolażu/posterze z wielu fotografii, wyborze zdjęć do publikacji i opisach. Also matches: relacja z turnieju, wyjazd, zdjęcia z sali, ring, foto grupowe, kolaż, montaż zdjęć, galeria, karuzela, poster z wielu zdjęć.'
license: MIT
metadata:
  author: adrianmikigo-cloud
  version: "1.0.0"
---

# REKSIO — relacje zdjęciowe (turnieje, wyjazdy, sala, ring, grupy)

Pipeline na **prawdziwych zdjęciach klubowych**: paczka zdjęć → selekcja →
spójna obróbka → kolaż/poster/karuzela → podpis → eksport i archiwum.
Fakty, zgody i czerwone linie: [`reksio-fight-team`](../reksio-fight-team/SKILL.md)
oraz `references/FAKTY.md`. Logo, typografia i pojedynczy plakat:
[`reksio-grafika-reklamowa`](../reksio-grafika-reklamowa/SKILL.md). Wideo z tych
samych ujęć: [`reksio-reels`](../reksio-reels/SKILL.md) /
[`reksio-video-animacja`](../reksio-video-animacja/SKILL.md). Szczegółowy
workflow, shotlisty i przepisy kolaży:
[`references/WORKFLOW-RELACJI.md`](references/WORKFLOW-RELACJI.md).

## Granica dokumentu i kreacji

- Relacja foto jest **dokumentem**: kadruj, prostuj, wyrównuj kolory, ale nie
  zmieniaj przebiegu zdarzeń, wyniku walki, sprzętu ochronnego ani kontekstu.
- Generatywne AI wolno używać tylko do tła/tekstury/ramy albo jawnej
  stylizacji kreacji — nigdy jako „zdjęcie z turnieju” ani do dokładania osób,
  ciosów, medali, publiczności czy sponsorów, których nie było w kadrze.
- Retusz nie zmienia anatomii, twarzy ani sylwetki zawodników; przy dzieciach
  zero upiększania/„bezpiecznych” filtrów zmieniających rysy.
- Wyniki, nazwiska, kategorie wagowe, miejsca i daty wpisuj wyłącznie ze
  źródła (karta/protokół/komunikat klubu zapisany w `OPIS.md` paczki).

## Brief przed montażem (obowiązkowy)

Zanim powstanie kolaż/plakat, ustal i zapisz w `OPIS.md` paczki:

1. wydarzenie/trening: co, gdzie, kiedy, kto fotografował, skąd są zdjęcia;
2. kanały i formaty: FB/IG post, karuzela, story, www, druk;
3. zgody: które osoby wolno publikować, szczególnie **Grupy Dziecięce**;
   kogo wykluczyć z kadru/kolażu;
4. fakty do podpisu: uczestnicy, trenerzy, wyniki — tylko potwierdzone;
5. logo: czy jest **potwierdzone** logo klubu do użycia, czy tylko napis
   „REKSIO Fight Team” / koncept oznaczony jako koncept.

Brakuje danych? Oznacz je „do potwierdzenia” w pliku roboczym i nie wpuszczaj
ich na publiczną grafikę jako faktów.

## Pipeline

### 1. Inwentaryzacja i oryginały

- Zostaw oryginały nienaruszone; pracuj na kopiach roboczych.
- Porządek paczki (nazwy bez polskich znaków): `media/zdjecia/relacje/<data>_<slug>/` z
  podfolderami `00_originaly/`, `01_wybrane/`, `02_obrobka/`, `03_montaze/`,
  `04_eksport/` oraz `OPIS.md` (szablon w WORKFLOW-RELACJI).
- Policz pliki, usuń dokładne duplikaty i techniczne niewypały z kopii
  roboczej; oryginały kasuj tylko świadomie, poza repo/na nośniku klubowym.

### 2. Selekcja większej paczki zdjęć

Wybieraj nie „najładniejsze”, tylko **opowiadające historię**. Minimalny
zestaw relacji: 1 mocny bohater akcji, 1 detal/emocja, 1 praca trenera lub
element techniki, 1 zdjęcie grupowe/atmosfery. Punktacja i shotlisty
(turniej / wyjazd / sala / ring / grupa): WORKFLOW-RELACJI.

- **Ring:** szczyt akcji, reakcja po akcji, skala sali/publiczności;
  ostre sylwetki wygrywają z rozmazanym „efektem”.
- **Sala/trening:** technika w sekwencji, korekta trenera, sprzęt, bezpieczne
  kadry pokazujące prawidłowy ruch — bez obiecywania efektów zdrowotnych.
- **Grupowe:** obie serie z tego samego ustawienia, każde twarze widoczne
  i nieucięte; sprawdź powiększenie przed eksportem.
- **Wyjazd:** przyjazd/rozgrzewka, sala z zewnątrz tylko jeśli adres jest
  potwierdzony, grupa, detale podróży — bez adresów hoteli/szkół dzieci.

### 3. Spójna obróbka paczki

- `photo-editing-craft`: ekspozycja, balans bieli, proste linie, kadrowanie;
  jedna paleta paczki (ten sam WB/kontrast), chronienie tonów skóry.
- `photo-retouch-master`: tylko czyszczenie (kurz, drobne rozpraszacze).
  Nie usuwaj sprzętu ochronnego, sędziów ani elementów zmieniających sens.
- Przed publikacją usuń metadane lokalizacji/GPS z kopii publicznych,
  jeśli plik je zawiera; nie ujawniaj szkół/adresów dzieci.
- Kadry docelowe: feed 4:5, kwadrat 1:1, story/okładka 9:16, www szeroki —
  kadruj świadomie, nie przycinaj głów, stóp przeciwnika ani rąk trenera
  wskazujących technikę.

### 4. Kolaż / montaż / plakat z wielu zdjęć

Przepis dobierz do celu (szczegóły i siatki: WORKFLOW-RELACJI):

- **Hero + pasek:** 1 duże zdjęcie bohatera + 2–3 małe kadry dowodowe.
- **Podsumowanie 2×2:** akcja / emocja / trener / grupa.
- **Mozaika 6–9:** turniej/wyjazd jako kronika; jedno zdjęcie może być większe.
- **Plakat zapowiedzi:** 1 wycięta postać (cutout) + 1–2 zdjęcia w ramkach;
  typografia i logo wg `reksio-grafika-reklamowa`.

Zasady wspólne: jedna dominantą, równe odstępy (gutter), mały promień rogów
albo zero, napis na przyciemnionym polu (nie na twarzach), test na telefonie.
Buduj w HTML/CSS/SVG lub `canvas-design`; nazwa eksportu mówi przepis
i sekwencję, np. `2026-01-18_turniej_montazA_1080x1350.jpg`.

### 5. Logo w relacji

- Używaj wyłącznie logo **potwierdzonego** przez klub; oficjalny brand jest
  wg FAKTY.md „do potwierdzenia”, więc domyślnie stosuj napis
  **REKSIO Fight Team** albo koncept jawnie oznaczony jako koncept.
- Logo federacji/organizatora/sponsera tylko informacyjnie i z prawem
  właściciela; nie dokładaj cudzych logotypów do kolażu jako współorganizatora.
- Logo/banner widoczny naturalnie w zdemontowanym zdjęciu zostaje; nie
  wklejaj dodatkowego znaku na twarz, głowę ani w strefę ciosu.

### 6. Podpis, eksport, archiwum

- Podpis PL: 1 zdanie faktu + 1 zdanie atmosfery + CTA tylko jeśli prawdziwe
  (np. nabór z potwierdzonym terminem). Nazwiska i wyniki tylko ze źródła;
  dodaj alt text opisujący zdjęcie dla czytników ekranu.
- Eksport: IG/FB 1080×1350, kwadrat 1080×1080, story/okładka 1080×1920,
  karuzela wg liczby wybranych kadrów, www dł. bok 1600 px; druk A4 ze
  spadem 3 mm tylko na wyraźne zamówienie (bez obiecywania CMYK).
- QA przed publikacją: podgląd na telefonie, test glyphów `Zażółć gęślą jaźń`
  na napisie, brak uciętych twarzy, logo czytelne, fakty zgodne z `OPIS.md`.
- Archiwizuj paczkę z `OPIS.md` (źródło zdjęć, zgody, użyte wyniki,
  program narzędzi) — przy kolejnych użyciach nie odtwarzaj faktów z pamięci.

## Czerwone linie

- „Do potwierdzenia” z FAKTY.md nie trafia na grafikę ani do podpisu jako fakt.
- Twarze dzieci tylko za zgodą (jak w `reksio-reels`); po cofnięciu zgody
  usuń kadry z kolejnych publikacji i z paczek roboczych do publikacji.
- Nie podpisuj kreacji AI/stylizacji jako dokumentalnej relacji; nie generuj
  „zdjęć z ringu” udających autentyk klubu.
- Cudze zdjęcia (organizatora, fotografa, FB/IG) tylko z prawem/atrybucją wg
  `tresci-z-internetu`; autorstwo dopisz w `OPIS.md` i podpisie, gdy wymagane.
- Zero obietnic zdrowotnych/turniejowych i hejtu na rywali w podpisach.
