---
name: securite-application
description: Intégrer la sécurité au quotidien du développement - contrôles essentiels (authentification, autorisation, validation, secrets, injections, XSS, CSRF, SSRF, journaux) à vérifier sur chaque changement exposé. À utiliser pour concevoir, coder ou relire une fonctionnalité sensible.
---

# Sécurité applicative au quotidien

## Objectif
Éviter les failles les plus courantes dès l'écriture du code. Pour un audit complet, utiliser l'agent `auditeur-securite`.

## Liste de contrôle par changement
**Entrées**
- [ ] Validation serveur de toute entrée (schéma, type, longueur, format), champs inconnus rejetés.
- [ ] Requêtes SQL/NoSQL paramétrées ; aucune commande shell construite avec des données externes.
- [ ] Chemins de fichiers et URL fournis par l'utilisateur contrôlés (traversée de répertoire, SSRF).
- [ ] Téléversements : type vérifié par contenu, taille limitée, stockage hors racine web, nom régénéré.

**Identité et accès**
- [ ] Authentification exigée sur toute route non publique.
- [ ] Autorisation vérifiée côté serveur **sur l'objet** (propriétaire, locataire, rôle).
- [ ] Champs sensibles non modifiables par le client (`role`, `price`, `ownerId`).
- [ ] Sessions et jetons : expiration, rotation, révocation, cookies `HttpOnly`, `Secure`, `SameSite`.

**Sorties**
- [ ] Échappement contextuel (HTML, attributs, JavaScript, URL) ; pas d'insertion HTML brute non assainie.
- [ ] Réponses sans champs internes (hachés, identifiants techniques, données d'autres utilisateurs).
- [ ] Messages d'erreur génériques côté client, détails seulement dans les journaux.

**Secrets et configuration**
- [ ] Aucun secret dans le code, les journaux, le bundle front ou l'application mobile.
- [ ] Mode débogage désactivé hors local ; CORS restreint ; en-têtes de sécurité (CSP, HSTS, X-Content-Type-Options).

**Abus et disponibilité**
- [ ] Limitation de débit sur connexion, inscription, réinitialisation, OTP et endpoints coûteux.
- [ ] Pagination et tailles maximales imposées.
- [ ] Idempotence des paiements et webhooks ; signature des webhooks vérifiée.

**Traçabilité**
- [ ] Journalisation des actions sensibles (connexion, changement de droits, paiement) sans données secrètes.

## Gravité indicative
Critique : prise de contrôle, accès massif aux données, exécution de code. Élevée : accès aux données d'un autre utilisateur, contournement d'authentification. Moyenne : fuite limitée, absence de limite de débit. Faible : durcissement manquant.

## Règles
Ne jamais afficher de secret. Aucun test intrusif sur un système tiers sans autorisation. Ne pas prétendre à une conformité sur la base d'une revue IA.
