---
name: televersement-fichiers
description: Recevoir et servir les fichiers envoyés par les utilisateurs (photo de profil, pièce d'identité, justificatif, document, vidéo) de façon sûre - limite de taille et de nombre, liste blanche de types vérifiée sur le contenu réel, renommage, stockage privé hors du dossier public (S3, R2, Supabase Storage, Firebase Storage) avec URL signées, ré-encodage des images, analyse antivirus, droits d'accès et téléchargement. À utiliser pour ajouter ou relire un envoi de fichiers dans une application web ou mobile.
---

# Téléversement de fichiers

## Le principe
Un fichier envoyé par un utilisateur est **une entrée non fiable de plusieurs mégaoctets** : il peut saturer le serveur, se faire passer pour une image, contenir un script, écraser un autre fichier ou exposer les documents des autres utilisateurs. Règle d'or (OWASP File Upload Cheat Sheet) : **limiter, vérifier, renommer, isoler, contrôler l'accès**.

## Les règles
1. **Limite de taille** côté serveur (et côté client pour le confort) : par fichier, par requête et en nombre de fichiers. Multer n'a **aucune limite par défaut** (`limits.fileSize` vaut l'infini) ; formidable, busboy ou le proxy (`client_max_body_size` de Nginx) doivent aussi être réglés (règle **DUR009**). Pour les images, limiter aussi le **nombre de pixels** (attaque par « bombe de pixels », OWASP ASVS 5.0).
2. **Liste blanche de types** (`image/jpeg`, `image/png`, `image/webp`, `application/pdf`…), jamais une liste noire. Vérifier **le contenu réel** (signature binaire avec `file-type` ou `libmagic`), pas l'extension ni le `Content-Type` envoyés par le client. Refuser SVG et HTML s'ils ne sont pas indispensables (ils peuvent contenir du script).
3. **Renommer** : nom aléatoire (`crypto.randomUUID()`) + extension déduite du type vérifié ; garder le nom d'origine seulement en métadonnée, nettoyé et tronqué. Jamais de chemin construit avec le nom fourni (traversée de répertoires `../`).
4. **Stocker hors du dossier public** : stockage objet **privé** (S3, Cloudflare R2, Supabase Storage, Firebase Storage, Google Cloud Storage) ou dossier non servi. Jamais dans `public/`, `static/` ou `uploads/` servi tel quel (règle **DUR007**).
5. **Envoi direct au stockage par URL signée** (presigned URL) pour les gros fichiers : le serveur vérifie l'utilisateur, fixe la taille maximale et le type dans la signature, avec une **expiration courte** (quelques minutes) ; puis il **confirme** le fichier (taille, type réel) avant de l'utiliser.
6. **Ré-encoder les images** (sharp, Pillow, ImageMagick à jour) : supprime les données cachées, les métadonnées EXIF (position GPS !) et neutralise les fichiers piégés ; générer les miniatures à ce moment.
7. **Antivirus** pour les documents partagés entre utilisateurs (ClamAV, service du fournisseur de stockage) ; fichier en quarantaine tant que l'analyse n'est pas terminée.
8. **Contrôle d'accès au téléchargement** : vérifier sur le serveur que l'utilisateur a le droit de voir **ce** fichier (propriétaire, membre de l'équipe), puis renvoyer une URL signée courte. Identifiants non devinables ne remplacent pas ce contrôle. Règles de stockage Supabase/Firebase écrites et testées (`securite-par-technologie`).
9. **Servir sans danger** : `Content-Disposition: attachment` pour les documents, `X-Content-Type-Options: nosniff`, type MIME issu de la vérification ; idéalement un **domaine séparé** pour les fichiers des utilisateurs.
10. **Seuls les utilisateurs connectés** envoient des fichiers, avec une **limitation de débit** et un quota par compte ; journaliser les refus (type interdit, taille dépassée).
11. **Données personnelles** : une pièce d'identité ou un document médical est une donnée sensible : chiffrement au repos, durée de conservation définie, suppression réelle (voir `database-data-protection`).

## Mobile
Compresser et redimensionner **avant** l'envoi (réseau lent, forfait limité), afficher la progression, permettre la reprise ou l'annulation, envoyer en arrière-plan pour les vidéos. Demander l'accès aux photos au moment où l'utilisateur appuie sur « Ajouter une photo », avec une phrase qui explique pourquoi.

Code d'exemple (Multer limité, vérification du type réel, sharp, URL signée S3/R2, Supabase Storage) : [references/exemples.md](references/exemples.md).

## Vérifier
- `node .kit/kit.mjs scan` : règles DUR007, DUR008 et DUR009.
- Tests : fichier trop gros refusé (413) ; `.exe` renommé en `.jpg` refusé ; image avec EXIF GPS → métadonnées supprimées ; nom `../../etc/passwd` sans effet ; utilisateur B ne peut pas télécharger le fichier de A (403) ; URL signée expirée refusée.

## Limites
Les quotas, prix et API des fournisseurs de stockage évoluent : vérifier leur documentation. Les agents ne créent pas de compartiment (bucket) ni de clé chez un fournisseur : l'utilisateur le fait et range les clés dans les variables d'environnement du serveur.
