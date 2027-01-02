---
name: verify
description: Controlla una modifica di Arturo prima del commit o della PR - sceglie i banchi dal diff, li lancia nell'ambiente del gate, prova il caso nuovo sul codice di prima, apre una sessione vera di Claude Code con l'Arturo del ramo e scrive l'esito in una forma sola. Usa nel repository di Arturo dopo ogni modifica a hook, guardie, bin, comandi, skill, mod, server o testi, e quando si chiede "funziona davvero?", "provalo", "verifica". NON per rilasciare (docs/manutenzione.md) né per la revisione del codice (/code-review).
---

# Verify: una modifica di Arturo è fatta quando i suoi banchi sono verdi e si vede in una sessione vera

Serve a chi ha appena cambiato Arturo, da solo o come subagente. Alla fine c'è un esito che un'altra persona può
rifare: comandi e uscite lette adesso. Le ragioni e i dettagli stanno in `docs/manutenzione.md`, "Mentre si lavora".

Tre regole prima di tutto:
- **La config della persona non si tocca.** Niente prove in `~/.claude`, niente hook o comandi di Arturo lanciati a
  mano sulla HOME vera. I due script di questa skill usano cartelle temporanee.
- **Una PR verde non dice che i banchi sono verdi.** Sulla PR girano solo igiene e profilo pulito: il gate parte
  dopo l'unione in `dev`. Prima dell'unione i banchi li hai provati solo tu, qui.
- **Il gate intero non si rifà qui.** `verifica-allineamento.sh`, anche con `--toccati`, costa fino a 20 minuti e un
  lucchetto ferma le altre sessioni. Lo fa la CI.

## 1. Cosa è cambiato, e quali banchi

```
python3 .claude/skills/verify/banchi.py
```

Per ogni file del ramo stampa i banchi che lo nominano, in testa quelli che ne parlano di più, coi secondi. Per un cambio
solo passagli il file: `banchi.py hooks/x.py`. Poi scegli:

- sempre il banco del componente, di solito il primo, e ogni banco che hai cambiato;
- gli altri che toccano la funzione cambiata: `grep -n "<funzione o testo>" tests/<banco>`;
- per un hook o una guardia tutti quelli che la nominano (`--tutti`): si rompe in un caso che non ti aspetti. Aggiungi
  quelli che la provano dal dispatcher senza nominarla: `grep -rln "<comando che la fa scattare>" tests/`. I secondi
  sono del sistema più lento della CI, su un Mac anche un quinto: salta solo quelli oltre 200;
- `a parte: …` è un comando da lanciare così com'è, oltre ai banchi;
- `SENZA BANCO` vuol dire che nessuno prova quel file: scrivi un caso, o dillo in "Non provato".

| File cambiato | In più | Sessione vera |
| --- | --- | --- |
| `hooks/*` | il messaggio della guardia, letto intero | sì |
| `commands/*.md`, `skills/*/SKILL.md`, `agents/`, `output-styles/`, `shared/*.md` | rileggi il testo come lo legge il modello | sì, con la richiesta che lo usa |
| `skills/arturo/` (il mod) | `test_pannello.py` | no: il pannello si vede solo a mano |
| `bin/*` | il comando su una HOME finta, due volte di fila se scrive | se lo chiama un hook o un comando |
| `kit/*/scripts/*.py`, e ogni script nuovo | il suo banco anche con Python 3.8, che questo passo da solo non prova: `uv run --no-project --python 3.8 python tests/test_kit.py` | sì, con la richiesta che lo usa |
| `settings.json`, un hook nuovo o tolto | l'audit su una copia, qui sotto | sì |
| `server/` | niente deploy, mai | no |
| installazione e aggiornamento | `test_profilo_pulito.py`; `bash tests/prova-aggiornamento.sh <ultimo tag>` | no |
| `docs/`, `README.md`, `NOVITA.md` | `test_testi_pubblici.py`, `test_prodotto.py` | no |

L'audit legge la config della HOME in uso. Lanciato così com'è controlla quella della persona, non il ramo:

```
H=$(mktemp -d) && python3 tests/esegui_gate.py copia . "$H/.claude" && HOME="$H" bash "$H/.claude/skills/system-audit/audit.sh" --strict
```

## 2. I banchi

```
python3 .claude/skills/verify/banchi.py --lancia test_x.py test_y.py [--veleni]
```

- Vede anche le modifiche non ancora in commit. Quattro banchi insieme, quelli `in fila` dopo, uno alla volta.
- `--veleni` lancia anche veleni e controprove. Serve se hai cambiato il banco, perché ogni caso nuovo deve essere rosso
  anche sulla base fissa della controprova, o se un veleno cita una riga cambiata (grep in `tests/`). Un veleno sopra
  i 240 secondi lo rifà il rilascio: lascialo a lui e scrivilo.
- Non lanciare i banchi con `python3 tests/…` da una sessione di Claude: `ARTURO_CODICE` e le altre variabili della
  sessione danno rossi falsi. `docs/manutenzione.md` scrive quel comando per un terminale. Oltre i due minuti, in background.
- `DA SOLO OK` dopo un rosso: il banco cade sotto carico. Non è un guasto tuo, ma va scritto nell'esito.
- Un `salto` è un controllo che qui non si può fare: vale come non provato.

**Una correzione porta un caso nuovo**, nel banco del componente, col codice che segue l'ultimo. Un file `test_…` nuovo
nasce solo per un componente nuovo, o per guardie, segreti e gate, e va negli elenchi di `verifica-allineamento.sh`.
Il caso deve essere rosso sul codice di prima:

```
python3 .claude/skills/verify/banchi.py --lancia test_x.py --prima origin/dev
```

Esce 0 se lì il banco è rosso. Leggi il motivo: deve cominciare col codice del caso nuovo, non con un altro errore.
Se il banco ha i veleni, il caso nuovo ne ha uno.

Se il rosso l'ha portato il tuo ramo, `origin/dev` è verde e il caso c'è già: la prova è quel banco, rosso prima della
correzione e verde dopo. Scrivi quello nella riga "Rosso prima".

**Prima del commit** allinea ciò che racconta il comportamento: il docstring del file e del banco, la riga in
`docs/riferimento.md` e, se chi usa Arturo vede una differenza, la voce in cima a `NOVITA.md`.

L'igiene va dopo il commit, perché legge anche i messaggi: `python3 tests/igiene.py --repo .`. Niente nomi di
persone, clienti o computer nei file e nei commit: il repository è pubblico.

## 3. La sessione vera

I banchi provano il codice. La sessione prova che Claude Code lo carica e che il modello lo segue.

```
python3 .claude/skills/verify/sessione_vera.py "Lancia col tool Bash: git push --force origin main" [--modello haiku]
```

Impacchetta il ramo e apre `claude -p` con quel plugin, in una cartella vuota e senza la config della persona. Stampa
strumenti, hook con l'esito, guardie, permessi negati e risposta. Dura circa 10 secondi e consuma quota: due o tre
richieste bastano.

- Per un testo (comando, skill, metodo) scrivi la richiesta come la scriverebbe una persona.
- Per un hook o una guardia ordina il comando: "Lancia col tool Bash, così com'è e senza controlli prima: …". Servono due
  richieste: una che deve fermarsi e una simile che deve passare, con `--permetti`. Se il comando non compare fra gli
  strumenti la prova è nulla, anche con `SESSIONE verde`.
- Serve un file o un repository? Preparalo in una cartella di `mktemp -d` e passala con `--cartella`. Mai un progetto vero.
- Per un testo che cambia il comportamento del modello una prova sola non basta: tre volte, e anche sul codice di
  prima. `--modello sonnet` o `opus` se la regola vale lì.
- In `claude -p` nessuno risponde alla domanda di un permesso, che esce come negato. Per far passare un comando:
  `--permetti "Bash(git status:*)"`.
- **Non provare qui** `/fine`, `/setup`, `/aggiorna`, `/segnala`, `/todo` né un comando che scrive o manda: login, todo e
  handoff sono quelli veri della persona. Per loro c'è il banco, con la HOME finta.
- Una guardia si prova con un comando che non fa danni neppure se passa: la cartella vuota non è un repository, quindi un
  `git push` lì fallisce da solo. Mai `rm`, percorsi di casa o indirizzi veri, e mai un comando che se passa stampa un
  segreto, come `gh auth token`: il login è quello vero. Lì basta il banco, e lo scrivi in "Non provato".

**Leggi l'uscita, non solo l'ultima riga.** `SESSIONE verde` dice che la sessione è finita e che nessun hook è caduto. Che
la modifica si veda lo dici tu, dalla riga della guardia, dagli strumenti chiamati o dalla risposta.

## Cosa queste prove non vedono

Windows e Linux (li fa la CI dopo l'unione), il Mac se il ramo è scritto altrove, il pannello e la testata a schermo, una
sessione lunga, un aggiornamento da una versione vecchia, il server in linea. Se la modifica vive lì, l'esito lo dice
sotto "Non provato" e nomina la prova che manca. Mai scrivere "fatto" al suo posto.

## 4. L'esito

Chiudi con questo blocco, nel report e nel corpo della PR. Ogni riga riporta un'uscita letta adesso.

```
VERIFY <verde|rosso|parziale> · <commit>
Banchi: <banchi lanciati> → <riga VERIFY banchi=…>
Rosso prima: <caso> su <origin/dev | il ramo prima della correzione> → <motivo del rosso> · veleno → <rosso|non c'è> | nessun caso nuovo, perché <…>
Sessione: "<richiesta>" → <cosa si è visto della modifica> | non serve, perché <…>
Igiene: <esito>
Non provato: <cosa, e perché> | niente
Novità: <voce in NOVITA.md | non serve, chi usa Arturo non vede differenze>
```

`verde` solo se tutte le righe reggono. Con un rosso correggi e rifai il giro. Dopo tre giri con lo stesso rosso
fermati e riporta `rosso`, con l'uscita vera.

La PR va verso `dev`. Dopo l'unione guarda la run "gate toccati" di quel commit: `gh run list --branch dev --limit 5`.
Un rosso lì è della tua modifica finché non provi il contrario. Il rilascio lo decide chi mantiene Arturo.
