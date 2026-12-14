---
name: program-nauczania
description: "Oficjalne programy nauczania i podstawy programowe — KMK
  Bildungsstandards, Lehrpläne/Bildungspläne krajów związkowych, polska podstawa
  programowa i ramowe plany nauczania. Używaj gdy trzeba ustalić zakres
  materiału dla klasy, sprawdzić oficjalne wymagania końcowoklasywne albo
  zmapować treść projektu edukacyjnego na program. Also matches: curriculum,
  Lehrplan, Bildungsplan, podstawa programowa, program nauczania, syllabus, KMK,
  standards, kształcenie ogólne."
license: MIT
metadata:
  author: kowalski
  version: 1.0.0
---
# Programy nauczania — oficjalne źródła zakresu materiału

Ten skill odpowiada na pytanie **„czego szkoła wymaga od dziecka w klasie X?"** — nie dostarcza treści zajęć, tylko oficjalny zakres (kompetencje, wymagania, tematy). Do pisania autorskich zadań użyj go jako listy kontrolnej pokrycia.

## 1. Hierarchia źródeł (DE)

| Poziom | Dokument | Gdzie | Uwagi |
| --- | --- | --- | --- |
| 🇩🇪 federalny | **Bildungsstandards für den Primarbereich (Jahrgangsstufe 4)** — Deutsch, Mathematik (Beschluss KMK 15.10.2004) | kmk.org → Beschlüsse | Podstawa wymagań end-of-grade-4 we wszystkich krajach |
| 🇩🇪 federalny | **Vereinbarung zur Arbeit in der Grundschule** (Beschluss KMK 15.03.2024) | [PDF](https://www.kmk.org/fileadmin/Dateien/veroeffentlichungen_beschluesse/2024/2024_03_15-Vereinbarung-Grundschule.pdf) | Mindeststundenzahlen, Rechtschreibrahmen, wiążący charakter |
| 🇩🇪 kraj związkowy | Lehrplan / Bildungsplan / Rahmenplan landu (np. **Hamburg: Bildungsplan Grundschule**, w mocy od 01.08.2023) | [hamburg.de — Bildungspläne](https://www.hamburg.de/politik-und-verwaltung/behoerden/bsfb/veroeffentlichungen/bildungsplaene) | Regelanforderungen am Ende der Jahrgangsstufe 4 — najbardziej precyzyjna lista |
| 🇩🇪 agregator | Deutscher Bildungsserver (bildungsserver.de) | katalog Lehrpläne per land | Wskaźnik do oficjalnych PDF-ów, nie samodzielne źródło |

Dla każdego landu wzorzec wyszukiwania: `site:<land>.de Lehrplan Grundschule Deutsch Mathematik Jahrgangsstufe 4 filetype:pdf` albo `Bildungsplan Grundschule <Land> Regelanforderungen`.

## 2. Hierarchia źródeł (PL)

| Dokument | Źródło | Zakres |
| --- | --- | --- |
| **Podstawa programowa kształcenia ogólnego dla szkoły podstawowej** — rozporządzenie MEN z 14.02.2017 (Dz.U. 2017 poz. 356), załącznik nr 2 | isap.sejm.gov.pl / gov.pl/web/edukacja | Wymagania szczegółowe klasa IV (język polski, matematyka, języki obce…) |
| **Ramowe plany nauczania** — rozporządzenie MEN z 03.04.2019 (Dz.U. 2019 poz. 639) | isap.sejm.gov.pl | Tygodniowa liczba godzin, przedmioty |
| Materiały CKE (cke.gov.pl) | strefa egzaminacyjna | Przykładowe zadania, elektroniczny zbiór zadań — kalibracja trudności |

Wzorzec: `site:cke.gov.pl podstawa programowa klasa 4 matematyka` · `site:gov.pl/web/edukacja podstawa programowa`.

## 3. Workflow

1. **Ustal kontekst**: kraj → land → klasa → przedmiot (dla uczniów PL w DE zwykle: DE Grundschule Jgst. 4 + PL klasa 4 jako punkt odniesienia).
2. **Pobierz PDF z oficjalnej domeny** (gov, kmk.org, landesbehörde) — nie z bloga nauczycielskiego ani z Scribdu.
3. **Wyekstrahuj listę wymagań**: w DE szukaj haseł `Regelanforderungen`, `Kompetenzen`, `Anforderungsbereiche` (I/II/III); w PL `wymagania szczegółowe`, `wiadomości i umiejętności`.
4. **Zamapuj na moduły projektu**: każda pozycja programu → istniejące zadanie albo „luka" do uzupełnienia. Zapisz wynik jako tabelę `programId → unitId`.
5. **Zapisz metrykę źródła** (patrz niżej) — bez niej za pół roku nie odtworzysz, na jakiej wersji oparto zakres.

## 4. Metryka źródła (minimum dla każdego dokumentu)

```
dokument:  Bildungsplan Grundschule — Rahmenplan Deutsch (Hamburg, 2022)
wydawca:   Behörde für Schule und Berufsbildung, Freie und Hansestadt Hamburg
url:       https://www.hamburg.de/.../data.pdf
data dostępu: 2026-12-07
wersja/obowiązuje od: 01.08.2023
użyte do:  pokrycie Heft 1–4 (moduły sprache/schreiben)
```

## 5. Prawo i cytowanie

- **DE**: akty prawne, rozporządzenia i urzędowe teksty nie podlegają ochronie autorskiej (§ 5 UrhG) — możesz cytować i parafrazować. **Ale**: część PDF-ów urzędowych ma notę „Alle Rechte vorbehalten" (np. Hamburger Bildungspläne) — wtedy cytuj krótko, z podaniem źródła, nie kopiuj całej struktury ani grafik.
- **PL**: akty prawne (rozporządzenia MEN) nie są przedmiotem prawa autorskiego — cytuj swobodnie, podając Dz.U. i pozycję.
- **Zawsze**: cytaty ≤ kilka zdań + pełna bibliografia; fakty i tematy (np. „umieścić liczby do 1 000 000 w tabeli miejsca liczbowego") są wolne — chronione są dopiero konkretne sformułowania, układ i ilustracje.
- **Nigdy** nie wciągaj do projektu zadań, przykładów ani grafik z podręczników — program jest mapą zakresu, nie źródłem treści (patrz `oficjalne-wydania`).

## 6. Checklist przed zamknięciem zakresu

- [ ] Program/oficjalny PDF pobrany z domeny rządowej lub landowej, nie z agregatora
- [ ] Zapisana metryka (dokument, url, data dostępu, wersja)
- [ ] Każde wymaganie końcowoklasywne ma pokrycie w projekcie lub świadomą lukę
- [ ] Poziomy I–III w projekcie odpowiadają Anforderungsbereichen I/II/III (nie mylić z poziomami trudności podręcznika!)
- [ ] Cytaty opatrzone źródłem; żadnych skanów ani zdjęć stron
