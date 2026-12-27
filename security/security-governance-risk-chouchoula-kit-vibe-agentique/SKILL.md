---
name: security-governance-risk
description: Piloter la sécurité d'un projet - choix du niveau L1/L2/L3, analyse de risque, seuils de blocage, exceptions, rôles et responsabilités, maturité OWASP SAMM 2.0 et pratiques NIST SSDF 1.1 (PO, PS, PW, RV). À utiliser pour cadrer un audit, choisir un profil ou décider d'accepter un risque.
---

# Gouvernance et gestion des risques

## Choisir le niveau du profil
| Question | Si oui |
|---|---|
| Données réelles d'utilisateurs ou application accessible publiquement ? | au moins **L2** |
| Comptes, paiements, géolocalisation, données de santé ou de mineurs ? | **L2**, envisager L3 |
| Transactions à forte valeur, actifs critiques, obligations réglementaires fortes ? | **L3** (avec revue humaine spécialisée) |
| Prototype local sans données réelles ? | **L1** temporairement, réévaluer avant ouverture |

Changer de niveau : `node .kit/kit.mjs security L2`. Le changement conserve l'autorisation de tests actifs existante.

## Analyse de risque simple
Risque = vraisemblance × impact, chacun sur 3 niveaux. Documenter : actif, menace, scénario, contrôles existants, risque résiduel, décision (réduire, transférer, éviter, accepter), responsable, échéance.

## Seuils de blocage du kit
| Règle | L1 | L2 | L3 |
|---|---|---|---|
| Secret exposé (confirmé ou potentiel) | bloque | bloque | bloque |
| Critique confirmé | bloque | bloque | bloque |
| Élevé confirmé | avertit | bloque | bloque |
| Critique potentiel | avertit | avertit | bloque |

## Exceptions
Une exception est une décision humaine, jamais une décision d'agent : approbateur nommé, justification, mesures compensatoires, date d'expiration courte (30 à 90 jours), revue à échéance.

## OWASP SAMM 2.0 (maturité des pratiques)
5 fonctions × 3 pratiques, niveaux 0 à 3 :
- **Gouvernance** : stratégie et métriques, politique et conformité, formation.
- **Conception** : évaluation des menaces, exigences de sécurité, architecture sécurisée.
- **Implémentation** : construction sécurisée, déploiement sécurisé, gestion des défauts.
- **Vérification** : évaluation de l'architecture, tests guidés par les exigences, tests de sécurité.
- **Opérations** : gestion des incidents, de l'environnement et des opérations.

## NIST SSDF 1.1
- **PO** — préparer l'organisation : rôles, exigences, outillage, environnements sécurisés.
- **PS** — protéger le logiciel : intégrité du code, provenance, archivage des versions.
- **PW** — produire un logiciel bien sécurisé : conception, revue, tests, configuration sûre par défaut.
- **RV** — répondre aux vulnérabilités : identification, analyse, correction, analyse des causes.

## Rôles
Responsable produit (accepte les risques), responsable sécurité ou référent (valide les exceptions), développeurs (corrigent), agents IA (détectent, proposent, documentent — ne décident pas).
