---
name: migration-donnees
description: Écrire et appliquer des migrations de schéma et de données sans perte ni interruption - stratégie expand/migrate/contract, migrations réversibles, remplissage par lots, index sans verrou, validation, sauvegarde et retour arrière. À utiliser pour toute modification de base de données (Prisma, Drizzle, TypeORM, Alembic, Django, Laravel, Rails).
---

# Migrations de données sûres

## Principes
- Une migration appliquée ne se modifie jamais : on en crée une nouvelle.
- Chaque migration doit être réversible ou accompagnée d'un plan de retour arrière écrit.
- Le code déployé doit fonctionner **avant et après** la migration (déploiements progressifs, plusieurs instances).
- Jamais d'application directe en production par un agent : l'agent prépare, l'humain applique.

## Stratégie expand → migrate → contract
Exemple : renommer `users.name` en `users.full_name`.
1. **Expand** : ajouter `full_name` (nullable). Déployer le code qui écrit dans les deux colonnes.
2. **Migrate** : copier les données par lots ; vérifier les comptes.
3. **Bascule** : le code lit `full_name`.
4. **Contract** (plus tard, après vérification) : supprimer `name`.

## Opérations à risque
| Opération | Risque | Approche sûre |
|---|---|---|
| Ajouter une colonne `NOT NULL` | échec ou verrou | ajouter nullable → remplir → contrainte |
| Créer un index sur une grosse table | verrou d'écriture | `CREATE INDEX CONCURRENTLY` (PostgreSQL) |
| Supprimer une colonne ou une table | perte de données, code cassé | retirer l'usage dans le code d'abord, sauvegarde, suppression différée |
| Changer un type | réécriture complète de la table | nouvelle colonne + copie |
| Mise à jour massive | verrous longs, journal saturé | lots de 1 000 à 10 000 lignes avec pause |

## Procédure
1. Estimer la volumétrie des tables concernées.
2. Écrire la migration aller et retour ; relire le SQL généré par l'ORM.
3. Tester aller → retour → aller sur une base locale avec un jeu de données réaliste et anonymisé.
4. Lancer les tests de l'application.
5. Préparer le plan d'application : sauvegarde vérifiée, ordre (migration avant ou après le code), durée estimée, surveillance, retour arrière.
6. Faire valider le plan par l'humain qui appliquera.

## Commandes utiles (local uniquement)
- Prisma : `npx prisma migrate dev --create-only` puis relecture du SQL ; `npx prisma migrate diff`.
- Alembic : `alembic revision --autogenerate`, relire, `alembic upgrade head` / `alembic downgrade -1`.
- Django : `python manage.py makemigrations`, `sqlmigrate` pour voir le SQL.

## Validation
Comptes de lignes avant/après, contraintes vérifiées, échantillon contrôlé, requêtes critiques testées avec `EXPLAIN`.
