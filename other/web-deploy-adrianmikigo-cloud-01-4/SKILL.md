---
name: web-deploy
description: "Wdrażanie statycznych stron www (HTML/CSS/JS) na GitHub Pages i
  Vercel — konfiguracja, typowe błędy, weryfikacja po publikacji. Używaj gdy
  trzeba opublikować stronę, włączyć hosting, naprawić 404/403 na adresie, dodać
  domenę lub zdeployować projekt ze GitHuba. Also matches: deploy, publish,
  hosting, GitHub Pages, Vercel, strona nie działa."
license: MIT
metadata:
  author: kowalski
  version: 1.0.0
---
# Wdrażanie stron www

## Podgląd lokalny

Zawsze serwuj pliki przez serwer HTTP (nie `file://` — inaczej blokowane bywają fetch, fonty, moduły):

```bash
python3 -m http.server 8080 --bind 0.0.0.0
# lub: npx serve .
```

## GitHub Pages

### Włączenie (najczęstsza przyczyna „strona nie działa")

Adres `https://<user>.github.io/<repo>/` zwraca 404, dopóki Pages nie jest **włączone** — samo wrzucenie plików nie wystarcza.

1. Repo → **Settings → Pages**
2. **Source**: `Deploy from a branch`
3. **Branch**: `main` + folder `/(root)` → **Save**
4. Poczekaj ~1 minuty, odśwież stronę

Sprawdzenie przez API (bez otwierania UI):

```bash
gh api repos/<owner>/<repo>/pages        # 404 = Pages wyłączone
gh api repos/<owner>/<repo> --jq .has_pages
```

Włączenie wymaga uprawnień zapisu do Pages — token bez `pages:write` zwróci **403 Resource not accessible**.

### Struktura plików

- `index.html` musi być w gałęzi/ folderze wskazanym w ustawieniach Pages (dla `/(root)` → korzeń `main`).
- Ścieżki do zasobów **względne**: `style.css`, nie `/style.css` (inaczej 404 przy podstronie w `<repo>/`).
- Wiele stron: `index.html`, `o-nas/index.html` → link `o-nas/`.

### Częste błędy

| Objaw | Przyczyna | Poprawka |
| --- | --- | --- |
| 404 na adresie Pages | Pages wyłączone | Settings → Pages → włącz (patrz wyżej) |
| 403 przy API | brak uprawnień tokena | użyj konta z adminem / ręcznie w UI |
| Strona bez stylów | ścieżka absolutna `/style.css` | zmień na względną |
| Stary content | cache CDN | dodaj `?v=2` do linków CSS/JS lub poczekaj |
| Pusta strona | brak `index.html` w wskazanym folderze | popraw source w ustawieniach |

## Vercel

Statyczna strona bez builda:

```bash
# przez UI: vercel.com → Add New Project → import z GitHub → Framework: Other
# build command: (puste)  output directory: .
```

Albo CLI:

```bash
npx vercel --prod
```

Domena projektu: `https://<nazwa-projektu>.vercel.app` (darmowy certyfikat TLS w cenie).

## Weryfikacja po publikacji

- [ ] Otwórz adres w trybie incognito (bez cache)
- [ ] Odśwież stronę z twardym cache: `Ctrl+Shift+R`
- [ ] Sprawdź konsolę (F12) — brak 404 dla CSS/JS/obrazów
- [ ] Testuj na telefonie / DevTools 375px
- [ ] Kliknij wszystkie linki w nawigacji i przyciski CTA
- [ ] Formularz: wyślij testowe zgłoszenie

## Domena własna

- **GitHub Pages**: Settings → Pages → `Custom domain` → wpisz domenę → dodaj rekordy DNS wg wskazówek GitHuba (CNAME/A)
- **Vercel**: Project → Settings → Domains → dodaj domenę → ustaw DNS wg instrukcji Vercel
