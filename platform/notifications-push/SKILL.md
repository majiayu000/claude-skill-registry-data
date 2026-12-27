---
name: notifications-push
description: Envoyer des notifications push utiles et sûres vers une application mobile ou web - Firebase Cloud Messaging (API HTTP v1), Apple Push Notification service, Expo Push, Web Push (VAPID, service worker), moment de la demande d'autorisation (Android 13 et plus, iOS, web), stockage et nettoyage des jetons d'appareil, contenu sans donnée sensible, préférences, fréquence et heures calmes, liens profonds, file d'envoi et tests. À utiliser pour ajouter, relire ou déboguer des notifications push.
---

# Notifications push

## Le principe
Une notification push est une **interruption** : elle doit être attendue, utile et à l'heure. Trop de notifications, une demande d'autorisation au premier lancement ou un contenu sans intérêt, et l'utilisateur coupe tout ou désinstalle (voir `comportement-utilisateurs`). Côté sécurité : **seul le serveur envoie**, et le contenu visible sur l'écran verrouillé ne révèle rien de sensible.

## Les canaux (vérifié le 19 décembre 2026)
| Cible | Service | À retenir |
|---|---|---|
| Android (et iOS via Firebase) | **Firebase Cloud Messaging, API HTTP v1** : `POST https://fcm.googleapis.com/v1/projects/<id>/messages:send` | Les anciennes API (clé serveur, XMPP) sont obsolètes depuis le 20 juin 2023 et fermées depuis juillet 2024 ; v1 utilise un **jeton d'accès OAuth court** obtenu avec le compte de service, jamais une clé fixe |
| iOS natif | **APNs** avec une clé d'authentification `.p8` (jeton JWT) | Environnement de développement et de production distincts |
| Application Expo | **Expo Push Service** (jeton `ExponentPushToken[…]`) | Simple pour démarrer ; vérifier les reçus (receipts) pour nettoyer les jetons morts |
| Navigateur | **Web Push** (clés VAPID + service worker) | Sur iPhone et iPad, seulement pour une **application web ajoutée à l'écran d'accueil** (iOS 16.4 et plus), et la demande doit suivre un geste de l'utilisateur |
Pour plusieurs canaux à la fois, un service comme OneSignal ou un agrégateur évite de tout coder ; garder une interface interne `envoyerNotification({ utilisateur, type, donnees })` pour pouvoir en changer.

## Autorisation : demander au bon moment
- **Android 13 et plus** : autorisation d'exécution `POST_NOTIFICATIONS` obligatoire ; **iOS** et **web** : demande système unique, difficile à reposer après un refus.
- Ne **jamais** demander au premier lancement. Demander **en contexte**, quand la valeur est évidente (« Être prévenu quand votre commande est livrée ? »), avec un écran d'explication à vous **avant** la boîte système, et un bouton « Plus tard ».
- Si l'utilisateur refuse : l'application marche quand même, et les réglages proposent de réactiver avec le chemin exact.

## Les règles
1. **Envoi depuis le serveur uniquement.** Le fichier du compte de service Firebase, la clé APNs `.p8`, la clé privée VAPID et le jeton d'accès Expo restent dans les secrets du serveur ; jamais dans l'application ni dans une variable `NEXT_PUBLIC_` / `EXPO_PUBLIC_` (détectés par gitleaks et la revue de code).
2. **Jetons d'appareil** : enregistrés par le serveur après connexion, liés au compte **et** à l'appareil, mis à jour à chaque lancement (ils changent), supprimés à la déconnexion et quand le service répond « jeton invalide / non enregistré » (FCM `UNREGISTERED`, APNs 410, Expo `DeviceNotRegistered`).
3. **Contenu sans donnée sensible** sur l'écran verrouillé : pas de montant détaillé, de code à usage unique complet, de diagnostic, de message privé. Afficher « Nouveau message de Paul » et montrer le contenu après ouverture et authentification. Ne jamais mettre de jeton de connexion dans les données de la notification.
4. **Lien profond vérifié** : la notification ouvre l'écran concerné ; l'application revérifie la session et les droits avant d'afficher (une notification peut être falsifiée sur un appareil compromis).
5. **Préférences par type** (commandes, messages, promotions), **heures calmes** selon le fuseau de l'utilisateur, plafond de fréquence ; les messages marketing exigent un consentement séparé.
6. **File d'envoi** avec nouvelles tentatives, **clé d'idempotence** (pas deux fois la même alerte), regroupement (`collapse_key`, `apns-collapse-id`, `tag`) pour remplacer au lieu d'empiler.
7. **Canaux Android** (importance, son) et catégories iOS définis dès le départ ; textes courts, verbe d'action, langue de l'utilisateur (`ux-writing-microcopy`).
8. **Journal** : identifiant d'envoi, type, statut, erreurs du service ; jamais le contenu complet ni le jeton entier.

Code d'exemple (FCM v1 en Node, Expo, Web Push VAPID, nettoyage des jetons) : [references/exemples.md](references/exemples.md).

## Vérifier
- Tests : jeton enregistré puis supprimé à la déconnexion ; réponse « non enregistré » → jeton effacé ; préférence « promotions » coupée → rien n'est envoyé ; heures calmes respectées ; contenu de l'écran verrouillé sans donnée sensible ; lien profond refusé sans session.
- Sur appareil réel : Android 13+ (refus puis réactivation), iPhone (application installée ou web app sur l'écran d'accueil), mode avion puis retour réseau.
- `node .kit/kit.mjs scan` : secrets dans le code client (gitleaks, règles MAIL001/MAIL002 pour les clés d'envoi), variables d'environnement documentées (DUR015).

## Limites
Les API des plateformes évoluent souvent : vérifier la documentation Firebase, Apple, Expo et MDN avant la mise en production. Les agents ne créent pas de projet Firebase, de clé APNs ni de compte chez un fournisseur : l'utilisateur le fait et range les clés dans les secrets du serveur.
