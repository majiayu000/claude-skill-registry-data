---
name: web-quality
description: 'Checklista jakości i audyt stron www przed publikacją — walidacja
  HTML/CSS/JS, dostępność (a11y), wydajność, SEO podstawowe, RWD i formularze.
  Używaj gdy użytkownik prosi o przegląd, test, audyt lub „sprawdź stronę" albo
  gdy kończysz projekt strony i chcesz go zweryfikować. Also matches: code
  review strony, accessibility, performance, Lighthouse, test strony.'
license: MIT
metadata:
  author: kowalski
  version: 1.0.0
---
# Jakość stron www — audyt przed oddaniem

Uruchom tę checklistę na końcu każdego projektu strony (i przy większych zmianach). Poprawki grupuj od blokujących do kosmetycznych.

## 1. Kod — szybkie testy automatyczne

```bash
# JS: składnia
node --check script.js

# HTML: struktura tagów (własny parser — wystarczy do wykrycia nieotwartych tagów)
python3 - <<'EOF'
from html.parser import HTMLParser
class C(HTMLParser):
    def __init__(self):
        super().__init__(); self.stack=[]; self.err=[]
    def handle_starttag(self, t, a):
        if t not in ('area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'):
            self.stack.append(t)
    def handle_endtag(self, t):
        if self.stack and self.stack[-1]==t: self.stack.pop()
        elif t in self.stack:
            self.err.append(f'niezamknięty tag przed </{t}>'); 
            while self.stack and self.stack.pop()!=t: pass
        else: self.err.append(f'zbędny </{t}>')
c=C(); c.feed(open('index.html',encoding='utf-8').read())
print('HTML OK' if not c.err and not c.stack else c.err + c.stack)
EOF

# CSS: balans nawiasów
python3 -c "import re,sys; c=re.sub(r'/\*.*?\*/','',open('style.css').read(),flags=re.S); sys.exit(0 if c.count('{')==c.count('}') else print('CSS MISMATCH'))" && echo "CSS OK"
```

## 2. Dostępność (a11y)

- [ ] Kontrast tekstu ≥ 4.5:1 wobec tła (zwłaszcza tekst na zdjęciach — dodaj overlay)
- [ ] Każdy `<img>` ma `alt` (dekoracyjne: `alt=""`)
- [ ] Formularze: `<label for>` / `aria-label`, błędy w `aria-live` lub widoczne pod polem
- [ ] Przyciski ikonowe mają `aria-label` (hamburger, lightbox ←/→/✕)
- [ ] Widoczny focus klawiatury (`:focus-visible`), nie `outline: none` bez zamiennika
- [ ] Kolejność tabulacji zgodna z kolejnością wizualną
- [ ] `lang="pl"` w `<html>`
- [ ] `@media (prefers-reduced-motion: reduce)` wyłącza animacje

## 3. Wydajność

- [ ] Fonty: `preconnect` do `fonts.googleapis.com` + `fonts.gstatic.com`, ≤ 2 rodziny
- [ ] Zdjęcia: `loading="lazy"` (poza foldem), rozsądne wymiary, `width`/`height` lub `aspect-ratio`
- [ ] CSS/JS bez zbędnych bibliotek; skrypty na końcu `<body>` lub `defer`
- [ ] Brak `transition: all` na elementach animowanych przy scrollu (wystarczy `transform`, `opacity`)
- [ ] Animacje tylko na `transform`/`opacity` (bezpieczeństwo 60fps)

## 4. SEO i meta

- [ ] Unikalne `<title>` (~50–60 znaków) i `<meta name="description">`
- [ ] Poprawna hierarchia nagłówków: jeden `<h1>`, potem `<h2>` bez przeskoków
- [ ] `og:title` / `og:description` / `og:image` (opcjonalnie, ale warto)
- [ ] `robots.txt` + `sitemap.xml` przy większych serwisach

## 5. Responsywność

- [ ] Brak poziomego scrolla przy 375px (`overflow-x` na `body` tylko gdy celowe)
- [ ] Navbar/mobile menu działa przy wąskim ekranie
- [ ] Tap targets ≥ 44px (przyciski, linki w menu)
- [ ] Tabele/karty przewijają się lub przeskakują do kolumny na mobile

## 6. Interaktywność

- [ ] Wszystkie linki w nawigacji prowadzą do istniejących `id` sekcji
- [ ] Menu hamburger: otwiera/zamyka (ESC, klik w tło, klik w link), `aria-expanded`
- [ ] Formularz: walidacja pustych pól, poprawny format telefonu/e-maila, komunikat sukcesu
- [ ] Lightbox/slider: zamyka się ESC, strzałki działają, fokus wraca po zamknięciu
- [ ] Liczniki/filtry: nie uruchamiają się wielokrotnie przy wielokrotnym scrollowaniu

## 7. Treść i detale

- [ ] Rok copyrightu z JS: `new Date().getFullYear()`
- [ ] Brak lorem ipsum (chyba że jawnie zaznaczono placeholder)
- [ ] Ceny/dane kontaktowe zgodne z briefem
- [ ] Działające `mailto:` / `tel:`

## Format raportu

Po audycie zwróć tabelę:

| Priorytet | Co | Gdzie | Poprawka |
| --- | --- | --- | --- |
| 🔴 blokuje | … | plik:linia | … |
| 🟡 warto | … | … | … |
| 🟢 kosmetyka | … | … | … |

Napraw blokery od razu, resztę zgłoś do decyzji użytkownika.
