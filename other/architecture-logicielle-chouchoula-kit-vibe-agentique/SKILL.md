---
name: architecture-logicielle
description: Concevoir ou faire évoluer l'architecture d'une application (modules, couches, découpage, flux de données, choix techniques) en comparant des options et en documentant la décision dans un ADR. À utiliser pour tout changement structurant ou difficile à défaire.
---

# Architecture logicielle

## Objectif
Choisir la structure la plus simple qui répond aux contraintes réelles, et rendre la décision traçable.

## Procédure
1. **État des lieux** : arborescence, modules et dépendances, points d'entrée, flux de données, intégrations, dette visible. Dessine-le en Mermaid.
2. **Forces en présence** : exigences fonctionnelles, volumétrie et charge attendues, latence, disponibilité, sécurité (niveau du profil), coûts d'hébergement, compétences de l'équipe, délais.
3. **Options** : 2 à 3, dont l'option minimale. Exemples de questions : monolithe modulaire ou services ? REST ou GraphQL ? SQL ou document ? Rendu serveur ou client ? File de messages ou appel direct ?
4. **Comparaison** sur des critères explicites : complexité, coût, performance, sécurité, testabilité, réversibilité, impact sur l'existant.
5. **Décision** et conséquences : ce qui devient plus facile, plus difficile, les risques et comment on les surveille.
6. **Migration** : chemin incrémental (pattern de l'étrangleur, double écriture, drapeaux de fonctionnalité).

## Principes utiles
- Séparer domaine métier, application (cas d'usage) et infrastructure (base, HTTP, fournisseurs).
- Dépendances orientées vers le domaine ; le domaine ne dépend pas du framework.
- Un module = une responsabilité, une interface publique claire.
- Concevoir les frontières de confiance dès le départ : tout ce qui vient du client est non fiable.
- Éviter l'abstraction prématurée : trois cas concrets avant de généraliser.

## Modèle d'ADR (`docs/adr/NNNN-titre.md`)
```markdown
# NNNN — Titre de la décision
Date : AAAA-MM-JJ · Statut : proposé | accepté | remplacé par NNNN
## Contexte
## Options envisagées
## Décision
## Conséquences (positives, négatives, risques)
## Suivi (indicateurs, date de réévaluation)
```

## Règles
- Pas de réécriture complète sans démontrer qu'une évolution incrémentale est impossible.
- Toute hypothèse non vérifiée (charge, coût) est signalée comme telle.
