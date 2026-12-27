---
name: authentification-comptes
description: Mettre en place une vraie authentification des utilisateurs dans une application web ou mobile - choix entre bibliothèque (Better Auth…) et service géré (Supabase Auth, Firebase Auth, Clerk, Auth0), inscription, connexion, hachage Argon2id, sessions et cookies sûrs, jetons mobiles, double authentification et clés d'accès (passkeys), mot de passe oublié, limitation des tentatives, journal des connexions suspectes, routes administrateur verrouillées. À utiliser pour créer ou relire les comptes utilisateurs, la connexion ou les rôles d'une application.
---

# Authentification des comptes

## Le principe
Ne jamais inventer son propre système de connexion. Prendre une **solution éprouvée**, la brancher correctement, et vérifier sur le serveur, à chaque requête, **qui** appelle et **ce qu'il a le droit de faire**. Le contrôle d'accès dans le détail (rôles, contrôle par objet, JWT d'API) est dans `api-authentication-authorization` ; cette skill couvre la mise en place des comptes.

## Choisir la solution (vérifié le 19 décembre 2026)
| Besoin | Choix conseillé | Remarque |
|---|---|---|
| Application avec base Supabase ou Firebase | **Supabase Auth** ou **Firebase Auth** | Coupler aux règles d'accès de la base (RLS, règles Firebase), sinon l'authentification ne protège rien |
| Application Node/TypeScript qui garde ses données | **Better Auth** (bibliothèque, données chez vous) | Auth.js a rejoint Better Auth en septembre 2025 et ne reçoit plus que des correctifs de sécurité ; Lucia n'est plus qu'un guide depuis mars 2025 |
| Équipe pressée, entreprises clientes (SSO, SAML) | **Clerk**, **Auth0**, **WorkOS** (services gérés) | Coût par utilisateur actif, dépendance au fournisseur |
| Django, Laravel, Rails | Le système intégré du framework (`django.contrib.auth`, Laravel Fortify/Breeze, Devise) | Activer ses protections plutôt que les contourner |
Écrire la décision dans un ADR (`architecture-logicielle`). Vérifier la documentation à jour de la solution choisie avant de coder.

## Les règles non négociables
1. **Mots de passe** : hachés avec **Argon2id** (au minimum m = 19 Mio, t = 2, p = 1, selon l'OWASP) ; scrypt à défaut ; bcrypt seulement sur un système existant, coût ≥ 10 et attention à sa limite de 72 octets. Jamais MD5, SHA-1, SHA-256 seuls (règle **DUR006** du scanner).
2. **Longueur plutôt que complexité** (NIST SP 800-63B-4) : au moins **15 caractères** si le mot de passe est le seul facteur, 8 avec double authentification ; accepter au moins 64 caractères, les espaces et l'Unicode ; pas de règles « une majuscule, un chiffre » ; refuser les mots de passe connus comme fuités ; pas de changement forcé périodique.
3. **Sessions web** : cookie `HttpOnly`, `Secure`, `SameSite=Lax` (ou `Strict`), préfixe `__Host-` si possible ; identifiant de session **renouvelé à la connexion** ; expiration d'inactivité et absolue ; déconnexion qui **invalide côté serveur** (règles **DUR003**, **DUR014**).
4. **Mobile** : jeton d'accès court et jeton de renouvellement **avec rotation**, rangés dans le **Keychain / Keystore** (Expo SecureStore, flutter_secure_storage), jamais dans AsyncStorage ou SharedPreferences en clair. Connexion sociale par le flux **OAuth 2 + PKCE** dans le navigateur du système.
5. **Limitation des tentatives** sur connexion, inscription, mot de passe oublié et codes : par IP **et** par compte, avec ralentissement progressif plutôt que blocage définitif (règle **DUR012**).
6. **Messages identiques** pour « compte inconnu » et « mauvais mot de passe », et pour « mot de passe oublié » (pas d'énumération des comptes, règle **MAIL004**).
7. **Réinitialisation** : jeton aléatoire (`crypto.randomBytes(32)`), stocké **haché**, à usage unique, **expiration courte (15 à 60 min)**, invalide les sessions ouvertes après changement ; lien construit avec `APP_URL`, jamais l'en-tête Host (voir `emails-transactionnels`).
8. **Routes administrateur** : vérification du rôle **sur le serveur**, dans un middleware commun appliqué à tout le préfixe `/admin` ; refus par défaut ; masquer un bouton côté client ne protège rien (règle **DUR013**).
9. **Journal de sécurité** : connexions réussies et échouées, réinitialisations, changement de mot de passe, d'e-mail ou de rôle, activation de la double authentification ; avec horodatage, identifiant de compte, IP, appareil ; **jamais** le mot de passe ni le jeton. Alerte sur rafale d'échecs ou connexion depuis un nouveau pays (règle **DUR019**, skill `observabilite`).

## Double authentification et clés d'accès
- Proposer en priorité les **clés d'accès (passkeys, WebAuthn)** : résistantes à l'hameçonnage, rien à retenir. Garder une méthode de secours.
- Codes TOTP (application d'authentification) en second ; codes de récupération à usage unique, hachés.
- Le SMS reste un dernier recours (détournement de carte SIM) ; s'il est nécessaire, passer par un agrégateur de messages et limiter les envois.
- Exiger une ré-authentification récente pour les actions sensibles : changer d'e-mail, de mot de passe, supprimer le compte, payer.

## Parcours et textes
Inscription courte (e-mail + mot de passe ou clé d'accès, le reste plus tard), afficher le mot de passe à la demande, autoriser les gestionnaires de mots de passe (`autocomplete="username"`, `"current-password"`, `"new-password"`, `"one-time-code"`), messages d'erreur utiles sans fuite d'information (voir `ux-writing-microcopy`).

Code d'exemple Node (Argon2id, session, limitation, middleware admin, journal) : [references/exemples-node.md](references/exemples-node.md).

## Vérifier
- `node .kit/kit.mjs scan` : règles DUR003, DUR006, DUR012, DUR013, DUR014, DUR019 et MAIL003 à MAIL005.
- Tests automatiques : mauvais mot de passe refusé ; même réponse pour compte inconnu ; 6e tentative ralentie ; route `/admin` refusée sans le rôle (403) et sans session (401) ; jeton de réinitialisation refusé après usage et après expiration ; cookie de session avec `HttpOnly; Secure; SameSite`.
- Revue par `api-security-auditor` (contrôle par objet, affectation de masse, élévation de rôle).

## Limites
Les offres et les recommandations évoluent : vérifier la documentation de la solution et l'OWASP à jour. Les agents ne créent pas de compte chez un fournisseur d'authentification et ne saisissent aucun secret ; l'utilisateur crée les clés et les range dans les variables d'environnement.
