---
name: reksio-fight-team
description: 'Projektowy skill strony i treści REKSIO Fight Team Skarszewy: zweryfikowane fakty o klubie (trenerzy, dyscypliny, grafik Skarszewy + Starogard Gdański, media FB/IG), kanoniczna struktura strony www31, zasady pracy z oryginalnymi zdjęciami klubowymi. Używaj przy każdej zmianie strony Reksia, grafiku zajęć, galerii, tekstów klubowych i postów — tylko dla tego klubu, nie dla innych projektów www. Also matches: Reksio Fight Team, REKSIO Skarszewy, strona Reksia, grafik Reksio, Przemysław Rekowski, kickboxing PZKb.'
license: MIT
metadata:
  author: adrianmikigo-cloud
  version: "1.0.0"
---

# REKSIO Fight Team — skill projektowy

Skill tylko dla **Stowarzyszenia REKSIO Fight Team Skarszewy**. Pilnuje, żeby strona,
grafik i treści wyglądały i brzmiały jak Reksio — na zweryfikowanych danych,
a nie jak kolejna sesja generowania `wwwNN` od zera.

Źródła prawdy (w tej kolejności):

1. [`references/FAKTY.md`](references/FAKTY.md) — dane klubowe zweryfikowane w tym repo;
2. oficjalne profile klubu: Facebook `facebook.com/profile.php?id=100095186708608`,
   Instagram `@reksio_fight_team` (z projektu `www03` w repo `adrianmikigo-cloud/01`);
3. kanoniczna realizacja: `www31` (kompleksowy redesign) i `www03` (autentyczne zdjęcia/media),
   poprzednie: `www01` (bazowa), `www02` (Emil Kowalski Design Engineering).

Przy sprzeczności źródeł: **nie zgaduj** — oznacz „do potwierdzenia” i zapytaj użytkownika.

## Fakty klubowe w skrócie (szczegóły: references/FAKTY.md)

- Licencjonowany klub PZKb; oddziały: **Skarszewy** i **Starogard Gdański**.
- Trenerzy: **Przemysław „Reksio” Rekowski** i **Marina Marzena Soczek**.
- Dyscypliny/zajęcia: Kickboxing PZKb, Boks, Fitness & Kettlebell, Grupy Dziecięce.
- Kontakt (www03): Skarszewskie Centrum Sportu.
- 15 oryginalnych fotografii klubowych z `www03` — to jest materiał graficzny klubu.

## Kanoniczna struktura strony (www31)

One-page, 10 sekcji: Hero → O klubie → Dyscypliny → Dlaczego my → Trenerzy →
Grafik (Skarszewy + Starogard Gdański) → Galeria z Lightboxem → Turnieje i Media →
Kontakt (przełączalna mapa obu sal + formularz zapisów) → Stopka.

Zasady architektury z `www31` obowiązują w każdej kolejnej wersji:

- **jedno źródło danych** (wzorzec `js/data/club-data.js`) — zero duplikacji treści
  w HTML/CSS/JS, zero inline CSS;
- stack: statyczny HTML/CSS/JS, GSAP + ScrollTrigger + Lenis, pełne wsparcie
  `prefers-reduced-motion`, zasoby `.webp` (+ `.jpg/.png`);
- interakcje sprawdzone w `www02/www03`: zakładki `clip-path`, Lightbox
  `drag-to-dismiss` + klawiatura `0 ms`, `#mobileDrawer`, filtry grafiku,
  Sonner-style toast, split-word.

## Workflow każdej zmiany

1. **Fakty** — sprawdź `references/FAKTY.md`; godziny, ceny, adresy, wyniki
   tylko ze źródeł zweryfikowanych. Brak danych = „do potwierdzenia”, nigdy wymysł.
2. **Dane** — edytuj wyłącznie centralne źródło danych; sekcje renderują z niego.
3. **Budowa** — skill `strony-www`; układ/animacje wg `motion-design`
   i skilli Emila (`emil-design-eng`, `animate`, `choreograph`,
   `animation-performance`, `mobile-native`, `gestures`).
4. **Treści/mediów** — skill `tresci-z-internetu` (licencje, atrybucja, FB/IG);
   prawdziwe zdjęcia klubu, bez generowanych „fotografii” udających autentyk.
5. **Test** — skill `browser-visual-testing`: filtr grafiku wg miasta, Lightbox
   (dotyk + klawiatura), mobile drawer, formularz, `prefers-reduced-motion`, mobile.
6. **Audyt** — skill `web-quality` (a11y, SEO, wydajność, RWD przed publikacją).
7. **Publikacja** — skill `web-deploy` (GitHub Pages/Vercel), weryfikacja na żywo.

## Grafik zajęć — czerwone linie

- Godziny/dni i ceny dla Skarszew i Starogardu tylko z aktualnego, zweryfikowanego
  grafiku klubu. Brak potwierdzenia → sekcja pokazuje status „do potwierdzenia”,
  a nie plausible-wymyślone godziny.
- Filtr miasto/grafiku jest funkcjonalny: zmiana miasta przebudowuje listę zajęć
  z tych samych danych (zero dodatkowej kopii grafiku w HTML).

## Media, wyniki, social

- Profile tylko zweryfikowane (FB/IG powyżej). Linków do innych kont nie dopisuj.
- Wyniki i udziały w turniejach wyłącznie udokumentowane (w materiałach klubu:
  DFN, MP PZKb, Fight Mode 2, GROMDA). Zero wymyślonych medali, walk, dat, rywali.
- Zdjęcia z FB/IG klubu: ocena licencji/prawa w `tresci-z-internetu` przed użyciem;
  cudze zdjęcia/wideo innych podmiotów — tylko z prawem lub atrybucją.

## Ton komunikacji (PL)

Sportowa energia Fight Teamu, ale wiarygodnie: konkretne zajęcia, trenerzy,
miejsce i droga zapisu. Bez obiecywania efektów zdrowotnych/turniejowych,
bez hejtu na rywali, zrozumiałe dla rodziców grup dziecięcych.

## Czerwone linie (nigdy)

- nie wymyślaj: grafiku, cen, adresu/telefonu/e-maila, kwalifikacji trenerów,
  wyników, dat turniejów, kontrowersyjnych opinii klubu;
- nie generuj zdjęć „z klubu” i nie podpisuj wygenerowanych grafik jako autentyk;
- formularz zapisów nie udaje backendu — bez endpointu jawny stan demo/kontakt bezpośredni;
- nie kopiuj 1:1 tekstów/zdjęć z konkurencji ani cudzych mediów bez prawa;
- nie zmieniaj faktów w `references/FAKTY.md` bez źródła i daty weryfikacji.

## Aktualizacja skillu

Nowe potwierdzone dane dopisz do `references/FAKTY.md` (fakt + źródło + data),
zmianę odzwierciedl w centralnym pliku danych strony. Skill trzymaj < 500 linii;
szczegóły ładowaj z `references/` na żądanie.
