---
name: paiements-agregateurs
description: Intégrer des paiements dans une application web ou mobile via des agrégateurs (Stripe, Adyen, PayPal, Flutterwave, Paystack, CinetPay, pawaPay, dLocal, Antom/Alipay+, Razorpay, Xendit, Mercado Pago, Mollie…) pour accepter cartes, portefeuilles et mobile money partout dans le monde, de façon sûre - montant fixé par le serveur, notifications (webhooks) vérifiées, idempotence, clés secrètes hors du client, remboursements, achats intégrés des stores. À utiliser pour ajouter un paiement, choisir un agrégateur ou relire une intégration de paiement.
---

# Paiements via agrégateurs

## Principe : un agrégateur, jamais un opérateur en direct
L'application ne parle **qu'à des agrégateurs** (prestataires qui regroupent cartes, portefeuilles électroniques, virements et mobile money derrière une seule API). On n'intègre pas un réseau de mobile money ou une banque en direct : chaque pays a ses moyens de paiement, et un client à Paris, Shanghai, Lagos ou São Paulo ne paie pas de la même façon. L'agrégateur affiche à chacun les moyens de son pays, gère les licences, la conformité des cartes (PCI DSS) et le change.

Choisir l'agrégateur selon **où sont les clients**, pas selon où est l'entreprise : voir [references/agregateurs-par-region.md](references/agregateurs-par-region.md). Une application mondiale combine souvent un agrégateur international (cartes, Apple Pay, Google Pay, Alipay, WeChat Pay) et un agrégateur régional là où les moyens locaux dominent (mobile money en Afrique, Pix au Brésil, UPI en Inde…).

## Architecture qui ne laisse pas de trou
```mermaid
sequenceDiagram
  participant C as Client (app ou navigateur)
  participant S as Ton serveur
  participant A as Agrégateur
  C->>S: Commander (identifiant de commande, jamais de montant)
  S->>S: Calcule le montant depuis la base (prix, quantité, taxes, devise)
  S->>A: Crée le paiement (clé secrète, montant, devise, référence unique, clé d'idempotence)
  A-->>C: Page de paiement hébergée / SDK / demande sur le téléphone
  A->>S: Notification (webhook) signée
  S->>S: Vérifie la signature, relit le statut chez l'agrégateur, compare montant + devise + référence
  S->>S: Marque payé une seule fois (événement déjà traité = ignoré)
  S-->>C: Confirmation (le client ne décide jamais qu'il a payé)
```

## Les 10 règles (le scanner `node .kit/kit.mjs scan` en vérifie une partie)
1. **Montant calculé par le serveur** à partir de la commande en base. Le client envoie un identifiant de commande, jamais un prix. *(scanner : PAY004)*
2. **Clés secrètes uniquement côté serveur** (variables d'environnement, gestionnaire de secrets). Dans l'application mobile ou le navigateur, seulement la clé publique (`pk_…`, clé publique de l'agrégateur). Jamais de secret dans une variable `NEXT_PUBLIC_`, `EXPO_PUBLIC_`, `VITE_`. *(PAY001, PAY002 : bloquants)*
3. **Notification vérifiée** : signature contrôlée avec la méthode documentée de l'agrégateur, sur le corps brut, en temps constant ; puis **nouvelle lecture du statut** par l'API de l'agrégateur avant de livrer. Comparer montant, devise et référence avec la commande. Détails par agrégateur : [references/notifications-et-verification.md](references/notifications-et-verification.md). *(PAY003)*
4. **Idempotence** : une clé d'idempotence à la création ; à la réception, enregistrer l'identifiant d'événement et ignorer un événement déjà traité (contrainte unique en base). *(PAY005)*
5. **Le retour du client n'est pas une preuve** : la page « merci » ou le retour du SDK affichent un état « en cours de vérification » jusqu'à la notification vérifiée.
6. **États explicites** : `créé → en attente → réussi | échoué | expiré | annulé | remboursé`. Le mobile money et les virements sont **asynchrones** (le client valide sur son téléphone, parfois plusieurs minutes) : prévoir l'attente, l'expiration et la relance.
7. **Montants en unités entières** (centimes, ou unité sans décimale comme XOF, XAF, JPY : se fier à la liste de devises de l'agrégateur). Jamais de nombre à virgule flottante pour de l'argent. Devise toujours stockée avec le montant.
8. **Numéros de téléphone au format international (E.164)** pour le mobile money ; laisser l'agrégateur détecter l'opérateur quand il le propose.
9. **Remboursements et litiges** gérés côté serveur, avec journal d'audit. Certains moyens (portefeuilles, mobile money) ne remboursent pas automatiquement : prévoir un versement (payout) ou une procédure manuelle.
10. **Environnements séparés** : clés de test en développement, clés live seulement en production ; un endpoint de notification distinct par environnement.

## Biens numériques dans une application mobile
Pour vendre du contenu ou un abonnement **numérique** consommé dans l'application, les stores imposent souvent leur système d'achat intégré, avec des exceptions qui changent selon le pays et l'année. Les biens et services physiques (courses, transport, livraison) passent par l'agrégateur. Détails et points à vérifier : [references/achats-dans-les-applications.md](references/achats-dans-les-applications.md).

## Expérience de paiement
- Montant, devise, frais et total affichés **avant** validation ; qui paie les frais, sans ambiguïté.
- Moyens de paiement du pays du client en premier (l'agrégateur le fait souvent automatiquement).
- Mobile money : expliquer « Validez la demande sur votre téléphone », afficher un compte à rebours, proposer « Renvoyer la demande ».
- Échec : dire si le compte a été débité ou non ; proposer un autre moyen.
- Reçu avec référence, date, statut ; partageable.
Voir aussi `design-mobile-app` (section argent et confiance) et `ux-writing-microcopy`.

## Choisir et changer d'agrégateur sans tout réécrire
Isoler l'agrégateur derrière une interface interne (`creerPaiement`, `verifierNotification`, `lireStatut`, `rembourser`). Le reste de l'application ne connaît que ces fonctions et vos propres statuts. Cela permet d'ajouter un deuxième agrégateur pour une région ou de basculer en cas de panne.

## Vérification avant livraison
- [ ] `node .kit/kit.mjs scan` puis `node .kit/kit.mjs gate` : aucun constat PAY bloquant ; les indices PAY003 à PAY005 sont examinés et confirmés ou écartés avec le contrôle nommé (méthode de `security-audit-reporting`).
- [ ] Tests automatisés : notification à signature invalide → refusée sans effet ; même notification reçue deux fois → un seul crédit ; montant modifié par le client → ignoré ; paiement expiré → commande non livrée.
- [ ] Test de bout en bout en mode test de l'agrégateur, pour chaque moyen de paiement proposé (carte, portefeuille, mobile money).
- [ ] Agent `api-security-auditor` sur les routes de paiement ; `reviewer-code` sur le diff.

## Limites
- Les agents ne créent pas de compte marchand, n'acceptent pas de conditions et ne déclenchent aucun paiement réel : ces actions reviennent à l'utilisateur.
- Les couvertures, frais et règles des stores évoluent : vérifier la documentation officielle à jour avant de choisir.
