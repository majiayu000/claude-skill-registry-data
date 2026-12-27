---
name: security-audit-reporting
description: Rédiger le rapport d'audit de sécurité et le fichier de suivi des constats - format des constats, échelle de sévérité, statuts, mapping OWASP ASVS 5.0, SAMM 2.0 et NIST SSDF 1.1, synthèse exécutive, couverture, risques résiduels et retests. À utiliser pour consolider un audit ou suivre une remédiation.
---

# Rapport d'audit de sécurité

## Fichiers produits
- `security/findings.json` : suivi machine des constats, lu par la porte de livraison (`node .kit/kit.mjs gate`). Modèle : `security/findings.example.json`.
- `security/reports/AUDIT-AAAA-MM-JJ.md` : rapport lisible. Modèle complet : [references/modele-rapport.md](references/modele-rapport.md).

## Format d'un constat
```json
{
  "id": "SEC-001",
  "title": "Accès aux commandes d'autres clients (IDOR)",
  "severity": "high",
  "status": "confirmed",
  "category": "authz",
  "location": "src/orders/orders.controller.ts:42",
  "evidence": "findOne(id) sans filtre userId ; test manuel décrit dans le rapport",
  "impact": "Lecture des commandes et adresses de tous les clients",
  "asvs": ["V8.2.2"],
  "cwe": "CWE-639",
  "recommendation": "Filtrer par userId et centraliser la politique d'accès",
  "retest": "Test d'intégration : l'utilisateur B reçoit 404 sur la commande de A"
}
```

## Sévérité (impact × exploitabilité)
| Niveau | Repères |
|---|---|
| critical | exécution de code, prise de contrôle de comptes, accès massif aux données, secret de production exposé |
| high | accès aux données d'un autre utilisateur, contournement d'authentification ou d'autorisation |
| medium | fuite limitée, absence de limite de débit sur une fonction sensible, XSS nécessitant interaction |
| low | durcissement manquant, information technique divulguée |
| info | bonne pratique, observation sans risque direct |

## Statuts
`confirmed` (prouvé) · `potential` (plausible, non démontré) · `false_positive` (vérifié, raison écrite) · `not_tested` (hors couverture) · `fixed` (corrigé et retesté) · `accepted` (risque accepté : exception obligatoire).

Exception :
```json
"exception": {
  "approved_by": "Nom du responsable",
  "justification": "Fonction désactivée en production jusqu'au correctif",
  "compensating_controls": "Route bloquée au niveau du pare-feu applicatif",
  "expires": "2027-02-15"
}
```
Une exception sans approbateur, sans justification ou expirée est rejetée par la porte.

## Référentiels — ne pas confondre les niveaux
- **ASVS 5.0** : statut exigence par exigence (Pass / Fail / N-A justifié / Non testé) pour le niveau du profil.
- **SAMM 2.0** : maturité (0 à 3) de chaque pratique observée, à présenter séparément ; ce n'est pas un score de sécurité de l'application.
- **SSDF 1.1** : activités couvertes par groupe (PO, PS, PW, RV).

## Calibration et clôture des constats
Avant de fixer une gravité ou de fermer une piste, lis `references/calibration-et-cloture.md` : trois états de clôture (confirmé, écarté avec contrôle nommé à fichier:ligne, preuve manquante), plaidoyer de l'autre camp, grille de gravité et liste de contrôle pour les niveaux élevé et critique. Les résultats Strix importés par `node .kit/kit.mjs strix-import` y passent aussi.

## Règles
- Aucune déclaration « certifié », « conforme » ou « sécurisé ».
- Toute preuve est expurgée (secrets, jetons, données personnelles).
- On ne supprime jamais un constat : on change son statut, avec la date et la raison.
