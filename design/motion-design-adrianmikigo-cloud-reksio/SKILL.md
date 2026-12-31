---
name: motion-design
description: 'Router animacji i ruchu na stronach www REKSIO (i innych projektów WWW): który skill z tego repo włączyć, kiedy użyć CSS/GSAP/Lottie, wspólne tokeny ruchu (czasy, krzywe, reduced-motion) i czerwone linie. Używaj przy każdym „dodaj animacje", „ruch na stronie", „animowana nowoczesna strona", „scroll efekty", „przejścia sekcji", „mikrointerakcje", „przyspiesz animacje". Also matches: animacje, ruch, motion design, choreography, easing, springs, scroll animations, GSAP, ScrollTrigger, animowana strona, tokeny ruchu, reduced motion.'
license: MIT
metadata:
  author: adrianmikigo-cloud
  version: "2.0.0"
---

# Motion Design — router ruchu na stronach

Ten skill **nie powtarza** wiedzy z skilli zewnętrznych — wskazuje, który włączyć
w danej sytuacji, i pilnuje, żeby wszystkie animacje w projekcie trzymały
**jeden zestaw tokenów ruchu**. Szczegóły tokenów: [`references/TOKENY-RUCHU.md`](references/TOKENY-RUCHU.md).

## 1. Najpierw ustal, czego potrzebujesz

| Potrzeba | Włącz skill | Uwaga |
| --- | --- | --- |
| Zbudować stronę od zera (struktura, sekcje, formularz) | `strony-www` | własny, PL — rusztowanie i design tokeny |
| Kierunek wizualny, typografia, „żeby nie wyglądało jak szablon" | `frontend-design` | zewnętrzny (anthropics) |
| Zasady interfejsu, audyt UX | `web-design-guidelines` | zewnętrzny (vercel-labs) |
| **Pojedyncza animacja od zera** (wejście, przejście, mikrointerakcja) | `animate` | **pierwszy wybór przy każdym ruchu** — ma tabele krzywych i czasów |
| Kilka elementów naraz (hero, lista, stagger, morph) | `choreograph` | kolejność, nakładanie, co zostaje w miejscu |
| Dopracowanie detali UI (press/hover, popover, gesty) | `emil-design-eng`, `apple-design`, `gestures` | springs, materiały, gesty 1:1 |
| **Efekty przy scrollu** (pinning, scrub, parallax, timeline) | `gsap-scrolltrigger` | najgłębszy skill w repo + `assets/starter_scroll/` |
| Animacje tekstu (split reveal, waga fontu, ścieżka) | `kinetic-typography` | CSS, GSAP SplitText, Framer Motion |
| Animacje SVG / ikon / draw-on | `svg-animations`, `reksio-animacje-2d` | ten drugi: własny, pod rolki i logo sting |
| Gotowa animacja z After Effects / plik JSON | `lottie-animations` | ma skrypty `optimize_lottie.py` |
| Ruch liczony fizyką (dokładny spring, `linear()`) | `physics-spring-choreography` | zamiast zgadywania liczb |
| Telefon: haptic feel, 100vh, tap highlight, notch | `mobile-native` | |
| Animacja się tnie / gubi klatki | `animation-performance` | budżet klatki, `transform`/`opacity` |
| Co tu w ogóle warto animować | `find-animation-opportunities` | tylko proponuje, nie rusza kodu |
| Audyt istniejących animacji + plan napraw | `improve-animations` | tylko plan |
| Recenzja diffu z animacją | `review-animations` | ostry próg, domyślnie flaguje |
| Za dużo ruchu / „strona jest ocięża" | `remove-animations` | odejmuje, nie dodaje |
| Testy w przeglądarce, zrzuty, RWD, reduced-motion | `browser-visual-testing`, `webapp-testing` | przed publikacją |
| Audyt jakości przed publikacją | `web-quality` | a11y, SEO, wydajność |
| Publikacja i weryfikacja na żywo | `web-deploy` | GitHub Pages / Vercel |

**Nie używaj do stron:** `remotion-*`, `hyperframes*`, `reksio-reels`,
`reksio-video-animacja`, `explainer-video`, `whiteboard-animation`,
`storyboard-timeline-director` — to produkcja wideo i rolek, nie kod strony.

Skille z opisami po chińsku (`video-edit-master`, `photo-retouch-master`,
`podcast-audio-master`) **nie dopasują się do zadań po polsku** — jeśli ich
potrzebujesz, włącz je z nazwy, nie po opisie. Lista i uzasadnienie:
[`AUDYT-SKILLI.md`](../../AUDYT-SKILLI.md).

## 2. Kolejność pracy przy „animowana, nowoczesna strona"

1. **`strony-www`** — szkielet i sekcje (bez frameworku, chyba że jest powód).
2. **`frontend-design`** — jeden mocny akcent, reszta spokojna.
3. **Tokeny ruchu** — sprawdź, czy projekt już je ma (patrz niżej). Jeśli nie,
   dodaj je **przed** pierwszą animacją, nie po.
4. **`animate`** — każda animacja osobno, z nazwanym celem.
5. **`choreograph`** — dopiero gdy elementów jest kilka.
6. **`gsap-scrolltrigger`** — jeśli strona ma „grać" przy przewijaniu.
7. **`animation-performance`** — budżet klatki na telefonie.
8. **`web-quality` + `browser-visual-testing`** — przed publikacją.
9. **`web-deploy`** — publikacja i sprawdzenie na żywo.

## 3. Tokeny ruchu — zasada nr 1

**Zero czasów i krzywych wpisanych na sztywno w regułach.** Każda animacja
sięga po token z `:root`. W tym repo kanoniczny zestaw siedzi
w `site/css/reels.css` (sekcja `/* TOKENY RUCHU */`):

```css
--ease-out: cubic-bezier(.23,1,.32,1);      /* wejścia, hover, press */
--ease-in-out: cubic-bezier(.77,0,.175,1);  /* przejścia stanów w obie strony */
--dur-fast:200ms;    /* mikrointerakcje: kolor, obramowanie, press */
--dur-base:250ms;    /* karty i listy */
--dur-slow:280ms;    /* elementy hero */
--dur-image:350ms;   /* powiększenie zdjęć */
--dur-enter:300ms;   /* wejście nowych elementów */
--dur-marquee:38s;   /* pętla dekoracyjna (ticker) */
```

Reguły:

- Czas nowej animacji = **najbliższy istniejący token**. Potrzebujesz innej
  wartości? Dodaj token z nazwą mówiącą, do czego służy — nie dopisuj `0.27s`
  w regule.
- Krzywe są dwie i wystarczają. Nie wymyślaj trzeciej „bo ładnie wygląda" —
  `cubic-bezier(0.4, 0, 0.2, 1)` to nie jest token, to przyzwyczajenie.
- Nowy projekt www poza Reksiem: skopiuj ten sam blok tokenów, żeby projekty
  nie rozjeżdżały się na trzech różnych systemach.

## 4. Czerwone linie (bez wyjątków)

1. **Animacja musi mieć nazwany cel:** feedback, ciągłość przestrzenna, zmiana
   stanu, most między stanami, wyjaśnienie, rzadka przyjemność. Nie umiesz
   nazwać — nie animujesz.
2. **Często używane rzeczy nie animują się wcale.** Skróty klawiszowe i akcje
   robione 100+ razy dziennie mają być natychmiastowe.
3. **Animuj `transform` i `opacity`.** Nigdy `transition: all`, nigdy
   `width`/`height`/`top`/`left`.
4. **Nie dokładaj biblioteki do fade.** Najtańsze narzędzie, które działa:
   CSS transition → CSS animation → WAAPI → dopiero na końcu biblioteka.
5. **Reduced-motion wchodzi razem z animacją**, nie „kiedyś". Stany mają się
   zmieniać natychmiast, ale nic nie może znikać ani zostawać w połowie ruchu.
6. **Zero migotania, wymuszonego parallaxu i pętli bez końca** bez możliwości
   zatrzymania (ticker, marquee, autoplay).
7. **Fakty o klubie tylko z `reksio-fight-team/references/FAKTY.md`** —
   animacja nie jest pretekstem, żeby dopisać „od 2015" na liczniku.

## 5. Kontrola przed oddaniem

- [ ] Każdy czas i krzywa w animacji to token z `:root`
- [ ] Wyłączony ruch w systemie (`prefers-reduced-motion`) — strona działa, nic nie znika
- [ ] Animacja działa z klawiatury i na dotyku, focus nie ucieka
- [ ] Da się przerwać w połowie i nie „skacze" po ponownym wyzwoleniu
- [ ] Brak animacji na elementach czytanych lub klikanych często
- [ ] Zmierzona wydajność na telefonie albo uczciwie napisane „nie mierzyłem"
