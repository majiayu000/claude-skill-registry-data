---
name: konsum-wunschliste
version: 1.0.0
type: assist
author: open-bricks contributors
created: 2026-12-02
updated: 2026-12-02
description: "Verwenden, wenn einmalige Konsumwünsche ohne Kleinkredit geplant, mit einer Bewährungsfrist (Abkühlzeit) geprüft, gegen freien Monatsspielraum nach dem 5. gerechnet und als Sparziel priorisiert werden sollen (z. B. 'Wunschliste anlegen', 'Konsumwunsch abkühlen lassen', 'Ansparen vs. Ratenkredit vergleichen', /konsum-wunschliste). NICHT verwenden für laufende Haushaltsvorräte (dafür assist/hauslagerist-reader) oder allgemeine Haushaltspläne (dafür assist/haushalt-manager)."
standalone: true
anthropic_compatible: true
bach_compatible: false
bach_origin: false
category: assist
tags: [wishlist, savings, cooling-off, budget, household, zero-debt]
language: de
status: stable
visibility: public
dependencies:
  tools: []
  services: []
  protocols: []
  python: []
provenance:
  origin: public-neutral
  origin_license: MIT
  notes: Data-free public calculation core and workflow; local persistence belongs in private host adapters.
---

> **Deutsch** — Kanonische deutsche Fassung von `konsum-wunschliste`. Weitere Sprachen: [EN](SKILL.en.md)

# Konsum-Wunschliste & Sparziel-Planung

## Zweck

Einmalige, aufschiebbare Konsumwünsche (z. B. Hardware, Werkzeug, Einrichtung) nicht per Teilzahlung oder Kleinkredit finanzieren, sondern geordnet über vier Schritte prüfen:

1. **Erfassen & Abkühlen:** Konfigurierbare Bewährungsfrist nach Preisschwelle (`< 100 EUR` = 7 Tage, `100–500 EUR` = 14 Tage, `> 500 EUR` = 30 Tage).
2. **Bewährungs-Check:** Nach Ablauf von `review_at` folgt die ausdrückliche Rückfrage: *„Willst du es immer noch?“* (Bestätigen -> `approved`, Vertagen -> neue Frist, Streichen -> `discarded`).
3. **Spielraum-Check („nach dem 5.“):** Berechnet den frei verfügbaren Monatsüberschuss nach Monatsanfangs-Fixkosten, Abos, aktiven Raten, Rücklage für unregelmäßige Kosten und Sicherheitspuffer.
4. **Ansparen & Schneeball-Priorisierung:** Berechnet Laufzeit, Zieldatum und eingesparte Effektivzinsen gegenüber einem Ratenkredit und verteilt den freien Spielraum deterministisch auf freigegebene Sparziele.

## Abgrenzung zum Lagerbestand

- **Laufender Verbrauchsbedarf** (Lebensmittel, Verbrauchsmaterial, Mindestbestand): gehört in `assist/hauslagerist-reader` bzw. `assist/haushalt-manager`.
- **Einmalige Konsumgüter** (aufschiebbar, mit Abkühlfrist und Sparziel): gehören in `konsum-wunschliste`.

## Rechenkern (datenfrei, Python-Stdlib)

Das Modul `scripts/wishlist_planner_core.py` arbeitet rein funktional mit Ganzzahl-Cent (`price_cents`, `saved_cents`, `monthly_rate_cents`, `credit_alt_apr_bps`):

- `default_cooling_off_days(price_cents)` — Standard-Abkühlzeit (7 / 14 / 30 Tage)
- `evaluate_cooling_off(item, today)` — prüft Fälligkeit und liefert *„Willst du es immer noch?“*
- `calculate_post_5th_headroom_cents(...)` — berechnet positiven Monatsspielraum nach Fixkosten
- `compare_savings_vs_credit(price_cents, saved_cents, monthly_rate_cents, apr_bps=1190)` — vergleicht Ansparen vs. Ratenkredit und berechnet `interest_saved_cents`
- `prioritize_wishes(items, available_headroom_cents, today)` — deterministisches Schneeball-Ranking

## Öffentlicher Kern und private Erweiterungen

Dieser öffentliche Skill enthält ausschließlich die übertragbare Methodik und den datenfreien Rechenkern. Persönliche Kontostände, Wunschlisten-Datenbanken und lokale Pfade bleiben strikt außerhalb dieses öffentlichen Repositories in privaten Host-Adaptern.

## Grenzen und Datenschutz

- Keine Speicherung persönlicher Konto- oder Wunschdaten im Skill-Ordner.
- Keine Netzwerkzugriffe, keine Finanz- oder Rechtsberatung.

## Änderungsprotokoll

### 1.0.0 (2026-12-02)

- Erstanlage als öffentlicher, datenfreier Skill mit Ganzzahl-Cent-Rechenkern (`scripts/wishlist_planner_core.py`) und Unit-Tests.
