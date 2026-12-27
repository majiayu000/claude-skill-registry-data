---
name: secrets-and-credentials
description: Détecter, traiter et prévenir l'exposition de secrets (clés API, jetons, mots de passe, clés privées, chaînes de connexion) dans le code, l'historique Git, la CI, les bundles front et les applications mobiles, sans jamais afficher leur valeur. À utiliser pendant un audit, avant un commit ou après une fuite.
---

# Secrets et identifiants

## Règle absolue
Ne jamais afficher, copier, journaliser ni tester un secret. Cite seulement : fichier, ligne, type, empreinte expurgée (`AKIA****`, `sk_live_****`).

## Détection
| Méthode | Commande |
|---|---|
| Arbre de travail | `node .kit/kit.mjs scan --only gitleaks` (rapport SARIF expurgé) |
| Historique Git (avec accord) | `gitleaks detect --source . --redact --report-format sarif --report-path security/reports/gitleaks-history.sarif --exit-code 0` |
| Fichiers suivis suspects | `git ls-files \| grep -Ei '(\.env|\.pem|\.key|\.p12|id_rsa|credentials|secret)'` |
| Alternatives | `trufflehog filesystem .` · `detect-secrets scan` |

Zones à inspecter : `.env*`, fichiers de configuration, CI (`.github/workflows`), `docker-compose.yml`, Dockerfiles (`ENV`, `ARG`), scripts, notebooks, fixtures de test, code front et mobile, documentation.

## Clés publiques ou privées ?
| Publique par conception (à restreindre) | Privée (ne doit jamais être côté client) |
|---|---|
| clé `anon` Supabase (avec RLS) | clé `service_role` Supabase |
| clé publiable Stripe `pk_` | clé secrète Stripe `sk_` |
| configuration Firebase web (avec règles et restrictions) | compte de service Firebase/GCP |
| clé Google Maps restreinte par domaine/application | jetons GitHub, AWS, OpenAI, SMTP |

## Réponse à une fuite (ordre impératif)
1. **Révoquer et régénérer** le secret chez le fournisseur (action humaine).
2. Remplacer dans le code par une variable d'environnement ou un gestionnaire de secrets.
3. Vérifier les journaux d'accès du fournisseur sur la période d'exposition.
4. Purger l'historique (`git filter-repo`) seulement si nécessaire et coordonné avec l'équipe ; la révocation reste obligatoire dans tous les cas.
5. Ajouter une prévention.

Supprimer le secret du code **ne suffit jamais** : il reste dans l'historique, les forks, les caches et les bundles déjà publiés.

## Prévention
- `.gitignore` : `.env`, `.env.*` (sauf `.env.example`), `*.pem`, `*.key`.
- `.env.example` avec les noms des variables et des valeurs factices.
- Hook pre-commit (`gitleaks protect --staged`) et analyse en CI (workflow `kit-security-gate.yml`).
- Secrets injectés par la CI ou un gestionnaire (GitHub Secrets, Vault, Doppler, gestionnaire du cloud).
- Rotation régulière, portée et droits minimaux pour chaque jeton.
- Pour connecter un service avec un agent, utiliser un flux qui stocke le secret dans le coffre du système (par exemple la compétence Connect Tool), jamais dans la conversation.

## Statut dans la porte de livraison
Tout constat de catégorie `secret` au statut `confirmed` ou `potential` bloque la livraison jusqu'à correction ou classement `false_positive` après vérification humaine.
