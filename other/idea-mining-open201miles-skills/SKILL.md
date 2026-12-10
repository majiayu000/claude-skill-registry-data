---
name: idea-mining
version: 1.3.0
type: skill
author: Lukas Geiger + Claude
created: 2026-07-03
updated: 2026-12-02
description: "Verwenden, wenn ein schweres Problem seit längerem feststeckt und neue Ansätze gewünscht sind, die gegen bereits Versuchtes geprüft werden und von denen einer bis zum Ende verfolgt wird: Forschungsfragen, Beweise, hartnäckige Architektur- oder Designblockaden, Innovationsrunden ('wir drehen uns im Kreis', 'wir hängen seit Wochen fest', 'schürf neue Ansätze', 'keine Sackgassen wiederholen', /idea-mining). Füllt IDEENSPEICHER.md mit zehn Schürftechniken (inkl. Fremdmodell-Schattenwurf, Prior-Inversion und Wunsch-Werkzeug-Steckbrief), filtert gegen die Projektdoku, zieht eine Idee durch und dokumentiert Fehlschläge. Bei mathematisch-physikalischen Beweisproblemen automatisch deep-idea-search mitnutzen; bei mehreren Beweisrouten navigate-proof-routes zuschalten. NICHT verwenden für freie Ideenlisten (brainstorm), Optionenwahl (decide), konkrete Fehlerdiagnose (think) oder Analyse-Ideen-Entscheidung (structured-thinking)."

standalone: true
anthropic_compatible: true
bach_compatible: false
bach_origin: false

category: utilities
tags: [ideen, kreativität, forschung, beweis, analogie, allegorie, recherche, innovation, schattenwurf, prior-inversion]
language: de
status: active
visibility: public

dependencies:
  tools: []
  services: [websearch]
  protocols: []
  python: []

provenance:
  origin: "custom"
  origin_path: null
  origin_version: null
  origin_repo: "github.com/open201miles/skills"
  last_sync_from_origin: null
  last_sync_to_origin: null
  local_changes_since_sync: false
---

<img src="banner.png" width="100%" alt="idea-mining banner">

> Deutsche Originalfassung. Weitere Sprachen: [EN](SKILL.en.md) · [FR](SKILL.fr.md) · [ES](SKILL.es.md) · [JA](SKILL.ja.md) · [RU](SKILL.ru.md) · [ZH](SKILL.zh.md)

# Idea-Mining — Ideen schürfen, filtern, eine durchziehen (Deutsch)

## Automatisches Fach-Routing (vor Phase A prüfen!)

- **Mathematisches, physikalisches oder formal-wissenschaftliches Problem (Beweis, Theorem, Ungleichung, formales Modell)?** → **`deep-idea-search` automatisch mitnutzen!** Dessen Teilgebiets-Gedankenexperiment (Erwartungskarte, blinder Zweitmodell-Schattenwurf, Prior-Inversion auf niedrigst bewertete Felder, Hoch-hoch-„Blumensträuße“, Hoch-niedrig-Bündel und zweigleisige Blockade-Diagnose mit Wunsch-Objekt-Steckbrief) läuft ergänzend zu Phase A und füttert denselben `IDEENSPEICHER.md`.
- **Mehrere konkurrierende Beweis- oder Forschungsrouten zu priorisieren?** → **`navigate-proof-routes` dazuschalten**, damit jeder gefundene Ansatz vor größerem Aufwand ein kleinstes Falsifikations-Gate, eine Rangposition und eine Sprungbedingung erhält.

## Übersicht & Zweck

Bei schweren Problemen scheitert Ideenfindung selten am Mangel an Einfällen, sondern an drei
Dingen: Die Einfälle werden nicht **festgehalten**, sie werden nicht gegen **bereits
Versuchtes** geprüft (man rennt in dieselben Sackgassen), und es wird keiner konsequent
**zu Ende verfolgt**. Dieser Workflow trennt die drei Phasen hart: erst divergent schürfen
(ohne Bewertung), dann filtern (gegen die Dokumentation des Projekts), dann EINE Idee
substanziell explorieren.

Herkunft: destilliert aus einem produktiven Forschungs-Automations-Lauf über offene
mathematische Probleme; funktioniert genauso für Architektur-, Design- und Konzeptblockaden.

## Phase A — Ideenspeicher füllen (divergent, ohne Bewertung)

Alle Fundstücke in eine Datei `IDEENSPEICHER.md` im Projektordner schreiben (Stichworte +
2–3 Sätze, Quelle/Auslöser notieren). Die zehn Techniken nacheinander durchgehen — sie
zielen auf unterschiedliche Assoziationsräume, deshalb bei wirklich festgefahrenen
Problemen keine überspringen (bei leichteren Blockaden oder knapper Zeit genügt eine
begründete Teilmenge, mindestens aber eine weiche Technik aus 3–5 plus Recherche sowie bei
hartnäckigen Blockaden Technik 9 oder 10):

1. **Wiedererkennung:** Kommt mir das bekannt vor? Habe ich diese Struktur schon einmal
   in anderem Kontext gesehen?
2. **Fern-Disziplin:** Gibt es ein ähnliches Problem/eine ähnliche Formel in einer weit
   entfernten Disziplin (Physik↔Ökonomie, Biologie↔Informatik, …)? Wo genau liegt die
   Verbindung?
3. **Alltags-Allegorie:** Das Problem in einer naturnahen Allegorie erzählen (Wellen,
   Sand, Strömung, Wachstum …). Wirksam: die Allegorie von einem **unbelasteten
   Subagenten** erfinden lassen und dann schauen, wohin sie führt — die eigene Sicht ist
   vom Problem schon deformiert.
4. **Störgefühl / Frosch→Prinz:** Was stört mich am aktuellen Stand, was finde ich
   hässlich? Was müsste sich ändern, damit ich es plötzlich schön fände? Ästhetisches
   Unbehagen zeigt oft auf die falsch gewählte Darstellung.
5. **Märchen-Reframing:** Das Problem als Märchen erzählen: Wer ist der Held, wer die
   Bösewichte, welche Gefahren lauern, was könnte dem Helden helfen? Die Rollenzuweisung
   erzwingt eine Kausalstruktur, die im Formalismus unsichtbar bleibt.
6. **Recherche:** Web, Fachdatenbanken, Preprint-Server, Foren (Reddit/ResearchGate/GitHub)
   nach neuen Veröffentlichungen, Scripts, Ansätzen durchsuchen. Relevante Quellen in einen
   Ordner `_sources/` laden und auf Innovationen lesen — bei Preprints kritisch bleiben.
7. **Geschwisterprojekte:** Verwandte eigene Projekte auf rücktransferierbare Lösungsideen
   prüfen (dort gelöste Teilprobleme, dort gebaute Werkzeuge).
8. **Bestandsquerlauf:** Den gesamten eigenen Projektbestand (Pipeline) auf Ansätze
   durchgehen, die auf DIESES Problem passen könnten.
9. **Erwartungs-Inversion & Fremdmodell-Schattenwurf (Anti-Bias):** Einschätzen, aus
   welchen Fachbereichen eine Lösung am ehesten kommt — und dieselbe Frage **blind**
   einem zweiten Modell (bevorzugt **anderer Anbieter**) stellen. An Übereinstimmungen
   und Abweichungen (Schattenwurf) arbeiten; gezielt die **am niedrigsten bewerteten
   Randgebiete** sowie **Hoch+Niedrig-Kombinationen** explorieren, um Trainingsdaten-Bias
   und eingefahrene Mainstream-Erwartungen zu brechen. *(Für Beweise vollständig
   ausgeführt in `deep-idea-search`.)*
10. **Wunsch-Werkzeug-Steckbrief (Rückwärts-Spezifikation):** Prüfen, ob die Blockade an
    einer *fehlenden Verbindung* (→ Reframing & Randgebiete) oder an einer *fehlenden
    Methode* liegt. Bei einer Methodenlücke präzise aufschreiben: *Welche exakten
    Eigenschaften und Kriterien müsste das fehlende Werkzeug/Konzept erfüllen, um die
    Blockade aufzulösen?* Danach gezielt in Literatur und Web recherchieren, ob etwas
    strukturell Ähnliches — ggf. unter anderem Namen — bereits existiert.

## Phase B — Filter (gegen bereits Versuchtes)

Den Ideenspeicher gegen die Projektdokumentation abgleichen: Beweisnotizen, Proof-Notes,
Entscheidungs-Logs, TODO/DONE, frühere Ideenspeicher. **Eliminiert wird, was dokumentiert
bereits versucht und abgeschlossen ist** — nicht, was nur „unwahrscheinlich klingt"
(Bewertung nach Attraktivität kommt erst in Phase C). Überlebende nach
`IDEENSPEICHER_FILTERED.md`.

Voraussetzung ist eine gepflegte Versuchs-Dokumentation — existiert keine, ist der erste
Schritt, sie anzulegen (sonst produziert jeder künftige Lauf Wiederholungen).

## Phase C — Wählen und durchziehen

1. Ein bis drei Ideen aus dem Filtrat kurz anexplorieren (je ein Absatz: was wäre der
   erste konkrete Schritt, was das Erfolgssignal?).
2. **Eine** wählen — die mit der stärksten Anziehung. Attraktion ist hier ein legitimes
   Kriterium: Bei schweren Problemen trägt nur eine Idee, der man nachgehen *will*.
3. Die Wahl bis zum Ende oder zumindest substanziell weiterführen — nicht nach dem ersten
   Hindernis zur nächsten Idee springen (das wäre Phase-A-Verhalten in Phase C). Bei
   mehreren konkurrierenden Beweisrouten die Kandidaten über `navigate-proof-routes` mit
   kleinsten Gates gegeneinander ranken.

## Phase D — Dokumentieren

- Erkenntnisse in die Projektdokumentation (Beweisnotiz, Entscheidungs-Log, ADR) —
  **auch die Fehlschläge**, sie sind der Filter für den nächsten Lauf.
- Offene Folgeideen zurück in `IDEENSPEICHER.md` bzw. TODO.
- Kurzbericht: geschürft (Anzahl) | gefiltert (überlebend) | exploriert | Ergebnis | nächster Schritt.

## Phase E — Aussaat (optionaler Rücktransfer nach außen)

Technik 7 holt Ideen aus Geschwisterprojekten HEREIN — Phase E dreht die Richtung um:
Wenn die Exploration etwas Übertragbares ergeben hat (Methode, Werkzeug, Lösungsmuster),
kurz den eigenen Projektbestand durchgehen: Wem würde das helfen?

- **Gezielt säen, nicht streuen:** höchstens ~3 Empfängerprojekte direkt mit einem
  konkreten TODO-Eintrag versehen (was übernehmen, wo es liegt, warum es passt);
  weitere Kandidaten nur als priorisierte Liste im eigenen Projekt notieren.
- Grund für die Grenze: Breites Streuen erzeugt in vielen Projekten vage Aufgaben,
  die niemand aufgreift — drei präzise Saatkörner schlagen zehn diffuse.

## Als periodischer Lauf

Der Workflow eignet sich als wiederkehrende Automation über ein festes Projekt (Innovations-
Runde). Dafür mit dem Rotations-Gerüst kombinieren (`rotation-check`-Skill): Registry
verhindert, dass dieselben Ideen mehrfach „neu entdeckt" werden — der Ideenspeicher und die
Versuchs-Doku sind hier das Gedächtnis.

## Beispiel & Anwendung

```text
Problem: Ein Konvergenzbeweis steckt seit Wochen an einer Abschätzung fest.
Routing: Mathematisches Beweisproblem → deep-idea-search automatisch mitnutzen.

A) Schürfen → IDEENSPEICHER.md: u. a. (2) ähnliche Struktur in der Warteschlangen-
   theorie?; (3) Subagent-Allegorie „Sand rieselt durch immer feinere Siebe" →
   Idee: Abschätzung stufenweise statt global; (6) Preprint von 2026 mit neuem
   Lemma, nach _sources/ geladen; (9) blinder Schattenwurf mit Zweitmodell +
   Hoch+Niedrig-Bündel aus deep-idea-search; (10) Wunsch-Werkzeug-Steckbrief für
   das fehlende Übergangs-Lemma → Literatursuche.
B) Filter gegen BEWEISNOTIZ.md: „globale Abschätzung verschärfen" wurde 2× versucht
   und dokumentiert verworfen → raus. Überlebende → IDEENSPEICHER_FILTERED.md.
C) Prime-Wahl: die Sieb-Idee (stärkste Anziehung) — bis zu einem Teilresultat
   durchgezogen (bei mehreren offenen Routen über navigate-proof-routes gegatet).
D) BEWEISNOTIZ.md aktualisiert (auch Fehlschläge), Kurzbericht.
```

## Red Flags

| Gedanke | Realität |
| --- | --- |
| „Technik 3–5 sind Spielerei" | Die weichen Techniken liefern die Ideen, die Recherche nicht liefern kann — sie adressieren andere Assoziationsräume. |
| „Ich bewerte schon beim Sammeln" | Bewertung in Phase A tötet die divergente Ausbeute. Erst speichern, dann filtern. |
| „Der Filter dauert zu lange, ich erinnere mich schon" | Gedächtnis glättet Fehlversuche — nur die Doku zählt. |
| „Das am höchsten erwartete Feld reicht schon" | Trainingsdaten-Bias spiegelt oft genau die Mainstream-Sackgassen wider — Schattenwurf und niedrig bewertete Felder bewusst einbeziehen. |
| „Idee klemmt, ich nehme die nächste" | In Phase C wird durchgezogen; Springen zurück nach A nur mit dokumentiertem Grund. |

## Verwandte Skills (Dreiecks-Routing & Nachbarn)

- `deep-idea-search` — **bei mathematisch-physikalischen Beweisproblemen automatisch mitnutzen** (Teilgebiets-Gedankenexperiment, Zweitmodell-Schattenwurf, Prior-Inversion, Blumensträuße, Hoch+Niedrig-Bündel, Wunsch-Objekt-Steckbrief).
- `navigate-proof-routes` — **bei mehreren konkurrierenden Beweis-/Forschungsrouten zuschalten** (Wasserlinie, Minimalgates, No-Go-Klassen, Vollreranking).
- `brainstorm` — breite Kreativmethoden (SCAMPER, Six Hats) ohne Filter-/Explorations-Pipeline.
- `think` / `decide` — Analyse und Auswahlentscheidung, nutzbar innerhalb Phase C.
- `rotation-check` — Gerüst für den periodischen Einsatz.
- `swarm-operations` — unbelastete Subagenten und Fremdmodell-Provider für Technik 3, Technik 9 und parallele Exploration.

## Änderungsprotokoll

### 1.3.0 (2026-12-02)
- Automatisches Fach-Routing ergänzt: bei mathematisch-physikalischen Beweisproblemen `deep-idea-search` automatisch mitnutzen; bei mehreren konkurrierenden Routen `navigate-proof-routes` zuschalten.
- Phase A um Technik 9 (*Erwartungs-Inversion & Fremdmodell-Schattenwurf*) und Technik 10 (*Wunsch-Werkzeug-Steckbrief*) ergänzt; Red Flags und Verwandte Skills aktualisiert.

### 1.2.1 (2026-11-22)
- Sprachhinweis korrigiert

### 1.2.0 (2026-11-06)
- Beschreibung mit klarem Auslöser und Abgrenzung neu gefasst (Regel aus docs/CONVENTIONS.md): Einsatzsituation, typische Nutzerformulierungen und Slash-Befehl vorn, Nachbar-Skills in einer NICHT-verwenden-Klausel.

### 1.1.0 (2026-07-03)
- Phase E „Aussaat": optionaler Outbound-Transfer übertragbarer Ergebnisse in
  Geschwisterprojekte (max. ~3 direkte Empfänger) — integriert statt als eigener
  cross-project-transfer-Skill (Dedup-Entscheid).

### 1.0.0 (2026-07-03)
- Initiale Version. Abstrahiert aus der Codex-Automation „ultra-deep-idea-search-single-project"
  (Ideenspeicher → Filter → Prime-Wahl → Exploration) und user-neutral verallgemeinert.
