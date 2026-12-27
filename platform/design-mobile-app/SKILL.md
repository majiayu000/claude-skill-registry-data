---
name: design-mobile-app
description: Concevoir des écrans d'application mobile (iOS, Android, React Native, Flutter, Expo) - barre de navigation du bas, zone du pouce, une tâche par écran, feuilles du bas (bottom sheets), gestes, états vides, conventions Apple HIG et Material 3, hors-ligne, réseau lent, téléphones d'entrée de gamme, paiement mobile. À utiliser quand on demande « fais l'écran mobile », « adapte au téléphone », « la navigation de l'app », ou pour critiquer une app mobile.
---

# Design d'application mobile

## Idée centrale
Sur mobile, l'utilisateur est pressé, distrait, souvent d'une seule main, avec un réseau instable. Chaque écran doit servir **une** tâche, atteignable avec le pouce.

## 1. Ergonomie physique
- **Zone du pouce** : les actions fréquentes en bas de l'écran (barre d'onglets, bouton principal), les actions rares ou dangereuses en haut.
- **Cibles tactiles** : au moins 44×44 pt (iOS) ou 48×48 dp (Android), avec au moins 8 dp entre deux cibles.
- Bouton principal pleine largeur en bas des formulaires et des étapes de paiement.
- Respecter les zones sûres (encoche, barre de navigation système, barre d'accueil iOS).

## 2. Navigation
| Modèle | Quand l'utiliser |
|---|---|
| Barre d'onglets en bas (3 à 5 onglets) | sections principales de même importance |
| Pile (écran → détail) | parcours hiérarchique, avec retour système fonctionnel |
| Feuille modale / bottom sheet | tâche courte qui ne fait pas quitter le contexte |
| Menu latéral (tiroir) | seulement pour des sections secondaires nombreuses |

- L'onglet actif est visible ; chaque onglet garde son propre historique.
- Le geste ou bouton retour d'Android et le balayage retour d'iOS doivent fonctionner partout.
- Pas plus de 3 niveaux de profondeur pour une tâche courante.

### Barre de navigation du bas (onglets)
C'est la zone la plus touchée de l'application : chaque choix compte.
- **3 à 5 onglets** (5 au maximum ; 3–4 est idéal). Au-delà : transformer la navigation en page d'accueil qui liste les sections, et libérer le bas pour une grande barre de recherche ou un bouton d'action.
- Seulement les **destinations principales et fréquentes** : accueil, recherche, création, messages, profil. Jamais : aide, déconnexion, mentions légales (elles vont dans le profil ou un menu).
- Pas de bouton retour, de logo ou d'éléments habituellement en haut : cela contredit les habitudes des utilisateurs.
- Une action centrale (créer, commander, envoyer) peut être mise en avant au milieu.
- **Libellés sous les icônes** dès que le public est peu habitué aux applications (cas fréquent : mettre des libellés par défaut). Libellés courts, sur une seule ligne, 11–12 px minimum.
- Icônes simples et connues (loupe pour la recherche), environ 24 px, cible tactile ≥ 44 px.
- **État actif évident : au moins deux changements visuels** (icône pleine + couleur, ou couleur + libellé en gras). Changer seulement le texte ne suffit pas.
- Pas de cadres autour des onglets : sobriété.
- Respecter l'indicateur d'accueil (la barre système en bas d'iPhone et des Android sans boutons) : la barre de navigation reste **au-dessus**, sans chevauchement.
- Les actions de la barre peuvent changer selon le contexte (en édition, la barre disparaît au profit des outils d'édition).

### Disposer le contenu
- **Un écran = une chose** (sauf l'accueil). Pour ajouter quelque chose, créer un nouvel écran plutôt que d'entasser.
- Sur ordinateur on dispose en lignes **et** en colonnes ; sur mobile, chaque section va dans **une seule direction** : liste verticale ou carrousel horizontal, pas les deux.
- Quatre briques suffisent : cartes, textes/liens, images, champs. Éviter les cartes dans des cartes (marges sur marges) : grouper avec l'espace.
- Les tailles ne rétrécissent pas sur mobile : texte de base ~17 pt sur iOS, souvent plus grand que sur ordinateur.
- **Feuille du bas (bottom sheet)** pour une tâche courte sans quitter le contexte (choisir un modèle, filtrer, confirmer) : titre, éventuellement recherche, valider/fermer, fermeture par glissement.

### Gestes
- Glisser vers la droite pour revenir ; glisser vers le bas pour fermer une feuille ; appui long = menu contextuel (équivalent du clic droit), avec le reste de l'écran flouté.
- Les gestes accélèrent les habitués mais ne remplacent jamais un bouton visible pour une action importante ; les enseigner au premier usage.

### États vides (deux sortes)
- **Premier usage** : écran vide simple qui met en avant l'action principale (le bouton +) et une courte explication.
- **Aucun résultat** : reconnaître qu'il n'y a rien pour ces mots, proposer des corrections (faute de frappe, filtres trop stricts) et un moyen de sortir de l'état vide.

## 3. Conventions de plateforme
- **iOS (Human Interface Guidelines)** : grands titres qui se réduisent au défilement, bouton retour en haut à gauche, feuilles modales, police système (SF), taille de texte dynamique.
- **Android (Material 3)** : barre supérieure, bouton d'action flottant pour l'action principale si pertinent, barre de navigation inférieure, surfaces et élévations, police système (Roboto ou celle de l'appareil).
- Une app multiplateforme peut partager son identité visuelle, mais doit respecter les gestes, le retour et les composants système attendus de chaque plateforme.

## 4. Contenu et saisie
- Une idée par écran ; les longs formulaires deviennent des étapes avec indicateur de progression.
- Claviers adaptés : numérique pour téléphone, montants et codes ; e-mail ; date via sélecteur natif.
- Remplissage automatique (code SMS, adresse, mot de passe) activé.
- Texte courant 15–17 pt minimum, respect de la taille de police choisie par l'utilisateur.
- Listes longues : virtualisées, avec chargement progressif et « tirer pour actualiser ».

## 5. Réseau lent, hors-ligne et appareils modestes
Indispensable pour un public dont les données mobiles coûtent cher et dont les téléphones sont d'entrée de gamme :
- Afficher immédiatement ce qui est en cache, puis rafraîchir (ne jamais bloquer l'écran sur un chargement).
- Squelettes de chargement plutôt que roues infinies ; délai d'expiration et bouton « Réessayer ».
- Mettre en file les actions faites hors-ligne et les synchroniser au retour du réseau, avec un statut clair (« En attente d'envoi »).
- Images compressées et redimensionnées côté serveur, chargement à la demande ; option « économie de données ».
- Taille de l'application et mémoire maîtrisées ; tester sur un téléphone d'entrée de gamme réel, pas seulement sur l'émulateur.

## 6. Argent et confiance (paiement mobile, tontine, transferts)
- Montant toujours affiché en grand, avec la devise (FCFA, XAF), et récapitulatif avant validation : destinataire, montant, frais, total.
- Confirmation explicite pour toute sortie d'argent ; protection par code ou biométrie.
- Reçu clair après l'opération (référence, date, statut), partageable.
- Statuts compréhensibles : « En cours », « Réussi », « Échoué — votre compte n'a pas été débité ».
- Jamais d'ambiguïté sur qui paie les frais.

## 7. Retours et états
- Retour haptique léger sur les actions importantes (si disponible).
- Messages courts en bas de l'écran (snackbar/toast) pour les confirmations, avec « Annuler » si l'action est réversible.
- États vides utiles : expliquer et proposer la première action (« Aucune cotisation. Créer une tontine »).
- Demander une permission (localisation, notifications, contacts) **au moment** où elle sert, en expliquant pourquoi.

## Liste de contrôle
- [ ] Actions principales dans la zone du pouce ; cibles ≥ 44 pt / 48 dp.
- [ ] Navigation par onglets ou pile cohérente ; retour système fonctionnel.
- [ ] Écrans testés en hors-ligne et en 3G lente.
- [ ] Taille de police système respectée ; contraste vérifié.
- [ ] Opérations d'argent : récapitulatif, confirmation, reçu, statuts clairs.
- [ ] Barre du bas : 3–5 onglets, libellés, état actif avec deux changements visuels, au-dessus de l'indicateur d'accueil.
- [ ] Une tâche par écran ; une seule direction de défilement par section ; pas de cartes imbriquées.
- [ ] États vides « premier usage » et « aucun résultat » conçus.
- [ ] Testé sur un vrai appareil Android d'entrée de gamme et, si possible, sur iOS (aperçu sur téléphone, par exemple avec l'application miroir de l'outil de maquette).
