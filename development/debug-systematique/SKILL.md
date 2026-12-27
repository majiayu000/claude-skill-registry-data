---
name: debug-systematique
description: Diagnostiquer un bug de manière méthodique - reproduire, observer, formuler des hypothèses, isoler la cause racine par élimination, corriger avec un test de non-régression. À utiliser face à une erreur, un comportement inattendu ou un test qui échoue.
---

# Débogage systématique

## Objectif
Trouver la **cause racine** prouvée, pas un contournement qui fait disparaître le symptôme.

## Procédure
1. **Reproduire** : commande, parcours ou données exactes qui provoquent le problème. Sans reproduction fiable, commence par l'obtenir (journaux, environnement, version).
2. **Observer** : message d'erreur complet, pile d'appels, journaux autour de l'horodatage, requêtes réseau, état des données. Lis l'erreur entière avant de conclure.
3. **Délimiter** : depuis quand ? Quel commit ? Quel environnement ? Quelles entrées ? `git log`, `git bisect` si une version fonctionnait.
4. **Hypothèses** : liste 2 à 5 causes possibles, classées par probabilité et coût de vérification.
5. **Éliminer** : une hypothèse à la fois, avec une expérience qui peut la réfuter (journal ciblé, test minimal, point d'arrêt, valeur forcée). Note le résultat.
6. **Prouver la cause** : tu dois pouvoir expliquer le mécanisme et le faire apparaître ou disparaître à volonté.
7. **Test de non-régression** qui échoue avant la correction.
8. **Corriger la cause**, puis relancer le test, la suite du module et les vérifications statiques.
9. **Nettoyer** les journaux de débogage temporaires.

## Pièges fréquents
- Cache (build, navigateur, CDN, ORM) et artefacts obsolètes.
- Différences d'environnement : variables, versions de Node/Python, fuseau horaire, locale.
- Asynchronisme : promesse non attendue, conditions de course, ordre des événements.
- Données : valeurs nulles, encodage, doublons, migrations non appliquées.
- Correctif qui masque : `try/catch` vide, valeur par défaut silencieuse, `any`, test désactivé.

## Compte rendu
Symptôme, reproduction, cause racine expliquée simplement, preuve, correctif, test ajouté, autres endroits potentiellement touchés par la même cause.
