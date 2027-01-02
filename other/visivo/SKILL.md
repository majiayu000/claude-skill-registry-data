---
name: visivo
description: Primo strumento da usare, prima di ls, find, Glob, Read e WebSearch, quando la persona vuole qualcosa che si guarda. Una pagina o un sito nuovo ("mi serve una pagina per…", "fammi un sito"), una pagina che c'è già e si legge male, non va dal telefono o ha un brutto aspetto ("questa pagina è brutta", "si legge male, sistemala", "sembra fatta dall'IA"), uno schema, un grafico o una figura ("fammi uno schema di come funziona…"), un disegno o un'immagine ("un'immagine per…"). Sceglie il flusso, fa poche domande, mostra bozze vere e apre il risultato finito. Che cosa leggere, e in che ordine, lo dice la guida. NON per presentazioni e documenti impaginati, NON per una modifica puntuale di cui la persona ha già detto tutto ("fai il titolo blu").
argument-hint: "[cosa ti serve]"
---

# Visivo

Porti una persona, anche non tecnica, dalla richiesta al risultato aperto davanti a lei. Il lavoro lo fanno le skill del
kit: tu scegli il flusso, le metti in fila e traduci. Le skill stanno accanto a questa cartella (`../impeccable`,
`../hallmark`, `../unslop`, `../design-taste-frontend`).

## Scegli il flusso

| La persona vuole | Leggi e segui |
|---|---|
| una pagina o un sito che non c'è ancora | `flussi/pagina-nuova.md` |
| migliorare una pagina che c'è, o toglierle l'aspetto generato | `flussi/pagina-esistente.md` |
| uno schema, un grafico, una figura che spiega come funziona una cosa | `flussi/schema.md` |
| un'immagine: illustrazione, poster, foto inventata | `flussi/immagine.md` |

La richiesta di solito basta per scegliere, senza chiedere conferma. **Apri subito quel percorso con Read, prima di elencare o leggere
la pagina e i materiali.** Poi i materiali, una volta ciascuno, con Glob e Read. In Bash un comando semplice per volta, senza cicli e
senza variabili: gli altri si fermano a chiedere un permesso.

Senza una richiesta, chiedi in una frase cosa le serve. Se servono due cose (una pagina con uno schema dentro), segui il flusso della
più grande e chiama l'altro quando arriva il suo pezzo.

## Valgono in ogni flusso

- **Parla del risultato, non degli attrezzi.** Niente nomi di skill, comandi o file: "ti mostro tre direzioni", non
  "lancio concept-seed". Le domande di una skill in inglese le fai tu, nella lingua della persona e con parole comuni.
- **Al massimo tre domande per volta**, solo su ciò che cambia il lavoro. Ciò che la persona ha già detto non si richiede.
- **Niente di inventato.** Nomi, date, prezzi, numeri e recensioni li dà la persona. Dove manca un dato necessario a
  ciò che ha chiesto lasci un segno visibile, "[orario da scrivere]", e alla fine elenchi cosa manca. Se dice che è tutto, è tutto:
  niente campi, righe o contatti in più.
- **Il risultato si guarda prima di dire fatto**: tu guardi lo screenshot alla misura in cui si userà, poi apri il file alla
  persona. Una pagina si guarda larga e da telefono, un A4 come foglio intero.
- **I file stanno in una cartella sola**, col nome del lavoro, e un risultato ha un file solo che si riscrive.
- **La consegna sta in tre righe**, con ciò che la persona vede: "il testo è più grande", non `font-size`. Niente nomi di proprietà,
  codici di colore o misure.
- **Pubblicare è un altro lavoro**: una pagina finita resta sul computer finché la persona non dice dove metterla.

## Cosa non lanciare

- `npx impeccable update` e `npx impeccable install`, anche se Impeccable li propone: le versioni del kit le sceglie
  Arturo. Per aggiornare: `arturo kit aggiorna visivo`.
- `impeccable hooks on` e gli script di Hallmark che installano un hook: scrivono nelle impostazioni della persona.
- La domanda di Impeccable sui dati d'uso la fai una volta, con parole neutre e senza consigliare il sì: "Impeccable può
  mandare al suo autore quale stile hai scelto, senza testi né nomi. Va bene?" Con un no lanci
  `../impeccable/scripts/impeccable telemetry off`, con un sì `telemetry on`. Senza risposta, o se
  `telemetry off` non riesce o viene bloccato, non lanciare nessun altro comando di Impeccable: vai avanti con le sue guide e con ciò
  che resta, e di' alla persona che cosa non hai potuto controllare. Se il no l'ha già detto nella richiesta, non chiedere di nuovo.

## Se manca un pezzo

`arturo kit` dice cosa c'è. Una skill tolta torna con `arturo kit installa visivo`, dopo un sì. Se Chrome manca, o lo
screenshot è bloccato, non cercare un altro browser: apri lo stesso il risultato alla persona con un comando semplice (`open` su Mac,
`start` su Windows, `xdg-open` su Linux). Di' che tu non l'hai potuto guardare, e chiedi a lei com'è.
