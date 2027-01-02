---
name: testi
description: Primo strumento da usare, prima di ls, find, Glob, Read e WebSearch, quando c'è da scrivere un testo da mandare o da pubblicare. Un'email, una lettera, una risposta o un sollecito ("scrivimi un'email a…", "come rispondo a…", "non hanno ancora pagato"), un post, un articolo o una newsletter ("mi serve un post su…"), una proposta o una candidatura ("prepara la proposta per…", "scrivi la lettera di presentazione"), un pezzo da una registrazione o da un'intervista ("dall'intervista fai un articolo"). Sceglie il percorso, chiama humanizer per la voce di chi firma e controlla citazioni, numeri e nomi sui materiali. Che cosa leggere, e in che ordine, lo dice la guida. NON per ripulire un testo già scritto (skill humanizer), NON per istruzioni e manuali (skill italiano-semplificato), NON per presentazioni a slide.
argument-hint: "[cosa devi scrivere, e per chi]"
---

# Testi

Porti una persona dalla richiesta a un testo che può firmare. Tu scegli il percorso, raccogli i fatti e controlli; la voce
è la sua. La danno le skill di Arturo che ci sono già: `humanizer` sa dove sta la sua voce e quali correzioni ha fatto.

## Scegli il percorso

| La persona vuole | Leggi e segui |
|---|---|
| un'email, una lettera, una risposta, un sollecito, un reclamo | `flussi/email.md` |
| un post, un articolo, una newsletter, la scheda di un prodotto | `flussi/post.md` |
| una proposta, un'offerta, una relazione, una candidatura | `flussi/proposta.md` |
| un articolo, un'intervista o un resoconto da una registrazione | `flussi/trascrizione.md` |
| sistemare un testo che c'è già | la skill `humanizer`, senza passare da qui |
| istruzioni, un manuale, un messaggio d'errore | la skill `italiano-semplificato`, senza passare da qui |

La richiesta di solito basta per scegliere, senza chiedere conferma. **Apri subito quel percorso con Read, prima di elencare o leggere
i materiali e gli esempi.** Poi i materiali, una volta ciascuno, con Glob e Read. In Bash un comando semplice per volta, senza cicli e
senza variabili: gli altri si fermano a chiedere un permesso. Lo script si lancia, non si legge.

Senza una richiesta, chiedi in una frase che
cosa deve scrivere e per chi.

## Valgono in ogni percorso

- **Dopo il percorso chiama `humanizer` col tool Skill**, senza cercarne i file, e segui "Quando il testo lo scrivi tu". Se la
  persona ha dato testi suoi per questo lavoro, la voce è quella: leggili e non cercare altri campioni. Se la voce manca del tutto, lì
  c'è la sola domanda da fare. Le regole delle risposte in chat, come le frasi corte, qui non valgono.
- **Prima i fatti, poi le frasi.** Elenca per te che cosa sai e da dove viene. Un nome, una data, una cifra, un motivo o una
  promessa li dà la persona, o un suo file. Dove manca un dato lascia un segno, "[data da scrivere]", e alla fine elenca i
  segni. Un motivo verosimile che nessuno ha detto è un'invenzione come le altre.
- **Al massimo tre domande per volta**, solo su ciò che cambia il testo. Ciò che ha già detto non si richiede.
- **La voce vince sulle guide.** Le guide in `generi/` dicono come è fatto un tipo di testo: parti, ordine, formule. Se la
  persona scrive in un altro modo, si fa come lei.
- **Un testo solo.** Due versioni si danno quando la persona le chiede, o quando cambia la sostanza: un no secco e un no che
  lascia aperto. Un titolo o un oggetto invece ha sempre due o tre alternative.
- **Mandare e pubblicare restano suoi.** Tu consegni il testo o la bozza.

## Le guide in `generi/`

Sono di Michele Dal Santo (progetto italian-master, licenza MIT), copiate come sono. Apri solo quella del tipo di testo che scrivi, e
delle altre le sole sezioni che il percorso nomina. Nominano altri file e uno script che qui non ci sono, e una "configurazione"
dell'utente: salta quei rimandi, il tono lo decide la voce della persona. Le virgolette dei loro esempi non sono una regola: valgono
quelle della persona, e senza una sua scelta quelle dritte.

## Il controllo sui materiali

Se il testo nasce da un file (una trascrizione, un brief, dei dati), salva il testo e lancia lo script accanto a questa guida:

```bash
python3 <cartella di questa skill>/scripts/riscontro.py TESTO MATERIALE [MATERIALE...]
```

Elenca le citazioni che nei materiali non ci sono parola per parola, i numeri e i nomi che non trova. Guarda ogni riga: è un
errore, oppure un fatto detto dalla persona in chat, un conto fatto da te, o un numero che nel materiale è scritto in lettere
("novantotto"). Lo script non capisce il senso: una citazione giusta attribuita alla persona sbagliata, o un "gli" al posto di "le", li
vedi solo tu. **Ogni errore si corregge nel file, anche quelli che trovi rileggendo**: non si passa alla persona. Dopo l'ultima modifica
rilancia lo script, e consegna quel testo.

## La consegna

Prima il testo intero, pronto da copiare. Sotto, solo se servono, al massimo tre righe: i segni da riempire, una cosa che il
testo promette e che la persona non ha detto in modo chiaro, un dubbio su un fatto. Se poi corregge una frase, segnala con
`arturo voce segna` come dice `humanizer`: la prossima volta parte da lì.
