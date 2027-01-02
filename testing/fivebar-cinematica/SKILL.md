---
name: fivebar-cinematica
description: 'Cinematica directă și inversă a unui robot paralel five-bar plan: directa
  cu ramură, inversa cu moduri, spațiul de lucru și singularitățile serie și paralelă,
  cu teste pytest.'
versiune: 1
stare: validat
contract:
  intrari: []
  iesiri:
  - README.md
  - fivebar_kin.py
  - tests/test_fivebar_kin.py
scheme:
  README.md:
    tip: text
  fivebar_kin.py:
    tip: text
  tests/test_fivebar_kin.py:
    tip: text
provenienta:
  rulare: fivebar_cinematica
  dir: ~/Downloads/Skill_FiveBar_Cinematica
  final: null
  jurnal: null
  nota: 'Rularea grafului s-a oprit pe 2026-11-29: teste_fivebar_kin esuat din cotă,
    fivebar_kin blocat. Livrabilele au fost completate după oprire și trec porțile
    din plan_efectiv. Candidatul nu a fost extras de graf.py competenta și nu e semnat.'
---

# fivebar-cinematica

Candidat de skill pentru cinematica unui robot paralel five-bar plan. Metoda stă în `graf.yaml` și nu numește un model.

## Când se folosește

Când trebuie calculate poziția efectorului din unghiurile motoarelor, unghiurile dintr-un punct, apartenența la spațiul de lucru sau singularitățile de tip serie și paralelă, cu parametri d, l1, l2.

## Metoda

1. `teste_fivebar_kin` scrie `tests/test_fivebar_kin.py` înainte de modul. Poarta cere numele de teste, colectarea fără modul și căderea fiecărui caz pe două module-ciot.
2. `fivebar_kin` scrie `fivebar_kin.py` și `README.md` astfel încât testele să treacă. Poarta rulează pytest și exemplul din primul bloc Python al README.

## Ce s-a întâmplat cu rularea de origine

Runner-ul s-a oprit pe 2026-11-29 la 17:07, cu `teste_fivebar_kin` eșuat (cotă) și `fivebar_kin` blocat. Testele erau deja pe disc și treceau poarta. Modulul și README-ul au fost scrise după oprire. Ambele porți din `plan_efectiv.yaml` trec. Pentru că `graf.py competenta` cere o rulare cu toate nodurile aprobate, audit complet și, dacă a existat, criticul de sistem aprobat, acest candidat nu e semnat. Validarea comenzilor cere `--ruleaza-comenzi`.

## Exemplul

`exemplu/` conține `fivebar_kin.py`, `README.md` și `tests/test_fivebar_kin.py`.
