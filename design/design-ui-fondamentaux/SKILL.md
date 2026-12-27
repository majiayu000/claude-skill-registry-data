---
name: design-ui-fondamentaux
description: Règles et recettes concrètes pour rendre une interface belle et lisible sans être designer - hiérarchie, espacement, typographie, couleur, contraste (script de vérification WCAG), ombres, texte sur photo, formulaires, boutons, tableaux, mode sombre. À utiliser quand on demande « rends ça plus beau », « ça fait amateur », « c'est illisible », « quelle couleur ou quelle police choisir », ou pour créer ou corriger un écran web ou mobile.
---

# Fondamentaux de l'interface (UI)

## Idée centrale
Une interface paraît professionnelle quand chaque décision visuelle suit un **système** : peu de tailles, peu de couleurs, des espacements réguliers, une hiérarchie évidente. L'amateurisme vient presque toujours de choix faits au cas par cas.

## 1. Commencer par la fonction, pas par le décor
- Dessine d'abord la fonctionnalité (le formulaire, la liste, l'action), pas la coque (menu, pied de page).
- Travaille en niveaux de gris au début : si l'écran fonctionne sans couleur, la couleur viendra renforcer, pas réparer.
- Conçois le contenu réel (vrais noms, vrais montants, textes longs) plutôt que du « Lorem ipsum ».

## 2. Hiérarchie visuelle
- Chaque écran a **une** action principale. Elle est la plus visible ; les actions secondaires sont plus discrètes (contour ou lien), les actions destructrices ne sont pas en rouge vif tant qu'elles ne sont pas l'action principale.
- La hiérarchie se fait avec trois leviers combinés : **taille, graisse, couleur**. Pour atténuer un texte, éclaircis sa couleur ou réduis sa graisse plutôt que de le rendre minuscule.
- Les libellés sont souvent secondaires : `Téléphone : 06 …` peut devenir la valeur seule, mise en valeur, avec un libellé discret.
- Désaccentue ce qui entoure l'élément important au lieu de surcharger l'élément lui-même.

## 3. Espacement
- Utilise une **échelle fixe** (multiples de 4 ou 8) : 4, 8, 12, 16, 24, 32, 48, 64, 96. N'invente jamais un 13 px.
- Commence avec **trop** d'espace, puis réduis. Le manque d'air est le défaut le plus fréquent.
- L'espace exprime les relations : plus d'espace **entre** les groupes qu'**à l'intérieur** d'un groupe (un libellé est plus proche de son champ que du champ précédent).
- Ne remplis pas toute la largeur : un texte se lit bien entre 45 et 75 caractères par ligne ; un formulaire n'a pas besoin de 1 400 px.

## 4. Typographie
- **Une** famille de police suffit (deux au maximum : titres et texte). Préfère une police système ou une police éprouvée et lisible.
- Échelle de tailles limitée, par exemple : 12, 14, 16, 18, 20, 24, 30, 36, 48. Texte courant : 16 px minimum sur le web, 15–17 pt sur mobile.
- Interligne : environ 1,5 pour le texte courant, plus serré (1,1–1,25) pour les grands titres.
- Deux ou trois graisses (normal, moyen ou demi-gras, gras). Évite les graisses très fines pour le texte courant.
- Aligne le texte à gauche (pour le français) ; le texte centré est réservé aux titres courts.

## 5. Couleur
- Construis une palette **avant** de coder : une couleur principale, une ou deux d'accent, des gris (8 à 10 nuances), et les couleurs d'état (succès, avertissement, erreur, information), chacune déclinée en plusieurs nuances (fond clair, bordure, texte, foncé).
- Gris légèrement teintés (vers le bleu ou la couleur principale) plutôt que gris purs.
- Contraste minimum : 4,5:1 pour le texte, 3:1 pour les grands textes et les icônes utiles (vérifier avec un outil).
- Ne transmets jamais une information **uniquement** par la couleur : ajoute une icône, un texte ou une forme.
- Sur fond coloré, utilise une teinte claire de la même couleur plutôt que du gris pour le texte secondaire.

## 6. Profondeur et séparation
- Les ombres expriment l'élévation : petite ombre pour une carte, plus grande pour une fenêtre au premier plan. Garde 3 à 5 niveaux d'ombre maximum.
- Pour séparer des éléments, préfère dans cet ordre : l'espace, une couleur de fond différente, puis seulement une bordure. Trop de bordures alourdit.
- Les couleurs de fond légèrement différentes suffisent souvent à grouper sans traits.

## 7. Images et icônes
- Icônes d'une **seule** famille, même épaisseur de trait, tailles cohérentes (16, 20, 24). Jamais d'émoji en guise d'icône d'interface.
- Texte sur image : ajoute un voile sombre ou un dégradé pour garantir le contraste.
- Images aux bonnes dimensions et formats modernes ; réserve leur espace pour éviter les sauts de mise en page.

## 8. Les états oubliés
Pour chaque composant, prévoir : normal, survol, focus (visible au clavier), actif, désactivé, chargement, vide, erreur, succès. Un écran sans état vide ni état d'erreur n'est pas terminé.

## 9. Finitions qui changent tout
- Arrondis cohérents (une seule échelle : 4, 8, 12, plein).
- Alignements stricts sur une grille ; aucun élément « presque » aligné.
- Accent de couleur discret (une bordure supérieure colorée, un badge) plutôt que de grands aplats.
- Chiffres alignés dans les tableaux (chiffres tabulaires), montants alignés à droite.

## Outils de la skill
- **Recettes détaillées** (couleur, typographie, formulaires, boutons, ombres, images, tableaux, mode sombre) : lire [references/recettes-visuelles.md](references/recettes-visuelles.md) quand un de ces sujets se pose.
- **Vérifier un contraste** au lieu de l'estimer : `node scripts/contraste.mjs "#64748B" "#FFFFFF" --corriger` (Node.js 18+). Le script indique la conformité AA/AAA et propose la couleur conforme la plus proche, de la même teinte. Option `--json` pour un résultat exploitable par un agent.

## Les 10 corrections les plus rentables
1. Une seule action principale, plus visible que tout le reste.
2. Plus d'espace, surtout entre les groupes.
3. Une police, une échelle de tailles ; grands titres resserrés (lettres −2 %, interligne 110–120 %).
4. Gamme de couleurs contrainte ; gris légèrement teintés.
5. Pas de gris sur fond coloré : une teinte du fond.
6. Supprimer les libellés évidents et les bordures inutiles.
7. Ombres plus douces, en deux couches, selon une échelle d'élévation.
8. Champs plus hauts, largeur adaptée à la saisie, icônes atténuées.
9. Tous les états (survol, focus, pressé, désactivé, chargement, vide, erreur).
10. Contrastes vérifiés avec le script.

## Liste de contrôle rapide
- [ ] Une seule action principale par écran, clairement dominante.
- [ ] Espacements issus d'une échelle, plus larges entre groupes qu'à l'intérieur.
- [ ] Une ou deux polices, une échelle de tailles, texte courant ≥ 16 px.
- [ ] Palette définie, contrastes vérifiés, aucune information portée par la seule couleur.
- [ ] Tous les états prévus, y compris vide, chargement et erreur.
- [ ] Rendu vérifié à la taille réelle sur mobile et sur ordinateur.
