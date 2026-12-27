---
name: design-critique-audit
description: Critiquer et noter une interface de façon structurée - grille sur 100 (hiérarchie, mise en page, typographie, couleur, cohérence, utilisabilité, accessibilité, contenu, finitions, performance perçue), détection des défauts typiques des interfaces générées par IA, priorisation des corrections. À utiliser pour relire un écran, une page ou une PR d'interface.
---

# Critique et audit de design

## Méthode
1. **Contexte** : à qui s'adresse l'écran, quelle tâche principale, quel ton (`DESIGN.md` s'il existe).
2. **Voir le rendu réel** : capture aux tailles réelles (mobile 375 px, tablette 768 px, ordinateur 1 440 px), pas seulement le code.
3. **Premier regard (5 secondes)** : qu'est-ce qu'on remarque en premier ? Est-ce l'élément le plus important ?
4. **Grille détaillée** ci-dessous.
5. **Priorisation** : ce qui gêne la tâche d'abord, l'esthétique ensuite.

## Grille de notation (/100)
| Critère | Points | Questions |
|---|---|---|
| Hiérarchie | 15 | une action principale évidente ? ordre de lecture clair ? |
| Mise en page et espacement | 12 | échelle respectée ? groupes lisibles ? air suffisant ? alignements ? |
| Typographie | 10 | 1–2 polices, échelle cohérente, lisibilité, longueur de ligne |
| Couleur | 10 | palette maîtrisée, contraste, sens des couleurs d'état |
| Cohérence | 10 | composants et jetons réutilisés, mêmes motifs partout |
| Utilisabilité | 15 | heuristiques respectées, retours, prévention des erreurs |
| Accessibilité | 12 | clavier, focus, libellés, contrastes, cibles tactiles |
| Contenu et microcopie | 8 | textes clairs, boutons explicites, états vides utiles |
| Finitions | 5 | états complets, arrondis et ombres cohérents, icônes homogènes |
| Performance perçue | 3 | squelettes, pas de saut de mise en page, réactivité |

Échelle : 90+ prêt à livrer · 75–89 bon, corrections ciblées · 60–74 correct mais générique ou incohérent · < 60 à retravailler.

## Défauts typiques des interfaces générées par IA
- Dégradés violet-bleu par défaut, lueurs, verre dépoli partout sans raison.
- Police par défaut choisie par habitude, sans intention ; tout centré.
- Cartes identiques en grille de trois avec icône + titre + phrase vague.
- Émojis utilisés comme icônes ; icônes de familles différentes.
- Texte de remplissage générique (« Révolutionnez votre flux de travail »), chiffres inventés.
- Ombres et arrondis excessifs, bordures partout, contrastes faibles gris sur gris.
- États vide, erreur et chargement absents ; boutons « Valider » ou « Envoyer » génériques.
- Animations décoratives sans fonction, sans respect de `prefers-reduced-motion`.

## Défauts concrets à chercher (vus dans les refontes d'interfaces réelles)
- Texte posé sur une photo chargée sans voile ni dégradé.
- Texte gris ou à opacité réduite sur un fond coloré (rendu terne).
- Libellés répétés partout (« Prix : », « Site : ») et bordures autour de tout.
- Ombres qui se remarquent avant le contenu ; une seule taille d'ombre pour tous les niveaux.
- Champs trop bas (< 40 px) ou de la même largeur quelle que soit la saisie ; icônes de champ plus voyantes que le texte.
- Composants natifs du navigateur non stylés (cases, radios, listes) à côté de composants soignés.
- Onglets en arc-en-ciel où l'onglet actif ne se distingue pas ; onglets qui font défiler au lieu de changer la vue ; défilement détourné.
- Mobile : cartes imbriquées, sections qui défilent dans deux directions, barre du bas à plus de 5 onglets, état actif signalé par un seul changement, barre qui chevauche l'indicateur d'accueil.
- États vides absents ou réduits à « Aucune donnée ».

## Mesurer au lieu d'estimer
- Contrastes : `node .agents/skills/design-ui-fondamentaux/scripts/contraste.mjs "<texte>" "<fond>"` pour chaque paire douteuse ; reporter le ratio exact dans le rapport.
- Tailles : relever les vraies valeurs (taille de police, hauteur des cibles tactiles) dans le code ou l'inspecteur.

## Format du rapport
```
Note : 68/100 (correct mais générique)
Premier regard : l'œil va au visuel décoratif, pas au bouton « Payer ».
[Bloquant] Contraste du texte secondaire 2,8:1 (min. 4,5:1) — écran Paiement.
[Important] Trois boutons de même poids sur l'accueil : garder « Envoyer de l'argent » en primaire.
[Suggestion] Remplacer les émojis du menu par la famille d'icônes du projet.
À conserver : formulaire d'inscription clair, états de chargement soignés.
```

## Outils complémentaires du kit
- `impeccable` : `/impeccable critique`, `/impeccable audit`, `/impeccable polish` et détection d'anti-modèles.
- `web-design-guidelines` : vérification ligne par ligne contre les règles d'interface web de Vercel.
- `ui-ux-pro-max` : règles par priorité et recherche dans 141 recommandations UX.
- `accessibilite-ux` : audit WCAG 2.2 AA.
