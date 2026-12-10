---
name: hauslagerist-reader
version: 2.0.0
type: assist
author: open201miles contributors
created: 2026-07-30
updated: 2026-11-09
description: "Verwenden, wenn Inventarlisten, Vorratsübersichten oder Lager-Exporte analysiert und strukturiert werden sollen (z. B. 'Bestandsliste auswerten', 'Vorratsinventar prüfen', 'Lagerliste analysieren', /hauslagerist-reader). Analysiert Bestände, Mindestmengen und Exportdateien unabhängig von spezifischer Lagersoftware. NICHT verwenden für physische Dateisystem-Bereinigungen (dafür utilities/speicherbereinigung)."
standalone: true
anthropic_compatible: true
bach_compatible: false
bach_origin: false
category: assist
tags: [inventory, export, stock, analysis]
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
  notes: Public core only; adapters and private profiles are excluded.
---


<img src="banner.png" width="100%" alt="hauslagerist-reader banner">

# Bestandsdaten-Leser

## Zweck

Bestände, Lagerorte, Mindestmengen und Unstimmigkeiten nachvollziehbar auswerten.

**Ergebnis:** Bestandsübersicht, Fehlmengen, Dubletten und Klärungsbedarf.

## Arbeitsablauf

1. Ziel, Kontext und gewünschtes Ausgabeformat klären.
2. Nur die im aktuellen Auftrag bereitgestellten Informationen verwenden.
3. Das Ergebnis strukturiert und nachvollziehbar erstellen.
4. Annahmen kennzeichnen und vor externen Änderungen eine Bestätigung einholen.

## Beispiel

**Eingabe:** Analysiere diese CSV-Liste auf Fehlbestände und doppelte Einträge.

**Ergebnis:** Bestandsübersicht, Fehlmengen, Dubletten und Klärungsbedarf.

## Öffentlicher Kern und private Erweiterungen

Dieser öffentliche Skill enthält ausschließlich die übertragbare Methode. App-spezifische Adapter, Konten, lokale Pfade, Datenbanken und persönliche Voreinstellungen gehören in ein privates Zusatzprofil oder einen privaten Fork und dürfen nicht in dieses Repository übernommen werden.

Ohne privates Profil arbeitet der Skill nur mit Informationen, die im aktuellen Auftrag ausdrücklich bereitgestellt wurden.

## Grenzen und Datenschutz

- Daten werden nicht standardmäßig gespeichert.
- Keine Quelle, Datei oder Schnittstelle wird ohne ausdrückliche Freigabe geöffnet oder verändert.

## Änderungsprotokoll

### 2.0.0 (2026-07-30)

- Nutzerneutraler öffentlicher Kern; private Integrationen und persönliche Profile entfernt.
