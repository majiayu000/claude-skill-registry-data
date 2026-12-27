---
name: cadrage-produit
description: Transformer une idée ou une demande floue en spécification fonctionnelle testable (user stories, critères d'acceptation Given/When/Then, périmètre, cas d'erreur). À utiliser avant de concevoir ou de coder une fonctionnalité.
---

# Cadrage produit et critères d'acceptation

## Objectif
Obtenir un besoin vérifiable sans inventer de règle métier. Une fonctionnalité mal cadrée coûte plus cher qu'une fonctionnalité mal codée.

## Procédure
1. **Contexte** : qui est l'utilisateur, quel problème rencontre-t-il, comment le résout-il aujourd'hui, à quoi reconnaîtra-t-on le succès ?
2. **Périmètre** : liste ce qui est inclus, ce qui est explicitement exclu et ce qui est reporté.
3. **Exigences** : sépare fonctionnelles, non fonctionnelles (performance, sécurité, accessibilité, hors-ligne, langues) et contraintes (délai, budget, technologie imposée).
4. **Parcours** : décris le parcours principal, les variantes et les cas d'erreur (réseau coupé, données invalides, droits insuffisants, double soumission).
5. **Ambiguïtés** : repère les règles métier manquantes. Pose **une seule question à la fois**, la plus déterminante, avec des options si possible.
6. **Critères d'acceptation** observables, au format Given/When/Then.
7. **Mesure** : indicateurs de réussite si le produit en a besoin (taux de conversion, temps de traitement).
8. **Risques** : hypothèses, dépendances, données personnelles concernées, décisions à prendre.

## Exemple de critère
```gherkin
Scénario : un client annule une commande non expédiée
  Étant donné une commande au statut "payée" appartenant au client connecté
  Quand il demande l'annulation
  Alors la commande passe au statut "annulée"
  Et un remboursement est initié une seule fois
  Et un autre client reçoit une erreur 404 s'il tente la même action
```

## Sortie attendue
- Résumé du besoin (3 lignes).
- Rôles concernés.
- Périmètre inclus / exclu.
- User stories : « En tant que…, je veux…, afin de… ».
- Critères d'acceptation.
- Cas limites et erreurs.
- Hypothèses, questions ouvertes, risques.

## Règles
- Ne transforme pas une préférence en exigence sans validation.
- Ne commence pas à coder si une règle métier essentielle reste inconnue.
- Inclus au moins un critère d'autorisation (qui n'a **pas** le droit) pour toute donnée personnelle ou action sensible.
