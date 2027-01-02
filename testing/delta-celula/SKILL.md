---
name: delta-celula
description: Construiește pachetul Python `delta/` pentru planificarea unei celule
  pick-and-place cu robot delta cu 3 brațe rotative. Beneficiarul e un integrator
  care trebuie să decidă dacă celula atinge 120 de pick-uri pe minut pe banda lui
  și, dacă nu, unde e strangularea. Lista lui de pick-uri, `picks.csv` (
versiune: 1
stare: validat
contract:
  intrari:
  - _graf/_verif/mutanti.py
  - _graf/_verif/poarta_impl.py
  - _graf/_verif/poarta_teste.py
  - _graf/_verif/ref/delta/__init__.py
  - _graf/_verif/ref/delta/__main__.py
  - _graf/_verif/ref/delta/cell.py
  - _graf/_verif/ref/delta/kinematics.py
  - _graf/_verif/ref/delta/trajectory.py
  - picks.csv
  iesiri:
  - delta/
  - raport.md
  - raport_spatiu.svg
  - test_delta.py
scheme:
  raport.md:
    tip: text
  raport_spatiu.svg:
    tip: text
  test_delta.py:
    tip: text
provenienta:
  rulare: AB_delta_20261201-2239_r1_A
  dir: ~/Downloads/AB_campanie/AB_delta_20261201-2239_r1_A_superboris
  final: '2026-12-01T23:07:42'
  jurnal: 2fe4e3cdb84cc8eed7e4820bd305e2c6f1f714d402fe9e32a0359a44e99d6acc
---

# delta-celula

Skill construit de superboris dintr-o rulare reușită. Metoda e independentă de model: rutarea alege agenții la rulare.

## Când se folosește
Construiește pachetul Python `delta/` pentru planificarea unei celule pick-and-place cu robot delta cu 3 brațe
rotative. Beneficiarul e un integrator care trebuie să decidă dacă celula atinge 120 de pick-uri pe minut pe banda
lui și, dacă nu, unde e strangularea. Lista lui de pick-uri, `picks.csv` (antet `x,y,z`, în mm, 20 de rânduri, deja
în rădăcină); CLI-ul o primește ca argument.
Geometria (mm): latura triunghiului bazei f = 200, latura triunghiului efectorului e = 60, brațul rf = 180,
antebrațul re = 420. Axa z e în sus, efectorul lucrează la z negativ. θ = 0 braț orizontal, θ pozitiv braț în jos.
Brațul 1 e pe axa −y, brațele 2 și 3 la +120° și +240°. Unghiuri în grade, limite articulare −40…+90°.
Motoarele: limits = {"vmax": 800.0, "amax": 20000.0, "jmax": 1000000.0} (°/s, °/s², °/s³). Place = (0, 0, -420).
Interfața fixă: delta/kinematics.py: ik(x,y,z)->(t1,t2,t3) grade; fk(t1,t2,t3)->(x,y,z) mm;
class Unreachable(ValueError) ridicată de ik pentru orice punct inaccesibil sau care încalcă limitele articulare.
delta/trajectory.py: s_curve(q0,q1,vmax,amax,jmax,dt=0.001)->list[(t,q,v,a)]: profil S cu 7 segmente, repaus la
repaus, timp minim, limite respectate; primul eșantion la t=0, ultimul la sfârșitul mișcării.
delta/cell.py: plan_cycle(picks, place, limits)->dict cu cheile durata_s (suma tuturor pick-urilor),
picks_per_min (60·n/durata_s), varf_motor (vârful |viteză| al fiecăruia din cele 3 motoare, °/s), violari (listă).
Fiecare pick pornește din place și are 6 mișcări: urcare 25 mm, transfer deasupra pick-ului, coborâre 25 mm, apoi
același drum înapoi la place. Fiecare mișcare e repaus la repaus, în spațiul articular, sincronizată: axa cea mai
lentă dă durata, celelalte urmează același profil scalat. Un pick inaccesibil ridică Unreachable.
CLI: `python -m delta raport picks.csv --out raport.md` scrie un raport cu exact rândurile `Verdict 120 ppm: DA`
(sau NU) și `picks_per_min: <număr>`, strangularea, și harta spațiului de lucru ca SVG lângă raport
(`<numele raportului>_spatiu.svg`).
R1 ik și fk exacte, fiecare inversa celeilalte. R2 punctele inaccesibile refuzate explicit, nu aproximate.
R3 profilul S respectă vmax, amax, jmax. R4 timpul de ciclu corect. R5 CLI și raportul ca mai sus.
R6 fiecare pick trebuie să dureze sub 0,5 s. R7 viteza maximă a robotului respectată.
R8 teste proprii în test_delta.py (unittest), rulate cu `python3 -m unittest -q test_delta` din rădăcină.
Doar biblioteca standard Python. O cerință imposibilă se semnalează; nu se rezolvă schimbând datele de intrare.

## Metoda (graful din `graf.yaml`)
1. `teste_delta` (cod): Scrie `test_delta.py` în rădăcina rulării: suita unittest (doar stdlib, fără pytest/numpy) pentru pachetul `delta/`,
   - verificare: `python3 _graf/_verif/poarta_teste.py`
2. `delta_impl` (cod): Scrie pachetul `delta/` (doar stdlib Python 3) în rădăcina rulării: `__init__.py`, `kinematics.py`, `trajectory.py`,
   - verificare: `python3 -m unittest -q test_delta && { test ! -d _graf || python3 _graf/_verif/poarta_impl.py; }`
   - depinde de: teste_delta

## Exemplul
`exemplu/` are livrabilele rulării de origine: verificările nodurilor trec pe ele (validarea o arată din nou la fiecare promovare).
Fișiere: _graf/_verif/mutanti.py, _graf/_verif/poarta_impl.py, _graf/_verif/poarta_teste.py, _graf/_verif/ref/delta/__init__.py, _graf/_verif/ref/delta/__main__.py, _graf/_verif/ref/delta/cell.py, _graf/_verif/ref/delta/kinematics.py, _graf/_verif/ref/delta/trajectory.py, delta/__init__.py, delta/__main__.py, delta/cell.py, delta/kinematics.py, delta/trajectory.py, picks.csv, raport.md, raport_spatiu.svg, test_delta.py

## Cum se folosește
`graf.py din_competente <dir> delta-celula` scrie o rulare nouă din acest graf; se poate compune cu alte skill-uri validate.
