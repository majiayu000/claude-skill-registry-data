---
name: evaluation-agents-skills
description: Évaluer et tester des agents et des skills comme du logiciel - tests de déclenchement des skills, revue d'un prompt d'agent « de son point de vue », analyse de trajectoire, cas d'essai avant/après, mesure de la qualité des résultats. À utiliser quand on demande « teste mes skills », « ma skill ne se déclenche pas », « la mauvaise skill est utilisée » ou « évalue cet agent ».
---

# Évaluer des agents et des skills

## 1. Déclenchement des skills
Une skill qui ne se déclenche pas, ou qui se déclenche à la place d'une autre, ne sert à rien.
1. Ouvrir `.kit/evals/declenchement.json` : liste de demandes réalistes et de la skill attendue pour chacune.
2. Pour chaque demande, en ne regardant **que les noms et descriptions** des skills (comme le fait l'outil), indiquer la skill qu'on choisirait.
3. Classer : correct / mauvaise skill / aucune skill.
4. Corriger les descriptions :
   - aucune skill → ajouter les mots et tournures de la demande ;
   - mauvaise skill → rendre les deux descriptions plus distinctes (préciser le domaine de chacune).
5. Ajouter au fichier chaque nouvelle demande réelle mal orientée : il devient un jeu de non-régression.

Dans Claude Code, vérifier aussi en conditions réelles : nouvelle session, poser la demande, observer la skill chargée ; en cas de problème de chargement, consulter le journal de `claude --debug`.

## 2. Revue d'un agent « de son point de vue »
Lire uniquement ce que l'agent recevra (description, prompt système, outils autorisés, message de lancement type) et répondre :
- La mission et les limites sont-elles claires ? Une consigne contredit-elle une autre ?
- Sait-il **quand s'arrêter** (format de sortie avec sections fixes) ?
- A-t-il les **moyens de vérifier** son travail (commandes de test, validateur, captures) ?
- Ses outils correspondent-ils exactement à son rôle (lecture seule si possible) ?
- Sa description dit-elle à l'agent principal quoi lui transmettre ?
- Apporte-t-il une consigne propre, ou n'est-il qu'un « expert » générique ?
Noter chaque point : ✅ / ⚠️ / ❌, avec la correction proposée.

## 3. Analyse de trajectoire
Sur une exécution réelle qui a mal tourné : relever chaque décision importante, l'information dont l'agent disposait à ce moment, et ce qui lui manquait. La correction vise presque toujours le contexte (prompt, description d'outil, données fournies), pas le modèle.

## 4. Cas d'essai avant / après
- Garder 3 à 10 demandes représentatives par agent, avec le résultat attendu (critères observables).
- Avant de modifier un agent ou une skill, noter le résultat actuel ; après, relancer les mêmes cas.
- Ne garder un changement que s'il améliore les cas sans en dégrader d'autres.

## 5. Indicateurs utiles
Taux de bon déclenchement, nombre d'allers-retours pour finir une tâche, erreurs détectées par la revue ou la porte de sécurité, note `auditeur-design`, temps et coût par tâche.

## Livrable
Tableau des tests (demande, attendu, obtenu, statut), corrections de descriptions ou de prompts proposées en diff, cas ajoutés au jeu de non-régression.
