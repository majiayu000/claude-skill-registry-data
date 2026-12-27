---
name: revue-code
description: Relire un changement (diff, branche, pull request) pour détecter bugs, régressions, failles, manques de tests et problèmes de maintenabilité, avec remarques classées et vérifiées. À utiliser avant commit, merge ou livraison.
---

# Revue de code

## Objectif
Empêcher les défauts d'atteindre la production, avec des remarques précises, vérifiées et actionnables.

## Préparer
- Périmètre : `git diff`, `git diff --staged`, `git diff main...HEAD` ou la pull request.
- Intention : ticket, description, critères d'acceptation.
- Contexte : lis les appelants, les tests et les contrats autour des lignes modifiées.

## Grille de lecture (dans cet ordre)
1. **Exactitude** : logique, conditions inversées, cas limites, valeurs nulles, erreurs avalées, concurrence, dates et fuseaux, arrondis monétaires, unités.
2. **Sécurité** : autorisation sur l'objet, validation serveur, injections, XSS, secrets, données personnelles dans les journaux, dépendances ajoutées.
3. **Contrats et compatibilité** : API publique, schéma, migrations, événements, configuration, comportement supprimé.
4. **Tests** : présents, pertinents, capables d'échouer, couvrant les erreurs et les droits.
5. **Performance** : N+1, boucles imbriquées sur des grandes listes, chargement de données inutiles, absence de pagination.
6. **Maintenabilité** : lisibilité, duplication, taille des fonctions, nommage, cohérence avec le dépôt.
7. **Exploitation** : journaux utiles, gestion des erreurs, drapeaux de fonctionnalité, documentation mise à jour.

## Format d'une remarque
```
[Bloquant] src/orders/service.ts:84
Problème : la commande est récupérée par id sans filtrer sur l'utilisateur.
Scénario : l'utilisateur B annule la commande 123 de l'utilisateur A.
Correction : where: { id, userId: currentUser.id } + test « B reçoit 404 ».
```

## Niveaux
- **Bloquant** : bug, faille ou perte de données ; à corriger avant merge.
- **Important** : risque réel ou dette significative ; à corriger rapidement.
- **Suggestion** : amélioration facultative ; ne bloque pas.

## Verdict
`approuvé` · `approuvé avec réserves` · `changements requis`, avec la liste des bloquants.

## Règles
Vérifie chaque remarque dans le code avant de l'écrire. Pas de remarque de goût personnel présentée comme un défaut. Le relecteur n'est jamais l'auteur du changement.
