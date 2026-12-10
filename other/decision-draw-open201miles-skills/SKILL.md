---
name: decision-draw
version: 1.6.0
type: skill
author: Lukas Geiger + agy
created: 2026-09-13
updated: 2026-11-27
description: "Verwenden, wenn mehrere gebündelte offene Entscheidungen auf einmal zur Abnahme vorgelegt werden sollen, etwa bei \"decision draw\", /decision-draw, \"gib mir alle Entscheidungen in der empfohlenen Form\", \"wie sieht das Ganze aus wenn wir allem zustimmen\", \"zeichne mir das Gesamtbild\". Standard ist die Kurzfassung -- jede Entscheidung in ein bis zwei Sätzen so ausgeschrieben, wie sie nach der Empfehlung lautet, danach Gesamtabnahme (\"Passt so\") oder Korrektur per Nummer. Korrekturen werden in Einzelentscheidungen übersetzt und über decision-briefing Phase 4 gebucht. Das ausführliche Gesamtbild (Konzept, Zusammenspiel, Umsetzung, Anhang) nur auf ausdrücklichen Wunsch. NICHT nutzen, wenn Alternativen pro Einzelpunkt diskutiert werden sollen -- das macht decision-briefing; NICHT für den Abhängigkeitsgraphen -- das macht decision-path; NICHT für strukturierte Einzelblöcke mit Optionen und Pro/Contra (auch bei eng zusammengehörigen Gruppen) -- das macht decision-shot; NICHT zur Herleitung einer einzelnen Entscheidung -- das macht decide."
visibility: public
language: de
standalone: true
anthropic_compatible: true
bach_compatible: false
bach_origin: false
category: utilities
tags: [entscheidung, kurzfassung, konzeptbild, gesamtabnahme, buendelung, zusammenspiel, ruecktransfer, workflow]
status: active
dependencies:
  tools: []
  services: []
  modules: [decide, decision-briefing, decision-path, decision-shot, decision-avatar]
provenance:
  origin: "custom"
  decision_ref: "Nutzerauftrag 2026-09-13"
---

<img src="banner.png" width="100%" alt="decision-draw banner">

# decision-draw — Gesamtbild und Abnahme gebündelter Entscheidungen

## Optionales natives Entscheidungsfenster

Der Skill enthält einen eigenständigen dateibasierten Tk/ttk-Viewer:
`python scripts/decision_viewer.py open /absolut/draw.json`.
[Format, Beispiel, Absenden, Undo und Consumer-Vertrag](references/viewer.md)
vor dem Erzeugen oder Rücktransfer einer GUI-Entscheidung lesen.
Vorwahl ist nur Entwurf. Ausschließlich der ausdrückliche Absenden-Klick bestätigt
die gesamte sichtbare Auswahl samt Kommentaren; gewöhnliche Teilkorrekturen
behalten die unten beschriebene Isolierung unberührter Posten.
Vor jeder externen Buchung muss der Consumer den Dateistand atomar beanspruchen;
der einzige Registerweg bleibt `decision-briefing` Phase 4.

> **Status:** Der Tk-Viewer ist nativ **nicht abgenommen**: Der Tk-Pfad wurde nie ausgeführt, die Tests laufen headless mit Attrappen. Der Nutzerin oder dem Nutzer ihn nur nach deren ausdrücklicher Zustimmung öffnen; bis dahin das HTML-Formular verwenden (Abschnitt „Entscheidungsvorlage als Formular“).

> Wenn fünf oder zehn Entscheidungen anstehen, verliert man im Klein-Klein der
> Optionen leicht den Überblick. decision-draw zeigt nicht die Alternativen,
> sondern schreibt jede Entscheidung kurz so aus, wie sie nach der Empfehlung
> lautet. Der Nutzer nimmt die Liste als Ganzes ab oder korrigiert gezielt. Das
> ausführliche Gesamtbild, wie die Systeme danach zusammenarbeiten, gibt es auf
> ausdrücklichen Wunsch.

---

## Standard: Kurzfassung

> **Nutzeranweisung (2026-11-14):**
> *„ich möchte einen kurzen decision draw [...] Für mich heisst das: Gib mir alle Entscheidungen in der empfohlenen Form ausgeschrieben“*

Ohne ausdrücklichen Wunsch nach der ausführlichen Fassung besteht ein `decision-draw` nur aus drei Teilen:

1. **Einleitungszeile:** ein Satz, worum es geht.
2. **Nummerierte Liste aller Entscheidungen:** je Posten **Klartext-Titel:** und ein bis zwei Sätze, die die Entscheidung so ausschreiben, wie sie nach der Empfehlung lautet. Ergebnisform im Indikativ („Das Prüfwerkzeug wird auf den veröffentlichten Stand gebracht“), kein Lagebericht und keine Ich-Erzählung. Einen Rückfall nur als Halbsatz, wenn die Empfehlung ihn enthält („…; sonst …“).
3. **Abnahmezeile:** „**Passt so** bucht alle; sonst Nummer und Korrektur, die übrigen Posten bleiben offen.“

Nicht in die Kurzfassung gehören Konzept, Zusammenspiel, Umsetzungsstränge, Grenzen-Abschnitt, Erklärungen zum Rücktransfer und die Anhangstabelle. Abhängigkeiten erscheinen nur, wenn sie eine Entscheidung ändern, dann als Halbsatz im betroffenen Posten. Die Stilregel unten gilt unverändert: keine Kürzel, Ticketnummern, Pfade, Hashes oder Messwerte im sichtbaren Text.

Die technische Zuordnung (Kürzel, Quelle, unterstellte Variante) bleibt im Hintergrund und wird erst bei der Buchung über `decision-briefing` Phase 4 gebraucht. Wird die Kurzfassung als Datei abgelegt, steht sie als eingeklappter Anhang (`<details>`) am Ende. Die Rücktransfer-Regeln (keine Mitbuchung bei Teilkorrekturen, Pflicht-Tabelle bei Korrekturen, Schreibweg nur über Phase 4) gelten für beide Fassungen.

Beispiel (erfundener Fall: Relaunch einer Vereinswebsite, als Kurzfassung):

```markdown
Fünf offene Entscheidungen zum Relaunch der Vereinswebsite, jeweils in der empfohlenen Form:

1. **Eigene Domain für die Vereinsseite:** Die Seite zieht von der kostenlosen Unteradresse auf eine eigene Domain; die alte Adresse leitet dauerhaft weiter und bleibt bei einem Ausfall der neuen vorerst parallel erreichbar.
2. **Sichere Zugangsschlüssel für den Webserver:** Der Webserver zieht Updates mit einem nur lesenden Schlüssel; laufende Dauerdienste werden nicht neu gestartet, sondern melden den Update-Bedarf.
3. **Einheitliches Seitenlayout:** Alle Unterseiten nutzen dieselben Farben und Schriften; bei den Bildern behalten die Abteilungen Spielraum.
4. **Feste Zeitzone im Terminkalender:** Veranstaltungszeiten rechnen überall mit einer fest eingestellten Zeitzone statt mit der des Besuchergeräts.
5. **Öffentlicher Jahresbericht:** Der Jahresbericht wird auf der Seite als öffentlich geführt, damit der Linkcheck des Newsletters ohne Warnung durchläuft.

**Passt so** bucht alle fünf; sonst Nummer und Korrektur, die übrigen bleiben offen.
```

---

## Entscheidungsvorlage als Formular (Bauanleitung)

Damit die Nutzerin oder der Nutzer ein Entscheidungsdokument im Dokument selbst anklickt (Massenabnahme, Anmerkung je Posten, Speichern und Abschicken, maschinenlesbare Antwortdatei `ticket-master.decision-answers.v1`), erzeugt `scripts/formular/build_form.py` aus einer kleinen Daten-JSON (`form.schema.json`, Beispiel `example_form.json`) **ein selbstenthaltenes HTML-Formular**. Das Formular wird nicht jedes Mal neu gebaut: Daten schreiben, `build_form.py` aufrufen. Je Posten kurzer Kontext (250 Zeichen), je Option ein Satz Wirkung, Empfehlung mit einem Grund und die Pflichtfelder Kosten/Aufwand, Risiko/rückgängig, Frist, Folge bei „Nein“; Längeres nur aufklappbar; die Wahl „Rückfrage / mehr Info nötig“ gibt es je Posten. Je nach Entscheidungsart stehen drei Bild-Modi (`bilder_modus`) zur Verfügung: `serie` (Standard, 1–12 Bilder), `polaroid` (2–12 Karten mit Buchstaben A, B, C... passend zu den Optionen für Variantenvergleiche, wählbar per Klick oder Tastendruck) und `swipe` (1–60 Bilder nacheinander wie ein Stapel mit Ja/Nein/Rückfrage und Bestätigung der Gesamtzusammenfassung für Massenprüfungen). Die Avatar-Vorhersage wird erst nach getroffener Wahl sichtbar, um nicht als Anker zu wirken. Die vollständige Anleitung mit den zwei Wegen (A: HTML-Formular, B: Tk-Fenster mit `draw.json`), dem Antwortschema und den Stellen, die für ein neues Dokument anzupassen sind: [references/formular.md](references/formular.md). Derselbe Weg gilt für [decision-briefing](../decision-briefing/SKILL.md). **Öffnen und Speichern:** Das Formular nie direkt als Datei oder per `Invoke-Item` öffnen (dann erscheint beim Speichern ein Ordnerdialog), sondern `python <skill>/scripts/formular/serve_form.py <formular.html> [--out-dir <Zielordner>]` als Hintergrundprozess starten. Der lokale Dienst (nur 127.0.0.1) öffnet das Formular im normalen Edge, schreibt beim Klick auf „Speichern und abschicken“ die Antwortdatei (`<dokument_id>.antwort.json`) und die beantwortete Kopie (`<dokument_id>_BEANTWORTET.html`) ohne Dialog in den Zielordner (Standard: Ordner des Formulars; `--out-dir` setzen, wenn das Dokument einen `zielordner` nennt) und beendet sich selbst. Der Zielordner steht nach dem Speichern im Formular; nenne ihn der Nutzerin oder dem Nutzer. Ohne Python öffnet sich das Formular als Datei und speichert über Download-Links, Text und zuletzt den Ordnerdialog (Regel 9).

Pflichtregeln aus dem Vorfall vom 2026-11-07 (Begründungen in der Anleitung):

1. Nichts vorausgewählt (oder ausdrücklich als vorausgewählt gekennzeichnet).
2. Gesamtabnahme nur nach ausdrücklichem „Ja“ im Dokument-Dialog; bei der Wiederherstellung eines Zwischenstands nie übernehmen.
3. Sensible Posten (rot, Geld, Löschung, Außenwirkung, Lizenz) vor dem Speichern auflisten.
4. UI-Tests nur headless, nie über sichtbare Browser oder die Playwright-MCP-Werkzeuge (ein sichtbarer Testbrowser hat das Formular einmal selbst ausgefüllt).
5. Zustellung erst nach unabhängiger Prüfung durch eine andere Instanz.
6. Buchung nur über `decision-briefing` Phase 4; der Vergleich mit einer versiegelten Avatar-Prognose ist optional.
7. Speichern hängt nie von einem Dialog ab (Regel 9 der Anleitung): Download-Links, Text zum Kopieren und „Zwischenstand sichern“ stehen schon vor dem Ordnerdialog bereit und bleiben nach jedem Abbruch oder Fehler stehen; „gespeichert“ erst nach vollständigem Schreiben.
8. Kurz und entscheidungsrelevant (Postenvorlage mit Grenzen und Pflichtfeldern, Längeres nur aufklappbar); die Wahl „Rückfrage / mehr Info nötig“ ist nie eine Zustimmung und blockiert die Gesamtabnahme.

---

## Wann nutzen

- Mehrere zusammenhängende Entscheidungen (aus [decision-briefing](../decision-briefing/SKILL.md) oder einer Entscheidungsvorlage) sollen nicht als zäher Einzelfragen-Katalog abgearbeitet werden.
- Der Nutzer möchte vor dem Beschluss sehen, wie die Komponenten nach der Umsetzung im Alltag tatsächlich zusammenwirken (dann die ausführliche Fassung).
- Aus dem Abhängigkeitsgraphen ([decision-path](../decision-path/SKILL.md)) wurde ein Bündel eng gekoppelter Entscheidungen identifiziert, das als funktionale Einheit abgenommen werden kann.
- Trigger-Wörter: `/decision-draw`, "gib mir alle Entscheidungen in der empfohlenen Form", "wie sieht das Ganze aus wenn wir allem zustimmen", "zeichne mir das Gesamtbild", "Gesamtkonzept der Entscheidungen", "decision draw", "wie greifen die Systeme danach zusammen", "Bild zur Gesamtabnahme".
- **Nicht** nutzen:
  - Wenn der Nutzer einzelne Optionen je Frage abwägen und per Buchstabe (A/B/C) wählen will — das macht [decision-briefing](../decision-briefing/SKILL.md).
  - Zur reinen Kausal- und Blockaden-Analyse im Terminal — das macht [decision-path](../decision-path/SKILL.md).
  - Zur isolierten Optionen-Abwägung in 5-teiligen Einzelblöcken (Kontext, Pro/Contra je Option, Empfehlung) für Einzelfragen oder eng zusammengehörige Gruppen — das macht [decision-shot](../decision-shot/SKILL.md).
  - Zur methodischen Erarbeitung einer einzelnen offenen Grundsatzfrage — das macht [decide](../decide/SKILL.md).

---

## Abgrenzung in der Entscheidungs-Familie

| Skill | UX & Fokus | Haltung zu Optionen | Abnahmeform |
|---|---|---|---|
| `decision-briefing` | **Zerlegt** in Einzelfragen | Zeigt alle Optionen A/B/C/D | Buchstabencodes (`1A 2C 3B`) |
| `decision-path` | **Strukturiert** Kausalitäten | Bewertet Optionen im Graphen | Diagnose im Terminal (ASCII) |
| `decision-draw` | **Kurzliste aller Entscheidungen** in empfohlener Form (Standard); zusammenhängendes Zielbild nur auf Wunsch | Beschreibt **nur die empfohlene Variante** (Alternativen verlinkt oder auf Nachfrage) | „Passt so“ oder Korrektur per Nummer/Titel |
| `decision-shot` | **Strukturierte Einzelblöcke** (für Einzelfragen oder enge Gruppen) | Zeigt Optionen mit 2–4 Pro/Contra-Punkten | Executive Decision / Einzelabnahme |
| `decide` | **Erarbeitet** Einzelfall | Bewertungsmatrix (Kriterien) | Analytische Empfehlung |

> **Zentrale Regel:**
> `decision-draw` beschreibt **ausschließlich die empfohlene Variante**. Die verworfenen Alternativen sind nicht verschwunden — sie sind in [decision-briefing](../decision-briefing/SKILL.md), [decision-shot](../decision-shot/SKILL.md) oder den verlinkten Tickets dokumentiert und werden im Header verlinkt. Ein Draw ohne diesen Verweis würde dem Nutzer die Wahl nehmen, statt sie ihm zu erleichtern. In der Kurzfassung genügt es, die Alternativen auf Nachfrage je Posten nachzureichen.

---

## Verbindliche Stilregel: Nutzertexte ohne Kürzel und Nummern

> **Kanonische Nutzeranweisung (Feedback 2026-09-13):**
> *„Die decision draws sind mir zu technisch, das muss ohne Nummer sein, die kennst du im Hintergrund oder nutzt du zur Texterstellung [...].“*

1. **Keine technischen Kürzel im sichtbaren Nutzertext:**
   Im sichtbaren Fließtext für den Menschen (Bündel, Konzept, Zusammenspiel, Umsetzung, Abfrage) stehen **keine** internen Kürzel (wie `DO-A`, `SZ-A`, `LA-A`), keine Ticketnummern (`T-2026...`), keine D-Nummern (`D-2026...`), keine relativen Pfade, Git-Hashes oder Messwerte.
2. **Ausführliche Fassung: je Posten 2–4 Sätze Alltagssprache in Ich-Form** (in der Kurzfassung ein bis zwei Sätze in Ergebnisform, siehe oben):
   Jeder Posten des Bündels wird nach dem Dreiklang formuliert:
   - *Lage:* Was ist die aktuelle Ausgangssituation?
   - *„Ich mache …“:* Was plane ich konkret / was ist meine Handlungsempfehlung?
   - *Rückfall:* Was passiert, wenn das scheitert oder was entscheidet der Nutzer danach?
   *(Beispiel: „Hermes unterstützt bei Tasks nur Englisch. Ich melde das bei Hermes als Issue und für uns bauen wir einen Workaround. Es liegen im Moment nicht nutzbare Altsessions vor. Ich versuche die wieder nutzbar zu machen. Wenn das nicht klappt, gebe ich dir eine zufällige Stichprobe aus 10 Sessions und fasse diese zusammen — so kannst du entscheiden, ob eine Rettung sinnvoll ist.“)*
3. **Klartext-Titel zur Orientierung:**
   Jeder Posten trägt einen verständlichen deutschen Titel (z. B. *„Eigene Domain für die Vereinsseite“*, *„Sichere Zugangsschlüssel für den Webserver“*). Der Nutzer interagiert über diesen Titel oder gibt eine Gesamtabnahme.
4. **Technische Zuordnung ausschließlich im Anhang:**
   Die Übersetzung zwischen Klartext-Titel, internem Kürzel, Ticket-ID und Register-Zustand erfolgt **ausschließlich in einer abschließenden Anhangstabelle** am Ende des Dokuments. Dort — und nur dort — greifen die automatisierten Parser und Register-Rückschreiber. In der Kurzfassung bleibt die Zuordnung im Hintergrund (bei Ablage als Datei eingeklappt am Ende).

---

## Ausführliche Fassung (acht Teile, nur auf Wunsch)

Verlangt der Nutzer ausdrücklich das ausführliche Gesamtbild („ausführlich“, „mit Zusammenspiel“, „Langfassung“), folgt der Draw dieser Struktur:

### 1. Bündel und Umfang (im Klartext)
Übersicht der gebündelten Posten in Alltagssprache (Ich-Form, 2–4 Sätze je Punkt, keine IDs/Kürzel im Text).

### 2. Konzept
Der angestrebte Zielzustand als zusammenhängender Fließtext in Prosa:
- Was für eine Systemlandschaft oder welcher Workflow entsteht, wenn alle Empfehlungen genau so umgesetzt werden?
- Keine Optionen-Gegenüberstellung, kein Konjunktiv-Nebeneinander („man könnte auch“).
- Klarer, präziser Indikativ: So arbeitet das System im Zielzustand.

### 3. Zusammenspiel
Das funktionale Herzstück des Skills:
- Wie greifen die entschiedenen Teile **nach** der Umsetzung real ineinander?
- Darstellung bevorzugt entlang eines konkreten End-to-End-Ablaufs statt einer bloßen Komponentenliste.
- Macht Datenflüsse, Schnittstellen und Zuständigkeiten greifbar.

### 4. Umsetzung
Die konkrete Realisierungsreihenfolge:
- Was passiert real in der Praxis?
- Übernimmt Kanten- und Abhängigkeitslogik direkt aus [decision-path](../decision-path/SKILL.md).
- Unabhängige Arbeitsstränge werden ehrlich als parallel dargestellt (keine künstlichen Kausalketten erfinden; ein Bündel darf aus mehreren parallelen Strängen bestehen). Reihenfolgen werden nur dort behauptet, wo belegte Abhängigkeiten oder Fristen existieren.
- Benennt Gates, Migrationsschritte und Checks.

### 5. Was dieses Bild nicht abdeckt
Schutz vor Scheinvollständigkeit:
- Welche Randfragen, offenen Punkte oder 🔴-Konfidenzen bleiben bewusst ausgeklammert?
- Wo liegen die Schnittstellengrenzen zu Nachbarsystemen?
- Ein Bild, das seine Ränder verschweigt, erzeugt falsche Sicherheit.

### 6. Abnahme
Die Interaktion mit dem Nutzer:
- Der Nutzer prüft das Bild als Ganzes.
- Antwortmöglichkeit 1: **Ausdrückliche Gesamtabnahme** („Passt so“, „Abnahme“, „So umsetzen“). Nur hierbei werden alle Posten des Bündels als entschieden verbucht.
- Antwortmöglichkeit 2: **Korrektur über Klartext-Titel oder in Alltagssprache** („Beim Webserver lieber kein Auto-Restart“, „Den Terminkalender erst mal vertagen“). Führt zur Zerlegung in Einzelentscheidungen; alle unkorrigierten Posten bleiben offen.

### 7. Rücktransfer
Die systematische Übersetzung von Nutzerkorrekturen in Einzelbeschlüsse:
- **Keine automatische Mitbuchung:** Nur bei ausdrücklicher Gesamtabnahme werden die unveränderten Posten gebucht. Eine Teilkorrektur ist **keine** Gesamtabnahme!
- **Isolierung bei Korrekturen:** Kommt eine Korrektur, wird sie in Einzelentscheidungen zerlegt; alle übrigen Posten des Bündels bleiben strikt **offen** (im Quellregister / der Vorlage), bis der Nutzer das bereinigte Bild als Ganzes annimmt oder die verbliebenen Posten einzeln bestätigt.
- **Pflicht-Tabelle des Rücktransfers:** Jede Korrektur-Rückmeldung erzeugt zwingend eine strukturierte Auswertungstabelle mit vier Spalten (Originalkorrektur, Betroffene Kürzel, Domino-Status, Offene Mehrdeutigkeiten).
- **Ausschließlicher Schreibweg über Phase 4:** `decision-draw` besitzt **keinen** eigenen Schreibweg ins Register. Die Verbuchung erfolgt **ausschließlich** über das standardisierte Verfahren aus [decision-briefing](../decision-briefing/SKILL.md) Phase 4.

### 8. Anhang: Technische Referenztabelle (nur für Buchung & Audit)
Kompakte Tabelle am Dokumentenende mit:
`| Klartext-Titel | Internes Kürzel / ID | Ticket-Referenz | Unterstellte Empfehlung | Konfidenz | Link / Details |`

---

## Beispiel ausführliche Fassung (erfundener Fall: Relaunch einer Vereinswebsite)

```markdown
# DECISION-DRAW: Relaunch der Vereinswebsite & Betriebsintegrität

## 1. Bündel und Umfang

- **Eigene Domain für die Vereinsseite:** Die Seite läuft bisher unter einer kostenlosen Unteradresse, die bei einem Anbieterwechsel verloren ginge. Ich registriere eine eigene Domain und richte für die alte Adresse eine dauerhafte Weiterleitung ein. Scheitert der Umzug, bleibt die alte Adresse vorerst parallel erreichbar.
- **Sichere Zugangsschlüssel für den Webserver:** Auf dem Webserver laufen Dauerprozesse, die bei harten Updates unsauber abbrechen können. Ich richte einen lesenden Schlüssel und ein Meldeskript ein, das Aktualisierungen anzeigt, ohne laufende Dienste abzuschießen. Sollte ein Dienst dennoch hängen, meldet der Watcher das direkt an die Betriebsübersicht.
- **Einheitliches Seitenlayout:** Die Unterseiten nutzen teilweise unterschiedliche Farben und Schriften. Ich gleiche sie über eine gemeinsame Vorlage an, lasse den Abteilungen aber ausreichend Spielraum bei den Bildern.
- **Feste Zeitzone im Terminkalender:** Veranstaltungszeiten hängen bisher vom Gerät des Besuchers ab. Ich verankere eine feste Zeitzone in den Seiteneinstellungen, damit Zeiten überall auf die Minute übereinstimmen.
- **Öffentlicher Jahresbericht:** Der Jahresbericht ist auf der Seite noch als intern markiert und löst Warnungen im Linkcheck aus. Ich korrigiere die Sichtbarkeit auf öffentlich, damit der Newsletter-Versand ohne Fehler durchläuft.

---

## 2. Konzept

Wir etablieren eine saubere, entkoppelte Vereinsseite, bei der der Domainumzug als
eigenständiger Arbeitsschritt `domainumzug` geführt wird. Weiterleitungen und Zertifikate
liegen strukturiert in einer SQLite-Datenbank, während Umzugsentscheidungen zweistufig
fallen: Der Kalender ermittelt die freien Zeitfenster, die Regelprüfung wählt darin
das passende Fenster für die Umstellung.

Auf dem Webserver laufen die Dauerdienste geschützt und stabil über einen read-only
Schlüssel; Updates ziehen automatisch ein, benachrichtigen den Betreuer bei laufenden
Diensten aber sanft, statt Hintergrundprozesse hart abzuschießen. Das Layout darf dort
bewusst abteilungsspezifisch abweichen, während seitenweite Einstellungen (wie die
Zeitzone im Terminkalender nach dem bewährten Kalender-Muster) deterministisch fest
verdrahtet sind. Der Jahresbericht bleibt der öffentliche Rechenschaftsbaustein und
behält seinen festen Platz auf der Seite.

---

## 3. Zusammenspiel

Die fünf Posten bilden keine serielle Kausalkette, sondern stellen modular entkoppelte Bausteine des täglichen Seitenbetriebs dar, die im Gesamtsystem parallel ineinandergreifen:

- **Adresse & Umzug (`DO-A`):** Der Schritt `domainumzug` entkoppelt die Adresse vom Anbieter. Trifft ein Besucher auf die alte Adresse, ermittelt die Weiterleitung das Ziel und die Regelprüfung wählt die passende Zielseite.
- **Layout & Server-Zugang (`LA-A`, `SZ-A`):** Während alle Unterseiten konsistente Vorlagen nutzen (`LA-A`; abteilungsabhängige Bilder bleiben transparent), betreibt der Webserver seine persistenten Hintergrundprozesse unter validierten Einstellungen. Bei Aktualisierungen zieht der Server den Code via Read-only-Schlüssel (`SZ-A`); der Seiten-Server startet neu, während langlebige Dauerdienste den Update-Bedarf sanft an die Betriebsübersicht melden.
- **Kalender-Persistenz & Termine (`ZZ-A`):** Der Terminkalender schreibt Veranstaltungszeiten gegen eine seitenweite `settings`-Tabelle nach Kalender-Muster. Zeitrechnungen und Erinnerungen operieren über alle Besucherprofile hinweg deterministisch auf derselben IANA-Zeitzone.
- **Öffentlicher Auftritt (`JB-A`):** Der nächtliche Seiten-Builder validiert den Zustand der Inhalte. Der Jahresbericht wird mit korrigierter `public`-Deklaration fehlerfrei publiziert, ohne Warnungen im Linkcheck auszulösen.

---

## 4. Umsetzung

Da die Vorlage für diese fünf Posten im Abhängigkeitsgraphen ([decision-path](../decision-path/SKILL.md)) keine serielle Kette vorgibt, erfolgt die Umsetzung ehrlich in vier voneinander unabhängigen, parallelen Arbeitssträngen (Ausweg a: parallele Stränge statt erfundener Kausalität). Eine sequenzielle Reihenfolge gilt nur dort, wo externe Fristen oder interne Schritte belegt sind:

- **Strang A (Termingebunden — Frist: vor dem nächsten Newsletter-Versand):**
  1. Jahresbericht-Metadaten auf `public` nachziehen (`JB-A`); Entwurfs-PR #2 verwerfen. Duldet wegen des nächtlichen Builder-Laufs keinen Aufschub, ist technisch jedoch von allen anderen Strängen unabhängig.
- **Strang B (Layout & Server-Zugang — parallel ausführbar):**
  1. B1: Vorlagen-Sollwerte in `<VORLAGEN_DIR>` festschreiben (`LA-A`), Bildqualität `hoch` für alle Abteilungen synchronisieren.
  2. B2 (unabhängig von B1): Read-only-Schlüssel auf dem Webserver hinterlegen und Pull-and-Report-Skript einrichten (`SZ-A`).
- **Strang C (Kalender-Datenbank — parallel ausführbar):**
  1. Migration der seitenweiten `settings`-Tabelle im Terminkalender nach Kalender-Vorbild implementieren (`ZZ-A`), um die saubere Basis für den nachgelagerten Newsletter-Bau zu schaffen.
- **Strang D (Domainumzug — interner Mehrstufenplan):**
  1. D1: SQLite-Schema für Weiterleitungen und Zertifikate im Schritt `domainumzug` anlegen (`DO-A` E1).
  2. D2: Weiterleitungs-Katalog als Skript ausgründen (`DO-A` E3) und die Regelprüfung für die Zielwahl anbinden (`DO-A` E2).
  3. D3: Domainumzug final umschalten und anbinden (`DO-A` E5, E6).

---

## 5. Was dieses Bild nicht abdeckt

- **Doppelte Hallenbuchung:** Der Fehler bei doppelt vergebenen Hallenzeiten läuft
  in einem separaten Hotfix-Ticket und ist nicht Teil dieser Freigabe.
- **Besucherstatistik:** Die Auswertungsansicht (`DO-A` E4) wird bewusst noch nicht gebaut,
  solange die neue Domain keine Zugriffe meldet.
- **Sichtbarkeitsschaltung nach außen:** Reine Bereitstellung von Seiten schaltet keine
  neuen Bereiche öffentlich; die finale Freigabe bleibt dem Nutzer vorbehalten.

---

## 6. Abnahme

Du kannst diesen Relaunch als Ganzes abnehmen oder in Alltagssprache korrigieren:

- **Ausdrückliche Gesamtabnahme:** „Passt so, genau so umsetzen.“ (Nur dies führt zur Verbuchung aller Posten).
- **Korrektur-Beispiele:**
  - *„Keine Sonderwege auf dem Webserver: SZ-A braucht volles Schreibrecht (A2) für direkte Updates, und LA-A soll alle Vorlagen strikt an die Hauptseite angleichen (Gruppe 1=A, 2=A).“* (Mehrfachtreffer)
  - *„DO-A E5 lieber Umschaltung nennen statt Domainumzug.“*
  - *„ZZ-A erst mal vertagen, der Newsletter hat noch Zeit.“*

---

## 7. Rücktransfer

Wird das Gesamtbild abgenommen oder korrigiert, übersetzt der Skill die Rückmeldung:

### Fall A: Ausdrückliche Gesamtabnahme
Nimmt der Nutzer das Gesamtbild ausdrücklich als Ganzes ab (z. B. *„Passt so, genau so umsetzen“*):
- Alle fünf Posten (`DO-A: 1A/2A/3A/4B/5A/6A`, `SZ-A: A1`, `LA-A: 1C/2B/3B`, `ZZ-A: A`, `JB-A: A`) werden als GETROFFEN an [decision-briefing](../decision-briefing/SKILL.md) Phase 4 übergeben.
- Phase 4 übernimmt die Eintragung ins Register `DECIDED-AND-DONE.md` und aktualisiert die fünf Quelltickets.

### Fall B: Teilkorrektur mit Mehrfachtreffer
Gibt der Nutzer eine inhaltliche Korrektur ein, z. B.:
> *„Keine Sonderwege auf dem Webserver: SZ-A braucht volles Schreibrecht (A2) für direkte Updates, und LA-A soll alle Vorlagen strikt an die Hauptseite angleichen (Gruppe 1=A, 2=A).“*

**1. Strukturierte Rücktransfer-Tabelle:**

| Originalkorrektur (Wortlaut des Nutzers) | Betroffene Kürzel | Domino-Status (welche abhängigen Knoten kippen dadurch) | Offene Mehrdeutigkeiten |
|---|---|---|---|
| *„Keine Sonderwege auf dem Webserver: SZ-A braucht volles Schreibrecht (A2) für direkte Updates, und LA-A soll alle Vorlagen strikt an die Hauptseite angleichen (Gruppe 1=A, 2=A).“* | `SZ-A`, `LA-A` *(Mehrfachtreffer: 1 Aussage bewegt 2 Posten)* | **`SZ-A`:** Kippt von A1 auf A2. Erfordert SSH-Write-Key auf dem Webserver, Push-Rechte im Seiten-Repo `vereinsseite` und Sicherheitsprüfung des Hintergrunddienstes.<br>**`LA-A`:** Gruppe 1 kippt von C auf A (das Farbschema der Abteilungen wird restriktiver). Gruppe 2 kippt von B auf A (die Schriftart wird starr angeglichen). Gruppe 3 bleibt B (`hoch`), da bereits einheitlich. | **`LA-A` Gruppe 1:** Nutzer verlangt Angleichung an die Hauptseite (1=A) — Rückfrage nötig, ob die bisher bewusste Freiheit der Abteilungen wirklich entzogen werden soll.<br>**`SZ-A`:** Unklar, ob der Write-Key für alle Repos oder nur für `vereinsseite` gelten soll. |

**2. Status der unberührten Posten (Schutz vor ungefragtem Mitbuchen):**
- Die unveränderten Posten `DO-A`, `ZZ-A` und `JB-A` werden **nicht** gebucht!
- Sie verbleiben im Status **OFFEN** (`PENDING`) in der Vorlage bzw. im Register `TO-DECIDE-USER.txt`.
- Eine Teilkorrektur ist **keine** Gesamtabnahme. Erst wenn das nach Korrektur aktualisierte Gesamtbild vom Nutzer als Ganzes abgenommen wird oder die verbleibenden Punkte einzeln bestätigt werden, dürfen sie verbucht werden.

**3. Buchungsweg:**
- `decision-draw` besitzt keinen eigenen Schreibmechanismus.
- Übergeben wird an **[decision-briefing](../decision-briefing/SKILL.md) Phase 4** nur, was die Tabelle als eindeutig ausweist: `LA-A` Gruppe 2 = A und Gruppe 3 = B.
- **Nicht** übergeben werden `SZ-A` und `LA-A` Gruppe 1 — für beide steht in der Spalte *Offene Mehrdeutigkeiten* eine Rückfrage. Eine Mehrdeutigkeit, die man vor der Buchung klären wollte, darf man nicht in derselben Runde als geklärt verbuchen.
- Phase 4 trägt die eindeutigen Teile mit Begründung in das zugehörige Ticket ein und aktualisiert `DECIDED-AND-DONE.md`. Das Ticket zu `SZ-A` bleibt offen, bis die Rückfrage beantwortet ist.

---

## 8. Anhang: Technische Referenztabelle (nur für Buchung & Audit)

| Klartext-Titel | Internes Kürzel | Ticket / Quelle | Unterstellte Empfehlung | Konfidenz | Link / Details |
|---|---|---|---|---|---|
| Eigene Domain für die Vereinsseite | `DO-A` | `T-YYYYMMDD-NNNNNNNNN` | 1A / 2A / 3A / 4B / 5A / 6A | 🟢 | `docs/DOMAINUMZUG-KONZEPT_2026-09-13.md` |
| Sichere Zugangsschlüssel für den Webserver | `SZ-A` | `T-YYYYMMDD-NNNNNNNNN` | A1 + Skript (nur Melden für Dauerdienste) | 🟢 | zugehöriges Ticket |
| Einheitliches Seitenlayout | `LA-A` | `T-YYYYMMDD-NNNNNNNNN` | 1C (begründet) / 2B (abteilungsabh.) / 3B (hoch) | 🟢 / 🟡 | zugehöriges Ticket |
| Feste Zeitzone im Terminkalender | `ZZ-A` | `T-YYYYMMDD-NNNNNNNNN` | A (seitenweite settings wie im Kalender) | 🟢 | zugehöriges Ticket |
| Öffentlicher Jahresbericht | `JB-A` | `T-YYYYMMDD-NNNNNNNNN` | A (auf public nachziehen, Status quo) | 🟢 | zugehöriges Ticket |
```

---

## Regeln für die Praxis

1. **Kein Konjunktiv im Konzept:** Beschreibe das Gesamtsystem so, als sei es bereits realisiert. Der Nutzer will Klarheit über das Resultat, keine theoretischen Eventualitäten.
2. **Kausalität vor Chronologie:** Die Reihenfolge im Abschnitt *Umsetzung* folgt den Ebenen des Abhängigkeitsgraphen aus [decision-path](../decision-path/SKILL.md). Unabhängige Stränge werden ehrlich als parallel dargestellt und nicht zu einer künstlichen Kausalkette verbogen.
3. **Expliziter Domino-Check im Rücktransfer:** Eine Korrektur des Nutzers darf niemals isoliert eingetragen werden, ohne zu prüfen, ob abhängige Knoten im Graphen entwertet oder beeinflusst werden.
4. **Kein automatisches Mitbuchen bei Teilkorrekturen:** Nur bei ausdrücklicher Gesamtabnahme werden unveränderte Posten gebucht. Bei jeder Teilkorrektur bleiben alle nicht betroffenen Posten strikt offen, bis das Gesamtbild erneut freigegeben oder die Posten einzeln bestätigt werden.
5. **Ausschließlicher Schreibweg über Phase 4:** `decision-draw` besitzt keinen eigenen Schreibweg ins Register. Buchungen erfolgen ausnahmslos über [decision-briefing](../decision-briefing/SKILL.md) Phase 4.
6. **Respektiere die Register-Verträge:** Buchungen erfolgen immer nach den Regeln des Entscheidungsregisters (keine Umnummerierung von IDs, eindeutige Buchungscodes, kanonisches Ziel `DECIDED-AND-DONE.md`).
7. **Nutzertexte ohne technische Nummern und Kürzel:** Im sichtbaren Fließtext für den Menschen stehen keine IDs, Kürzel, Pfade oder Ticketnummern. Jeder Posten wird verständlich formuliert; alle Kennungen wandern in die Anhangstabelle bzw. in der Kurzfassung in den Hintergrund.
8. **Kurzfassung ist der Standard:** Ohne ausdrücklichen Wunsch keine Konzept-, Zusammenspiel-, Umsetzungs- oder Anhangabschnitte. Regel 1 und 2 betreffen nur die ausführliche Fassung.

---

## Session-Provenienz

Wird ein Decision-Draw als dauerhaftes Konzeptdokument gespeichert, endet es mit:

`session: <session-id> | <agent>@<host> | YYYY-MM-DD`

- Quellenpriorität: Explizite Laufzeit-/CLI-Angabe, danach autoritative Provider-Umgebung oder Hook, sonst `unbekannt`.
- Subagenten erben die Session-ID der Elternsession.
- Reine Chat-Vorlagen erhalten keinen Stempel.

---

## Konfiguration & Templates (`draw-config.json`, `templates/`)

Farben, Fenstergrößen, Formular-Limits, Bildgrenzen und Server-Parameter liegen ausgelagert in [draw-config.json](draw-config.json) und werden über [scripts/draw_config.py](scripts/draw_config.py) mit automatischem Rückfall und Selbstheilung (`.corrupt.<ts>.bak` bei `--repair`) geladen. Austauschbare Markdown- und HTML-Vorlagen liegen unter `templates/` ([decision-draw-short.template.md](templates/decision-draw-short.template.md), [decision-draw-detailed.template.md](templates/decision-draw-detailed.template.md), [markdown_form_shell.template.html](templates/markdown_form_shell.template.html)).

## Changelog


### 1.6.0 (2026-11-27)
- Hardcodierte Theme-/Fenster-, Formular- und Server-Schwellen in `draw-config.json` ausgelagert (`scripts/draw_config.py` mit Selbstheilungs-Fallback); Markdown-/HTML-Ausgabe-Templates unter `templates/` ausgelagert und `tests/test_decision_draw.py` ergänzt.

### 1.5.0 (2026-11-15)
- Formular ohne Ordnerdialog speichern: `scripts/formular/serve_form.py` (lokaler Speicherdienst auf 127.0.0.1, nur Standardbibliothek) öffnet das Formular im normalen Edge und schreibt die Antwort selbst; Anleitung zum Öffnen und Speichern im Formular-Abschnitt, Rückfall ohne Python bleibt (Download-Links, Text, Ordnerdialog zuletzt). Anlass:.
### 1.4.0 (2026-11-14)
- Kurzfassung als Standard (Nutzeranweisung 2026-11-14: „Gib mir alle Entscheidungen in der empfohlenen Form ausgeschrieben“): Einleitungszeile, nummerierte Liste mit ein bis zwei Sätzen je Entscheidung in Ergebnisform, Abnahmezeile. Der achtteilige Aufbau heißt jetzt „Ausführliche Fassung“ und kommt nur auf ausdrücklichen Wunsch. Anlass: Ein Draw über acht Audit-Entscheidungen fiel nach dem Pflichtaufbau so lang aus, dass der Nutzer ihn als aufgebläht zurückwies.
- `description` beginnt mit dem Auslöser und nennt die Kurzfassung; neues Beispiel (Vereinswebsite als Kurzfassung); Stilregel 2 und 4, Abgrenzungstabelle und Praxisregel 8 entsprechend angepasst. Rücktransfer- und Formularregeln unverändert.

### 1.3.0 (2026-11-09)
- Bild-Modi für das Formular-Template (`build_form.py`, `form.schema.json`, `formular.js`, `formular.css`): `serie` (Standard, 1–12 Bilder), `polaroid` (2–12 Karten mit Buchstaben A, B, C... passend zu den Optionen, wählbar per Klick oder Tastendruck) und `swipe` (1–60 Bilder nacheinander wie ein Stapel mit Ja/Nein/Rückfrage und Bestätigung der Gesamtzusammenfassung für Massenprüfungen).
- Avatar-Vorhersage: Badge wird erst nach getroffener Wahl sichtbar (kein kognitiver Vorab-Anker).
- Kürzel-Badge im Kartenkopf: Sprechender Klartext-Titel im `<legend>` zuerst, technisches Kürzel dezent rechtsbündig.
- `make_fixtures.py` für Regel-9-Sicherungsbereich repariert (wartet auf `#save-links a` und liest Blob-Inhalte aus).
- Vollständige DE/EN-Parität mit `SKILL.en.md` sichergestellt.

### 1.2.0 (2026-11-07)
- Template statt Dokumentgenerator: `scripts/formular/build_form.py <daten.json>` mit `formular.html`, `form.schema.json` und `example_form.json`. Postenvorlage mit Längengrenzen (Fehler statt stillem Kürzen) und Pflichtfeldern Kosten/Aufwand, Risiko/rückgängig, Frist, Folge bei „Nein“; Wahl „Rückfrage / mehr Info nötig“ (Antwortschema um `state: question` und `counts.questions` erweitert); optionale `bilder[]` als eingebettete `data:`-URIs. Der frühere Generator ist `build_from_markdown.py` (Beispielmigration), die Regel-9-Tests laufen als gemeinsamer Mixin an beiden.
- Bauanleitung „Entscheidungsvorlage als Formular“ (Abschnitt oben und `references/formular.md`) mit Referenzimplementierung `scripts/formular/` (Generator, Skript, Stil, Selbsttest, Headless-Hilfen) und Antwortschema `ticket-master.decision-answers.v1`; Pflichtregeln aus dem Vorfall vom 2026-11-07.
- Statusvermerk: Der Tk-Viewer ist nativ nicht abgenommen; bis zur ausdrücklichen Zustimmung das HTML-Formular verwenden.
- Regel 9 „Speichern hängt nie von einem Dialog ab“ (Vorfall vom 2026-11-07: Nach dem Abbruch der Ordnerwahl bot das Formular nichts mehr an): Das Referenzformular hat jetzt Download-Links je Datei (nichts startet von allein), Text zum Kopieren, „Zwischenstand sichern“, ehrliche Erfolgs- und Fehlermeldungen, kein `startIn`; Tests `HeadlessSave` (headless, simulierte Ausfälle) und `SaveArea`.
- `references/viewer.md` korrigiert: Die Prüfung der Rücknahme-Herkunft bei `preselect: none` schützt vor versehentlicher Vorbelegung, nicht vor absichtlicher Dateimanipulation. `history` ins `draw.schema.json` aufgenommen.

### 1.1.0 (2026-09-18)
- Stilregel für nutzergerechte Entscheidungstexte verankert (Nutzeranweisung 2026-09-13):
  - Keine technischen Kürzel, Ticket-/D-Nummern, Pfade oder Messwerte im sichtbaren Nutzertext.
  - 2–4 Sätze Alltagssprache in Ich-Form (Lage, „Ich mache …“, Rückfall) je Posten.
  - Sprechende Klartext-Titel zur Identifikation und Abnahme.
  - Technische Zuordnung (Kürzel, Ticket-ID, Register-Zustand) strikt in abschließende Anhangstabelle (Abschnitt 8) verlagert.

### 1.0.1 (2026-09-13)
- Nacharbeit nach Review:
  - Rücktransfer-Vertrag geschärft: Keine automatische Mitbuchung bei Teilkorrekturen; unberührte Posten bleiben strikt offen bis zur Gesamtabnahme.
  - Rücktransfer-Pflicht-Tabelle mit 4 Spalten (Originalkorrektur, Betroffene Kürzel, Domino-Status, Offene Mehrdeutigkeiten) eingeführt.
  - Mehrfachtreffer im Beispiel demonstriert (eine Nutzerkorrektur bewegt `SZ-A` und `LA-A` gleichzeitig).
  - Ausschließlicher Schreibweg über `decision-briefing` Phase 4 im Vertrag und Beispiel verankert.
  - Kausalketten-Fehlannahme im Beispiel behoben: Unabhängige Posten ehrlich als vier parallele Arbeitsstränge dargestellt (Ausweg a).
  - Abgrenzung zu `decision-shot` über Ausgabeformat (strukturierte Einzelblöcke mit Pro/Contra vs. zusammenhängendes Zielbild mit Gesamtabnahme) präzisiert.

### 1.0.0 (2026-09-13)
- Erstfassung auf Basis eines Nutzerauftrags.
- Siebenteiliger verbindlicher Aufbau (Bündel, Konzept, Zusammenspiel, Umsetzung, Grenzen, Abnahme, Rücktransfer).
- Bündelungslogik auf Basis von `decision-path` und Rückschreibe-Brücke zu `decision-briefing` Phase 4.
