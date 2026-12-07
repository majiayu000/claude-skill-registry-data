---
name: warsaw-five-art
description: >
  Generuje kolejne grafiki do Warsaw Five w ustalonym stylu i tonie — cinematic teal-night z ciepłymi
  punktami światła, semi-realistic painterly. Zawiera system wizualny (paleta, światło, obiektywy),
  gotowe bloki promptów, konwencję nazw plików i checklistę wpięcia grafiki w stronę, grę oraz
  segregację zdjęć. Używaj przy dodawaniu lokacji, scen, propów, portretów lub teł do WARSAW-FIVE.
  Also matches: nowa grafika, kolejne grafiki, concept art, location plate, scene still, portret,
  rozwiń galerię, styl się nie zmienia, 10 grafik.
license: MIT
metadata:
  author: adrianmikigo
  version: "1.0.0"
  project: WARSAW-FIVE
---

# Warsaw Five — grafiki w stałym stylu

Ten skill utrzymuje **jeden kierunek wizualny** przy każdej kolejnej grafice. Nie wymyśla nowego stylu —
bierze ten, który już jest w `WARSAW-FIVE/assets/img/**` (98 plików), i dokłada do niego nowe ujęcia.

Zasada nadrzędna: **każda nowa grafika musi wyglądać, jakby wyszła z tej samej sesji zdjęciowej co
poprzednie.** Jeśli po wygenerowaniu trzeba się zastanawiać, czy pasuje — nie pasuje.

## Kiedy używać

- Dodanie lokacji, sceny, propa, tła lub portretu do Warsaw Five.
- Uzupełnienie brakującej planszy (np. lokacja ze sceny, która nie ma jeszcze własnego pliku).
- Rozszerzenie galerii, planszy gry albo segregacji `seg/` o nowy materiał.

**Nie ten skill:** layout strony i CSS (`strony-www`, `web-quality`), publikacja (`web-deploy`),
mechanika gry (`level-design`, `game-feel`), generowanie sprite'ów do gier 2D w innej konwencji
(`create-game-assets`).

## TL;DR — 6 kroków

1. Wybierz kategorię i sprawdź, czego **naprawdę** brakuje (nie duplikuj istniejącej grafiki).
2. Skopiuj blok promptu z `PROMPTY.md`, podmień `{{SUBJECT}}` i szczegóły. Reszta bloków zostaje.
3. Wygeneruj **jeden** obraz na grafikę. Bez siatek, kolaży i „czterech wariantów w jednym".
4. Odrzuć wynik, jeśli łamie którąkolwiek regułę z „Czerwone linie" — nawet jeśli ładny.
5. Zapisz PNG pod właściwą nazwą i w rozmiarze z tabeli formatów.
6. Wepnij: `project.json` → `build_assets.py` → `check_assets.mjs` → `gra-assets.mjs` → `segreguj.mjs` → testy.

## Format klatek (trzymaj się dokładnie)

Wymiary wzięte z `assets/js/image-manifest.json` — nowe pliki muszą pasować do reszty kategorii.

| Kategoria | Folder | Rozmiar | Proporcja | Uwagi |
|---|---|---|---|---|
| Lokacje | `assets/img/locations/` | **1600×672** | 2.39:1 | kadr filmowy, **bez postaci** |
| Sceny | `assets/img/scenes/` | **1600×672** | 2.39:1 | kadr z odcinka, postacie dozwolone |
| Tła (plates) | `assets/img/backgrounds/` | **1600×672** | 2.39:1 | do wielokrotnego użycia, bez postaci |
| Concept art | `assets/img/concept-art/` | **1600×672** | 2.39:1 | studium, może być szkicowe |
| Propy | `assets/img/props/` | **1408×768** | 1.83:1 | przedmiot na neutralnym tle |
| Pojazdy | `assets/img/vehicles/` | **1408×768** | 1.83:1 | sheet projektowy |
| Portrety głównej piątki | `assets/img/characters/portraits/` | **768×1376** | 0.56 | pion, biust, bokeh tła |
| Portrety dorosłych | `assets/img/characters/portraits/` | **1408×768** | 1.83 | poziom — trzymaj to, co już jest dla danej postaci |

Ważne: portret Zosi, Mili i Niny jest **pionowy**, a Kuby i Antka **poziomy** — to nie błąd, tylko
wynik pierwszej sesji. Nowa postać z głównej obsady → pion 768×1376.

## Konwencja nazw

`<kategoria>-<temat>-<pora/światło>.png`, wyłącznie małe litery, myślniki, bez polskich znaków.

```
location-lazienki-park-winter.png          ✅ tak jak reszta
location-Śródmieście-Park_Zima.png         ❌ polskie znaki, podkreślenia, wielkie litery
scene-13-the-missing-street.png            ✅ numer = kolejność scen
prop-kuba-multimeter.png                   ✅ właściciel w nazwie, jeśli prop jest czyjś
```

Numeracja scen: `scene-01` … `scene-12` to sezon 1. Kolejne zaczynają od `scene-13` i **muszą** mieć
w `project.json` pole `act` (bez niego segregacja zgadnie akt z numeru i wpakuje scenę w złe miejsce —
patrz „Pułapki").

## Czerwone linie (odrzuć wynik, jeśli…)

- jest na nim **jakikolwiek tekst, napis, litera, logo, znak wodny lub podpis** — nawet nieczytelny;
- kadr jest kolażem, siatką, „sheetem" albo ma ramkę/mockup;
- proporcja nie zgadza się z tabelą formatów;
- w lokacji lub tle stoi człowiek (lokacje są puste — postacie dokleja inscenizacja);
- światło jest płaskie, dzienne, „stockowe" — brak kontrastu zimne otoczenie / ciepły praktyk;
- kolorystyka odjeżdża w stronę pastelową, HDR, neonowo-fioletową albo ciepło-brązową „sepia";
- dłoń, twarz lub perspektywa są rozjechane (typowe dla modeli) — poprawka przez edit, nie przez akceptację;
- widać „plastic skin" albo wygładzenie rodem z reklamy.

## System wizualny

Pełny opis (paleta w hexach, kierunki światła, obiektywy, materiały, ziarno) leży w **`STYL.md`**.
Przeczytaj go przed pierwszą grafiką w sesji — zwłaszcza sekcje „Światło" i „Materiały".

Skrót:

- **Baza:** noc, błękitno-zielony cień `#0a0c0f` / `#1b2a33`, ciepłe praktyki `#e5a340` / `#c4552f`,
  akcent zimny `#4e9d95`. Skóra i papier w cieple `#f2e3c6`.
- **Światło:** jeden dominujący ciepły punkt (żarówka, girlanda, okno, latarnia) + zimna poświata z nieba
  i mgła wolumetryczna. Reszta w półcieniu.
- **Powierzchnie:** mokry asfalt, patyna, rdza, szkło, papier; wszystko „używane", z rysą i kurzem.
- **Kadr:** 2.39:1, horyzont w 1/3 lub 2/3, punkt zbiegu poza środkiem, pierwszy plan przycięty
  (fragment dachu, barierka, futryna), głębia trzyplanowa.
- **Ziarno:** delikatne, filmowe; ostrość na twarzy/punkcie zainteresowania, tło w bokeh.

## Prompt — szkielet

Każdy prompt składa się z tych samych bloków, w tej kolejności. Bloki `ROLA`, `STYL`, `ŚWIATŁO`,
`KAMERA`, `TECHNIKA`, `WYKLUCZ` są **stałe** — kopiujesz je z `PROMPTY.md` bez zmian.
Zmieniasz tylko `TEMAT`, `MIEJSCE`, `PORA`, `DETALE`.

```text
TEMAT:        co dokładnie jest w kadrze, jednym zdaniem, bez ozdób
MIEJSCE:      dzielnica + konkretne miejsce + co je wyróżnia
PORA:         night / dusk / dawn / rain / winter — zgodnie z nazwą pliku
DETALE:       3–5 rekwizytów, które opowiadają historię (nie dekoracje)
STYL:         painterly semi-realistic illustration, cinematic, grounded stylised realism
ŚWIATŁO:      one warm practical, cold teal ambient, volumetric mist, wet reflections
KAMERA:       39:1 anamorphic still, horizon on lower third, off-centre vanishing point
TECHNIKA:     no characters, no text, no logos, no watermark, no frame, clean edges
WYKLUCZ:      text, letters, signage text, UI, collage, contact sheet, signature, oversaturation
```

Dla portretu zmieniasz `KAMERA` na `85mm, shallow depth of field, chest-up` i dodajesz blok
`TOŻSAMOŚĆ` (wiek, włosy, piegi, konkretny ubiór z `project.json` → `characters[].signature`).

## Praca z istniejącą grafiką

Najlepszy sposób na trzymanie stylu to **edit z referencją**, nie nowy prompt od zera:

1. Wybierz najbliższą istniejącą grafikę (np. `location-praga-rooftops-night.png` dla dachów).
2. Podaj ją jako referencję i napisz, **co zostaje** (paleta, światło, faktura, ziarno), a **co się zmienia**
   (temat, kąt).
3. Jedna zmiana na jeden przebieg. Zmiana trzech rzeczy naraz = dryf stylu.

## Wpięcie grafiki (definition of done)

Bez tego kroku grafika „istnieje", ale nigdzie nie działa.

```bash
cd WARSAW-FIVE

# 1. plik na miejsce
#    assets/img/<kategoria>/<nazwa>.png   (PNG, sRGB, dokładny rozmiar z tabeli)

# 2. wpis w assets/data/project.json
#    locations: { id, name, district, image, file, role, text }
#    scenes:    { id, title, act, image, file, caption }   ← act OBOWIĄZKOWE dla scene-13+
#    props:     { id, title, file, owner, note }

# 3. pochodne strony + manifest
python3 tools/build_assets.py

# 4. weryfikacja danych → plików (musi być 0 braków)
node tools/check_assets.mjs

# 5. pochodne dla gry (chars/, loc/, scene/, gal/)
node tools/gra-assets.mjs

# 6. segregacja do seg/<akt>/<dzielnica>/{sceny,lokacje,postaci}
node tools/segreguj.mjs --check && node tools/segreguj.mjs

# 7. testy — oba muszą przejść
node tests/e2e.mjs
node tests/gra-e2e.mjs
```

Co się dzieje automatycznie po dodaniu wpisu:

- **portfolio** (`index.html`): nowa lokacja/scena trafia do galerii i do swojej sekcji z licznikiem;
- **gra** (`gra.html`): nowa lokacja w dzielnicy **Praga** lub **Śródmieście** wchodzi na planszę
  (limit 8 kafli, reszta dzielnic tylko jako karty w sekcji „Lokalizacje");
- **segregacja**: plik ląduje w `seg/akt-N/<dzielnica>/<kategoria>/` i w `seg/index.json` + `SCENY.md`.

## Publikacja (GitHub Pages)

Strona jest statyczna, **bez build-stepu** — to, co jest w repo, jest online.

| Co | Adres |
|---|---|
| Portfolio | `https://adrianmikigo-cloud.github.io/01/WARSAW-FIVE/` |
| Gra | `https://adrianmikigo-cloud.github.io/01/WARSAW-FIVE/gra.html` |
| Segregacja (dane) | `…/WARSAW-FIVE/seg/index.json`, `…/seg/SCENY.md` |
| LLGames | `https://adrianmikigo-cloud.github.io/01/LLGames/` |

Zasady, które już raz wywaliły deploy:

- **wszystkie ścieżki względne** (`assets/…`, `loc/…`) — strona działa i pod `/01/WARSAW-FIVE/`, i pod domeną;
- **żadnego `node_modules` w commicie** — nawet symlink psuje Pages (`sharp`/`jsdom` tylko lokalnie, w `/tmp`);
- `.nojekyll` musi zostać w rootcie repo, inaczej foldery z podkreśleniami znikają;
- `og:image` to **absolutny URL do istniejącego pliku** (używaj `.webp`, nie `.jpg` — JPG już nie są generowane);
- duże pliki trzymaj poza `assets/img/` (oryginały PNG zostają, ale nie dorzucaj kolejnych tarballów);
- po merge sprawdź build: `gh api repos/adrianmikigo-cloud/01/pages/builds/latest --jq .status`.

## Pułapki (wszystkie już wystąpiły w tym projekcie)

- **Akt sceny z numeru.** `scene-13` → `ceil(13/3) = 5` → poza zakresem. Zawsze dodawaj `act`.
  Regresja, która już się zdarzyła: `Act II` → `2/3` → `ceil = 1` → cały akt II wpadał do aktu I.
- **Portret bez awatara.** Segregacja kopiuje `<slug>-portrait.webp` **i** `<slug>-portrait-320.webp`.
  Jeśli `gra-assets.mjs` nie wygeneruje obu wariantów, indeks `seg/` wskaże nieistniejący plik.
- **`.jpg` w danych.** Pochodne są tylko WebP. Wpis z `.jpg` = 404 w lightboxie i w `og:image`.
- **Duplikaty w galerii.** Ta sama grafika leży w kilku aktach; galeria grupuje po nazwie pliku
  (`plik`), a nie po ścieżce.
- **Nadpisywanie oryginałów.** Pliki w `assets/img/**` to mastering — nowa wersja dostaje nową nazwę,
  stara zostaje.
- **Tekst w obrazie.** Model zawsze coś dopisze na szyldzie. Napisy są kodem, nie grafiką.

## Pliki tego skilla

- `STYL.md` — system wizualny: paleta hex, światło, kamera, materiały, ziarno, kompozycja.
- `PROMPTY.md` — gotowe bloki do kopiowania + **następne 10 grafik** z promptami i miejscami wpięcia.
- `README.md` w `WARSAW-FIVE/` — opis projektu, pipeline'ów i testów.

## Wersja

Zweryfikowano: 2026-12-05, na podstawie 98 grafik w `assets/img/**` i 112 pozycji w `seg/index.json`.
