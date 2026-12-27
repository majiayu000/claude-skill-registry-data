---
name: conception-api
description: Concevoir une API REST ou GraphQL claire et durable - ressources, verbes, codes HTTP, erreurs normalisées, pagination, filtres, versionnement, idempotence, contrat OpenAPI. À utiliser avant de créer ou de modifier des endpoints publics ou partagés entre équipes.
---

# Conception d'API

## Objectif
Une API prévisible, documentée et évolutive sans casser ses consommateurs.

## REST : conventions
| Action | Méthode | Chemin | Succès |
|---|---|---|---|
| Lister | GET | `/orders?status=paid&limit=20&cursor=…` | 200 |
| Lire | GET | `/orders/{id}` | 200 |
| Créer | POST | `/orders` | 201 + `Location` |
| Remplacer / modifier | PUT / PATCH | `/orders/{id}` | 200 |
| Supprimer | DELETE | `/orders/{id}` | 204 |
| Action métier | POST | `/orders/{id}/cancel` | 200 ou 202 |

- Ressources au pluriel, en minuscules, identifiants opaques (UUID) plutôt que séquentiels exposés.
- Codes d'erreur : 400 entrée invalide, 401 non authentifié, 403 interdit, 404 introuvable (aussi pour ne pas révéler l'existence d'une ressource d'autrui), 409 conflit, 422 règle métier, 429 trop de requêtes, 5xx erreur serveur.

## Erreurs normalisées (RFC 9457 « Problem Details »)
```json
{ "type": "https://api.example/errors/validation", "title": "Données invalides",
  "status": 400, "detail": "Le champ quantity doit être positif",
  "errors": [{ "field": "quantity", "message": "doit être > 0" }] }
```
Jamais de pile d'appels, de requête SQL ou de chemin serveur dans la réponse.

## Listes
Pagination obligatoire (curseur pour les gros volumes, `limit` plafonné), tri et filtres sur liste blanche de champs, réponse avec `next_cursor`.

## Évolution
- Ajouts compatibles : nouveaux champs optionnels, nouveaux endpoints.
- Changements cassants : nouvelle version (`/v2` ou en-tête), période de dépréciation annoncée (`Deprecation`, `Sunset`).
- Ne jamais changer le sens d'un champ existant.

## Fiabilité
- Idempotence des créations sensibles (paiement, commande) via l'en-tête `Idempotency-Key`.
- Délais d'expiration, limites de taille des corps, limitation de débit documentée (`RateLimit-*`).

## Contrat
Décrire l'API en OpenAPI 3.1 (ou schéma GraphQL) dans le dépôt, générer types et clients si possible, tester le contrat en CI.

## GraphQL : points d'attention
Limiter profondeur et complexité, désactiver l'introspection en production si l'API n'est pas publique, autorisation dans les résolveurs (pas seulement sur la requête racine), éviter les N+1 (DataLoader).

## Sécurité
Voir la skill `api-authentication-authorization` : authentification, contrôle d'accès par objet, affectation de masse, CORS.
