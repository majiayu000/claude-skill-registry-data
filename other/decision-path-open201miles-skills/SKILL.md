---
name: decision-path
version: 1.1.0
type: skill
author: Lukas Geiger + agy
created: 2026-09-13
updated: 2026-11-09
description: "Verwenden, wenn Abhängigkeiten und Reihenfolgen zwischen Entscheidungen visualisiert oder Widersprüche aufgedeckt werden sollen (z. B. 'welche Entscheidungen hängen voneinander ab', 'Abhängigkeitsgraph der Entscheidungen', 'Entscheidungspfad visualisieren', 'Widersprüche zwischen Entscheidungen prüfen', /decision-path). Erzeugt einen kompakten ASCII-Abhängigkeitsgraphen für das Terminal mit Status, Blockern und Kantenbeziehungen. NICHT verwenden zur Erstinventarisierung (dafür decision-briefing), für das abnahmefertige Gesamtkonzept (dafür decision-draw), für kompakte 5-Zeiler-Entscheidungsblöcke (dafür decision-shot) oder für Einzelfall-Erwägungen (dafür decide)."
visibility: public
language: de
standalone: true
anthropic_compatible: true
bach_compatible: false
bach_origin: false
category: utilities
tags: [entscheidung, abhaengigkeiten, ascii-graph, decision-path, visualisierung, routing, widerspruchs-erkennung]
status: active
dependencies:
  tools: []
  services: []
  modules: [decide, decision-briefing, decision-draw, decision-shot, decision-avatar]
provenance:
  origin: "custom"
  decision_ref: "Nutzerauftrag 2026-09-13"
---


<img src="banner.png" width="100%" alt="decision-path banner">

# decision-path — ASCII-Abhängigkeitsgraph offener Entscheidungen

> Entscheidungen fallen nicht im luftleeren Raum. Was isoliert betrachtet
> vernünftig wirkt, blockiert oft Folgearbeiten, erfordert unfertige Vorstufen
> oder hebelt bestehende Schutzverträge aus. decision-path macht Kausalitäten,
> Reihenfolgen und Widersprüche im Terminal transparent sichtbar.

---

## Wann nutzen

- Ein Vorlagenbestand offener Entscheidungen (aus [decision-briefing](../decision-briefing/SKILL.md) Phase 1, einem Session-Kontext oder einer Entscheidungsvorlage) soll strukturiert werden.
- Es muss geklärt werden, welche Entscheidungen sofort frei entscheidbar sind (Wurzelknoten) und welche an Vorbedingungen oder externen Blockern hängen.
- Ein Überblick ist gefragt, welche Empfehlungen miteinander harmonieren und wo sich zwei Beschlüsse logisch oder organisatorisch widersprechen.
- Trigger-Wörter: `/decision-path`, "welche Entscheidungen hängen voneinander ab", "Abhängigkeitsgraph der Entscheidungen", "Entscheidungspfad visualisieren", "Entscheidungsbaum ASCII", "Widersprüche zwischen Entscheidungen", "Kausalitäten prüfen".
- **Nicht** nutzen:
  - Zum erstmaligen Erfassen und Inventarisieren von offenen Fragen — das macht [decision-briefing](../decision-briefing/SKILL.md) Phase 1.
  - Zur Bündelung der empfohlenen Varianten zu einem zusammenhängenden Gesamtbild zur Abnahme — das macht [decision-draw](../decision-draw/SKILL.md).
  - Für kompakte Fünfteiler-Einzelblöcke mit Optionen und Pro/Contra je Option — das macht [decision-shot](../decision-shot/SKILL.md).
  - Zur methodischen Erarbeitung einer einzelnen komplexen Fragestellung (Weighted Scoring, Szenarien) — das macht [decide](../decide/SKILL.md).

---

## Abgrenzung in der Entscheidungs-Familie

| Skill | Aufgabe | Input | Output |
|---|---|---|---|
| `decide` | Erarbeitet **eine einzelne** Entscheidung methodisch | Kriterien, Optionen | Bewertungsmatrix, Einzelentscheidung |
| `decision-briefing` | **Zerlegt viele** offene Entscheidungen in Einzelfragen mit Optionen | Liste offener Punkte | Nummeriertes A/B/C/D-Briefing, Grobmarkierungen, Buchung |
| `decision-path` | **Validiert und visualisiert Kausalitäten und Widersprüche** über viele Entscheidungen | Grobmarkierungen aus Briefing / Register | ASCII-Abhängigkeitsgraph mit 5 Knotenbewertungen und Kantenstatus |
| `decision-draw` | **Bündelt Empfehlungen zu einem Gesamtbild** zur Abnahme als Ganzes | Bündel aus `decision-path` | Konzept, Zusammenspiel (nur empfohlene Variante), Rücktransfer |
| `decision-shot` | Komprimiert **fertige Analysen** auf die Essenz (1 Entscheidung oder enges Bündel) | 1 analysierte Frage oder Gruppe | Fünfteilige Kurzfassung mit Optionen, Pro/Contra und Vollanalyselink |
| `decision-avatar` | Liefert die **Modellierung von Nutzerpräferenzen** | Kontext, bisherige Beschlüsse | Konfidenzbewertung 🟢 / 🟡 / 🔴 |

### Vertrag und Zuständigkeit gegenüber decision-briefing

`decision-briefing` Phase 1 ermittelt beim Einlesen bereits grob Abhängigkeiten und Reihenfolgen (z. B. aus Signalwörtern wie „Danach automatisch:“, Blockern oder Ticket-Bezügen). `decision-path` leitet diese Struktur nicht stillschweigend ein zweites Mal her, sondern setzt direkt auf diesen Grobmarkierungen auf:

1. **decision-briefing liefert die Grobmarkierungen:** Es stellt das rohe Inventar offener Entscheidungen und deren erste Koppelungssignale bereit.
2. **decision-path validiert, bewertet und visualisiert:** Es prüft die Signale gegen den realen Belegstand, trennt gesicherte von vermuteten Kanten, vergibt die fünf Bewertungen je Knoten und deckt Gate-Kollisionen schonungslos auf.
3. **Rückmeldung bei Diskrepanzen:** Findet `decision-path` eine Abhängigkeit, die im Briefing fehlt oder unvollständig erfasst war, übernimmt es sie niemals stillschweigend, sondern meldet sie als Korrektur-Notiz an das Briefing zurück.

---

## Die fünf Bewertungen je Knoten (und Kanten-Belegstatus)

Die fünf Dimensionen `[S E U Z W]` bewerten die **Knoten** (die anstehenden oder gefallenen Entscheidungen im systemischen Kontext). Kanten tragen ihren semantischen Beziehungstyp (z. B. freischaltend, blockierend, voraussetzend) sowie ihren Belegstatus (gesichert vs. vermutet).

Jeder Knoten im Graphen trägt eine kompakte Bewertungszeile mit genau fünf Dimensionen:

```
[S+ E:<Option> U<Richtung><Konfidenz> Z+ W-]
```

1. **sinnvoll (`S`)** — Fachliche und architektonische Tragfähigkeit:
   - `S+`: Lösung ist robust, löst ein reales Problem, vermeidet unnötige Komplexität.
   - `S~`: Teilweise sinnvoll, birgt aber Wartungs- oder Prozessrisiken.
   - `S-`: Scheinlösung, Aktionismus oder bekannter Holzweg (z. B. Filter am falschen Hebel).

2. **empfohlen (`E`)** — Die konkrete, faktenbasierte Handlungsempfehlung:
   - `E:<Option>`: Klare Option (z. B. `E:A`, `E:B`, `E:klaeren`, `E:Schritt1`).
   - `E-`: Keine Empfehlung möglich (etwa bei fehlenden Fakten oder echter Grundsatzfrage).

3. **usertypisch (`U`)** — Übereinstimmung mit Arbeitsweise und Regeln des Nutzers (via `decision-avatar`):
   Kodiert **Richtung** (Passt die Option zur Arbeitsweise?) und **Belegsicherheit / Konfidenz** getrennt:
   - **Richtung (erstes Zeichen nach U):**
     - `+`: Usertypisch — entspricht historisch belegten Entscheidungen, Richtlinien (`CLAUDE.md`, Policies) oder expliziten Nutzerpräferenzen.
     - `~`: Neutral / offen — keine ausgeprägte Präferenzrichtung belegbar.
     - `-`: Untypisch — bricht mit gewohnter Arbeitsweise oder bisherigen Mustern des Nutzers.
   - **Belegsicherheit / Konfidenz (zweites Zeichen):**
     - Im ASCII-Graphen rein ASCII:
       - `!`: Hoch / gesichert (in Prosa: 🟢 belegt).
       - `~`: Mittel / plausibel (in Prosa: 🟡 Wertungsentscheidung, Nutzerabwägung erforderlich).
       - `?`: Niedrig / ungesichert (in Prosa: 🔴 Neuland, Grundsatzfrage). **Eskalieren statt raten!**
   - *Beispiele:* `U+!` (usertypisch und belegt), `U+~` (usertypisch, aber Abwägungssache), `U-!` (belegt untypisch), `U~?` (offen, keine Vorgabe -> Eskalation).

4. **zusammenpassend (`Z`)** — Weiche stilistische und architektonische Passung mit Nachbarn:
   - `Z+`: Passt stilistisch und architektonisch nahtlos zusammen; bildet ein schlüssiges Ganzes ohne Reibung.
   - `Z~`: Leichte stilistische Reibung oder organisatorischer Mehraufwand, aber funktional verträglich.
   - `Z-`: Reibt spürbar im Systemverbund (z. B. Konfigurations-Wildwuchs, unsaubere Kopplung, Paradigmenbruch), verletzt aber noch keine harte Regel.

5. **widersprechend (`W`)** — Harter Widerspruch und Regel-/Gate-Verletzung (**wichtigste Ausgabe — Alarm!**):
   - `W-`: Widerspruchsfrei gegenüber anderen Empfehlungen, verbindlichen Richtlinien und aktiven Schutz-Gates.
   - `W+`: **Harte Kollision / Alarm!** Hebt eine andere Empfehlung auf, verletzt eine verbindliche Policy (`CLAUDE.md`, P-00x) oder missachtet ein aktives Schutz-Gate. Kollidierende Knoten werden immer zwingend im Abschnitt `WIDERSPRUECHE` mit Ursache und Auflösungsweg aufgeführt.

---

## Kanten-Typen und Ableitungsregeln

Abhängigkeiten werden **strikt aus den Quelltexten abgeleitet**, niemals spekulativ erfunden. Kanten tragen ihren Beziehungstyp und ihren Belegstatus:

| Signal im Text | Kanten-Typ | Notation | Bedeutung |
|---|---|---|---|
| „Danach automatisch: …“, „gibt frei“, „ermöglicht“ | Schaltet frei | `+-->` | Zielentscheidung wird erst durch Quellentscheidung ausführbar (belegt) |
| „blockiert“, „verhindert“, „Schutz-Gate greift“ | Blockiert | `=>` | Ziel ist blockiert, solange Quelle nicht gelöst ist |
| „setzt voraus“, „braucht zuvor“, „Vorbedingung“ | Setzt voraus | `-->` | Ziel verlangt chronologisch und logisch den Quellentscheid |
| „Folgeentscheidung“, „Schritt 2 danach“ | Reihenfolge | `-->` | Logischer Folgeschritt nach Vollzug |
| „ist durch Messung widerlegt“, „überholt“, „hinfällig“ | Entwertet | `--X-->` | Quellerkenntnis macht Zielposten obsolet |
| Gleiche D-ID, Ticket-ID oder gleiches System ohne Textbeleg | Vermutet | `?-->` | Plausible Koppelung ohne expliziten Kausalnachweis (unbelegt) |

> **Regel für unbelegte Kanten:**
> Wo kein expliziter Kausalbeleg im Text vorliegt, wird die Kante als vermutet (`?-->`) gekennzeichnet — niemals als gesicherte Tatsache. Wo gar kein Zusammenhang belegt ist, stehen die Knoten unabhängig nebeneinander.

---

## Formatvorgaben für den ASCII-Graphen

1. **Monospace & Terminal-Gerecht:** Maximale Zeilenbreite **100 Spalten**. Keine breiten Tabellen, die im Terminal umbrechen.
2. **Zeichensatz & Reinheit:** Reines ASCII. Innerhalb des Graphen-Codeblocks dürfen keine Emojis (🟢🟡🔴) vorkommen; Konfidenzen werden dort ausschließlich über ASCII-Zeichen (`!`, `~`, `?`) codiert.
3. **Knoten-IDs:** Ausschließlich vorhandene Kürzel (z. B. `DO-A`, `SZ-A`, `JB-A`, `D-001`). Niemals neue Kunst-IDs erfinden! Fehlt ein Kürzel, gilt die Postennummer. Interne Folgeschritte werden als unnummerierte Annotationen `(...)` an der Kante geführt.
4. **Ebenen-Gliederung:**
   - `EBENE 0 - haengt an nichts`: Wurzelknoten, unblockierte Entscheidungen, externe Hebel.
   - `EBENE 1 - haengt an genau einer`: Direkte Folgeentscheidungen.
   - `EBENE 2 - haengt an mehreren / tiefe Kette`: Mehrfach abhängige oder nachgelagerte Knoten.
   - `WIDERSPRUECHE`: Harte Widersprüche, Gate-Kollisionen und inkonsistente Empfehlungen (`W+`).
   - `LEGENDE`: Pflichtbestandteil jedes Graphen. Jedes im Graphen verwendete Strukturzeichen (`|`, `=Option`, `(...)`, Kantenpfeile) muss in der Legende aufgeführt und erklärt werden.
5. **Optionale Mermaid-Projektion:** Darf bei Bedarf als zusätzliches Code-Fence (`mermaid`) angehängt werden, wenn es ohne Mehraufwand abfällt. Der ASCII-Graph bleibt die verbindliche primäre Ausgabe.

---

## Beispiel (erfundener Fall: Relaunch einer Vereinswebsite)

Erfundener Auszug (dasselbe Szenario wie im Beispiel von [decision-draw](../decision-draw/SKILL.md)) mit den Knoten `D-001`, `AB-A`, `JB-A`, `DO-A`, `D-002`, `SZ-A`:

```
====================================================================================================
DECISION-PATH: ABHAENGIGKEITSGRAPH (Beispiel Vereinswebsite-Relaunch)
====================================================================================================

EBENE 0 - haengt an nichts (Wurzelentscheidungen & externe Blocker)
  [D-001] Hosting-Vertrag klaeren                           [S+ E:klaeren U+! Z+ W-]
      |  schaltet frei
      +--> [AB-A] Abteilungsseiten freigeben                [S+ E:A       U+~ Z+ W-]

  [JB-A] Jahresbericht per Admin-Merge (PR #6 & PR #8)      [S+ E:A       U+! Z+ W-]
      |  blockiert durch: [Gate "1 Approving Review" (Self-Approval unmoeglich)]
      --> (Folgeentscheidung: Branchschutz auf 0 oder Zweitkonto anlegen)

  [DO-A] Domain-Weiterleitung umstellen (alt -> neu)        [S+ E:B       U+! Z+ W-]
      +--> [D-002] Umzug im Nachtfenster faehrt             (belegt: nur unter B)

  [SZ-A] Pilot: Zugangsschluessel fuer den Webserver        [S+ E:Schritt1 U+~ Z+ W-]
      --> (Folgeschritte 2-4: Update-Automatisierung nach Schluessel-Bereitstellung)

EBENE 1 - haengt an genau einer Vorbedingung
  [AB-A] Abteilungsseiten freigeben                         [S+ E:A       U+~ Z+ W-]
      |  setzt voraus: [D-001] (Vertrag geklaert, Remote-Pruefungen wieder aktiv)
      |  setzt voraus: [Gate "gruene Remote-Pruefung"]
      --> (Folgeschritt: Sichtbarkeit schalten bleibt reine Nutzerhandlung)

EBENE 2 - haengt an mehreren / tiefe Kette
  [D-002] Umzug im Nachtfenster autonom fahren              [S+ E:B       U+! Z+ W-]
      |  setzt voraus: [DO-A]=B (Weiterleitung gesetzt)
      |  setzt voraus: (Weiterleitung auf der Zweitdomain per Uebergabe-Ticket gesetzt -
      |                  Ticketnummer in der Vorlage nicht genannt)

----------------------------------------------------------------------------------------------------
WIDERSPRUECHE & GATE-KOLLISIONEN
----------------------------------------------------------------------------------------------------
  [AB-A]=B  X  [Gate "gruene Remote-Pruefung"]
               Konflikt: Option B wuerde die Abteilungsseiten rein auf lokaler Testbasis freigeben,
               obwohl zwei Vertraege ausdruecklich gruene Remote-Pruefung fordern.
               Aufloesung: Empfehlung A erzwingt erst [D-001] (Vertrag), heilt Kollision.

  [JB-A]=StatusQuo  X  [Gate "1 Approving Review" (Self-Approval unmoeglich)]
               Konflikt: master verlangt 1 Review, einziges Repo-Konto ist der Vorstand.
               Aufloesung: Empfehlung A (Admin-Merge) bricht Blockade legitim auf.

----------------------------------------------------------------------------------------------------
LEGENDE & BEWERTUNGSSCHLUESSEL
----------------------------------------------------------------------------------------------------
  Kanten & Struktur:
    +-->   schaltet frei (Kausalitaet im Quelltext belegt)
    =>     blockiert / verhindert (Gate oder externer Blocker)
    -->    setzt voraus / Reihenfolge (Vorbedingung oder Folgeschritt)
    ?-->   vermutete Abhaengigkeit (Koppelung plausibel, aber unbelegt)
    --X--> entwertet / ueberholt (macht Zielposten obsolet)
    X      Widerspruch / Kollision (Gate- oder Regelverletzung)
    |      vertikaler Verbindungsstrang / Attribut-Zuordnung
    [ID]   Entscheidungsknoten (Kuerzel oder Postennummer aus Vorlage)
    [Gate]  externes Gate / Regel / Vertrag - KEIN Entscheidungsknoten
    =Opt   spezifische Option eines Knotens (z. B. [AB-A]=B)
    (...)  unnummerierte Kanten-Annotation / Folgeschritt (keine neue ID)

  Knoten-Status [S E U Z W]:
    S: Sinnvoll      (+ tragfaehig / ~ mit Vorbehalt / - ungeeignet)
    E: Empfohlen     (A, B, C, klaeren, Schritt1, - keine Empfehlung)
    U: Usertypisch   (Richtung: + typisch / ~ neutral / - untypisch;
                      Konfidenz: ! gesichert / ~ Abwaegung / ? Eskalation)
                      [! = belegt (Prosa gruen), ~ = Nutzerabwaegung (Prosa gelb),
                       ? = ungesichert / Eskalation (Prosa rot)]
    Z: Zusammenpass. (+ harmoniert stilistisch / ~ Reibung / - Architektur-Bruch)
    W: Widerspruch   (- widerspruchsfrei / + harte Kollision mit Gate oder Regel)
====================================================================================================
```

---

## Was decision-path NICHT tut

1. **Keine Entscheidungen fällen:** Der Skill liefert eine transparente Kartierung der Lage. Die Entscheidungsgewalt verbleibt beim Nutzer.
2. **Keine Optionen erarbeiten:** Der Skill diskutiert keine neuen Varianten oder Kriterienkataloge; das ist die Aufgabe von [decide](../decide/SKILL.md) oder [decision-briefing](../decision-briefing/SKILL.md).
3. **Kein Rückschreiben ins Register:** Der Graph modifiziert keine Register- oder Ticketdateien. Das Rückschreiben nach erfolgter Entscheidung erfolgt durch [decision-briefing](../decision-briefing/SKILL.md) Phase 4 oder über die Rücktransfer-Mechanik von [decision-draw](../decision-draw/SKILL.md).
4. **Keine unverständlichen Kryptokürzel im Fließtext an den Nutzer:** Werden die Ergebnisse des Graphen dem Nutzer erläutert, gilt die verbindliche Stilregel: 2–4 Sätze Alltagssprache in Ich-Form (Lage, „Ich mache …“, Rückfall). Knotenbeschriftungen nutzen lesbare Kurztitel. Technische Kennungen und Ticketnummern wandern in eine Anhangstabelle.

---

## Session-Provenienz

Wird der Abhängigkeitsgraph als dauerhaftes Analyse-Artefakt gespeichert, endet das Dokument mit:

`session: <session-id> | <agent>@<host> | YYYY-MM-DD`

- Quellenpriorität: Explizite Laufzeit-/CLI-Angabe, danach autoritative Provider-Umgebung oder Hook, sonst `unbekannt`.
- Subagenten erben die Session-ID der Elternsession.
- Routine-Chat und temporäre Terminal-Ausgaben erhalten keinen Stempel.

---

## Changelog

### 1.1.0 (2026-09-18)
- Stilregel für verständliche Entscheidungstexte verankert (Nutzeranweisung 2026-09-13):
  - Erläuterungen an den Nutzer in natürlicher Ich-Form ohne Nummernflut.
  - Lesbare Kurztitel für Knoten im Terminal-Graph.
  - Technische Zuordnung (Ticket-/D-Nummern) in Anhangstabelle ausgelagert.

### 1.0.0 (2026-09-13)
- Erstfassung auf Basis eines Nutzerauftrags.
- Fünfteiliger Bewertungsschlüssel je Knoten (sinnvoll, empfohlen, usertypisch mit getrennter Richtung und Konfidenz via `decision-avatar`, zusammenpassend, widersprechend); Kanten tragen Beziehungstyp und Belegstatus.
- Verbindlicher Vertrag mit `decision-briefing`: Briefing liefert Grobmarkierungen, decision-path validiert und visualisiert; Rückmeldung bei Diskrepanzen.
- Scharfe Abgrenzung zu `decision-shot` über Ausgabeformat (kompakte Fünfteiler mit Optionen und Pro/Contra).
- Korrektur der Kausalstruktur: CL-A am Approval-Gate statt Billing; Beseitigung erfundener IDs zugunsten unnummerierter Kantenannotationen.
- Konsistente ASCII-Spezifikation (max. 100 Spalten) mit einheitlicher Kantennotation `--X-->`, vollständiger Strukturlegende und emoji-freiem Graphencode.
