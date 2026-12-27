---
name: ux-writing-microcopy
description: Écrire les textes d'interface (microcopie) - boutons, titres, libellés, aides, messages d'erreur, états vides, confirmations, notifications, onboarding - clairs, courts, cohérents et localisés en français. À utiliser pour rédiger ou relire les textes d'un écran ou d'un parcours.
---

# Rédaction d'interface (UX writing)

## Principes
1. **Clair avant d'être malin** : l'utilisateur doit comprendre sans relire.
2. **Court** : supprimer chaque mot qui n'aide pas à agir.
3. **Utile** : dire quoi faire ensuite.
4. **Cohérent** : un même concept porte toujours le même nom (« cotisation » partout, pas « versement » ailleurs).
5. **Humain** : ton poli et direct ; tutoiement ou vouvoiement choisi une fois pour toutes.

## Boutons
- Verbe à l'infinitif + objet : « Créer la tontine », « Envoyer 5 000 FCFA », « Enregistrer les modifications ».
- Éviter « OK », « Valider », « Soumettre », « Cliquez ici ».
- Dans une confirmation, le bouton répète l'action : « Supprimer le membre » / « Annuler », pas « Oui » / « Non ».

## Messages d'erreur
Structure : **ce qui s'est passé** + **pourquoi (si utile)** + **comment corriger**, sans blâmer l'utilisateur ni afficher de code technique.
| À éviter | À préférer |
|---|---|
| « Erreur 422 » | « Le numéro doit contenir 9 chiffres. » |
| « Entrée invalide » | « Saisissez une date au format JJ/MM/AAAA. » |
| « Échec de la transaction » | « Le paiement n'a pas abouti. Votre compte n'a pas été débité. Réessayez ou choisissez un autre moyen. » |

## États vides
Expliquer ce qui apparaîtra ici + proposer la première action : « Aucun trajet pour l'instant. Commandez votre première moto en 30 secondes. » [Commander]

## Confirmations et notifications
- Confirmation précise : « Cotisation de 10 000 FCFA envoyée à Grâce. » plutôt que « Succès ! ».
- Notification : utile, actionnable, jamais insistante ; l'utilisateur peut régler la fréquence.

## Formulaires
- Libellé court au-dessus du champ ; aide seulement si nécessaire (« Nous l'utilisons uniquement pour les reçus. »).
- Champs facultatifs signalés « (facultatif) » plutôt que les obligatoires marqués d'astérisques partout.

## Localisation (français)
- Espaces insécables avant « : ; ! ? » et dans les montants (« 10 000 FCFA »), guillemets « », dates JJ/MM/AAAA, heures 14 h 30.
- Prévoir des textes 20–30 % plus longs qu'en anglais dans les maquettes.
- Pas de texte dans les images ; textes externalisés dans des fichiers de traduction.

## Ton selon le contexte
Argent, sécurité, erreurs : sobre et rassurant. Réussite, accueil : chaleureux mais bref. Jamais d'humour dans un message d'erreur ou de paiement.

## Livrable
Tableau écran → élément → texte actuel → texte proposé → raison, plus un mini-lexique des termes du produit.
