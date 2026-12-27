---
name: securite-par-technologie
description: Points de contrôle défensifs propres à Supabase, Firebase, NestJS et Next.js (règles d'accès, clés, gardes, Server Actions, cache). À utiliser pendant un audit ou une revue de code quand le projet utilise l'une de ces technologies, pour vérifier la configuration et le code sans tests actifs.
---

# Sécurité par technologie

Ces listes servent à **lire** le code et la configuration (audit en lecture seule). Elles ne contiennent aucune technique d'attaque. Un test dynamique de ces points reste soumis à l'autorisation du profil (`dast-pentest-auditor`).

## Quand l'utiliser
Repère la pile dans `package.json`, `supabase/`, `firebase.json`, `nest-cli.json`, `next.config.*`, puis ouvre seulement la référence utile :

| Technologie | Référence | Agents concernés |
|---|---|---|
| Supabase (Postgres, RLS, Storage, Edge Functions) | `references/supabase.md` | database-security-auditor, api-security-auditor, secrets-auditor |
| Firebase (Firestore, Realtime Database, Storage, Functions) | `references/firebase.md` | database-security-auditor, api-security-auditor |
| NestJS | `references/nestjs.md` | api-security-auditor, sast-auditor |
| Next.js (App Router, Pages Router, Server Actions) | `references/nextjs.md` | sast-auditor, api-security-auditor |

## Règle de base commune
Le client est hostile : tout ce qui part dans le navigateur ou l'application mobile (clés, identifiants d'objets, rôles, champs cachés) peut être lu et modifié. L'autorisation se décide côté serveur ou dans les règles de la base, à partir de l'identité vérifiée (JWT, session), jamais d'un champ envoyé par le client.

## Méthode
1. Liste les surfaces exposées de la technologie (tableau en tête de chaque référence).
2. Coche chaque point : `OK` (avec fichier:ligne du contrôle), `KO` (constat), `À vérifier` (preuve manquante), `N/A`.
3. Pour chaque `KO` ou `À vérifier`, applique la méthode de clôture de `security-audit-reporting` (`references/calibration-et-cloture.md`).
4. Vérifie la version installée avant de citer un avis de sécurité : beaucoup de points dépendent de la version (consulte la documentation officielle ou l'avis lui-même).

## Livrable
Tableau des points cochés par technologie, constats au format `security/findings.json`, et liste des points non vérifiables sans test actif.
