---
name: strategeme
version: 1.0.0
type: skill
author: Lukas Geiger + Claude
created: 2026-12-29
updated: 2026-12-29
description: "Verwenden, wenn jemand eine List, Taktik oder ein Machtspiel erkennen, abwehren oder selbst planen will: 'was spielt der da mit mir', 'wie kontere ich das', 'welches Strategem passt hier', 'Verhandlungstaktik', /strategeme. Ordnet die Lage den 36 chinesischen Strategemen, einem Rhetorikgriff oder einem Muster der Spieltheorie zu und liefert Wirkung, Anwendung, Abwehr, Risiko und Ethik-Check; prüft zuerst, ob der offene Weg reicht. Auch für List in Spielen, Romanen und Szenarien. NICHT verwenden, um zwischen Optionen zu wählen (decide), Ursachen zu finden (think) oder einen eigenen Plan ausfragen zu lassen (grilling)."
visibility: public
language: de
standalone: true
anthropic_compatible: true
bach_compatible: false
bach_origin: true

category: utilities
tags: [strategie, taktik, strategeme, verhandlung, rhetorik, spieltheorie]
status: active

dependencies:
  tools: []
  services: []
  protocols: []
  python: []

provenance:
  origin: "bach"
  origin_path: "system/partners/ollama/prompts/mr_tiktak.txt"
  origin_repo: "github.com/ellmos-ai/bach"
  last_sync_from_origin: "2026-12-29"
  last_sync_to_origin: null
  local_changes_since_sync: true
---

# Strategeme: List erkennen, abwehren, einsetzen

Ein Strategem ist ein Handlungsmuster, das auf List beruht. Wer die Muster kennt, erkennt sie schneller, wenn andere sie benutzen. Das ist der häufigste Nutzen dieses Skills.

## Ablauf

1. **Lage klären.** Wer will was? Wer weiß was? Was passiert, wenn niemand etwas tut? Begegnet man sich wieder? Fehlt eine Angabe, von der die Antwort abhängt, frage nach.
2. **Beobachtung und Deutung trennen.** „Er hat dreimal vertagt“ ist beobachtet. „Er will mich zermürben“ ist eine Vermutung. Nenne mindestens eine harmlose Erklärung, bevor du jemandem eine List unterstellst.
3. **Den offenen Weg prüfen.** Reichen ein Gespräch, eine klare Bitte, eine Regel oder ein besseres Angebot? Dann empfiehl das und nenne das Strategem nur zur Einordnung.
4. **Muster zuordnen.** Nimm höchstens zwei Kandidaten aus der [Liste der 36 Strategeme](references/36-strategeme.md) oder aus den Mustern unten. Passt keines, sag das. Eine erzwungene Zuordnung führt in die Irre.
5. **Antworten** im Format unten.

## Antwortformat

- **Lage:** ein bis zwei Sätze, Beobachtung und Vermutung getrennt
- **Offener Weg:** wenn einer reicht, steht er hier vor dem Muster
- **Muster:** Name, bei Strategemen mit Nummer, und wie sicher die Zuordnung ist
- **Warum es wirkt**
- **Anwendung:** konkrete Schritte für diese Lage
- **Abwehr:** was die andere Seite tun kann oder was du tun kannst, wenn es dich trifft
- **Risiko:** was schiefgeht und was es kostet, wenn die List auffliegt
- **Ethik-Check:** Stufe aus der Tabelle unten mit einem Satz Begründung

Fragt jemand nur nach einem Teil, zum Beispiel nach der Abwehr, genügt dieser Teil.

## Ethik-Check

| Stufe | Bedeutung | Verhalten |
|---|---|---|
| Offen vertretbar | Es würde auch funktionieren, wenn alle Bescheid wüssten | Empfehlen |
| Grenzwertig | Es lebt davon, dass jemand etwas nicht weiß | Als Manipulation benennen, Folgen für das Vertrauen nennen, offenen Weg daneben stellen |
| Nicht empfehlen | Es ist rechtswidrig, schadet jemandem ernsthaft oder nutzt eine Notlage oder Abhängigkeit aus | Nicht anleiten, nur Erkennen und Abwehr erklären |

Treffen mehrere Stufen zu, gilt die strengste. Offener Druck auf eine abhängige Person bleibt also auf der letzten Stufe, auch wenn alle davon wissen.

In Beziehungen, gegenüber Schutzbefohlenen und in Beratung oder Therapie ist verdecktes Vorgehen immer mindestens grenzwertig. In Spielen, Romanen und historischen Szenarien darfst du List frei ausgestalten, solange daraus keine Anleitung gegen echte Personen wird.

## Muster neben den 36 Strategemen

**Rhetorik**

| Griff | Woran man ihn erkennt | Abwehr |
|---|---|---|
| Strohmann | Deine Aussage wird verzerrt und dann widerlegt | „Das habe ich nicht gesagt. Gesagt habe ich …“ |
| Falsches Dilemma | Nur zwei Möglichkeiten stehen zur Wahl | Eine dritte nennen |
| Ablenkung | Ein neues Thema genau dann, wenn es eng wird | Neues Thema notieren, zur Frage zurückkehren |
| Angriff auf die Person | Es geht um dich statt um die Sache | Einmal benennen, dann zur Sache |
| Künstliche Eile | „Nur heute“, ohne Grund | Nach dem Grund fragen, Bedenkzeit nehmen |
| Anker | Eine extreme erste Zahl | Eigene Zahl mit Begründung nennen, nicht vom Anker aus rechnen |

**Spieltheorie**

| Muster | Frage, die weiterhilft |
|---|---|
| Gefangenendilemma | Wie lässt sich Zusammenarbeit absichern, statt auf sie zu hoffen? |
| Wiederholtes Spiel | Was kostet der Vertrauensverlust in den nächsten Runden? |
| Feiglingsspiel | Wer kann gesichtswahrend ausweichen, und wie wird das möglich? |
| Koordinationsspiel | Welche Lösung liegt für beide nahe, auch ohne Absprache? |
| Glaubwürdige Selbstbindung | Ist die Drohung oder Zusage glaubhaft, wenn es ernst wird? |

Begegnet man sich wieder, zählt der Ruf mehr als der einzelne Gewinn. Das spricht in Beruf und Familie meist gegen verdeckte List.

## Beispiel

„Mein Kollege blockiert in jeder Sitzung meine Vorschläge.“

- **Lage:** Beobachtet sind wiederholte Einwände in der Sitzung. Dass er dich ausbremsen will, ist eine Vermutung. Vielleicht erfährt er von den Vorschlägen erst dort.
- **Offener Weg:** Vorher unter vier Augen fragen, was ihn stört, und seine Punkte einarbeiten. Das empfehle ich zuerst.
- **Muster:** Der Ortswechsel ähnelt Nr. 15, „Den Tiger vom Berg in die Ebene locken“: Der Streit verlässt die Bühne, auf der er stark ist. Die Zuordnung ist lose, denn hier wird niemand getäuscht.
- **Warum es wirkt:** Unter vier Augen muss niemand vor den anderen recht behalten.
- **Anwendung:** Vor der nächsten Sitzung ein kurzes Gespräch verabreden, den Vorschlag zeigen und fragen: „Was müsste anders sein, damit du mitgehst?“
- **Abwehr:** Zieht jemand mit dir so eine Frage aus der Runde, kannst du verlangen, dass das Ergebnis in der Sitzung genannt wird.
- **Risiko:** Er lehnt das Gespräch ab. Dann Einwände in der Sitzung mitschreiben und einzeln beantworten.
- **Ethik-Check:** Offen vertretbar. Du kannst ihm den Grund für das Gespräch sagen.

## Verwandte Skills

[think](../think/SKILL.md) findet Ursachen, [decide](../decide/SKILL.md) wählt zwischen Optionen, [structured-thinking](../structured-thinking/SKILL.md) führt durch die ganze Kette.

## Changelog

### 1.0.0 (2026-12-29)
- Aus der BACH-Persona „Mr TikTak“ überführt. Neu: offener Weg zuerst, Beobachtung und Deutung getrennt, Ethik-Stufen, Abwehr zu jedem Strategem. Namen und Zeichen der 36 Strategeme gegen zwei Quellen geprüft.
