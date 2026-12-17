---
name: seo-audit
version: 0.1.0
type: skill
author: Ocean Contributors
created: 2026-12-13
updated: 2026-12-13
description: "Verwenden, wenn eine Webseite auf Auffindbarkeit geprüft werden soll (z. B. 'SEO-Audit', 'warum finde ich meine Seite nicht', 'sind wir für KI-Antworten zitierfähig', 'brauche ich llms.txt', /seo-audit). Prüft Technik, Seitentexte, strukturierte Daten (JSON-LD) und KI-Zitierfähigkeit ohne Bezahl-APIs und liefert eine To-do-Liste nach Wirkung. NICHT verwenden für Store-Einträge (store-listing-optimization)."
category: web
tags: [seo, audit, json-ld, schema, llms-txt, robots-txt, geo, ki-zitierfaehigkeit, web]
language: de
standalone: true
anthropic_compatible: true
bach_compatible: false
bach_origin: false
status: active
visibility: public
dependencies:
  tools: [curl]
  services: []
  protocols: [product-marketing-context, marketing-umbrella, web-reading]
  python: []
provenance:
  origin: "custom"
  origin_path: "skills/web/seo-audit/"
  origin_version: "0.1.0"
---

# SEO-Audit (schlank, ohne Bezahl-Dienste)

## Zweck

Ein einzelner Durchgang über eine Webseite, der **messbare** Mängel findet und sie **nach Wirkung sortiert** als To-do-Liste ausgibt. Er braucht nur `curl`, einen Browser oder Lighthouse und die Seite selbst. Bezahl-Dienste (Ahrefs, DataForSEO, Semrush u. ä.) werden **nicht** vorausgesetzt; Aussagen, die nur damit prüfbar wären (Backlink-Profil, Suchvolumen, Rankings), stehen als „nicht geprüft“ im Bericht.

Der Ansatz folgt dem Aufbau der Nachschlagewerke `claude-seo` (`AgriciDaniel/claude-seo`, MIT, Kopf `b209a0976b2b`) sowie `seo-audit`, `ai-seo` und `schema` aus `coreyhaines31/marketingskills` (MIT, Kopf `64d38bd2457a`). Dieser Skill enthält deren Text nicht, sondern ein eigenes, kleineres Prüfgerüst; für Tiefe dort nachschlagen.

Zuerst `product-marketing-context` lesen: Zielgruppe und Suchabsicht bestimmen, was „gefunden werden“ heißt.

## Regeln vorweg

- **Messen, nicht vermuten.** Jeder Befund nennt Beleg (URL, Antwortkopf, Ausschnitt). Ohne Beleg: „unbestätigt“.
- **Nur Stärken des eigenen Quelltexts behaupten**, die er hergibt. In JSON-LD keine erfundenen Preise, Bewertungen, Zahlen, Autoren.
- **Nur Seiten prüfen, die dir gehören oder die der Eigentümer freigibt.** robots.txt beachten, kein Massen-Crawl; für Stichproben genügen 10–30 Seiten.
- **Keine Garantien.** Suchmaschinen und KI-Dienste entscheiden selbst; der Audit senkt Hindernisse, er verspricht keinen Rang.

## Ablauf

### 1. Zugang und Grunddaten (alles mit `curl -sIL`, `curl -s`)

- `https://<domain>/robots.txt`: erreichbar? Sperrt es versehentlich alles (`Disallow: /`)? Verweist es auf die Sitemap?
- Sitemap (`/sitemap.xml` oder laut robots.txt): vorhanden, nur Seiten mit Status 200, keine Weiterleitungsketten.
- Startseite: Statuscode, Weiterleitungen (HTTP → HTTPS, www → ohne www höchstens ein Sprung), `Content-Type`, Komprimierung, Cache-Header.
- `lang`-Attribut, `<title>`, Meta-Description, `rel=canonical`, Open-Graph-Angaben, `hreflang` bei mehrsprachigen Seiten.

### 2. Technik (Lighthouse, falls Node vorhanden)

`npm install -g lighthouse`, dann `lighthouse <url>`; er prüft Leistung, Barrierefreiheit, SEO und mehr und erzeugt einen Bericht (Chrome-Entwicklerdokumentation). Mobile Darstellung, Kernmesswerte (LCP, INP, CLS) als Beleg, **nicht** als Selbstzweck. Ohne Lighthouse: Seite im Browser öffnen, Entwicklertools prüfen.

### 3. Seitentexte

- **Titel** ist die wichtigste Zeile: beschreibt die Seite, einzigartig, nennt die Hauptaufgabe. Google wählt den Titel-Link selbst, der `<title>` ist eine Eingabe dafür (Google Search Central, „Titel-Links“). Titel in der Sprache und Schrift der Seite.
- Eine H1 je Seite; Überschriften als Gliederung, nicht zur Gestaltung.
- Inhalt beantwortet die Suchfrage in den ersten Absätzen; keine Wortlisten, keine doppelten Seiten; Bilder mit `alt`-Text, wo sie Inhalt tragen.
- Interne Links mit sprechendem Ankertext; wichtige Seiten über wenige Klicks von der Startseite erreichbar (flache Struktur).

### 4. Strukturierte Daten (JSON-LD)

- Vorhandenes erkennen (`<script type="application/ld+json">`), auf gültiges JSON und passende Typen prüfen (`Organization`, `WebSite`, `Article`, `Product` bzw. `SoftwareApplication`, `BreadcrumbList`).
- **FAQ-Auszeichnung:** Google zeigt FAQ-Rich-Ergebnisse laut seiner Dokumentation nur für bekannte, maßgebliche Regierungs- und Gesundheitsseiten; für normale Seiten bringt `FAQPage` darin keinen sichtbaren Vorteil. Trotzdem darf die Seite sachlich FAQ-Inhalte zeigen.
- JSON-LD muss dem sichtbaren Inhalt entsprechen. Prüfung mit dem Rich-Results-Test oder dem Schema-Validator von schema.org (online).

### 5. KI-Zitierfähigkeit (GEO)

- **Zugang der KI-Crawler** in der robots.txt bewusst entscheiden, je Zweck getrennt:
  - OpenAI: `OAI-SearchBot` (Suche in ChatGPT), `GPTBot` (Training), `ChatGPT-User` (Nutzeranfragen); die Einstellungen sind laut OpenAI voneinander unabhängig.
  - Anthropic: `ClaudeBot` (Training), `Claude-User` (Nutzeranfragen), `Claude-SearchBot` (Suchindex); die Crawler beachten robots.txt.
  - Perplexity: `PerplexityBot` zeigt Seiten in den Suchergebnissen; laut Perplexity nicht für das Training von Basismodellen.
  - Google: `Google-Extended` ist ein eigener robots.txt-Token (Crawler-Übersicht von Google); Bedeutung vor dem Setzen dort nachlesen.
  Wer in KI-Antworten erscheinen will, sperrt die **Such**-Crawler nicht; ob das Training erlaubt wird, ist eine eigene Entscheidung des Eigentümers.
- **Zitierbare Seiten:** eine klare Aussage zuerst; belegbare Zahlen mit Quelle; Autor und Datum sichtbar; Definitionen in eigenen Absätzen; Tabellen für Vergleiche; Seiten mit stabiler URL.
- **`llms.txt`:** ein Vorschlag (llmstxt.org, Version 2.1), keine verabschiedete Norm: eine Markdown-Datei im Wurzelverzeichnis mit H1 (Pflicht), Kurzbeschreibung und Linklisten. Anlegen ist billig und schadet nicht; **eine Wirkung auf KI-Zitate ist nicht belegt**, im Bericht so sagen.
- **Prüfung der Sichtbarkeit:** 5–6 echte Nutzerfragen in mehreren KI-Suchen und klassischer Suche stellen und notieren, ob und wie die Seite genannt wird (Tabelle, Datum). Nach 30 Tagen wiederholen. Ergebnisse schwanken; Einzelmessungen nicht als Trend ausgeben.

### 6. Bericht

```markdown
# SEO-Audit <domain> · <Datum> · geprüft: <n> Seiten
## Zusammenfassung (3 Sätze, wichtigster Hebel zuerst)
## To-do nach Wirkung
| # | Befund | Beleg | Wirkung (hoch/mittel/niedrig) | Aufwand | Wo (CMS/Code/Hosting) |
## Was gut ist
## Nicht geprüft (und warum)
## Nachprüfung: <Datum +30 Tage>
```

Sortierung: zuerst, was Auffindbarkeit sperrt (robots, noindex, 404, Weiterleitungsschleifen), dann Titel und Inhalte der wichtigsten Seiten, dann strukturierte Daten, dann KI-Zugang, zuletzt Feinheiten. Pro Befund ein konkreter Fixvorschlag; JSON-LD-Entwürfe nur mit bestätigten Fakten (sonst `TO CONFIRM` markieren).

## Grenzen

Kein Ranking-Versprechen; keine Backlink- oder Suchvolumen-Aussagen ohne Daten; rechtliche Pflichtseiten (Impressum, Datenschutz, Cookies) prüft `marketing-umbrella`, nicht dieser Skill. Webseiten-Texte schreiben: `textproduction`.

## Selbstaktualisierung

Crawler-Namen, Google-Dokumentation und die `llms.txt`-Spezifikation ändern sich: Quellen vor Anwendung neu lesen und das Datum der Prüfung in den Bericht schreiben. Stand der Quellen dieser Fassung: 2026-12-13 (llmstxt.org v2.1; OpenAI-, Anthropic-, Perplexity-Crawlerdokumentation; Google Search Central FAQPage und Titel-Links; Chrome Lighthouse).

## Changelog

### 0.1.0 (2026-12-13)
- Erstfassung. Lückenschluss aus der Analyse von `claude-seo` und `marketingskills` (siehe oben); Text eigenständig, ohne Übernahme.
