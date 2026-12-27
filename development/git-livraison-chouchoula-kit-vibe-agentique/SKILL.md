---
name: git-livraison
description: Préparer une livraison propre avec Git - vérification de l'état, commits logiques au format Conventional Commits, branche, pull request, changelog et version - sans pousser ni fusionner sans accord. À utiliser en fin de tâche.
---

# Git et livraison

## Objectif
Un historique lisible et une livraison vérifiée, sans action distante non autorisée.

## Avant de committer
1. `git status` et `git diff` : uniquement les changements voulus ; aucun fichier généré, binaire inattendu, `.env`, clé ou dump de base.
2. Lint, types, tests et build passent ; résultats notés.
3. Porte de sécurité : `node .kit/kit.mjs gate`. Si elle bloque, la livraison s'arrête.

## Commits
Format Conventional Commits :
```
type(portée): résumé à l'impératif, 72 caractères maximum

Pourquoi ce changement, ce qu'il change pour l'utilisateur,
et toute précaution de déploiement.

Refs: #123
```
Types : `feat`, `fix`, `docs`, `refactor`, `test`, `perf`, `build`, `ci`, `chore`, `security`. Ajoute `!` et `BREAKING CHANGE:` pour un changement cassant.
Un commit = un objectif cohérent qui compile et passe les tests.

## Branches et pull requests
- Branche nommée `type/sujet-court` (`feat/annulation-commande`).
- Description de PR : contexte, changements, captures, comment tester, risques, migration, retour arrière, liste de contrôle (tests, docs, sécurité).
- Pull request petite et ciblée de préférence.

## Version et changelog
- SemVer : MAJEURE (cassant), MINEURE (fonctionnalité), CORRECTIF.
- `CHANGELOG.md` au format Keep a Changelog, section `[Non publié]` alimentée au fil de l'eau.

## Actions soumises à accord explicite
`git push`, `git push --force` (déconseillé), merge, création de tag ou de release, publication de paquet, déploiement. Le hook du kit refuse `git push --force` et applique la porte de sécurité avant tout `git push`.

## Règles
Ne réécris jamais un historique déjà partagé. Ne contourne pas les hooks (`--no-verify`) sans accord.
