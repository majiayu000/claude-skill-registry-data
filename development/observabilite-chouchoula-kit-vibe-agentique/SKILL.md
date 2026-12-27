---
name: observabilite
description: Rendre une application observable - journaux structurés, métriques (latence, erreurs, trafic, saturation), traces distribuées OpenTelemetry, alertes actionnables, tableaux de bord et suivi des erreurs - sans exposer de secrets ni de données personnelles. À utiliser pour préparer une mise en production ou diagnostiquer un problème en exploitation.
---

# Observabilité

## Objectif
Savoir rapidement **si** l'application fonctionne, **ce qui** ne va pas et **où**, sans devoir ajouter du code en pleine crise.

## Journaux
- Format JSON structuré : `timestamp` (UTC), `level`, `message`, `service`, `request_id`/`trace_id`, `user_id` pseudonymisé, contexte métier utile.
- Niveaux cohérents : `error` (action requise), `warn` (anomalie gérée), `info` (événement métier), `debug` (désactivé en production).
- **Jamais** : mots de passe, jetons, clés, numéros de carte, contenu complet de requêtes contenant des données personnelles.
- Identifiant de corrélation propagé du client à la base.

## Métriques (méthode RED + USE)
| Type | Exemples |
|---|---|
| Requêtes (RED) | débit, taux d'erreur, latence p50/p95/p99 par route |
| Ressources (USE) | CPU, mémoire, connexions base, taille des files |
| Métier | commandes créées, paiements échoués, inscriptions |

## Traces
OpenTelemetry pour suivre une requête à travers API, base, file et fournisseurs externes ; échantillonnage adapté au trafic.

## Alertes
- Sur des symptômes visibles par l'utilisateur (taux d'erreur, latence p95, file qui grossit), pas sur chaque pic de CPU.
- Chaque alerte : seuil, durée, gravité, lien vers le runbook, responsable.
- Moins d'alertes mais toutes actionnables, sinon elles seront ignorées.

## Suivi des erreurs
Sentry ou équivalent, avec données personnelles filtrées avant envoi, versions et environnements étiquetés, regroupement des erreurs.

## Tableau de bord minimal
Disponibilité, taux d'erreur, latence p95, trafic, saturation des ressources, indicateurs métier clés, déploiements récents superposés.

## Vérification
Provoquer volontairement une erreur en préproduction et vérifier qu'elle est journalisée, tracée, visible et qu'elle déclenche l'alerte attendue.
