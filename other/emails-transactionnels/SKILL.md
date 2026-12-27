---
name: emails-transactionnels
description: Envoyer depuis une application les e-mails transactionnels (vérification d'adresse, réinitialisation de mot de passe, lien magique, code à usage unique, reçu, confirmation de commande, alerte de sécurité) de façon fiable et sûre - fournisseur d'envoi par API, SPF, DKIM et DMARC, file d'envoi, rebonds et plaintes, jetons sûrs, modèles lisibles et accessibles, tests locaux. À utiliser pour ajouter ou relire un envoi d'e-mail, quand les e-mails arrivent en spam ou pour préparer la mise en production.
---

# E-mails transactionnels

## Le principe
Un e-mail transactionnel est **déclenché par une action de l'utilisateur ou un événement de son compte** et lui est utile tout de suite : vérifier son adresse, réinitialiser un mot de passe, recevoir un reçu, être prévenu d'une connexion inhabituelle. Il doit arriver **vite, dans la boîte de réception**, et ne jamais servir d'arme à un attaquant (lien piégé, jeton devinable, fuite d'informations).

Il se distingue de l'e-mail **marketing** (lettres d'information, promotions), qui exige un consentement et un désabonnement en un clic. Les deux ne partent jamais du même flux : un taux de plaintes élevé sur le marketing ferait tomber les e-mails de mot de passe en spam.

## Ce que demandent Gmail, Yahoo et Microsoft (vérifié le 19 décembre 2026)
- **Tout expéditeur** vers Gmail : SPF **ou** DKIM, connexion TLS, enregistrements DNS directs et inverses valides, taux de spam bas.
- **Plus de 5 000 messages par jour** vers Gmail (depuis février 2024) ou vers Outlook.com, Hotmail et Live (depuis le 5 mai 2025) : SPF **et** DKIM **et** DMARC (au moins `p=none`), avec un domaine `From:` **aligné** sur SPF ou DKIM. Chez Microsoft, les messages non conformes vont d'abord dans les indésirables, puis peuvent être rejetés.
- Pour les messages commerciaux : désabonnement en un clic (en-têtes `List-Unsubscribe` et `List-Unsubscribe-Post`) et demandes traitées vite.
- Garder le taux de plaintes pour spam sous 0,1 % (Google) et ne jamais atteindre 0,3 %.
Configurer SPF, DKIM et DMARC **dès le premier envoi**, même à faible volume : c'est la condition pour arriver en boîte de réception. Détails et enregistrements DNS : [references/delivrabilite-et-dns.md](references/delivrabilite-et-dns.md).

## Architecture
```mermaid
flowchart LR
  A[Action utilisateur] --> S[Serveur : crée le message]
  S --> Q[(File d'envoi)]
  Q --> W[Tâche d'envoi : nouvelle tentative, clé d'idempotence]
  W --> P[Fournisseur d'envoi par API]
  P --> B[Boîte du destinataire]
  P -- notifications signées --> H[Serveur : rebonds, plaintes, livrés]
  H --> L[(Liste de suppression)]
```
1. **Toujours depuis le serveur.** La clé d'API du fournisseur reste dans les variables d'environnement du serveur ; jamais dans l'application mobile, le navigateur ou une variable `NEXT_PUBLIC_` (règles MAIL001 et MAIL002 du scanner).
2. **Par une file d'envoi** (tâche en arrière-plan) : la requête de l'utilisateur ne doit pas attendre le fournisseur ; nouvelles tentatives avec attente croissante ; **clé d'idempotence** pour ne pas envoyer deux fois le même reçu.
3. **Derrière une interface interne** (`envoyerEmail({ a, modele, donnees })`) pour pouvoir changer de fournisseur ; choix du fournisseur : [references/fournisseurs-et-outils.md](references/fournisseurs-et-outils.md).
4. **Notifications du fournisseur** (rebond, plainte, livré) reçues par un webhook **dont la signature est vérifiée**, comme pour les paiements. Une adresse en rebond définitif ou qui s'est plainte va dans une **liste de suppression** : on ne lui écrit plus.
5. **Journaux sans contenu** : identifiant du message, modèle, statut, horodatage ; jamais le corps de l'e-mail ni le jeton.
6. **Sous-domaine dédié** (`notifications.exemple.com` pour le transactionnel, un autre pour le marketing) pour séparer les réputations.

## Sécurité des liens et des codes
| Règle | Pourquoi |
|---|---|
| Jeton aléatoire cryptographique d'au moins 128 bits (`crypto.randomBytes(32)`) | Un jeton devinable donne accès au compte (MAIL005). |
| Stocker **l'empreinte** du jeton (SHA-256), jamais le jeton | Une fuite de la base ne donne pas les liens valides. |
| Usage unique, expiration courte (15 à 60 minutes pour une réinitialisation), invalidé après changement de mot de passe | Limite la fenêtre d'attaque. |
| Lien construit à partir d'une **adresse de base configurée** (`APP_URL`), jamais de l'en-tête `Host` | Sinon un attaquant fait envoyer un lien vers son domaine et vole le jeton (MAIL003). |
| Même réponse que le compte existe ou non (« Si un compte existe, un e-mail a été envoyé ») | Évite de révéler qui a un compte (MAIL004). |
| Limitation de débit par adresse et par IP | Empêche de bombarder une boîte et de deviner les codes. |
| Données de l'utilisateur **échappées** dans le HTML, retours à la ligne retirés des en-têtes | Évite l'injection de contenu et d'en-têtes. |
| Jamais de mot de passe, de clé ou de donnée sensible complète dans un e-mail | Un e-mail circule et reste stocké. |
| Alerte envoyée à l'**ancienne** adresse quand l'e-mail ou le mot de passe change | L'utilisateur peut réagir à un piratage. |

Catalogue des e-mails, contenu et code d'exemple : [references/modeles-et-securite.md](references/modeles-et-securite.md).

## Contenu qui arrive et qui se lit
- Expéditeur reconnaissable (`Mini boutique <commandes@notifications.exemple.com>`), adresse de réponse lue par quelqu'un ; pas de `noreply` agressif.
- Objet qui dit ce qui se passe (« Votre code de connexion : 482913 », « Reçu de votre commande n°1042 »), texte d'aperçu renseigné.
- Version **texte** en plus du HTML ; HTML simple, largeur d'environ 600 px, `lang`, textes alternatifs, contraste suffisant, lisible en mode sombre et sans images.
- Une action principale, en bouton **et** en lien texte ; liens sur votre propre domaine, jamais de raccourcisseur d'URL.
- Langue de l'utilisateur ; dates, montants et devises formatés pour lui (voir `ux-writing-microcopy`).

## Tester
- **En local**, capturer les e-mails sans rien envoyer : Mailpit (serveur SMTP de test, port 1025, interface web 8025), ou le mode test du fournisseur.
- **Tests automatiques** : le modèle rend bien les données (et les échappe), le lien utilise `APP_URL`, le jeton est à usage unique et expire, la réponse « mot de passe oublié » est identique pour un compte inconnu.
- **Avant la production** : vérifier SPF, DKIM et DMARC avec l'outil du fournisseur ; envoyer vers Gmail, Outlook et Yahoo et regarder les en-têtes `Authentication-Results` ; suivre Google Postmaster Tools.
- `node .kit/kit.mjs scan` lance le scanner `emails` (règles MAIL001 à MAIL005) avec les autres.

## Hors de portée
Les campagnes marketing (consentement, segmentation, désabonnement) et les SMS ou messages WhatsApp de secours relèvent d'autres outils ; si un code doit arriver même sans e-mail, prévoir un second canal via un agrégateur de messages.

## Limites
Les règles des messageries et les offres des fournisseurs évoluent : vérifier leur documentation à jour avant la mise en production. Les agents ne créent pas de compte chez un fournisseur et ne modifient pas les DNS : ces actions reviennent à l'utilisateur.
