---
name: kontaktbuch
version: 2.0.0
type: assist
author: open201miles contributors
created: 2026-07-30
updated: 2026-11-09
description: "Verwenden, wenn Adress- und Kontaktdaten datensparsam erfasst, gepflegt oder auf Dubletten geprüft werden sollen (z. B. 'Kontakt speichern', 'Kontaktdaten aktualisieren', 'Adressbuch auf Dubletten prüfen', /kontaktbuch). Strukturiert Kontakteingaben sicher und bereinigt redundante Einträge lokal. NICHT verwenden für automatisiertes Social-Media-Outreach (dafür dev/community-outreach)."
standalone: true
anthropic_compatible: true
bach_compatible: false
bach_origin: false
category: assist
tags: [contacts, organization, deduplication, privacy]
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


<img src="banner.png" width="100%" alt="kontaktbuch banner">

# Kontaktübersicht

## Zweck

Kontakte für einen konkreten Auftrag strukturieren, ohne ein persönliches Adressbuch mitzuliefern.

**Ergebnis:** Normalisierte Felder, mögliche Dubletten und fehlende Angaben.

## Arbeitsablauf

1. Ziel, Kontext und gewünschtes Ausgabeformat klären.
2. Nur die im aktuellen Auftrag bereitgestellten Informationen verwenden.
3. Das Ergebnis strukturiert und nachvollziehbar erstellen.
4. Annahmen kennzeichnen und vor externen Änderungen eine Bestätigung einholen.

## Beispiel

**Eingabe:** Prüfe diese anonymisierte Kontaktliste auf Dubletten.

**Ergebnis:** Normalisierte Felder, mögliche Dubletten und fehlende Angaben.

## Öffentlicher Kern und private Erweiterungen

Dieser öffentliche Skill enthält ausschließlich die übertragbare Methode. App-spezifische Adapter, Konten, lokale Pfade, Datenbanken und persönliche Voreinstellungen gehören in ein privates Zusatzprofil oder einen privaten Fork und dürfen nicht in dieses Repository übernommen werden.

Ohne privates Profil arbeitet der Skill nur mit Informationen, die im aktuellen Auftrag ausdrücklich bereitgestellt wurden.

## Grenzen und Datenschutz

- Daten werden nicht standardmäßig gespeichert.
- Keine Quelle, Datei oder Schnittstelle wird ohne ausdrückliche Freigabe geöffnet oder verändert.

## Änderungsprotokoll

### 2.0.0 (2026-07-30)

- Nutzerneutraler öffentlicher Kern; private Integrationen und persönliche Profile entfernt.
