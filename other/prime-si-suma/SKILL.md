---
name: prime-si-suma
description: Două fișiere mici, al doilea construit din primul, ca probă vie a runner-ului
  (Claude și Codex, sandbox implicit, /clear între sarcini).
versiune: 1
stare: validat
contract:
  intrari: []
  iesiri:
  - lista.txt
  - suma.txt
scheme:
  lista.txt:
    tip: text
  suma.txt:
    tip: text
provenienta:
  rulare: proba_a4
  dir: ~/Downloads/superboris-proba-2026-11-30/a4
  final: '2026-12-01T10:02:31'
  jurnal: 1300f7399047d2e1bd0bc8f5766d9e3ad90cea6e9ee5450d046df85dd47ca710
---

# prime-si-suma

Skill construit de superboris dintr-o rulare reușită. Metoda e independentă de model: rutarea alege agenții la rulare.

## Când se folosește
Două fișiere mici, al doilea construit din primul, ca probă vie a runner-ului (Claude și Codex, sandbox implicit, /clear între sarcini).

## Metoda (graful din `graf.yaml`)
1. `lista` (mecanic): Scrie lista.txt: numerele prime mai mici decât 50, câte unul pe rând, crescător, fără alt text.
   - verificare: `test "$(tr '\n' ' ' < lista.txt | xargs)" = '2 3 5 7 11 13 17 19 23 29 31 37 41 43 47'`
2. `suma` (mecanic): Citește lista.txt și scrie suma.txt cu un singur rând: suma numerelor din lista.txt, ca număr întreg.
   - verificare: `printf '328\n' | cmp -s - suma.txt && test "$(awk '{s+=$1} END {print s}' lista.txt)" = "$(cat suma.txt)"`
   - depinde de: lista

## Exemplul
`exemplu/` are livrabilele rulării de origine: verificările nodurilor trec pe ele (validarea o arată din nou la fiecare promovare).
Fișiere: lista.txt, suma.txt

## Cum se folosește
`graf.py din_competente <dir> prime-si-suma` scrie o rulare nouă din acest graf; se poate compune cu alte skill-uri validate.
