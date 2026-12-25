---
name: allineamento-github-wiki-kb
description: "Tiene allineati repo del progetto, wiki e KB: dove va ogni informazione, come passa dal lavoro alla wiki e alla KB, e cosa controllare prima di ogni commit e push. Da usare quando si scrive in una KB o in una wiki, si consolidano note di una sessione cloud (docs/kb-handoff/), si sta per fare push di un repo di conoscenza, o più sessioni lavorano insieme sugli stessi repo. NON da usare per il codice del progetto in sé, né per il contenuto di una singola pagina wiki."
---

# Allineamento repo, wiki e KB

**Principio**: ogni informazione ha un posto solo, e chi scrive in KB o wiki committa soltanto ciò che ha toccato. Il resto della conoscenza altrui non si travolge mai.

Questa skill è la procedura di lavoro. L'ingest di una sessione è descritto nel comando `/memoteca:kb-ingest`.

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
   - Rimuovi le note consolidate dal repo del progetto con `git rm -- <file>` e poi `git commit -m "docs(handoff): note consolidate" -- <file>`, così il resto che è in stage resta fuori. Il push del progetto segue le sue regole.
5. **Commit mirato e push di KB e wiki** con la procedura della fase 4 di questa skill, un commit per repo toccato.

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

1. **Commit in uscita** (solo se il repo ha `origin`). `git log origin/<branch>..HEAD`. Un commit che non riconosci è un allarme: non pubblicare, scopri chi l'ha fatto e perché.
2. **File modificati lasciati fuori.** `git status` nel repo di KB e di wiki. Un file modificato che non hai toccato è di un'altra sessione: non committarlo e non annullarlo. Un file modificato che hai toccato tu e che manca dal commit è una dimenticanza: aggiungilo.
3. **Solo i file toccati.** Nomina i path nel commit. Mai `git add -A`, `git add .` o `git commit -a` su una KB o una wiki: c'è sempre del lavoro altrui nell'albero.
4. **Nessuno stash e nessun `reset --hard`.** Toccano tutto l'albero e cancellano il lavoro non committato di un'altra sessione.
5. **Lock.** Con più sessioni sugli stessi repo, un solo commit alla volta (`mkdir` in `.git`, rilascio a fine).
6. **Nessun segreto.** Prima del commit, leggi il diff in stage (fase 4, punto 4).
7. **Sessione cloud.** Niente commit diretti su `main` o `master` di KB e wiki: nota di handoff.

## 4. La procedura di commit

Un repo alla volta, con i soli file che hai toccato. `<repo>` è la cartella di wiki o KB, `<branch>` il branch corrente (`git -C <repo> symbolic-ref --short HEAD`). Se un passo fallisce ti fermi, rilasci il lock e lo dici.

Prima guarda se c'è un remote: `git -C <repo> remote get-url origin`. Se fallisce, `origin` non esiste: salta i punti 3, 6 e 7 e finisci col commit locale.

1. **Lock.** `mkdir <repo>/.git/conoscenza.lock`. Se esiste già, un'altra sessione sta scrivendo: aspetta. Toglilo di tua iniziativa solo se l'utente conferma che nessuno lo sta usando. A fine lavoro, anche dopo un errore: `rmdir <repo>/.git/conoscenza.lock`.
2. **Sessione cloud.** Se `<branch>` è `main` o `master` e la sessione è cloud, fermati: nota di handoff (fase 3).
3. **Allineamento** (solo se `origin` esiste). `git -C <repo> fetch origin`, poi, se il branch è già su `origin` (`git -C <repo> rev-parse --verify origin/<branch>`), `git -C <repo> merge --ff-only origin/<branch>`. Se viene rifiutato, fermati: niente stash e niente `reset`.
4. **Stage e controllo dei segreti.**
   - `git -C <repo> add -A -- <file>...` con i path uno per uno (o la sola cartella che hai toccato).
   - `git -C <repo> diff --cached --name-only -- <file>...`: non deve comparire niente come `.env`, `*.pem`, `*.p8`, `*.p12`, keystore o file di account di servizio. I file binari non si leggono nel diff: controllane il nome e l'origine.
   - `git -C <repo> diff --cached -- <file>...`: leggilo tutto. Cerca blocchi di chiavi private, token con prefissi noti (`ghp_`, `github_pat_`, `sk-`, `sk_live_`, `AKIA`, `AIza`, `xox`), stringhe JWT (`eyJ...`), URL con `utente:password@`, assegnazioni a `password`, `secret` o `token` con un valore vero.
   - Se trovi qualcosa: `git -C <repo> restore --staged -- <file>` (in un repo senza commit `git -C <repo> rm --cached <file>`), niente commit, indica file e riga senza ripetere il valore.
   - È un controllo a lettura: meno affidabile di uno scanner automatico. Dillo se il diff è troppo grande per leggerlo tutto, e in quel caso non fare il push.
5. **Commit.** Senza modificare i file dopo il controllo: `git -C <repo> commit -m "<messaggio>" -- <file>...`. Il messaggio inizia con un prefisso riconoscibile: `kb(`, `wiki(`, `docs(`, `fix(`, `feat(`, `chore(`, `handoff(`.
6. **Commit in uscita** (solo se `origin` esiste). `git -C <repo> log origin/<branch>..HEAD --format="%h %an %s"`; se il branch non è ancora su `origin`, `git -C <repo> log --format="%h %an %s"`. Se c'è un commit che non riconosci, non fare il push: il tuo resta in locale.
7. **Push** (solo se `origin` esiste). `git -C <repo> push origin HEAD:refs/heads/<branch>`. Se è rifiutato, il commit resta locale: `git fetch`, `git rebase origin/<branch>`, rifai il punto 6 e riprova. Se il rebase dà conflitti, `git rebase --abort` e chiedi.
8. **Rimasti fuori.** `git -C <repo> status --porcelain`: segnala ciò che è ancora modificato.

Esempio, dopo aver aggiornato una pagina della wiki:

```bash
git -C ~/wiki add -A -- wiki/projects/progetto-x.md
git -C ~/wiki diff --cached -- wiki/projects/progetto-x.md
git -C ~/wiki commit -m "wiki(progetto-x): stato dopo la release 1.2" -- wiki/projects/progetto-x.md
```

## 5. Una sola sessione di controllo

- Più agenti in parallelo vanno bene, ognuno sul proprio compito e sui propri file.
- **Commit, merge, push e deploy li decide la sessione principale.** Gli agenti consegnano file e report, non pubblicano.
- Niente sessioni secondarie che committano per conto loro sugli stessi repo.
- Prima di ogni push, la sessione principale guarda `git log origin/<branch>..HEAD`.
- Se hai scritto in KB o wiki, commit e push con la procedura della fase 4 sui soli file toccati, prima del report finale.

## 6. Review log

Dopo ogni review, aggiorna il log nel file di memoria del progetto, sezione `## Review log`: data, SHA rivisto, esito, finding ancora aperti. Mai nella `docs/` del repo. La prossima review guarda solo `git diff <ultimo-sha>..HEAD`. Se il log non esiste, la prima review è completa. Segna lo SHA davvero rivisto, non uno successivo; riporta nella riga nuova i finding ancora aperti; se la storia è stata riscritta e lo SHA non esiste più, rifai una review completa.

Il log si committa con la procedura della fase 4, come ogni altra scrittura in KB.

## Errori tipici

- `git add -A` in una KB con le modifiche di un'altra sessione dentro: commit di lavoro non finito.
- Push senza guardare `git log origin/<branch>..HEAD`: pubblichi un commit che non conosci.
- Stato del progetto copiato in tre posti: due si disallineano.
- Scrivere in KB da una sessione cloud: il commit fallisce o, peggio, finisce su `main`.
- Review log nella `docs/` del repo: il repo di prodotto si riempie di storia di lavoro.
