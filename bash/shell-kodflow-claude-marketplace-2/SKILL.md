---
name: shell
description: 'Install, check or remove what kodflow-shell puts on this machine: super-claude and
  its TAB session picker, the status line, the shipped permission rules.'
when_to_use: When super-claude is not found or runs an old version, after changing shells, or
  before removing the plugin. The SessionStart hook already keeps it in sync.
argument-hint: '[check|install|uninstall]'
model: inherit
effort: low
allowed-tools:
- Bash(${CLAUDE_PLUGIN_ROOT}/bin/kodflow-shell-setup:*)
- Bash(${CLAUDE_PLUGIN_ROOT}/bin/kodflow-statusline-setup:*)
- Bash(${CLAUDE_PLUGIN_ROOT}/bin/kodflow-permissions-setup:*)
- Bash(command -v:*)
- Bash(type:*)
- Bash(readlink:*)
- Bash(ls:*)
- Read(**/*)
---

# shell — the shell side of the harness

`kodflow-shell` puts five things on the system and keeps them in sync:

| Ce qui est posé | Où | Pourquoi là |
|---|---|---|
| `super-claude`, `claude-sessions` | liens dans `~/.local/bin` | déjà dans le PATH, donc aucune variable à modifier |
| l'implémentation zsh | `$ZSH_CUSTOM/kodflow-shell.zsh` (oh-my-zsh la source seule) sinon une ligne marquée dans `.zshrc` | complétion et autosuggestion vivent dans le shell interactif, pas dans un binaire |
| le contenu du plugin | copié dans `~/.claude/kodflow-shell/` | le plugin s'installe dans un chemin versionné qui disparaît à chaque update ; les liens pointent vers un chemin stable |
| la status line | `~/.local/bin/status-line` et `statusLine` dans `settings.json` | téléchargée une fois, se met à jour seule |
| des règles de permission | `permissions.allow` et `autoMode.allow` de `settings.json` | fusionnées à chaque lancement ; `KODFLOW_PERMISSIONS=off` les coupe |

Le dossier est `${CLAUDE_CONFIG_DIR:-~/.claude}/kodflow-shell`. Un essai isolé fixe les deux :
`HOME` et `CLAUDE_CONFIG_DIR`. `--check` et `--uninstall` impriment la destination en première
ligne ; `--uninstall` s'arrête (code 3) quand aucun lien ne pointe vers elle et qu'elle est
hors de `HOME`. Les scripts de la status line et des règles s'arrêtent de même.

Le hook `SessionStart` relance la synchronisation à chaque lancement de Claude : mettre à jour
le marketplace suffit à mettre à jour le shell, sans rien retaper.

## Marche à suivre

1. **`check`** (défaut si l'utilisateur demande un état) — lancer
   `"${CLAUDE_PLUGIN_ROOT}"/bin/kodflow-shell-setup --check`,
   `"${CLAUDE_PLUGIN_ROOT}"/bin/kodflow-statusline-setup --check` et
   `"${CLAUDE_PLUGIN_ROOT}"/bin/kodflow-permissions-setup --check`, puis rapporter chaque
   ligne telle quelle, script par script. Ne rien modifier.
2. **`install`** — lancer `"${CLAUDE_PLUGIN_ROOT}"/bin/kodflow-shell-setup`, puis
   `"${CLAUDE_PLUGIN_ROOT}"/bin/kodflow-statusline-setup` et
   `"${CLAUDE_PLUGIN_ROOT}"/bin/kodflow-permissions-setup`. Chaque script est idempotent :
   sur une machine déjà câblée il ne fait que comparer une somme de contrôle.
3. **`uninstall`** — d'abord l'aperçu, qui n'écrit rien :
   `"${CLAUDE_PLUGIN_ROOT}"/bin/kodflow-shell-setup --uninstall --check`,
   `"${CLAUDE_PLUGIN_ROOT}"/bin/kodflow-statusline-setup --uninstall --check` et
   `"${CLAUDE_PLUGIN_ROOT}"/bin/kodflow-permissions-setup --uninstall --check`. Montrer les
   trois sorties en entier (liens, copie, ligne de `.zshrc`, status line, règles) et
   **demander avant de retirer** : une règle que l'utilisateur voulait aussi à la main
   partirait avec les autres. Si l'aperçu affiche « HOME et CLAUDE_CONFIG_DIR vont-ils
   ensemble ? », ou si la première commande sort en code 3, s'arrêter là : ne pas lancer les
   deux autres, montrer les deux chemins et demander. Après accord, lancer les trois mêmes commandes, dans cet
   ordre, sans `--check` (les deux dernières sauvegardent `settings.json` en
   `settings.json.kodflow-bak.<horodatage>` avant de l'écrire). Dire ce qui part : les
   liens, la copie dans `<dossier de configuration>/kodflow-shell`, la ligne marquée de
   `.zshrc` (le lien qu'est peut-être `.zshrc` reste un lien), la status line si elle est à
   nous et les règles de `permissions.json` ; **les sessions Claude ne sont pas touchées**.
   Puis donner à l'utilisateur la commande qui retire le plugin, sans quoi le hook
   `SessionStart` repose tout au prochain lancement :
   `claude plugin uninstall kodflow-shell@kodflow` (ou `disable`). `kodflow-shell-setup`
   n'est pas dans le PATH : la forme complète est
   `"${CLAUDE_PLUGIN_ROOT}"/bin/kodflow-shell-setup --uninstall`. `KODFLOW_PERMISSIONS=off`
   ne coupe que les règles de permission.

## Ce qu'il faut vérifier et dire

- `type super-claude` doit répondre un chemin dans `~/.local/bin`, **pas** « is a shell function ».
  Une fonction du même nom masque la commande : le plugin livrerait des mises à jour que
  personne n'exécute. Le setup commente l'ancienne définition dans `~/.shell-functions.sh` et
  en garde une sauvegarde `.pre-kodflow-shell` — le dire quand ça arrive.
- `superclaude` (sans tiret) n'est plus posé. Une version antérieure le liait vers la même
  cible que `super-claude` : la synchronisation retire ce lien quand il pointe vers
  `~/.claude/kodflow-shell/` (`--check` affiche alors `à délier …/superclaude`). Un
  `superclaude` qui n'est pas à nous (fichier ou lien ailleurs) n'est jamais touché.
- Après un premier install, la complétion n'est active que dans un **nouveau** shell (`exec zsh`).
  Le dire au lieu de laisser croire que ça n'a pas marché.
- Si `~/.local/bin` n'est pas dans le PATH, le script le signale : c'est la seule chose que
  l'utilisateur doit corriger lui-même, dans son `.zshrc` ou `.profile`.

## Du symptôme au geste

| Symptôme | Geste |
|---|---|
| `synchronisation incomplète au démarrage` | relancer les trois scripts sans `--quiet`, lire la ligne en erreur |
| `super-claude: command not found` | `ls -lL ~/.local/bin/super-claude` ; erreur (lien absent ou cible disparue) : `install` ; fichier affiché : le PATH |
| `is a shell function` | `grep -n super-claude` dans les fichiers du shell ; `install` ne migre que `~/.shell-functions.sh`, le reste est à l'utilisateur |
| `existe et n'est pas un lien — laissé tel quel` | fichier étranger : le montrer, ne pas l'écraser |
| `non relié vers` ou `copie bin échouée` | droits ou disque de `~/.local/bin` et du dossier de la copie ; corriger, relancer `install` |
| TAB ne propose rien | `exec zsh`, puis lien `$ZSH_CUSTOM/kodflow-shell.zsh` ou ligne marquée de `.zshrc` |
| ancienne version exécutée | lancer `--check` : « à resynchroniser » : `install` ; « à jour » : la copie est la bonne, chercher un autre `super-claude` avec `type -a super-claude` |

Chaque diagnostic finit par `--check` et `type super-claude`.

## Ce que l'intégration donne, une fois posée

```
super-claude                  session neuve ici
super-claude <TAB>            les sessions de ce dossier puis des autres, filtrées sur les
                              mots du titre autant que sur l'id, âge colorié
super-claude <uuid>           reprend — depuis le dossier d'origine de la session
super-claude sessions [-a]    la liste
super-claude clean red|warn|green [-a] [-n]
                              supprime les vieilles sessions, une confirmation par session
                              (Entrée = oui), avec tout ce qui est indexé sur leur id
super-claude rm <TAB> [-y] [-n]
                              supprime une session précise (id ou préfixe, plusieurs
                              acceptés), choisie dans le même sélecteur ; [y/N], Entrée
                              = non, la session en cours refusée
```

`clean` et `rm` demandent confirmation dans un terminal : donner la commande à l'utilisateur,
et ne lancer soi-même que leur forme `-n`, qui ne supprime rien.

Les titres ne sont pas inventés : Claude Code écrit lui-même des enregistrements
`{"type":"ai-title"}` dans le transcript, et c'est ce que la liste affiche.
