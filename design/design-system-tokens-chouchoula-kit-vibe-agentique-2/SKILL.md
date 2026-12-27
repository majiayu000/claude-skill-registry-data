---
name: design-system-tokens
description: Créer ou documenter un système de design - jetons (couleurs, typographie, espacements, rayons, ombres, mouvements), thèmes clair et sombre, composants réutilisables et fichier DESIGN.md partagé par les agents ; intégration Tailwind CSS, shadcn/ui, CSS variables, React Native et Flutter. À utiliser au démarrage d'un projet ou quand l'interface devient incohérente.
---

# Système de design et jetons

## Pourquoi
Sans système, chaque écran réinvente ses couleurs et ses espacements, et les agents IA produisent des interfaces incohérentes. Un système de design donne **une seule source de vérité** que les humains et les agents respectent.

## 1. Jetons (design tokens) en trois niveaux
| Niveau | Exemple | Rôle |
|---|---|---|
| Primitifs | `blue-600 = #2563EB`, `space-4 = 16px` | valeurs brutes |
| Sémantiques | `color-primary = blue-600`, `color-danger`, `surface`, `text-muted` | sens, indépendant de la valeur |
| Composants | `button-primary-bg = color-primary` | usage précis |

Les composants n'utilisent **que** des jetons sémantiques ou de composant, jamais de valeur brute (`#2563EB` en dur est un défaut).

## 2. Jetons minimaux à définir
- **Couleurs** : primaire, secondaire/accent, neutres (échelle de 10), états (succès, avertissement, erreur, info), surfaces (fond, carte, superposition), texte (principal, secondaire, désactivé, sur primaire), bordures, focus.
- **Typographie** : familles, échelle de tailles, graisses, interlignes, espacement des lettres pour les grands titres.
- **Espacement** : échelle de 4 ou 8.
- **Rayons** : 3 à 4 valeurs (petit, moyen, grand, plein).
- **Ombres / élévations** : 3 à 5 niveaux.
- **Mouvement** : durées (100, 200, 300 ms) et courbes d'accélération.
- **Points de rupture** : par exemple 640, 768, 1 024, 1 280 px.

### Construire la gamme de couleurs
Partir de la couleur principale de la marque et dériver 9–10 nuances (50 → 900) : les nuances claires servent de fonds, les foncées de textes. Gris légèrement teintés vers la couleur principale. Couleurs d'état déclinées de la même façon (fond clair, bordure, texte foncé). Vérifier chaque paire texte/fond avec `design-ui-fondamentaux/scripts/contraste.mjs`.

### Ombres
Définir 4–5 niveaux d'élévation, chacun composé de deux ombres (une courte et nette, une longue et douce), par exemple :
`--shadow-1: 0 1px 2px rgb(15 23 42 / .08), 0 1px 3px rgb(15 23 42 / .06);`
`--shadow-3: 0 4px 6px rgb(15 23 42 / .07), 0 10px 20px -5px rgb(15 23 42 / .10);`

## 3. Thèmes clair et sombre
- Le thème sombre n'est pas une inversion : fonds très foncés (pas noir pur, éventuellement teintés), surfaces **plus claires** quand elles s'élèvent (les ombres ne se voient plus), bordures moins contrastées, couleurs vives et pastilles désaturées, contrastes revérifiés.
- Seuls les jetons sémantiques changent entre thèmes ; les composants restent identiques.

## 4. Mise en œuvre
- **Web** : variables CSS (`--color-primary`) + configuration Tailwind qui les référence ; avec shadcn/ui, adapter ses variables plutôt que de surcharger chaque composant.
- **React Native** : objet de thème typé + fournisseur de contexte ; respect du mode sombre système.
- **Flutter** : `ThemeData` et `ColorScheme` Material 3, extensions de thème pour les jetons personnalisés.
- **Figma** : variables et modes alignés sur les mêmes noms que le code.

## 5. Composants
Pour chaque composant : rôle, variantes (primaire, secondaire, fantôme, destructif), tailles, états (normal, survol, focus, actif, désactivé, chargement), règles d'accessibilité, exemples de bon et de mauvais usage.
Commencer par : bouton, champ, sélection, case/interrupteur, carte, modale/feuille, notification, onglets, tableau ou liste, état vide.

## 6. Le fichier `DESIGN.md` (à la racine du projet)
Document court que tout agent lit avant de toucher à l'interface :
```markdown
# DESIGN.md — <Projet>
## Intention : 3 adjectifs (ex. sobre, chaleureux, fiable) et le public visé
## Jetons : lien vers le fichier source (tokens.css / theme.ts) + tableau résumé
## Typographie : familles, échelle, usages
## Composants : liste et emplacement dans le code
## Règles : ce qu'on fait / ce qu'on ne fait jamais (ex. pas d'émoji comme icône, pas de dégradé violet)
## Références : captures ou maquettes validées
```
La skill tierce `impeccable` sait générer ce fichier depuis le code existant (`/impeccable document`) ; `ui-ux-pro-max` peut proposer un système complet de départ (`--design-system`).

## Règles
- Toute nouvelle valeur passe par un jeton, sinon c'est une dette.
- Documenter une décision une fois dans `DESIGN.md` plutôt que la rappeler à chaque demande.
