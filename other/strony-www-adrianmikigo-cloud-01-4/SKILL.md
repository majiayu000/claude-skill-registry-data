---
name: strony-www
description: "Budowa nowoczesnych stron www (one-page, wizytówki firm, landing
  pages, portfolia) w czystym HTML5/CSS3/JavaScript lub z lekkimi narzędziami.
  Używaj gdy użytkownik chce stworzyć, przebudować lub zaktualizować stronę
  internetową, landing page, stronę klubu/firmy albo portfolio — od struktury
  sekcji, przez design, po animacje i formularze. Also matches: website, landing
  page, one-pager, business site, portfolio site."
license: MIT
metadata:
  author: kowalski
  version: 1.0.0
---
# Strony WWW — kompletny workflow

Buduj strony, które są szybkie, responsywne i gotowe do wdrożenia — bez frameworków, chyba że projekt tego ewidentnie wymaga.

## 1. Ustal stack

| Sytuacja | Stack |
| --- | --- |
| Wizytówka, landing, one-page, portfolio | **Czysty HTML5 + CSS3 + Vanilla JS** (domyślny) |
| Wiele podstron, blog ze szablonami | statyczny HTML lub lekki generator (Astro/11ty) |
| Sklep, dashboard, logowanie, dane na żywo | framework (Next.js, Vue itp.) — wymaga uzasadnienia |

Zasady:
- Brak ciężkich frameworków „na wszelki wypadek" — każda zależność kosztuje czas ładowania.
- Dozwolone zewnętrznie: Google Fonts, Font Awesome / Lucide, zdjęcia stockowe (Unsplash).
- Preferowane pliki: `index.html`, `style.css`, `script.js` (oddzielone warstwy, łatwe do utrzymania).

## 2. Szkielet projektu

```
projekt/
├── index.html      # semantyczna struktura (HTML5)
├── style.css       # design tokeny + komponenty + RWD
├── script.js       # interakcje (Vanilla JS)
└── assets/         # zdjęcia, ikony (opcjonalnie)
```

W `index.html` zawsze ustaw:
- `<!DOCTYPE html>`, `<html lang="pl">`, poprawny `<meta charset>` i viewport
- `<title>` + meta description (SEO)
- preconnect do Google Fonts, żeby nie blokować renderowania

## 3. Blueprint sekcji one-page

Standardowa kolejność — każdą sekcję opisz `id` pasującym do linku w nawigacji:

1. **Navbar** — `position: sticky/fixed`, logo, linki do sekcji, CTA; na mobile hamburger obsługiwany w JS (`aria-expanded`, zamykanie po ESC / kliku w tło / kliku w link)
2. **Hero** — pełny ekran (`100svh`, nie `100vh`), mocne hasło, 1–2 CTA, tło (zdjęcie/gradient/wideo) z ciemnym overlayem dla czytelności
3. **O nas / oferta** — treść + wizual (zdjęcie, karty z efektem hover)
4. **Kluczowe sekcje branżowe** — grafik, cennik, opinie, galeria, zespół — zależnie od tematu
5. **Statystyki / osiągnięcia** — liczniki animowane przy scrollu (Intersection Observer + `requestAnimationFrame`, ease-out)
6. **Kontakt** — dane firmy, mapa (iframe OpenStreetMap bez klucza API), formularz z walidacją
7. **Footer** — logo, nawigacja, social media, copyright z aktualnym rokiem (JS)

## 4. Design system

Zdefiniuj na starcie CSS custom properties — spójność i łatwość zmian:

```css
:root {
  --bg: #0a0a0a;          /* czerń / grafit jako baza */
  --bg-soft: #111;
  --accent: #e63946;      /* jeden kolor akcentu */
  --text: #f5f5f5;
  --text-muted: #a8a8a8;
  --radius: 14px;
  --font-head: "Oswald", sans-serif;   /* nagłówki */
  --font-body: "Inter", sans-serif;    /* tekst */
}
```

Zasady:
- **Jeden** wyrazisty kolor akcentu na całą stronę + ewentualnie ciepły gradient do CTA.
- Nagłówki: font displayowy, uppercase, `clamp()` zamiast sztywnych px (skalowanie fluidne).
- Tekst: czytelny sans-serif, `line-height: 1.6`, max ~70 znaków w wierszu.
- Ciemny motyw: nakładaj `overlay`/gradient na zdjęcia, żeby tekst miał kontrast ≥ 4.5:1.
- Hover kart: `transform: translateY(-8px)` + zmiana bordowa + cień — nigdy sam kolor.

## 5. Interakcje w Vanilla JS (checklista)

Wszystko obsłuż czystym JS, bez bibliotek:

- [ ] **Sticky navbar** — klasa `.scrolled` po `window.scrollY > 40`
- [ ] **Hamburger** — toggle klasy, blokada scrolla `body`, `aria-expanded`
- [ ] **Smooth scroll** — `html { scroll-behavior: smooth }` + `scroll-padding-top` (offset pod fixed navbar)
- [ ] **Animacje wejścia** — Intersection Observer, klasa `.reveal` → `.visible`, jednorazowo (`unobserve`), opóźnienie kaskadowe przez `--delay`
- [ ] **Liczniki** — IO + `requestAnimationFrame`, ease-out, `prefers-reduced-motion` respektowane
- [ ] **Filtry / zakładki** — przełączanie klas, komunikat „brak wyników"
- [ ] **Lightbox / slider** — zamykanie ESC, strzałki ←/→, blokada scrolla, zwracanie fokusu
- [ ] **Formularz** — walidacja na blur + przy submicie, komunikaty błędów pod polami, stan sukcesu, scroll do pierwszego błędu

Wzór na animację przy scrollu:

```js
const io = new IntersectionObserver((entries, obs) => {
  entries.forEach((e) => {
    if (e.isIntersecting) {
      e.target.classList.add("visible");
      obs.unobserve(e.target);
    }
  });
}, { threshold: 0.12 });
document.querySelectorAll(".reveal").forEach((el) => io.observe(el));
```

## 6. Responsywność

- Mobile-first: styluj bazę pod telefon, dodawaj breakpointy w górę.
- Typowe breakpointy: `640px`, `900px`, `1024px` (od razu trzy, nie pięć).
- Siatki: `grid-template-columns: repeat(auto-fit, minmax(...))` tam, gdzie to możliwe.
- Header hero: `min-height: 100svh` (bezpieczne paski przeglądarki mobile).
- `@media (prefers-reduced-motion: reduce)` — wyłącz animacje.

## 7. Jakość przed oddaniem

- `node --check script.js` — brak błędów składni
- Parser HTML — brak nieotwieranych/zamykanych tagów
- CSS — zbalansowane `{}` (można szybko zweryfikować skryptem)
- Wszystkie `<img>` mają `alt` + `loading="lazy"` (poza foldem)
- Test na wąskim ekranie (375px) i desktopie (1440px)
- Formularz: próba wysyłki pustym formularzem → czy błędy się pokazują

## 8. Wdrożenie

Szczegóły: patrz skill **web-deploy** (GitHub Pages / Vercel). Przed deployem uruchom kontrolę z **web-quality**.

## Przykłady użycia

- „Zrób stronę dla siłowni / klubu / restauracji" → pełny workflow powyżej
- „Dodaj sekcję z opiniami" → rozważ w istniejącym projekcie: sekcja + reveal + design tokeny
- „Tylko odśwież design" → zachowaj strukturę HTML, wymień tokeny i styl komponentów
