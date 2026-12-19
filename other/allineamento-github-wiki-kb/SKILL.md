---
name: allineamento-github-wiki-kb
description: "Tiene allineati repo del progetto, wiki e KB: dove va ogni informazione, come passa dal lavoro alla wiki e alla KB, e cosa controllare prima di ogni commit e push. Da usare quando si scrive in una KB o in una wiki, si consolidano note di una sessione cloud (docs/kb-handoff/), si sta per fare push di un repo di conoscenza, o più sessioni lavorano insieme sugli stessi repo. NON da usare per il codice del progetto in sé, né per il contenuto di una singola pagina wiki."
---

# Allineamento repo, wiki e KB

**Principio**: ogni informazione ha un posto solo, e chi scrive in KB o wiki committa soltanto ciò che ha toccato. Il resto della conoscenza altrui non si travolge mai.

Questa skill è la procedura di lavoro. Le regole di dettaglio stanno nei documenti del repo, qui si rimanda:
- dove vive ogni tipo di informazione: `docs/single-source-of-truth.md`
- review log: `docs/incremental-review-log.md`
- ingest di una sessione: `commands/kb-ingest.md`
- orchestrazione e sessione di controllo: `docs/orchestration.md`

## 1. Dove va ogni informazione

| Cosa | Dove |
|---|---|
| Codice, test, documentazione del progetto, `CLAUDE.md` con le istruzioni operative | repo del progetto |
| Stato corrente del progetto (fase, versione, prossimi passi) | pagina del progetto nella wiki |
| Fatti stabili del progetto (stack, deploy, comandi, trappole) e review log | file di memoria del progetto nella KB |
| Guide riusabili, procedure su risorse condivise | KB |
| Pattern tra progetti non ancora guida, decisioni, lezioni datate | wiki |
| Feedback e preferenze su come Claude deve lavorare | memoria locale di Claude Code, solo questo |
| Segreti | gestore di password o `.env` del server, mai nei repo |

Gli altri posti tengono al massimo un link o una riga. Se stai per copiare un fatto in un secondo posto, scrivi il link e basta.

## 2. Il ciclo

1. **Lavoro nel repo del progetto.** Commit normali, con le regole del progetto.
2. **Cosa è stato imparato?** Se la sessione ha scritto qualcosa che vale oltre il progetto, passa alla fase 3. Altrimenti ti fermi qui.
3. **Strada in base alla sessione.**
   - Sessione locale, con KB e wiki scrivibili: ingest con `/kb-ingest` (con il plugin `/memoteca:kb-ingest`), oppure scrivi tu nelle pagine giuste.
   - Sessione cloud, con KB e wiki in sola lettura: scrivi una nota in `docs/kb-handoff/AAAA-MM-GG-<slug>.md` nel repo del progetto e committala lì. Non si scrive in KB o wiki da una sessione cloud.
4. **Consolidamento in locale (handoff).** In una sessione locale lancia `/kb-ingest handoff` (con il plugin `/memoteca:kb-ingest handoff`), oppure fai gli stessi passi a mano.
   - Leggi ogni nota. Segui la sua sezione "Dove va".
   - Integra "Cosa è stato imparato" nella pagina di destinazione, con la struttura e lo stile già in uso in quel file.
   - Se la nota contiene un segreto, fermati e segnalalo. Non lo copiare.
   - Commit mirato di KB e wiki (fase 5).
   - Rimuovi le note consolidate dal repo del progetto con `git rm` e un commit. Il push del progetto segue le sue regole.
5. **Commit mirato e push di KB e wiki** con lo script di questa skill (sotto), un commit per repo toccato.

Modello di nota handoff:

```markdown
# Handoff 2026-01-15: <titolo breve>

## Cosa è stato imparato
- <fatto o trappola, una riga ciascuno, senza segreti>

## Dove va
- `project-memories/<progetto>.md`, sezione "Trappole"
- `wiki/projects/<progetto>.md`, "Stato corrente"
```

## 3. Prima di ogni push

Controlla, in quest'ordine.

1. **Commit in uscita.** `git log origin/<branch>..HEAD`. Un commit che non riconosci è un allarme: non pubblicare, scopri chi l'ha fatto e perché.
2. **File modificati lasciati fuori.** `git status` nel repo di KB e di wiki. Un file modificato che non hai toccato è di un'altra sessione: non committarlo e non annullarlo. Un file modificato che hai toccato tu e che manca dal commit è una dimenticanza: aggiungilo.
3. **Solo i file toccati.** Nomina i path nel commit. Mai `git add -A`, `git add .` o `git commit -a` su una KB o una wiki: c'è sempre del lavoro altrui nell'albero.
4. **Nessuno stash e nessun `reset --hard`.** Toccano tutto l'albero e cancellano il lavoro non committato di un'altra sessione.
5. **Lock.** Con più sessioni sugli stessi repo, un solo commit alla volta. Lo script di sotto prende il lock per te. A mano, usa lo stesso schema (`mkdir` in `.git`, rilascio a fine).
6. **Nessun segreto.** Prima del commit, passa i file a uno scanner (vedi `KB_COMMIT_SECRET_SCAN`).
7. **Sessione cloud.** Niente commit diretti su `main` o `master` di KB e wiki: nota di handoff.

## 4. Lo script

`${CLAUDE_SKILL_DIR}/scripts/kb-commit.sh` fa i controlli 1, 3, 5, 6 e 7 per te e avvisa sul 2.

```bash
bash "${CLAUDE_SKILL_DIR}/scripts/kb-commit.sh" <repo_dir> "<messaggio>" <file|dir>...
```

Esempio, dopo aver aggiornato una pagina della wiki e un file di memoria:

```bash
bash "${CLAUDE_SKILL_DIR}/scripts/kb-commit.sh" ~/wiki "wiki(progetto-x): stato dopo la release 1.2" wiki/projects/progetto-x.md
bash "${CLAUDE_SKILL_DIR}/scripts/kb-commit.sh" ~/kb "kb(progetto-x): trappole del deploy" project-memories/progetto-x.md
```

Cosa fa, in ordine: lock, scan opzionale, `fetch` e `merge --ff-only`, `add` e `commit` solo sui path dati, controllo dei commit in uscita, `push`, avviso sui file rimasti fuori. Non fa mai stash, `reset --hard` o `add -A` sull'intero repo. Le cancellazioni dentro una directory data entrano nello stesso commit.

Il messaggio deve iniziare con un prefisso ammesso, altrimenti lo script blocca il suo stesso push. Default: `kb(`, `wiki(`, `docs(`, `fix(`, `feat(`, `chore(`, `handoff(`.

| Variabile | Effetto |
|---|---|
| `KB_COMMIT_ALLOWED_PREFIXES` | prefissi ammessi, separati da `\|`. Con `*` il controllo è spento |
| `KB_COMMIT_SECRET_SCAN` | comando che riceve i file e esce con 0 se sono puliti. Con Memoteca: `bash scripts/lib/secret-scan.sh` |
| `KB_COMMIT_LOCK_WAIT` | secondi di attesa del lock, default 130 |
| `CLAUDE_CODE_REMOTE=true` | segnala una sessione cloud: rifiuta su `main` e `master` |

Uscite: 0 ok, 1 errore o commit in uscita non riconosciuto, 2 lock occupato, 3 scan bloccante, 5 `fetch`/`ff-only` rifiutato, 6 push rifiutato, 8 sessione cloud su `main`/`master`. In ogni errore il commit resta locale e il lavoro altrui è intatto. Se il push è rifiutato lo script non ricostruisce nulla: `git fetch`, `git rebase origin/<branch>`, poi rilancia.

Il collaudo è in `scripts/test/kb-commit.test.sh`.

## 5. Una sola sessione di controllo

- Più agenti in parallelo vanno bene, ognuno sul proprio compito e sui propri file.
- **Commit, merge, push e deploy li decide la sessione principale.** Gli agenti consegnano file e report, non pubblicano.
- Niente sessioni secondarie che committano per conto loro sugli stessi repo.
- Prima di ogni push, la sessione principale guarda `git log origin/<branch>..HEAD`.
- Se hai scritto in KB o wiki, commit e push con lo script sui soli file toccati, prima del report finale.

## 6. Review log

Dopo ogni review, aggiorna il log nel file di memoria del progetto, sezione `## Review log`: data, SHA rivisto, esito, finding ancora aperti. Mai nella `docs/` del repo. La prossima review guarda solo `git diff <ultimo-sha>..HEAD`. Se il log non esiste, la prima review è completa. Dettagli e cautele in `docs/incremental-review-log.md`.

Il log si committa con lo script, come ogni altra scrittura in KB:

```bash
bash "${CLAUDE_SKILL_DIR}/scripts/kb-commit.sh" ~/kb "kb(progetto-x): review log a1b2c3d" project-memories/progetto-x.md
```

## Errori tipici

- `git add -A` in una KB con le modifiche di un'altra sessione dentro: commit di lavoro non finito.
- Push senza guardare `git log origin/<branch>..HEAD`: pubblichi un commit che non conosci.
- Stato del progetto copiato in tre posti: due si disallineano.
- Scrivere in KB da una sessione cloud: il commit fallisce o, peggio, finisce su `main`.
- Review log nella `docs/` del repo: il repo di prodotto si riempie di storia di lavoro.
