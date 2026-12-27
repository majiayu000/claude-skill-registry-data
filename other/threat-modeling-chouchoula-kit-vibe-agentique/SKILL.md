---
name: threat-modeling
description: Modéliser les menaces d'une application ou d'une fonctionnalité avec STRIDE - diagramme de flux, actifs, frontières de confiance, scénarios d'abus, priorisation et contrôles vérifiables. À utiliser avant un changement sensible ou au début d'un audit de sécurité.
---

# Modélisation des menaces (STRIDE)

## Objectif
Identifier ce qui peut mal tourner avant que cela n'arrive, et relier chaque menace à un contrôle testable.

## Procédure
1. **Périmètre** : application entière ou fonctionnalité (connexion, paiement, téléversement, géolocalisation, administration).
2. **Diagramme de flux de données** en Mermaid : acteurs externes, processus, stockages, flux, frontières de confiance (navigateur ↔ API, API ↔ base, API ↔ fournisseur).
3. **Actifs** : comptes et sessions, données personnelles, paiements, positions, secrets, disponibilité, intégrité des données métier.
4. **STRIDE** sur chaque flux qui traverse une frontière :

| Catégorie | Question | Exemples |
|---|---|---|
| Spoofing | Peut-on se faire passer pour quelqu'un ? | vol de jeton, webhook non signé |
| Tampering | Peut-on modifier des données ? | prix envoyé par le client, rôle modifiable |
| Repudiation | Peut-on nier une action ? | paiement sans journal d'audit |
| Information disclosure | Peut-on lire ce qu'on ne devrait pas ? | IDOR, erreurs verbeuses, journaux |
| Denial of service | Peut-on rendre le service indisponible ? | pas de limite de débit, requêtes coûteuses |
| Elevation of privilege | Peut-on obtenir plus de droits ? | route admin sans contrôle serveur |

5. **Scénarios d'abus métier** : fraude, contournement de quota, énumération, abus de promotions.
6. **Priorisation** : vraisemblance × impact (élevé / moyen / faible), justifiée.
7. **Contrôles** : existant (preuve dans le code) ou recommandé, et test qui le vérifie.

## Registre des menaces
| ID | Élément | STRIDE | Scénario | Vraisemblance | Impact | Contrôle existant | Contrôle recommandé | Test |
|---|---|---|---|---|---|---|---|---|
| T-01 | API commandes | I | B lit la commande de A via l'id | élevée | élevé | aucun | filtre par userId | test 404 inter-utilisateurs |

## Exemple de diagramme
```mermaid
flowchart LR
  U[Client mobile] -- HTTPS + JWT --> API
  subgraph Confiance serveur
    API --> DB[(PostgreSQL)]
    API --> Q[File de tâches]
  end
  API -- webhook signé --> PSP[Prestataire de paiement]
```

## Règles
Aucune exploitation. Les tests actifs nécessitent autorisation, périmètre, environnement et fenêtre explicites dans le profil. Signale les zones non analysées.
