---
name: database-data-protection
description: Protéger les données et la base - requêtes paramétrées, rôles au moindre privilège, Row Level Security (PostgreSQL, Supabase), règles Firebase, chiffrement, données personnelles, sauvegardes et restauration, journal d'audit. À utiliser pour concevoir un schéma, écrire des requêtes ou auditer l'accès aux données.
---

# Protection des données et de la base

## Requêtes
- Toujours paramétrées : `db.query('SELECT * FROM orders WHERE id = $1 AND user_id = $2', [id, userId])`.
- Méthodes « unsafe » des ORM (`$queryRawUnsafe`, `raw`, `whereRaw` avec gabarit) interdites avec des données externes.
- Noms de colonnes ou de tri dynamiques : liste blanche uniquement.
- Pagination imposée, délai d'expiration des requêtes.

## Accès
- Compte applicatif dédié avec droits limités aux tables nécessaires ; pas de super-utilisateur ; migrations exécutées par un rôle distinct.
- Base non exposée publiquement ; connexion chiffrée (TLS) ; chaîne de connexion dans le gestionnaire de secrets.

## Row Level Security (PostgreSQL / Supabase)
```sql
ALTER TABLE orders ENABLE ROW LEVEL SECURITY;
CREATE POLICY orders_owner_select ON orders
  FOR SELECT USING (user_id = auth.uid());
CREATE POLICY orders_owner_write ON orders
  FOR INSERT WITH CHECK (user_id = auth.uid());
```
Vérifier : RLS activée sur **chaque** table exposée, politiques pour chaque opération (`SELECT`, `INSERT`, `UPDATE`, `DELETE`), `WITH CHECK` sur les écritures, aucune politique `USING (true)` sur des données privées, clé `service_role` uniquement côté serveur, fonctions `SECURITY DEFINER` justifiées avec `SET search_path`.

Firebase : règles Firestore et Storage fondées sur `request.auth.uid`, jamais `allow read, write: if true;`.

## Données personnelles
1. **Inventaire** des colonnes sensibles : identité, contact, position GPS, santé, paiement, identifiants nationaux.
2. **Minimisation** : ne collecter que le nécessaire.
3. **Protection** : chiffrement applicatif des champs très sensibles, hachage pour ce qui n'a pas besoin d'être relu, masquage dans les journaux.
4. **Conservation** : durée définie, purge automatisée, suppression réelle sur demande.
5. **Environnements** : pas de copie de production en développement sans anonymisation.

## Résilience
Sauvegardes automatiques et chiffrées, restauration **testée** régulièrement, objectif de perte de données (RPO) et de durée de reprise (RTO) connus, journal d'audit des accès et modifications sensibles.

## Tests à écrire
- Un utilisateur ne lit ni ne modifie les lignes d'un autre utilisateur ou locataire.
- Une requête avec injection (`' OR 1=1 --`) ne renvoie rien d'inattendu.
- La migration de retour arrière restaure le schéma précédent.
