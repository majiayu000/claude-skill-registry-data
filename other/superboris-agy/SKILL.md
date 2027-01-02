---
name: superboris-agy
description: Rulează o sarcină SuperBoris exclusiv cu agy prin herdr.
---

Dacă utilizatorul cere execuție, rulează `uv run --script ~/.claude/skills/graf/scripts/graf.py superboris-agy <sarcină>`, cu sarcina ca un singur argument. La un graf pregătit, fixează `rulare.profil: superboris-agy` înainte de analiză și rulare. Folosește numai herdr și familia selectată; la eroare nu trece la alt transport sau altă familie de modele. Nu folosi subagenți nativi ca scurtătură. Respectă oprirea pentru aprobarea planului și opțiunile explicite ale utilizatorului. Dacă mesajul doar discută metoda, nu porni nimic.
