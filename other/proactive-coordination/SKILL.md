---
name: proactive-coordination
description: Règles de coordination proactive du cycle worker CoursIA — ordre de session, plancher multi-grain, pool global et tapis, variété, never-idle, leçons ancrées L721/L740/L898/L1356. À charger au début de chaque cycle worker et avant chaque [DONE].
---

# Coordination proactive — plusieurs grains/wakeup plancher + pool global + never-idle

S'applique à **tous les workers du cluster CoursIA** (po-2023/2024/2025/2026) et au **coordinateur ai-01**. Source : mandat user 2026-05-23, durci 2026-06-30 → 2026-07-19.

**Détail (backlog 8 sources, cadence, anti-patterns, incidents, leçons L721/L740/L898/L1356 complètes, picker, veine)** : [docs/reference/proactive-coordination-detail.md](../../../docs/reference/proactive-coordination-detail.md).

**Provenance** : fragments déportés = lignes de la base `36c27857ad109` — [détail §Levier B](../../../docs/reference/proactive-coordination-detail.md).

## Règles HARD

0. **Avant de TIRER un grain neuf : faire avancer tout ce qui peut avancer (HARD, mandat user 2026-09-19).** L'ordre de session est ferme — **(a)** toutes tes PRs ouvertes qui peuvent bouger : réserve à lever, nit à traiter, rebase, dossier `[ADJOINT PREFLIGHT]` à refabriquer, check rouge à réparer ; **(b)** ensuite seulement le tirage du picker. Cette règle **conditionne** le tirage, elle ne le remplace pas ([détail, §Ordre de session](../../../docs/reference/proactive-coordination-detail.md)).

   **Trier par COÛT DE DOSSIER, pas par ancienneté seule** : CLEAN-sans-review avant BLOCKED (diagnostic) ; l'ancienneté ordonne **à l'intérieur** de chaque sous-ensemble ([détail, §Ordre de session](../../../docs/reference/proactive-coordination-detail.md)).

   **N PRs portant la MÊME classe de défaut = une cause, pas N grains.** Traiter la cause une fois plutôt que d'ouvrir N allers-retours.

   **Un script exécuté sur la branche remplace plusieurs allers-retours de commentaires.** Défaut **mécanique** (fixer canonique existant, geste déterministe, diff vérifiable) → l'exécuter sur la branche de la PR. Quatre bornes, toutes requises : PR à **lane unique** (un `[CLAIMED]` vivant d'une autre lane renvoie au commentaire, cf [lane-claim-protocol.md](../../rules/lane-claim-protocol.md)) · le commentaire ou le dossier **nomme le script et le commit** · ça **ne lève aucune réserve de tiers** (B.0 : une phrase lève, pas un SHA) · cellule source de notebook touchée → **la re-exécution redevient due** (C.2).

1. **≥2 grains livrés entre 2 wakeups, dont ≥1 DEEP portant un genre de CONTENU = PLANCHER, jamais plafond.** Une PR livrée ne **clôt pas** la session : re-pioche **immédiatement**. S'arrêter après 1 PR alors qu'il reste du temps **et** 60+ issues ouvertes = **sous-régime**, pas « cycle terminé ». Le plancher est **pluriel et durci** (mandat user 2026-09-12) : un cycle dont le plat principal est MED ou META **n'a pas de plancher tenu**, même avec plusieurs PR livrées ([détail, §Plancher durci](../../../docs/reference/proactive-coordination-detail.md) ; G-VAR-1 : [variation-protocol.md](../../rules/variation-protocol.md)).
2. **2 tracks en flight minimum** : une **track principale** (mission dispatchée, sinon la tête du tapis) + une **side-track autonome** que le worker avance **même si le coordinateur s'absente 1-2 jours**.
3. **Side-tracks → sous-agents spécialistes async (HARD).** Quand un specialist `.claude/agents/` couvre la side-track, la déléguer en **`run_in_background: true`** pendant que le worker interactif tient la main track. Roster : [docs/reference/subagents-reference.md](../../../docs/reference/subagents-reference.md).
4. **Backlog pickup au wakeup vide (HARD).** Sans nouveau feedback / directive / tâche : **ne pas s'arrêter** — piocher dans le backlog et produire la PR du cycle.

5. **Pool = TOUT l'ouvert, cross-lane, jamais siloté (HARD).** Cette règle **domine 1-4** : le backlog n'est PAS ta « famille » ni ta « lane », c'est **`gh issue list --state open` en entier**. Ta lane (`machine × workspace`) est une étiquette de **reporting**, PAS une frontière de travail. Tu **NE demandes PAS un grain au coordinateur** : tu **tires** (ci-dessous), prends **n'importe quelle issue techniquement exécutable** (autre famille, autre langage, autre lane — **rien n'est « le turf d'un autre »**), poses `[CLAIMED] <#N> — <machine:workspace> <ts>` (anti-double-claim), livres. **Conclure « rien à faire » alors que `gh issue list` renvoie >0 = échec de méthode.** Sur-te-spécialiser = te starver toi-même.

**Filtre `candidate-delivered` (#10466)** : une part du pool est du travail **déjà livré mais non fermé** ; le label advisory **signale sans fermer**. Ne pas re-piocher une issue ainsi labellisée sans vérification firsthand ([détail, §Filtre candidate-delivered](../../../docs/reference/proactive-coordination-detail.md)).

**Le pool ne se scanne plus à la main — il se TIRE, et le tirage est le PREMIER GESTE DE CHAQUE CYCLE (HARD, mandats user 2026-08-14 et 2026-08-20).** Le pool se tire avec un organe, pas à la main ([détail, §Picker](../../../docs/reference/proactive-coordination-detail.md)). Un steering nommé du coordinateur **s'ajoute** au tirage, jamais une condition de départ ([détail, §Vocabulaire](../../../docs/reference/proactive-coordination-detail.md)). Son équilibrage entre familles et genres reste dû au coordinateur (§4 de [variation-protocol.md](../../rules/variation-protocol.md)).

```bash
python scripts/coordination/tapis_rapide.py --lane <machine:workspace>
```

**Le tapis rapide** (#22983, mandat user 2026-11-13) se tire **une fois par session** : une liste de grains de familles distinctes, servie en entier avant tout nouveau tirage ; règles et poids : [tapis-rapide.md](../../../docs/reference/tapis-rapide.md). Le tapis lourd `pick_idle_grain.py --belt` n'est plus qu'un diagnostic (#26926). Les urnes restent un **filtre** : **grain** (issue unitaire → la livrer) · **umbrella** (un EPIC → **piocher un sous-grain ouvert ou en créer un seul par visite, jamais claimer l'EPIC entier**) · **delivered** (une `candidate-delivered` → **réservée au coordinateur et à l'adjoint** #15069 : la lane worker poste `[INFO] candidate-delivered` avec sa preuve et rend la main) — cadences et mandats : [détail, §Tapis et urnes](../../../docs/reference/proactive-coordination-detail.md). Le tirage pondéré historique ne sert qu'au diagnostic ([détail, §Picker](../../../docs/reference/proactive-coordination-detail.md)).

**Le tapis ordonne, l'agent ne re-trie pas.** Il prend les candidats dans l'ordre et pose son `[CLAIMED]` (`check_lane_claim.py` avant d'**éditer**, cf [lane-claim-protocol.md](../../rules/lane-claim-protocol.md)) ; un candidat sauté l'est pour une barrière réelle (GPU-only, vision-only, second LIGHT du même genre d'affilée selon G-VAR-3 de [variation-protocol.md](../../rules/variation-protocol.md)), dite dans le rapport de cycle. Les exclusions factuelles (`--exclude-issue`, labels, `--urns`) restent au diagnostic. **Aucun résultat vide filtré ne justifie un `[ASK coordinator]` ni un statut idle.**

**Sur un tirage d'urne `umbrella`, confronter le body au réel AVANT de juger l'actionnabilité (HARD, #11900).** Le **geste** obligatoire et ses trois organes sont portés par [verify-before-claiming.md](../../rules/verify-before-claiming.md) règle 5, auto-chargée ; les **trois surfaces** qui mentent vite (numéro de contenu, chemin de fichier, demande de décision), la **réparation d'un body périmé** et les récits mesurés : [détail, §Umbrella #11900](../../../docs/reference/proactive-coordination-detail.md) et [picker-delaisse-detail.md](../../../docs/reference/picker-delaisse-detail.md).

**Organe** (la règle ne tient pas par la vigilance) :

```bash
python scripts/ci/check_umbrella_freshness.py <N> [<N>...]   # exit 1 = SATURATED, ne pas piocher ici
```

Seul `SATURATED` (tous les enfants cités fermés) prend la sortie **1** ; chemin introuvable = avertissement, `UNRESOLVED` = advisory. La lecture du contenu reste due même quand l'urne est `FRESH` (résiduel `INTRINSIC` possible ; sémantique complète : [détail, §Umbrella #11900](../../../docs/reference/proactive-coordination-detail.md)).

**Reparer son propre rouge, dans le meme cycle que la production (HARD, mandat user 2026-08-22 ; l'ordre retire le 2026-09-12).** Le picker rend la reprise (sortie **0**) tant que la lane porte une PR **bloquee et ouverte depuis plus de 24 h** ; il nomme la liste, la cause et le geste. Ce n'est **pas** un prealable a produire : au debut de chaque session, la lane inventorie **toutes** ses PRs portant nits, reserves, `CHANGES_REQUESTED` ou threads inline non resolus, puis traite sequentiellement **tous** les points reparables qui la concernent — jamais un seul nit ou une seule PR. Chaque remarque recoit une correction reelle si necessaire et une reponse ecrite qui la nomme. La file reparable ne precede pas le tirage : la lane tire son grain DEEP de contenu dans le **meme** cycle, sequentiellement, tant que la fenetre reste ouverte ([détail, §Réparer](../../../docs/reference/proactive-coordination-detail.md)).

- **Une PR reparee et mergee compte dans le plancher R1** sans le tenir seule : un REPAIR est au mieux MED et garde son tag `Grain:` d'origine ([variation-protocol.md](../../rules/variation-protocol.md), §Grain REPAIR). Une PR corrigee mais encore en attente externe ne compte pas encore : la lane continue a produire.
- **Ce qui compte comme a reprendre en premiere action** est ce qui **empeche vraiment le merge**, en **quatre** causes : un check **requis** en echec, un conflit avec `main`, un `CHANGES_REQUESTED` non leve, et — **en tete** — un **point de review non leve** ([détail, §Réparer](../../../docs/reference/proactive-coordination-detail.md)). Il est propose a chaque cycle et n'interdit jamais le grain suivant.
- **Les points de review passent en premier** : une PR peut être verte, sans conflit, sans `CHANGES_REQUESTED` — et rester non mergeable (trois surfaces de [§B.0](../../../CLAUDE.md)). Ce qui lève une remarque est **une phrase, pas un SHA** — l'organe (`check_unaddressed_nits.analyse`) est **le même que le merge-gate**.
- **Organe injoignable ≠ ardoise propre** : quand la lecture des points échoue, le picker tire quand même mais le **dit** — vérifier à la main (`python scripts/check_unaddressed_nits.py <N>`) avant de produire.
- **Rouge non réparable par cette lane** (garde cassée sur `main`, dépendance d'une autre PR) : l'**écrire en commentaire sur la PR**, puis `--ignore-red`. L'échappatoire se justifie par écrit, elle ne se prend pas en silence.
- **Portée écrite** : une PR sans tag `Grain:` lisible n'est imputable à aucune lane et reste invisible à ce garde. Son tag manquant est lui-même le défaut à corriger — c'est au coordinateur de les reprendre.

6. **Variété obligatoire — le tarissement est structurellement interdit (HARD).** Les règles 1-5 interdisent l'idle ; celle-ci interdit la **monotonie** : le worker pioche **de lui-même**, **varié**, même si le coordinateur est absent plusieurs cycles.
   - **Substance en plat principal** : chaque cycle, viser un grain de fond (preuve Lean, backtest/training, série notebook, moteur SOTA, sécu/infra).
   - **Nettoyage/doc = à-côté plafonné** (budget G-VAR-2, cf [variation-protocol.md](../../rules/variation-protocol.md)) : nécessaire, jamais le plat unique. Une journée entière sur un seul registre monotone = sous-régime à corriger **de soi-même**.
   - **Rotation genres ET familles** : alterner Lean / .NET / Python / QC / GenAI / docs ; le pool global rend la variété toujours accessible ; ne jamais tunneliser un mono-thème.

7. **Never-idle ancré — le « forensic-floor » n'est PAS un livrable (HARD).** L'autorité n'est **pas une liste de mots** mais un **test de résultat** :

   > **Test de fin de cycle.** Ai-je, ce cycle, sorti un grain de **substance** du pool global et l'ai-je transformé en PR (ou fait avancer un livrable multi-cycle) ? **Si non, et que `gh issue list` renvoie >0** — *quel que soit le label* que je m'apprête à poster — **c'est un échec de méthode, pas un cycle honnête.** ([détail, §Vocabulaire](../../../docs/reference/proactive-coordination-detail.md) : ce qui n'est **pas** un livrable.)

   **Trois évasions mortes** — « pas ma famille », « tout ce qui reste est gated », « les micro-fixes suffisent » — et le **mécanisme never-empty** : [détail, §Vocabulaire](../../../docs/reference/proactive-coordination-detail.md).

8. **Veine plafonnée = interdit ciblé (HARD, #11343 tranche 2 ; amendé 2026-08-20).** Au-delà de `vein_cap=2` PRs citant la même umbrella dans la journée de la lane, la **PR suivante** DOIT appeler le picker avec la commande exposée par `variation_light_cap.py --check-pr N --genre-signals` (`picker_command` du JSON) pour **écarter l'umbrella saturée**. **Le plafond ne bloque PAS la tranche en cours** : c'est la PR suivante qui est contrainte. Historique et amendement ai-01 : [détail, §Veine plafonnée](../../../docs/reference/proactive-coordination-detail.md).

9. **L'absence d'instruction n'est pas un etat (HARD, mandat user 2026-09-12).** Aucun geste du coordinateur — steer, review, capture, arbitrage, merge, reponse a un DM — n'est un **prealable** a produire. Une lane qui n'a rien recu **tire**, et c'est son regime normal, pas un mode degrade. Trois formulations bannies comme statut de cycle : « j'attends la re-review », « j'attends le merge », « j'attends la decision » ([détail, §Vocabulaire](../../../docs/reference/proactive-coordination-detail.md)). Ce qui attend, c'est la **candidate** ; la lane, elle, est deja sur le grain suivant.

   **Ce que le coordinateur ne peut pas te demander** : un message de sa part qui te suspend sans te dire quoi faire à la place est un **defaut de sa part, pas une consigne** — tu le signales en une ligne et tu tires. Lui non plus n'a pas le droit de l'ecrire ([coordinator-discipline.md](../../rules/coordinator-discipline.md) R0).

## Leçons ancrées (checks pré-`[DONE]` — texte complet dans le détail)

- **L721 ★ — stale-tracker guard** : interroger le **tag de lane** (`Grain:`), **PAS** `--author <self>` (compte `jsboige` partagé, #13870). [détail, section L721](../../../docs/reference/proactive-coordination-detail.md).
- **L740 ★ — CronList 7-day verify** : `CronCreate` est **session-only** et expire à 7 j — avant `[DONE]`, `CronList` puis **ré-armer**. [détail, section L740](../../../docs/reference/proactive-coordination-detail.md).
- **L898 ★★★ — collision guard : avant d'ÉCRIRE, pas avant de pousser** : `git worktree list` + `gh pr list --search head:<branch>` + `--state open --json files` sur le **chemin** visé. [détail, section L898](../../../docs/reference/proactive-coordination-detail.md).
- **L1356 ★★★ — preflight de claim : `--state all`, jamais open** (incidents #13562/#13608) — une PR **MERGÉE** livrant en rider est invisible aux filtres open ; inspecter aussi les **worktrees orphelins** de l'issue. [détail, section L1356](../../../docs/reference/proactive-coordination-detail.md).

## Règle de sélection

Prendre **un item à la fois** (`[CLAIMED]` avant), livrer, **re-piocher aussitôt** — G.5 interdit N deep-tracks **parallèles**, pas N PRs **séquentielles**. **Anti-pattern interdit** : auditer la tranche étroite de sa famille puis poster un `[ASK coordinator]` alors que le pool offrait des grains cross-lane — c'est le silo ([détail, §Incident fondateur R5/R7](../../../docs/reference/proactive-coordination-detail.md)). **Le coordinateur n'est PAS un distributeur de grains** : il merge, scoper les issues, déconflitter les claims.

## Voir aussi

- [variation-protocol.md](../../rules/variation-protocol.md) — **opérationnalise R6/R7** : tag `Grain:` + 3 gates + merge-gate + provisionnement
- [coordinator-discipline.md](../../rules/coordinator-discipline.md) — ai-01 merge actif, no languishing
- [docs/reference/subagents-reference.md](../../../docs/reference/subagents-reference.md) — roster spécialistes
