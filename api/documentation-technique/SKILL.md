---
name: documentation-technique
description: Rédiger ou mettre à jour une documentation technique utile (README, guide d'installation, API, ADR, CHANGELOG, runbook) à partir du code réel, avec des commandes vérifiées. À utiliser après un changement visible ou pour rendre un projet utilisable par d'autres.
---

# Documentation technique

## Objectif
Permettre à quelqu'un qui découvre le projet de l'installer, l'utiliser et le modifier sans te demander.

## Types de documents
| Document | Contenu minimal |
|---|---|
| README | à quoi sert le projet, captures, démarrage rapide en moins de 5 commandes, configuration, scripts, structure, contribution, licence |
| Guide d'installation | prérequis avec versions, étapes par système, variables d'environnement (noms et rôle, jamais les valeurs), vérification |
| Documentation d'API | endpoints, authentification, schémas, codes d'erreur, exemples de requête et de réponse ; OpenAPI de préférence |
| ADR | contexte, options, décision, conséquences |
| CHANGELOG | format « Keep a Changelog », versions SemVer, sections Ajouté / Modifié / Corrigé / Supprimé / Sécurité |
| Runbook | symptôme, diagnostic, action, retour arrière, contact |

## Procédure
1. Lis le code, les scripts (`package.json`, `Makefile`) et la configuration : la documentation décrit ce qui existe, pas ce qui devrait exister.
2. Vérifie chaque commande documentée en l'exécutant, ou marque-la clairement « non vérifiée ».
3. Écris pour le lecteur visé : débutant (étapes détaillées) ou contributeur (architecture, conventions).
4. Utilise des exemples copiables, des tableaux pour les options, des diagrammes Mermaid pour les flux.
5. Mets à jour la documentation dans le même changement que le code.

## Règles
- Aucune valeur de secret, URL interne ou donnée personnelle dans la documentation.
- Dates absolues (« 18 décembre 2026 ») plutôt que relatives (« récemment »).
- Supprime la documentation obsolète plutôt que de la laisser contredire le code.
