---
name: web-ui-audit
description: Technical audit of a web interface for accessibility, performance, responsiveness and robustness. Use before shipping a UI or when asked to audit, harden or optimize a front end.
---

# Web UI audit

1. **Accessibility (WCAG 2.2 AA).** Semantic HTML and landmarks, one `h1`, logical heading order; every control has an accessible name; full keyboard use with visible focus and no traps; contrast 4.5:1 (text) and 3:1 (UI); alt text on meaningful images; form labels and error association (`aria-describedby`); live regions for async updates; no color-only meaning; zoom to 200% without loss.
2. **Performance.** Core Web Vitals targets: LCP under 2.5 s, INP under 200 ms, CLS under 0.1. Check image size and format (WebP/AVIF, `srcset`, dimensions set), lazy loading below the fold, font loading (`font-display`, subset, preload the critical one), bundle size and unused code, render-blocking CSS and JS.
3. **Responsive.** 320, 360, 768, 1280 and 1920 px; at 320 px content reflows without scrolling in two directions (WCAG 2.2 AA, 1.4.10), except where a two-dimensional layout is essential, such as data tables or maps; touch targets at least 24 by 24 px (WCAG 2.2 AA, 2.5.8), 44 px recommended; no overflow or clipped text; safe areas; print if relevant.
4. **Robustness.** Loading, empty and error states; slow or offline network; long and non-Latin text (Italian, German); dates and numbers by locale; double submit; browser back; JavaScript failure on content pages.
5. **Hygiene.** No console errors, no unused CSS or dead markup, no inline secrets, CSP and external scripts reviewed.
6. **Report** by severity (blocker, major, minor): element or file, the problem, the user it affects, the fix. Run the repository's lint and tests first; use a browser or Lighthouse when available and say what you could not measure.
