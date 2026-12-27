---
name: secure-architecture
description: Évaluer et concevoir une architecture sécurisée - frontières de confiance, identité, autorisation centralisée, isolation multi-tenant, chiffrement, gestion des clés et des secrets, exposition réseau, résilience - en lien avec OWASP ASVS 5.0 et NIST SSDF. À utiliser pour une revue de conception ou un choix technique sensible.
---

# Architecture sécurisée

## Principes
- **Moindre privilège** pour les utilisateurs, services, jetons et comptes de base de données.
- **Défense en profondeur** : plusieurs contrôles indépendants (validation, autorisation, RLS, pare-feu).
- **Échec sécurisé** : en cas d'erreur, refuser plutôt qu'autoriser.
- **Client non fiable** : toute décision de sécurité se prend côté serveur.
- **Sécurité par défaut** : configuration initiale restrictive, ouverture explicite.
- **Simplicité** : moins de composants, moins de surface d'attaque.

## Grille de revue
| Domaine | Points à vérifier |
|---|---|
| Frontières de confiance | composants exposés, authentification service-à-service, réseau privé, administration isolée |
| Identité | fournisseur, hachage (argon2id/bcrypt/scrypt), MFA, récupération de compte, durée et révocation des jetons |
| Autorisation | modèle (RBAC/ABAC/propriété), point de décision centralisé, contrôle sur l'objet, isolation des locataires |
| Données | classification, TLS partout, chiffrement au repos, gestion des clés (KMS), minimisation, conservation |
| Secrets | gestionnaire de secrets, injection à l'exécution, rotation, aucun secret côté client |
| Exposition | CORS, en-têtes (CSP, HSTS), webhooks signés, téléversements isolés, limites de débit |
| Résilience | quotas, délais d'expiration, disjoncteurs, sauvegardes chiffrées et testées |
| Journalisation | événements de sécurité tracés, intégrité des journaux, pas de données sensibles |
| Chaîne de livraison | branches protégées, revue obligatoire, CI avec porte de sécurité, artefacts signés |

## Correspondances
- ASVS 5.0 : choisir les exigences du niveau du profil (L1/L2/L3) et marquer chacune Pass / Fail / N-A justifié / Non testé.
- SSDF 1.1 : PW.1 (concevoir pour la sécurité), PW.2 (revoir la conception), PS.1 (protéger le code), PO.5 (environnements sécurisés).

## Livrable
Tableau des domaines (conforme à l'intention / écart / non évalué), constats avec preuve, recommandations classées par réduction de risque et effort, risques acceptés à faire valider par un humain.

## Règles
Distinguer ce qui est prouvé par le code de ce qui est déduit de la documentation. Ne pas recommander d'outil ou de service sans justifier le besoin.
