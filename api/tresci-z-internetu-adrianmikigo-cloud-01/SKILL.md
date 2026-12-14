---
name: tresci-z-internetu
description: "Pozyskiwanie treści z internetu do projektów — wyszukiwanie
  źródeł, weryfikacja wiarygodności, licencje (CC0/CC-BY/Domains publiczne),
  cytowanie, import danych z publicznych API, granica między faktami a
  chronionymi treściami. Używaj gdy trzeba znaleźć w sieji teksty, dane, obrazy
  lub przykłady i bezpiecznie włączyć je do własnego projektu. Also matches:
  źródła z internetu, research, cytowanie, licencje Creative Commons, public
  domain, domena publiczna, API, weryfikacja informacji, skąd wziąć treść."
license: MIT
metadata:
  author: kowalski
  version: 1.0.0
---
# Treści z internetu — wyszukiwanie, licencje, weryfikacja

Odpowiada na pytanie **„skąd wziąć treść z sieci i nie narazić projektu na kłopoty?"**. Kolejność zawsze ta sama: **fakt/wolne źródło → licencja → cytowanie → import**, a nie „kopiuj i wklej".

## 1. Drzewo decyzji

```
Potrzebuję treści z internetu
├─ To fakt/liczba/wynik? → zapisz źródło, cytuj (treści chronione nie dotyczą samych faktów)
├─ To tekst/obraz/muzyka?
│   ├─ Domena publiczna (PD) / CC0 → wolno, ale zapisz skąd
│   ├─ CC-BY / CC-BY-SA / inne CC → wolne z WARUNKIEM (atrybucja / ta sama licencja)
│   ├─ Licencja nieznana / „znalezione w Google" → NIE używaj; szukaj dalej
│   └─ Wydawnictwo, prasa, podręcznik, stock płatny → NIE używaj bez licencji
└─ To API/dane? → publiczne API + regulamin; zapisz endpoint, wersję, datę
```

## 2. Skąd brać bezpiecznie

| Typ | Źródła | Uwagi |
| --- | --- | --- |
| **Dane/statystyki** | destatis.de, stat.gov.pl, eurostat, banki danych rządowych | cytuj: instytucja, rok, tabela/URL |
| **Obrazy (wolne)** | Wikimedia Commons (filtr licencji!), Openverse, Nappy, Pixabay (sprawdź regulamin), Bilder aus dem Bildungsbereich landów DE | **każdy plik osobno** — na Commons różne licencje w jednej kategorii |
| **Ikony** | SVG z repo (np. lucide, heroicons), ikony rządowe (np. deutsche flagi z Wikimedia) | sprawdź, czy licencja pozwala na redystrybucję |
| **Teksty (wolne)** | Wikiźródła, Project Gutenberg (PD), LIBRIS, teksty z licencją CC na stronach instytucji | dziecięce teksty autorskie — lepiej pisać samemu |
| **Słownictwo/terminy** | Duden, Wiktionary (CC BY-SA!), słowniki urzędowe | definicje krótkie + źródło; dłuższe hasła — nie kopiować |
| **TTS/音频** | Web Speech API, darmowe banki głosów z licencją | sprawdź prawo do komercyjnego użycia głosu |
| **Gotowe API** | Open-Meteo, REST Countries, Open Library, Wikipedia REST API | rate limit, brak klucza ≠ brak regulaminu |

## 3. Weryfikacja wiarygodności (checklist)

- [ ] **Dwóch niezależnych potwierdzających źródeł** dla każdego faktycznego twierdzenia (nie dwa artykuły cytujące ten sam raport)
- [ ] Pierwszorzędne źródło: dokument instytucji, nie artykuł o dokumencie
- [ ] Data: rok publikacji i data dostępu; stare dane (CPI, granice, programy szkolne) — zweryfikuj aktualność
- [ ] Autor/instantcja: imię + instytucja albo redakcja; anonimowy blog = punkt wyjścia, nie źródło
- [ ] Konflikt interesów i reklama oznaczone
- [ ] Cytat weryfikowany w oryginale (nie z „snippetu" wyszukiwarki)

## 4. Licencje — ściągawka

| Licencja | Wolno | Warunek |
| --- | --- | --- |
| **PD / CC0** | wszystko | — |
| **CC BY** | wszystko | atrybucja: autor, tytuł, licencja, URL |
| **CC BY-SA** | wszystko | atrybucja + dzieło pochodne na tej samej licencji |
| **CC BY-NC** | tylko niekomercyjnie | atrybucja |
| **CC BY-ND** | bez modyfikacji | atrybucja |
| **GNU / ODbL** | wszystko | udostępnienie kodu/danych na tej samej licencji |
| **brak info** | nie używaj | poproś autora albo szukaj innego źródła |

Atrybucja w stopce/projekcie — gotowy wzorzec:

```
Obraz: „Tytuł" © Autor (CC BY 4.0) — https://commons.wikimedia.org/wiki/File:...
Dane: Destatis (Statistisches Bundesamt), Tabelle 12411-001, dostęp: 2026-12-07
```

## 5. Import danych z API

1. Zapisz: endpoint, parametry, wersja, data pobrania, licencja/zasady wykorzystania.
2. Trzymaj surowe dane w `data/raw/` (albo nie trzymaj — cache'uj wynik), przetwarzanie w skrypcie, aby dało się odtworzyć.
3. Trzymaj się rate limit; przy limicie — pobieraj raz, nie odpytuj przy każdym renderze.
4. Niepublikuj kluczy API w repo; tylko publiczne endpointy bez klucza albo zmienne środowiskowe.
5. W UI: „Dane: <źródło>, <rok>" — użytkownik ma widzieć pochodzenie liczb.

## 6. Granica prawna — czego ten skill nie usprawiedliwia

- **Prawo cytatu** (§ 51 UrhG / art. 29 pr. aut.) obejmuje **krótkie fragmenty** z jawnie wskazanym źródłem — nie „podróbki całości z dopiskiem" (nie dotyczy też programów szkolnych i podręczników „do opracowania").
- Parafraza to nie kopia: 1:1 zdanie/zadanie/układ = naruszenie nawet po zmianie dwóch słów.
- Twórczość własna projektu (patrz `oficjalne-wydania`) ma pierwszeństwo — internet jest uzupełnieniem faktami i wolnymi materiałami, nie magazynem treści.

## 7. Workflow w jednym zdaniu

Zdefiniuj potrzebę → znajdź dwa źródła → sprawdź licencję i datę → zapisz metrykę + atrybucję → dopiero wtedy importuj → przetestuj (`web-quality`) → opublikuj (`web-deploy`).
