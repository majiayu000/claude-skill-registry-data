---
name: performance-optimisation
description: Mesurer puis améliorer les performances (Core Web Vitals, taille de bundle, rendu, requêtes base de données, N+1, cache, latence API, mobile) avec des mesures avant et après. À utiliser face à une lenteur constatée ou avant une montée en charge.
---

# Performance et optimisation

## Règle d'or
Mesurer d'abord, optimiser ensuite, mesurer encore. Une optimisation sans mesure est une supposition.

## Démarche
1. **Symptôme précis** : quelle page, quelle route, quel appareil, quelle donnée, à quel volume ?
2. **Mesure de référence** reproductible (outil, conditions, chiffres).
3. **Profilage** pour trouver le vrai goulot d'étranglement.
4. **Une optimisation à la fois**, la plus rentable d'abord.
5. **Mesure après**, et test de non-régression fonctionnelle.

## Front web
| Indicateur | Bon seuil | Leviers |
|---|---|---|
| LCP | ≤ 2,5 s | image principale optimisée et préchargée, rendu serveur, CDN |
| INP | ≤ 200 ms | moins de JavaScript sur le fil principal, découpage des tâches longues |
| CLS | ≤ 0,1 | dimensions réservées pour images et encarts, polices maîtrisées |

Outils : Lighthouse, WebPageTest, onglet Performance, analyseur de bundle (`vite-bundle-visualizer`, `@next/bundle-analyzer`). Leviers : chargement différé des routes, images modernes (AVIF/WebP) et dimensionnées, suppression des dépendances lourdes, mémoïsation ciblée, virtualisation des longues listes.

## Mobile
Démarrage à froid, taille de l'application, listes virtualisées (`FlatList` bien configurée), images en cache, travail hors du fil principal, réseau lent et hors-ligne testés sur un appareil réel d'entrée de gamme.

## Backend et base de données
- `EXPLAIN ANALYZE` sur les requêtes lentes ; index adaptés aux filtres et tris réels.
- Suppression des N+1 (jointures, `include`, chargement groupé).
- Pagination, sélection des seules colonnes utiles.
- Cache (HTTP, Redis) avec stratégie d'invalidation explicite.
- Travaux lourds en tâche de fond (file de messages).
- Pool de connexions dimensionné, délais d'expiration partout.

## Compte rendu
Mesure avant, changement, mesure après (mêmes conditions), compromis introduits (complexité, cache à invalider), ce qui reste à surveiller.
