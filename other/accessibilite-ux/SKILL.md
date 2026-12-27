---
name: accessibilite-ux
description: Rendre les interfaces web et mobiles accessibles et utilisables (WCAG 2.2 niveau AA) - sémantique, clavier, focus, contrastes, libellés, lecteurs d'écran, formulaires, mouvements, cibles tactiles - et le vérifier avec des outils et des tests. À utiliser pour créer ou relire un écran ou un composant.
---

# Accessibilité et expérience utilisateur

## Objectif
Une interface utilisable par tous, y compris au clavier, avec un lecteur d'écran, en basse vision ou sur un petit écran. Cible : WCAG 2.2 niveau AA.

## Liste de contrôle
**Structure**
- [ ] Éléments sémantiques (`button`, `a`, `nav`, `main`, `h1`…`h6` dans l'ordre), langue de la page déclarée.
- [ ] Un seul `h1` par page, titres décrivant le contenu.

**Clavier et focus**
- [ ] Tout est utilisable au clavier (Tab, Maj+Tab, Entrée, Espace, Échap).
- [ ] Focus visible, ordre logique, pas de piège ; focus géré à l'ouverture et à la fermeture des modales.

**Perception**
- [ ] Contraste ≥ 4,5:1 pour le texte, ≥ 3:1 pour le grand texte et les composants.
- [ ] L'information ne repose pas uniquement sur la couleur.
- [ ] Texte alternatif utile pour les images informatives, vide (`alt=""`) pour les décoratives.
- [ ] Zoom à 200 % sans perte de contenu ; mise en page fluide.
- [ ] Respect de `prefers-reduced-motion` ; pas de clignotement.

**Formulaires**
- [ ] Chaque champ a un libellé associé ; aides et erreurs reliées (`aria-describedby`).
- [ ] Messages d'erreur explicites, annoncés, sans effacer la saisie.
- [ ] Types de champs adaptés (`email`, `tel`) et `autocomplete`.

**Mobile**
- [ ] Cibles tactiles ≥ 44×44 pt (iOS) / 48×48 dp (Android).
- [ ] `accessibilityLabel`/`contentDescription` sur les icônes, rôles corrects, tailles de police dynamiques respectées.

**ARIA**
- N'utiliser ARIA que lorsqu'aucun élément natif ne convient ; un `div` cliquable n'est pas un bouton.

## Vérifier
- Contrastes : `node .agents/skills/design-ui-fondamentaux/scripts/contraste.mjs "<texte>" "<fond>" --corriger` (ratio exact et couleur conforme proposée).
- Automatique : axe-core (`@axe-core/playwright`, `jest-axe`), Lighthouse, eslint-plugin-jsx-a11y.
- Manuel : parcours complet au clavier, lecteur d'écran (NVDA, VoiceOver, TalkBack), zoom 200 %.
- Les outils automatiques détectent environ un tiers des problèmes : le test manuel reste nécessaire.

## UX : états à prévoir
Chargement (squelette), vide (avec action proposée), erreur (message humain + réessayer), succès (confirmation), hors-ligne (mobile).
