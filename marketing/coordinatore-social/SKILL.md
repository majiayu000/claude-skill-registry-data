---
name: coordinatore-social
description: "Coordina post, caroselli, reel e storie di uno o più progetti: calendario editoriale in schede dentro il repo del progetto, piano di lancio di un'app sugli store, produzione affidata alle skill esistenti, approvazione a lotti da parte dell'utente (in chat o su Telegram), programmazione e pubblicazione con backend intercambiabile (browser, telefono, Postiz), misura. Da usare quando si avvia o si porta avanti la comunicazione social di un progetto, il lancio di un'app o la ripresa di una pagina ferma, si prepara il lotto settimanale da approvare, si programma ciò che l'utente ha approvato, o serve la vista d'insieme delle uscite. NON da usare per scrivere un singolo testo (vedi testi-umani), per la scheda store né per un calendario editoriale che ha già un suo formato."
---

# Coordinatore social

**Principio**: l'utente decide e approva, l'agente prepara, programma e tiene il registro. Nessun testo esce senza il suo ok. Il ritmo è quello di una persona sola: pochi contenuti buoni, ricavati dallo stesso materiale.

La skill la usa il lead (sessione principale). Non c'è un agente dedicato: un subagent non può chiedere l'ok all'utente né delegare ad altri agenti, e la pubblicazione dal browser vuole una sola sessione per volta. La produzione va agli agenti esistenti (tabella "Produzione").

## Da leggere prima

- Testi: skill `testi-umani` (toglie le impronte AI) e, se ne hai una, la tua skill di voce. Strategia di contenuto, lancio, annunci: le skill di marketing che hai installato.
- Grafiche: skill `image-gen` (flusso gratuito prima, API a pagamento solo con ok).
- Browser: skill `claude-in-chrome` (scelta del browser per deviceId, cosa fare se l'estensione non risponde).
- Lavori non presidiati e ok su Telegram: skill `approvazione-telegram`.
- Prima di adottare uno strumento esterno di pubblicazione: skill `valuta-strumento`.
- Prima di dichiarare un lotto pronto: skill `verifica-prima-di-completare`.
- Per decidere il piano di un progetto nuovo con l'utente: skill `brainstorming-design`.

## Regole fisse

1. **Solo testi approvati.** L'approvazione si registra con lo script e vale per un'impronta: testi, asset e destinazione (progetto, piattaforma, account, formato). Cambia una virgola, un'immagine o l'account: l'ok decade e si richiede. Limite: l'impronta ferma le modifiche involontarie, non chi edita la scheda a mano riscrivendo anche il campo `approvato`. Lì la difesa è di processo: `approvato` lo scrive solo `calendario.py approva`, subito dopo l'ok dell'utente, e il diff delle schede si guarda prima del commit.
2. **Delega dopo l'ok, se l'utente l'ha detto.** Quando l'utente ha dato questa delega in chat, con il testo approvato programmazione e pubblicazione di post e commenti le fa l'agente senza un secondo ok, poi riferisce cosa e quando. Senza delega esplicita si chiede l'ok anche per il clic finale. Commenti sotto post altrui e risposte a persone: testo approvato come per i post.
3. **Un browser dedicato**, scelto per deviceId, un agente per volta, mai schede altrui.
4. **Tono**: fatti senza epica, niente vanto. Si racconta come funziona l'app e quale problema risolve, non come è stata costruita né i suoi inciampi. Ogni numero viene dai "Fatti verificati" del brief.
5. **Niente spese**: nessuna API a pagamento (immagini, video, voci) senza ok esplicito nella sessione; nessuna promozione a pagamento, mai (solo proposta, vedi "Misura").
6. **Mai segreti nel repo**: token di piattaforme e backend solo in un `.env` fuori dal repo.
7. **Messaggi per l'utente** (testi da approvare, messaggi che manderà lui): dentro blocchi di codice, paragrafi su una riga.
8. **Azioni irreversibili non presidiate**: ok su Telegram (vedi "Approvazione a lotti").
9. **Niente automazioni contro i termini delle piattaforme** (elenco in "Anti-pattern").

## Scelte di default

Si confermano con l'utente all'avvio e si scrivono nel brief.
- **Account dedicati per ogni app pubblicata**: un account Instagram professionale e una Pagina Facebook, non il profilo personale. Gli account li crea l'utente (password e verifiche sono sue); l'agente prepara nome, bio, immagine del profilo e copertina e li scrive nel brief.
- **Cartella di coordinamento** (facoltativa, per più progetti): un file con l'elenco dei repo seguiti, la vista d'insieme generata (`VISTA.md`) e il materiale comune. Il calendario di ogni app resta nel suo repo.
- **Ritmo**: lotto un giorno fisso a settimana (default: domenica), al massimo 3 uscite a settimana per progetto. Finché l'utente non lo conferma, il brief lo riporta come proposta.

## Dove vive il calendario (fonte unica)

- **Repo del progetto**, cartella `docs/social/`:
  - `BRIEF.md`: pubblico, account, pilastri, fatti verificati, ritmo, piano di lancio (modello: `modelli/brief.md`).
  - `uscite/AAAA-MM-GG-<piattaforma>-<slug>.md`: una scheda per uscita (modello: `modelli/uscita.md`). **È l'unica fonte dello stato.**
  - `assets/`: immagini finali in git. **I video non entrano nella storia del repo**: il `.gitignore` del progetto esclude `docs/social/assets/**/*.mp4`, `*.mov` e `*.webm`; il file resta in `assets/` sulla macchina che lo ha prodotto (è lì che si calcola l'impronta e da lì parte il caricamento) e una copia va nella cartella video condivisa indicata nel brief. Registrazioni grezze e render intermedi fuori da git.
- **Nessuna tabella del calendario salvata nel repo**: la vista si genera dalle schede, per un progetto o per più progetti insieme. L'unico file di vista è `VISTA.md` nella cartella di coordinamento, rigenerato dallo script e mai modificato a mano.
- Se tieni una wiki di progetto: una riga di stato (fase della campagna e link a `docs/social/BRIEF.md`), non l'elenco delle uscite.
- Il repo è scrivibile anche dalle sessioni cloud: lì si preparano schede e bozze; la pubblicazione dal browser no. Su ogni macchina diversa da quella che ha prodotto il video il file non c'è: l'impronta segna ASSET MANCANTE, `approva` e `controlla` rifiutano. Per lavorare altrove si copia prima il file dalla cartella video condivisa nello stesso percorso di `assets/` e si rilancia `controlla`, che torna PRONTA solo se il file è identico a quello approvato.

## Il calendario

### Scheda uscita

Frontmatter piatto, una chiave per riga:

| Campo | Valori |
|---|---|
| `progetto` | slug del progetto |
| `piattaforma` | `instagram`, `facebook`, `linkedin`, `x`, `tiktok`, `youtube` |
| `account` | handle copiato dall'URL del profilo |
| `formato` | `post`, `carosello`, `reel`, `story`, `thread`, `commento`, `video`, `diffusione` (una per famiglia, vedi "Diffusione") |
| `quando` | `2027-01-12T18:30+01:00` |
| `stato` | `idea` → `bozza` → `approvato` → `programmato` → `pubblicato` → `misurato` (oppure `annullato`); transizioni sotto |
| `backend` | `browser-nativo`, `browser-diretto`, `telefono`; `postiz` è rifiutato da `controlla` finché non è abilitato (vedi "Backend") |
| `famiglia` | il materiale madre da cui deriva (stesso nome nei vari formati) |
| `asset` | lista di percorsi relativi a `docs/social/` |
| `approvato` | scritto solo da `approva`: data, chi, impronta |
| `rif_backend`, `link`, `misura` | id del contenuto programmato, URL pubblico, numeri raccolti |

Nel corpo, ciò che verrà pubblicato sta in blocchi ```` ```testo ````, uno per sezione: didascalia, testo delle slide, testo a schermo del reel, testo dello sticker della story, primo commento. Il resto (obiettivo, note di produzione, esito) è libero e non entra nell'impronta.

Transizioni ammesse (tabella `TRANSIZIONI` dello script, che le fa rispettare):

| Da | Verso |
|---|---|
| `idea` | `bozza`, `annullato` |
| `bozza` | `idea`, `annullato`; `approvato` solo con `approva` |
| `approvato` | `programmato`, `pubblicato`, `bozza`, `annullato` |
| `programmato` | `pubblicato`, `bozza`, `annullato`; `approvato` con una nuova `approva` dopo una modifica |
| `pubblicato` | `misurato` |
| `misurato` | nessuno |
| `annullato` | `bozza` |

Verso `programmato` e `pubblicato` serve un'approvazione con impronta valida. Il frontmatter non ammette chiavi duplicate; un fence simile a ```` ```testo ```` ma diverso (```` ```text ````, ```` ```Testo ````) è un errore, non un blocco ignorato.

Campi per formato:
- **post**: didascalia, 1 immagine (1080x1350 su Instagram).
- **carosello**: didascalia + un blocco con il testo di ogni slide; 5-8 immagini 1080x1350.
- **reel**: didascalia + testo a schermo per scena; video 9:16 1080x1920, copertina dal fotogramma con il logo (il primo è spesso nero).
- **story**: testo dello sticker e link; 1-3 immagini 1080x1920, testo tra y=260 e y=1660. Lo sticker link nasce al centro dell'immagine: si progetta la storia con il centro libero.
- **LinkedIn**: testo semplice, link nel primo commento.

### Script

```bash
S="${CLAUDE_SKILL_DIR}/scripts/calendario.py"
python "$S" vista ~/progetti/app-a ~/progetti/app-b --da 2027-01-11 --a 2027-01-17
python "$S" vista --config ~/social/progetti.txt     # scrive VISTA.md lì accanto
python "$S" lotto <repo...> --da ... --a ... --out <cartella-temporanea>/lotto.html
python "$S" approva <scheda> --chi <nome>
python "$S" impronta <scheda>           # stampa l'impronta e segnala gli asset mancanti
python "$S" controlla <scheda>          # PRONTA solo con ok valido e asset presenti
python "$S" imposta <scheda> stato=programmato rif_backend=... link=...
```

La vista segnala: APPROVAZIONE DECADUTA, ASSET MANCANTE, IN RITARDO, SENZA LINK, DA MISURARE, SENZA DIFFUSIONE. Lo script rifiuta di scrivere `approvato` a mano e di portare a `programmato` una scheda con l'ok decaduto. `progetti.txt`: un percorso di repo per riga, `#` per i commenti. Solo libreria standard di Python. Test: `python -m pytest -q "${CLAUDE_SKILL_DIR}/tests"`.

**Abilitare un backend.** `BACKEND_ABILITATI` (in cima allo script) contiene `browser-nativo`, `browser-diretto` e `telefono`. Un altro backend noto (oggi `postiz`) si abilita dopo la prova a 24 ore descritta più sotto, in uno di due modi: lo si aggiunge all'insieme nello script, oppure si imposta la variabile d'ambiente `CALENDARIO_BACKEND_ABILITATI=postiz` (elenco separato da virgole, si somma all'insieme). Finché non è abilitato, `controlla` rifiuta le schede che lo usano.

## Piano di lancio di un'app

Si scrive nel `BRIEF.md`, con l'utente, prima di produrre qualsiasi contenuto. Giorno T = l'app è in produzione su almeno uno store. Le fasi (beta, early access, lancio, post-lancio) sono quelle di una skill di lancio, adattate a una persona sola:

| Quando | Fase | Contenuti | Prerequisiti |
|---|---|---|---|
| T-3 settimane | beta | 1 reel "il problema e come lo risolve l'app" + lo stesso tema su LinkedIn | brief approvato, fatti verificati, account dell'app creati dall'utente |
| T-2 settimane | beta | 1 carosello "come funziona"; story di ricerca tester se serve (test chiuso su Play) | link di opt-in |
| T-1 settimana | early access | 1 reel con l'anteprima della funzione chiave | controllo del sito e delle anteprime social, scheda store rivista, link store pronti |
| T | lancio | reel di annuncio, story con gli screenshot dello store, post LinkedIn, post Facebook: tutti della famiglia "lancio" | app scaricabile, link verificati il giorno stesso |
| T+1, T+2, T+3 settimane | post-lancio | 2 uscite a settimana: una funzione per volta, una risposta a domande vere arrivate, un aggiornamento | misure della settimana prima |
| T+4 settimane | bilancio | nessun contenuto nuovo obbligatorio | misure raccolte, decisione dell'utente sul seguito |

Regole del ritmo:
- Default da confermare: lotto un giorno fisso, al massimo 3 uscite a settimana per progetto durante il lancio, 1-2 dopo. Le storie si aggiungono solo se l'utente ha tempo di pubblicarle dal telefono.
- Un lancio per volta: mai due progetti nelle stesse 4 settimane.
- Tempo dell'utente: un lotto a settimana da approvare in 15 minuti al massimo.
- Canali "presi in prestito" (gruppi, associazioni, club, sezioni locali): l'agente prepara il messaggio in un blocco di codice, lo manda l'utente.

**Una famiglia, tre formati.** Ogni settimana nasce da un materiale madre: uno screencast di 30-45 secondi o 5-6 schermate più un fatto verificato. Ne derivano un reel (15-30 s, le scene migliori), un carosello (fotogrammi chiave con una frase ciascuno), una story (un fotogramma più sticker) e, se ha senso, un post LinkedIn con GIF. Stesso fatto, parole diverse per piattaforma, una scheda per uscita.

## Ripresa di una pagina esistente

Per una pagina già aperta e poi lasciata ferma.
1. **Audit in sola lettura** sul browser dedicato: account e tipo (professionale o personale, pagina collegata), bio e link, data dell'ultima uscita, cosa è uscito negli ultimi 12 mesi e cosa ha funzionato secondo le statistiche native, commenti e messaggi senza risposta (si elencano all'utente, non si risponde), link rotti. Nessuna modifica, nessun clic su "segui", "rispondi" o "modifica".
2. **Report all'utente** in 10 righe: stato, problemi, tre cose da sistemare prima di ripartire.
3. **Piano di ripartenza** nel `BRIEF.md` del repo: bio e link aggiornati (testi approvati come i post), una prima uscita che dice cosa c'è di nuovo senza scusarsi del silenzio, poi 4 settimane al ritmo "post-lancio" e un bilancio a fine periodo.
4. Le modifiche al profilo (bio, link, immagine) le fa l'agente solo con testo e immagine approvati in chat.

## Produzione: chi fa cosa

Modello più economico che basta. Lavori indipendenti in parallelo.

| Lavoro | Skill o strumento | Agente |
|---|---|---|
| Brief, pilastri, piano di lancio, proposta di budget | skill di strategia e di annunci, se le hai | lead con l'utente |
| Bozze di didascalie, slide, copioni | `testi-umani` (+ la tua skill di voce) | `fast-worker` |
| Controllo meccanico del lotto: `check.py` di `testi-umani`, limiti di caratteri, link, peso e misure degli asset, `calendario.py vista` | `testi-umani`, questa skill | `quick-worker` |
| Story dagli screenshot dello store con parametri già decisi | script tuo o del progetto | `quick-worker` |
| Grafiche nuove (caroselli, copertine) | `image-gen` (handoff gratuito; API solo con ok) | `fast-worker` |
| Screencast di una web app | strumento di registrazione a tua scelta | `fast-worker` |
| Registrazioni e screenshot dell'app dal simulatore o dall'emulatore | pattern del progetto mobile | `mobile-dev` |
| Montaggio reel, testi animati | strumenti video che hai | `fast-worker` |
| Ricodifica video sotto i 10 MB (vedi "Gotcha del browser") | `ffmpeg` | `quick-worker` |
| Approvazione, programmazione, pubblicazione, commit | questa skill | lead, una sola sessione |

Ogni prompt di produzione include: la scheda, il brief, i fatti verificati, il formato con le misure, report in italiano con tetto di righe. Gli screenshot si controllano uno per uno: solo account demo, nessun dato personale (nomi, email, posizioni).

## Approvazione a lotti

Il giorno del lotto (nel brief) il lead genera la vista della settimana seguente e il provino: `calendario.py lotto ... --out <cartella-temporanea>/lotto-AAAA-MM-GG.html`, da aprire nel browser: anteprime di immagini e video, testi, avvisi. Poi si approva in uno di due modi.

### Via 1: in chat

1. Un messaggio unico: tabella numerata (giorno, ora, progetto, piattaforma, formato); per ogni uscita i testi esatti, ciascuno nel suo blocco di codice; il percorso del provino.
2. L'utente risponde in una riga: "ok tutto", oppure "ok 1, 2, 4; 3: cambia ...". Nessun silenzio vale come ok.
3. Per ogni uscita approvata: `calendario.py approva <scheda> --chi <nome>`. Lo script scrive data e impronta.

### Via 2: su Telegram (azioni non presidiate)

Con la skill `approvazione-telegram`. Per i social, regole in più rispetto allo schema base:
- **Un messaggio per uscita**, con i pulsanti Approva e Annulla.
- **Media mandati prima dei pulsanti** (foto, video, gruppi da 2-10), così si approva ciò che si vede.
- **Ok legato allo sha256 di testo + byte dei media**: cambiare un'immagine invalida l'ok.
- **Testi lunghi divisi** in più messaggi prima di quello coi pulsanti (oltre circa 3500 caratteri, il limite di Telegram è 4096), mai troncati.
- **Un bot dedicato ai social, separato da quello tecnico**: altro token, altra chat di approvazione, altri tempi (richiesta valida a lungo, ok con scadenza). Un bot per uso, un solo processo che legge gli aggiornamenti.
- Lo script `chiedi_ok.py` della skill copre solo testo e pulsanti: media, hash dei file e divisione dei testi vanno aggiunti nel tuo servizio. Dopo l'esito "approvato" si registra comunque `calendario.py approva`.

### In entrambi i casi

- **Modifica dopo l'ok** (anche una parola, un hashtag, un'immagine): l'impronta cambia, la vista mostra APPROVAZIONE DECADUTA, la programmazione si blocca. Si mostra all'utente solo la differenza, si riapprova. Se l'uscita era già programmata sulla piattaforma, la si annulla o la si modifica lì e si riverifica.
- Commit delle schede nel repo del progetto, deciso dalla sessione principale.

## Programmazione e pubblicazione

### Contratto comune a ogni backend

Per ogni uscita, nell'ordine; al primo dubbio ci si ferma e si riferisce:
1. `calendario.py controlla <scheda>` deve dire PRONTA.
2. **Già uscito?** Si cerca il contenuto tra i pubblicati e i programmati della piattaforma (per `rif_backend` o per l'inizio del testo). Se c'è: si aggiorna la scheda e non si invia nulla.
3. **Account giusto**, letto dall'URL del profilo o dal backend, non da una schermata.
4. **Invio**: testi dei blocchi e asset, identici. Programmazione nativa quando esiste, perché esce anche a computer spento.
5. **Verifica**: si rilegge dalla piattaforma il testo (confronto con l'approvato), i media, data e ora.
6. **Registro**: `calendario.py imposta <scheda> stato=programmato|pubblicato rif_backend=... link=...`, ora effettiva nella sezione Esito. Le schede sono il registro di ciò che è uscito (`vista --stato pubblicato`).
7. Report all'utente: cosa, quando, link.

Fermarsi se: login richiesto, CAPTCHA, account diverso, file non caricabile, testo diverso dopo l'inserimento, interfaccia diversa da quella descritta, dubbio che sia già uscito. Mai riprovare alla cieca dopo un errore a metà: prima il controllo "già uscito?".

### Backend `browser-nativo` e `browser-diretto`

Claude in Chrome sul browser dedicato, scelto per deviceId come descrive la skill `claude-in-chrome`; sessione presidiata, un agente per volta. `browser-nativo` usa la programmazione della piattaforma; `browser-diretto` pubblica all'ora esatta e richiede una sessione aperta a quell'ora.

Cosa tentare per piattaforma. Sono osservazioni, non garanzie: le interfacce cambiano. Ciò che non hai ancora provato si prova la prima volta in sessione presidiata, e l'esito si annota nel tuo registro.

| Piattaforma e formato | Come | Stato |
|---|---|---|
| LinkedIn post con immagine, GIF, video | programmazione nativa (icona orologio nel compositore) | osservato funzionante |
| LinkedIn primo commento | non si programma: sessione presidiata o coda Telegram | osservato |
| Instagram reel | instagram.com: i video diventano reel; "Programma contenuti" nel passo della didascalia | da provare sul tuo account |
| Instagram post e carosello | instagram.com | da provare |
| Instagram story | non da instagram.com su desktop; da Meta Business Suite (compositore storie, con "Programma"), altrimenti backend `telefono` | da provare |
| Facebook post, reel, story | Meta Business Suite | da provare con un'uscita presidiata prima di metterla in calendario |
| X | digitazione reale o paste (`form_input` non salva) | pubblicazione sì; programmazione nativa da verificare |

Un'attività pianificata che pubblica da sola richiede l'ok su Telegram prima del clic finale e un prompt completo (testo esatto, account, deviceId, controllo "già uscito?", condizioni di arresto), provato fino all'ultimo passo prima di affidarle una pubblicazione vera. Ogni attività pianificata è una sessione nuova senza memoria.

#### Gotcha del browser

- **`file_upload` accetta al massimo 10 MB per chiamata.** Video più pesanti: `ffmpeg -c:v libx264 -preset slow -crf 25 -movflags +faststart -c:a aac -b:a 128k` (osservato a dicembre 2026: 82 s in 1080p sono rimasti sotto 8 MB), poi si estrae un fotogramma per controllare la nitidezza del testo.
- Non cliccare "Seleziona dal computer": apre la finestra di sistema, che l'agente non vede. Si cerca l'input file con `find` e si usa `file_upload`; dove l'input compare solo dopo un clic, si neutralizza prima `HTMLInputElement.prototype.click` per i `type=file`.
- Editor `contenteditable` (LinkedIn): `form_input` non va; funziona `document.execCommand('insertText', ...)` dopo il focus. Il paste sintetico viene ignorato.
- Miniatura video: di default è il primo fotogramma, spesso nero. Si carica come copertina un fotogramma con il logo.
- **Meta Business Suite, sticker link della storia** (osservato a dicembre 2026, l'interfaccia cambia): con destinazione solo Instagram "Aggiungi link" è disabilitato; si usa Modifica, Altri adesivi, Link (testo facoltativo, massimo 25 caratteri). Lo sticker nasce al centro dell'immagine: si progetta con il centro libero, oppure lo si sposta con una sequenza JS di `pointerdown`/`pointermove` a piccoli passi/`pointerup` sul suo contenitore (`left_click_drag` non lo sposta), verificando con uno zoom.
- **Meta Business Suite, didascalia (Draft.js)** (osservato a dicembre 2026, l'interfaccia cambia): `insertText` con i `\n` scompone i blocchi. Si scrive un paragrafo per volta con `type` e `Return Return`, gli hashtag per ultimi seguiti da uno spazio, poi Escape, `End` e `BackSpace` per togliere lo spazio. Mai `execCommand('selectAll')` seguito da `delete`: rimuove l'editor dal DOM e il composer va ricaricato. Verifica leggendo i `[data-block=true]` uniti da `\n`.
- Dopo "Programma" Business Suite propone di promuovere il post a pagamento: si risponde "Forse più tardi", mai altro.
- Un'attività non può usare le schede del gruppo di un'altra sessione: se un'esecuzione si ferma a metà, chi riprende rifà il percorso in una scheda sua. Un agente che chiude le sue schede può chiudere quelle di un altro: per questo un agente per volta.

### Backend `telefono`

Per le storie e per tutto ciò che il browser non fa. L'agente prepara asset finale, testo dello sticker, link e orario; l'utente pubblica dal telefono e risponde "fatto"; l'agente aggiorna la scheda. Nessuna automazione del telefono.

### Backend `postiz` (self-hosted, da provare)

Postiz ([gitroomhq/postiz-app](https://github.com/gitroomhq/postiz-app)) è un programmatore di post che si ospita da soli e ha un'API pubblica. Valutalo prima con la skill `valuta-strumento`. Se lo adotti:
- **API**: endpoint `/api/public/v1` dell'istanza; l'header `Authorization` porta la chiave API **senza** il prefisso `Bearer`; i media si caricano con un upload multipart prima del post; un post programmato è una richiesta con `type` impostato a `schedule` e la data.
- **Issue note**: doppia pubblicazione ([#2557](https://github.com/gitroomhq/postiz-app/issues/2557)), primo tentativo fallito ([#2554](https://github.com/gitroomhq/postiz-app/issues/2554)). Con la #2557 aperta si contano le copie uscite; dopo un primo tentativo fallito (#2554) non si ripubblica alla cieca: prima il controllo "già uscito?".
- **Gotcha di installazione**: chiudere la registrazione aperta (`DISABLE_REGISTRATION=true`) dopo il primo utente; con storage S3-compatibile serve il CORS sul bucket per l'upload dal browser; i media cancellati sono marcati e non rimossi dallo storage (serve una pulizia periodica); un cookie di sessione legato a un dominio che è suffisso pubblico (per esempio quello di una rete privata) viene scartato dal browser e il login non regge; per Instagram servono account professionali collegati a una Pagina e un'app Meta in modalità sviluppo (osservato a dicembre 2026: per i propri account non sono servite né revisione né accesso avanzato; verifica con le regole Meta in vigore).
- **Limiti**: sticker link delle storie e caroselli non passano dalle API: restano su browser o telefono.

**Prova a 24 ore, poi abilitazione.** Un solo account di prova: programma un reel e una storia a 24 ore. La prova riesce se escono all'ora giusta una volta sola. Solo allora abilita il backend (lo aggiungi a `BACKEND_ABILITATI` nello script, oppure imposti `CALENDARIO_BACKEND_ABILITATI=postiz`, vedi "Script"). Prima di usarlo per le uscite vere, scrivi nel tuo registro:
- dove gira l'istanza, chi la gestisce, dove stanno i token (`.env`, mai nel repo);
- canali collegati (account e tipo);
- formati che passano da Postiz e con quali limiti;
- invio: chiamata usata e macchina di partenza; `rif_backend` = id del post Postiz;
- già uscito: come elenchi i post programmati e pubblicati per evitare doppioni;
- verifica: stato in Postiz più controllo sulla piattaforma;
- errori e limiti noti, con la data della prova.

## Diffusione (parte integrante di ogni famiglia)

Tag, inviti, messaggi e gruppi non sono un extra: fanno parte di ogni promozione. Ogni famiglia con contenuti propri ha una scheda `formato: diffusione` (modello `modelli/diffusione.md`); senza, la vista segnala SENZA DIFFUSIONE.

- **Canali**: `docs/social/canali.md` del progetto, elenco verificato in sola lettura (handle dall'URL, follower, attività, priorità A/B/C). Si aggiorna una volta al mese. Marchi ed enti di terzi: mai taggati né presentati come partner senza autorizzazione scritta.
- **Cosa contiene la scheda**: tag nei contenuti, inviti Collab, messaggi a persone e pagine scelte, post in gruppi e canali di altri, commenti utili sotto post altrui, rilancio sui tuoi canali (storia di ricondivisione, Pagina Facebook). Ogni testo in un blocco ```` ```testo ````: si approva nel lotto con il resto.
- **Tag e Collab** vanno nella scheda del contenuto PRIMA dell'approvazione (fanno parte della destinazione): inserirli dopo fa decadere l'ok.
- **Ritmo**: per ogni famiglia almeno 3 tag pertinenti, 1-2 inviti Collab, 2-3 gruppi, 2-3 commenti utili, il rilancio in storia. Conta la copertura completa a ogni uscita, non il volume: messaggi diretti solo a persone scelte, uno per persona, mai in serie; niente like, follow o commenti automatici; rispettare le regole di ogni gruppo.
- **Esecuzione**: l'agente fa tutto dopo l'ok (browser dedicato, sessione presidiata o attività pianificata con il prompt completo); i gruppi dove può pubblicare solo il tuo profilo personale vanno a te come testo pronto, solo quando il gruppo non accetta post di Pagine, e raccolti in un unico messaggio a settimana.
- **Esito**: azione per azione nella scheda (fatto il, risposta, ricondivisioni); entra nella misura della famiglia.

## Misura

Si annota nel campo `misura` a 48 ore e a 7 giorni, poi stato `misurato`. Solo dati gratuiti:
- Instagram e Facebook: statistiche native (visualizzazioni, salvataggi, condivisioni, commenti, visite al profilo); su Instagram solo con account professionale.
- LinkedIn: statistiche del post (impressioni, reazioni, commenti).
- Store: App Store Connect (visualizzazioni della pagina, download, origine) e Play Console (acquisizioni della scheda per origine). I link di campagna per distinguere il traffico social sono da verificare al primo uso; finché non funzionano, si confrontano solo le curve giornaliere.
- Una riga di lezione nella sezione Esito: cosa ha funzionato e cosa no.

A T+4 il lead prepara il bilancio (numeri, tre lezioni, proposta di ritmo) e l'utente decide il seguito.

**Proposta di budget** (mai spesa): solo dopo T+4, con app stabile e senza bug bloccanti aperti, e se un contenuto organico è andato chiaramente meglio della mediana degli altri per salvataggi e condivisioni. Si propone di promuovere quel contenuto, con pubblico, durata e importo piccolo scritti nella proposta. Decide e paga l'utente. L'agente non apre il flusso di pagamento.

## Ciclo settimanale (giorno del lotto)

1. `vista` della settimana seguente su tutti i progetti attivi: ritardi e uscite da misurare.
2. Misure della settimana passata (lettura delle statistiche nel browser).
3. Schede mancanti dal piano di lancio; produzione delegata in parallelo (tabella "Produzione").
4. Controllo meccanico (`quick-worker`).
5. Lotto all'utente, approvazioni registrate.
6. Programmazione con il backend di ogni scheda, verifica, registro, commit, report.

## Anti-pattern e limiti

- Pubblicare o programmare senza approvazione registrata, o con l'impronta cambiata.
- Riscrivere un testo al momento della pubblicazione (hashtag compresi).
- Automazioni contro i termini delle piattaforme: bot di follow, like o commenti, messaggi diretti automatici, account finti, strumenti anti-bot, superare CAPTCHA, automatizzare app del telefono o chat di assistenti AI.
- Promettere risultati, scrivere numeri non verificati, dare garanzie che l'app non può dare (per un'app di escursioni: la sicurezza dei sentieri).
- Marchi di terzi, screenshot con dati personali, voce sintetica non dichiarata dove la piattaforma lo chiede.
- Più di un lancio per volta, o un ritmo che l'utente non regge.
- Seconda copia del calendario (tabelle salvate, fogli, wiki): la vista si genera; `VISTA.md` non si modifica a mano.
- Video in git: gonfiano la storia del repo per sempre.
- Ripubblicare dopo un errore senza controllare se il contenuto è già uscito.
- Spendere soldi o accettare termini, cookie, permessi OAuth senza l'utente.
