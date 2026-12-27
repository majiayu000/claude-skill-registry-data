---
name: design-ux-utilisabilite
description: Concevoir et évaluer l'utilisabilité d'une application ou d'un site - principes « ne pas faire réfléchir », affordances et retours, 10 heuristiques d'utilisabilité, lois de l'UX (Fitts, Hick, Jakob, Miller, proximité), parcours, formulaires et tests utilisateurs rapides. À utiliser pour concevoir un parcours, critiquer une interface ou préparer un test.
---

# Utilisabilité et expérience utilisateur (UX)

## Idée centrale
Les gens ne lisent pas : ils **balaient** l'écran, cliquent sur la première option plausible et continuent tant que ça marche. Une bonne interface est évidente au premier coup d'œil ; chaque question que l'utilisateur doit se poser (« c'est cliquable ? », « où suis-je ? ») est un coût.

## 1. Principes de base
- **Évidence** : un bouton ressemble à un bouton, un lien à un lien, un champ à un champ. Ce qui est cliquable doit le paraître (affordance).
- **Retour immédiat** : toute action produit une réaction visible en moins de 100 ms (état pressé, indicateur de chargement, message).
- **Correspondance avec le monde réel** : vocabulaire de l'utilisateur, pas celui de la base de données (« Mes commandes », pas « Entités Order »).
- **Contraintes** : empêcher l'erreur plutôt que l'expliquer (désactiver ce qui est impossible, proposer une liste plutôt qu'un champ libre).
- **Cohérence** : mêmes mots, mêmes emplacements, mêmes comportements partout.
- **Supprimer** : la moitié des mots d'une page peut souvent disparaître, puis la moitié de ce qui reste dans les textes d'aide.

## 2. Les 10 heuristiques d'évaluation (grille de critique)
1. Visibilité de l'état du système (où en est-on, que se passe-t-il ?).
2. Correspondance avec le langage et les habitudes de l'utilisateur.
3. Contrôle et liberté (annuler, revenir, quitter facilement).
4. Cohérence et respect des standards de la plateforme.
5. Prévention des erreurs.
6. Reconnaître plutôt que se souvenir (options visibles, historique, suggestions).
7. Flexibilité et efficacité (raccourcis pour les habitués).
8. Esthétique et design minimalistes (pas d'information inutile).
9. Aider à reconnaître, diagnostiquer et corriger les erreurs (messages clairs et constructifs).
10. Aide et documentation accessibles au bon moment.

Pour chaque problème : heuristique violée, écran, gravité (0 cosmétique → 4 bloquant), recommandation.

## 3. Lois de l'UX utiles au quotidien
| Loi | Ce qu'elle dit | Application |
|---|---|---|
| Fitts | une cible est plus rapide à atteindre si elle est grande et proche | boutons principaux larges, dans la zone du pouce sur mobile |
| Hick | plus il y a de choix, plus la décision est lente | limiter les options, mettre en avant une recommandation |
| Jakob | les utilisateurs passent leur temps sur d'autres sites | réutiliser les conventions connues (panier en haut à droite, onglets en bas sur mobile) |
| Miller | la mémoire de travail est limitée | regrouper par blocs (numéro en 06 12 34 56 78), étapes courtes |
| Proximité (Gestalt) | les éléments proches semblent liés | grouper par l'espace avant les bordures |
| Effet de position | on retient mieux le début et la fin d'une liste | placer l'essentiel en premier et en dernier |
| Doherty | une réponse sous ~400 ms garde l'utilisateur engagé | retour optimiste, squelettes de chargement |
| Pic-fin | on juge une expérience sur son meilleur moment et sa fin | soigner la confirmation finale (paiement, envoi) |
| Esthétique-utilisabilité | une interface belle est perçue comme plus facile | le soin visuel n'est pas cosmétique, mais il ne masque pas un vrai problème d'usage |
| Isolement (von Restorff) | l'élément différent des autres est retenu | rendre l'action clé visuellement distincte, avec parcimonie |
| Zeigarnik | on se souvient des tâches inachevées | barre de progression, « Profil complété à 60 % », brouillons conservés |
| Tesler (complexité irréductible) | une part de complexité ne disparaît pas, elle se déplace | la faire porter par le système (valeurs par défaut, calculs automatiques) plutôt que par l'utilisateur |
| Postel (robustesse) | accepter largement, renvoyer proprement | accepter « 06 12 34 56 78 », « 0612345678 », « +242… » et normaliser |
| Pareto (80/20) | 20 % des fonctions servent 80 % des usages | optimiser d'abord les parcours les plus fréquents |
| Rasoir d'Ockham | la solution la plus simple qui marche est préférable | retirer les étapes et options qui n'ajoutent rien |
| Région commune, connexion, similarité (Gestalt) | un cadre, un trait ou un style commun font percevoir un groupe | grouper par conteneur ou style ; distinguer clairement les liens du texte |
| Prägnanz | l'œil interprète les formes complexes au plus simple | formes et icônes simples, mises en page lisibles d'un coup d'œil |
| Parkinson | une tâche s'étire sur le temps disponible | formulaires courts, remplissage automatique, délais affichés |

## Signifiants
Une bonne interface **montre** comment elle fonctionne, sans mode d'emploi : un conteneur autour d'éléments indique qu'ils sont liés ; un élément surligné indique la sélection ; un texte grisé indique qu'il est inactif ; états de survol, pressé, focus et info-bulles complètent. Si une explication écrite est nécessaire pour comprendre une commande, le signifiant manque.

## 4. Navigation
- L'utilisateur doit toujours savoir : où il est, ce qu'il peut faire, comment revenir.
- Titre de page explicite, élément de menu actif visible, fil d'Ariane sur les sites profonds.
- Le bouton retour (navigateur ou système) doit fonctionner comme attendu.
- Recherche visible si le contenu est abondant.

## 5. Formulaires (le lieu de la plupart des abandons)
- Demander le minimum ; chaque champ doit être justifié.
- Un libellé visible au-dessus du champ (jamais seulement un texte d'exemple qui disparaît).
- Validation au bon moment : à la sortie du champ, pas à chaque frappe ; message à côté du champ, qui dit comment corriger.
- Clavier adapté (numérique pour le téléphone), remplissage automatique, format libre accepté (« 06 12 34 56 78 » comme « 0612345678 »).
- Bouton d'envoi explicite (« Créer mon compte », pas « Valider »), désactivé seulement si l'utilisateur comprend pourquoi.

## 6. Tester sans budget
- 5 utilisateurs suffisent pour trouver la majorité des problèmes importants d'un parcours.
- Donne une tâche réaliste (« Envoie 5 000 FCFA à ta sœur »), observe sans aider, note où il hésite.
- Corrige les 3 problèmes les plus graves, puis reteste.
- Test des 5 secondes : montre l'écran 5 secondes, demande ce qu'il a retenu et ce qu'il ferait ensuite.

## Livrable d'une revue UX
Parcours testé, problèmes classés par gravité avec heuristique, capture ou description, recommandation précise, et ce qui fonctionne déjà bien (à conserver).
