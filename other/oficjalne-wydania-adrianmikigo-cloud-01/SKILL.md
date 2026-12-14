---
name: oficjalne-wydania
description: "Oficjalne wydania książek i materiałów edukacyjnych — katalogi
  wydawnictw, metadane (ISBN, Reihe, Ausgabe, Auflage), weryfikacja danych
  bibliograficznych, granica między metadanymi a chronioną treścią. Używaj gdy
  trzeba znaleźć oficjalne dane wydania książki, potwierdzić ISBN, ustalić
  zakres serii podręcznikowej albo bezpiecznie odwołać się do dzieła. Also
  matches: ISBN, książka, wydawca, edition, publisher, Katalog, DNB, metadane
  książki, podręcznik, Verlagsangaben."
license: MIT
metadata:
  author: kowalski
  version: 1.0.0
---
# Oficjalne wydania książek — metadane bez naruszania praw

Odpowiada na pytanie **„jakie jest oficjalne wydanie, kto je wydał i jak je poprawnie zacytować?"**. Metadane (tytuł, autor, ISBN, rok, zakres serii) to fakty — wolne. Treść książki (zdania, zadania, ilustracje, układ) jest chroniona — nieodpłatnie z niej korzystać nie wolno.

## 1. Gdzie szukać oficjalnych danych

| Źródło | Co daje | Przykład |
| --- | --- | --- |
| **Strona produktu wydawcy** | metadane + spis tytułów serii + oficjalne opisy | westermann.de → produkt/reihe (np. [Flex und Flora Lesebuch 4](https://www.westermann.de/artikel/978-3-14-105501-6/Flex-und-Flora-Ausgabe-2021-Lesebuch-4)) |
| **Katalogi innych wydawnictw szkolnych** | to samo dla konkurencji | cornelsen.de, klett.de (+ Diesterweg), duden.de, hueber.de, pearson.de |
| **Deutsche Nationalbibliothek** | kanoniczne metadane, potwierdzenie ISBN | dnb.de → Katalog (portal.dnb.de) |
| **Open Library / VLB** | szybkie lookup ISBN, warianty wydania | openlibrary.org/isbn/… , vlb.de |
| **Katalogi biblioteczne (GVK, WorldCat)** | wydania historyczne, porównanie roczników | k10plus.de, worldcat.org |

Zapytania: `site:westermann.de <seria> <klasse>` · `<tytuł> ISBN wydawca` · `ISBN <numer> DNB`.

## 2. Co zapisuje się w metryce wydania

```
tytuł:     Flex und Flora — Ausgabe 2021 — Lesebuch 4
wydawca:   Westermann Bildungsmedien Verlag GmbH, Braunschweig
ISBN:      978-3-14-105501-6
wydanie:   Ausgabe 2021 (obejmuje wszystkie Länder poza Bayern)
seria:     Flex und Flora (Deutsch) / Flex und Flo (Mathematik), Klasse 4
zakres:    4 Themenhefte + Lesebuch + Beilagen (Fachwörter, Stoffverteilungsplan)
url:       https://www.westermann.de/artikel/978-3-14-105501-6/...
dostęp:    2026-12-07
```

Szybka weryfikacja sumy kontrolnej ISBN-13:

```bash
python3 -c "
s='9783141055016'; d=[int(c) for c in s]
print('OK' if sum(d[i]*(1 if i%2==0 else 3) for i in range(12))%10 == (10-d[12])%10 else 'BŁĘDNY ISBN')"
```

## 3. Granica: metadane wolne / treść chroniona

| ✅ Wolno (fakty i krótkie cytaty) | ❌ Nigdy |
| --- | --- |
| tytuł, autor, wydawca, ISBN, rok, liczba stron | kopiowanie zadań, zdań, tekstów źródłowych |
| nazwy działów i pojęć dydaktycznych (Wortarten, Umstellprobe, Punkt vor Strich) | skanowanie/zdjęcę stron, screenshoty PDF-ów |
| ogólny zakres serii („4 Themenhefte, 3 Niveaustufen") | układ strony, ilustracje, makiety, maskotki wydawcy |
| porównanie programu z opisem serii (do własnej analizy pokrycia) | importowanie plików BiBox/kopioworek, nawet „na próbę" |
| odwołanie z cytatem: *„koncepcja nawiązuje do serii Flex und Flora 4 (Westermann)"* | udawanie, że treść pochodzi z podręcznika |

Zasada projektowa: **inspiracja zakresem → 100% autorska realizacja**. Wydanie oficjalne traktuj jak *specyfikację* (co tematycznie ma pokryć dany Heft), nie jak bazę treści.

## 4. Workflow

1. Znajdź **oficjalną stronę wydawcy** (nie aukcję, nie sklep z używanymi) — tam są Ausgabe, Region, Klassenstufe.
2. Zapisz metrykę (sekcja 2) + zweryfikuj ISBN sumą kontrolną.
3. Spisz **strukturę serii** (tytuły działów, poziomy, beilagi) jako listę faktów — to materiał do porównania z własnym projektem.
4. Oznacz w dokumentacji projektu: *zakres inspirowany oficjalnym programem wydania; treść autorska* (patrz README projektu — nota prawna).
5. Jeśli potrzebujesz prawdziwych treści z książki (cytat w recenzji, zamówienie) — poproś o zgodę wydawcę; skanów „do użytku własnego" do projektu nie wciągaj.

## 5. Cytowanie w praktyce

- **Bibliografia (DE):** Westermann Bildungsmedien Verlag: *Flex und Flora — Ausgabe 2021 — Lesebuch 4*. Braunschweig, ISBN 978-3-14-105501-6.
- **Wzmianka w tekście:** „Zakres tematyczny (Westermann, Flex und Flora 4, Ausgabe 2021) został zrealizowany w formie autorskich zadań."
- **Program/Lehrplan** cytuj osobno, przez `program-nauczania` (dokumenty urzędowe ≠ podręcznik).

## 6. Checklist

- [ ] Dane z domeny wydawcy lub biblioteki narodowej, nie z marketplace
- [ ] ISBN zweryfikowany sumą kontrolną; zapisano Ausgabe/Region (wydania regionalne różnią się!)
- [ ] Spisano tylko metadane i strukturę — zero treści chronionej w plikach projektu
- [ ] Odwołanie do serii sformułowane jako inspiracja + nota o treści autorskiej
- [ ] Żadnych skanów, zdjęć stron, logo wydawcy w assetach projektu
