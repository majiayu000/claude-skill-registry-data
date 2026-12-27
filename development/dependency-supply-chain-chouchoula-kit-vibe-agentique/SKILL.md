---
name: dependency-supply-chain
description: Auditer les dépendances et la chaîne d'approvisionnement logicielle - vulnérabilités connues (CVE) et leur atteignabilité, lockfiles, paquets abandonnés ou suspects, typosquatting, scripts d'installation, licences, SBOM, actions CI épinglées. À utiliser pendant un audit ou avant d'ajouter une dépendance.
---

# Dépendances et chaîne d'approvisionnement

## Outils (lecture seule)
| Écosystème | Commande |
|---|---|
| Multi-langages | `osv-scanner scan source -r .` · `trivy fs --scanners vuln .` · `node .kit/kit.mjs scan --only osv-scanner,trivy` |
| JavaScript | `npm audit --omit=dev --json` · `pnpm audit` · `yarn npm audit` |
| Python | `pip-audit` |
| PHP | `composer audit` |
| Ruby | `bundle audit check` |
| Go | `govulncheck ./...` (analyse l'atteignabilité) |
| Rust | `cargo audit` |

Ne lance jamais `npm audit fix`, de mise à jour ou d'installation pendant l'audit.

## Procédure
1. **Inventaire** des manifests et lockfiles ; un projet sans lockfile est un constat.
2. **Vulnérabilités** : pour chaque CVE high/critical, détermine :
   - dépendance de production ou de développement ;
   - fonction vulnérable réellement appelée (atteignabilité) ;
   - exposition (entrée réseau, données utilisateur) ;
   - version corrigée disponible et changement cassant éventuel.
3. **Santé** : dernière publication, nombre de mainteneurs, dépôt archivé, paquets dépréciés.
4. **Provenance** : noms proches de paquets populaires, registres non officiels, dépendances Git non épinglées, scripts `preinstall`/`postinstall` inattendus.
5. **Licences** : GPL/AGPL dans un produit propriétaire, paquets sans licence.
6. **CI** : actions GitHub épinglées (version ou SHA), jetons à permissions minimales, Dependabot ou Renovate configuré.
7. **SBOM** (niveau L3) : génération CycloneDX ou SPDX à chaque build (`syft`, `cyclonedx-npm`, `trivy fs --format cyclonedx`).

## Priorisation
Critique atteignable en production > élevée atteignable > critique non atteignable > dépendance de développement. Une CVE non atteignable reste à corriger, avec moins d'urgence.

## Avant d'ajouter une dépendance
Besoin réel ? Alternative native ? Activité et mainteneurs ? Taille ? Licence ? Vulnérabilités connues ? Nombre de dépendances transitives ?

## Livrable
Tableau (paquet, version, CVE, sévérité, atteignabilité, version corrigée, effort), constats au format de l'équipe, plan de mise à jour ordonné.
