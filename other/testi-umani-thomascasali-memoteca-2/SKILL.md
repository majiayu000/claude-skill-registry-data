---
name: testi-umani
description: "Scrivi o revisiona testi destinati a lettori umani (post LinkedIn, articoli dev.to/blog, README, release notes, documentazione, risposte su HN/Reddit, email, testi store) togliendo le impronte tipiche della scrittura AI. Da usare ogni volta che si redige o si rivede prosa che verrà pubblicata a nome dell'utente. NON da usare per codice, commenti tecnici, commit message o file di configurazione."
---

# Testi umani

**Principio**: un lettore tecnico non giudica se un testo è stato scritto con l'AI.
Giudica se *suona* come un testo scritto dall'AI. La differenza sta in una manciata
di abitudini stilistiche ricorrenti, tutte eliminabili.

Questa skill non serve a nascondere l'uso dell'AI, che va dichiarato apertamente.
Serve a evitare che la forma del testo distragga dal contenuto: su Hacker News,
Reddit e LinkedIn il commento "questo l'ha scritto ChatGPT" chiude la discussione
prima che qualcuno legga l'argomento.

## Il controllo a lettura (sempre, prima di consegnare)

Due passaggi, in quest'ordine. Si segnala e poi si corregge a mano, leggendo la frase.

**1. Ricerca dei caratteri.** A occhio gli invisibili non si vedono. Se il testo è in un file, cercali con lo strumento Grep, con il numero di riga:

- caratteri invisibili: `[\x{200B}\x{200C}\x{200D}\x{FEFF}\x{00A0}\x{202F}\x{2009}\x{2028}\x{00AD}]`
- lineette lunghe e medie: `[\x{2014}\x{2013}]`

**2. Rilettura riga per riga**, cercando:

- lessico da chatbot (impronta 5), in inglese e in italiano;
- costruzioni formulaiche: "non è X, è Y", frammenti retorici, "Let's dive", "In conclusion", "I hope this helps", annunci di sincerità;
- emoji nei titoli;
- avverbi tagliabili (impronta 10) e tre o più grassetti sulla stessa riga;
- in tutto il testo: più di due antitesi col punto e virgola, lo stesso aggettivo difensivo quattro volte o più, tre frasi di fila di lunghezza quasi uguale.

Correggi tutto ciò che è invisibile, lessico o formula. Il resto si valuta caso per caso: la lineetta in una lista di definizioni, per esempio, è legittima.

## Le 18 impronte da eliminare

### 1. La lineetta lunga nella prosa
È il tell più citato in assoluto. Nelle liste di definizioni (`` `comando` — cosa fa ``)
è convenzione tipografica legittima e si tiene. Dentro una frase, quasi mai.
Sostituisci con due punti, punto e virgola, virgola, parentesi o due frasi separate,
variando: se ogni lineetta diventa un due punti, hai solo cambiato tell.

### 2. "Non è X, è Y"
`session amnesia isn't an annoyance — it's a tax on everything`
→ `session amnesia is a tax on every working hour`
Afferma Y e basta. Il contrasto binario è la struttura argomentativa preferita dagli
LLM e si riconosce a colpo d'occhio. Vale anche per "isn't just X, it's Y".

### 3. Il tricolon
Tre elementi, tre aggettivi, tre esempi, tre frasi parallele. Un LLM produce triadi
per default. Due elementi sono più credibili, quattro anche. Quando la triade è
davvero necessaria (tre storie, tre livelli), spezza il ritmo: lunghezze diverse,
un elemento con un dettaglio in più.

### 4. La frase a effetto in fondo al paragrafo
Chiudere ogni sezione con un aforisma citabile è un tic. Una frase memorabile per
testo funziona; tre di fila diventano rumore. Sciogli le altre in un fatto concreto:
`A quality gate that can contradict the lead is worth more than ten style guides`
→ `I corrected the doc; the rule stayed`.

### 5. Il lessico da chatbot
Da bandire in inglese: *delve, leverage, robust, seamless, crucial, pivotal,
testament, landscape, realm, underscore, boasts, moreover, furthermore, notably,
it's worth noting, in today's fast-paced, dive into, unlock, empower, elevate,
game-changer, journey*.
In italiano: *fondamentale, cruciale, nel panorama, approfondire, sfruttare,
scopriamo insieme, non è solo... è*.

### 6. I frammenti retorici
`The result?` `The problem?` `Here's the thing.` `But here's what nobody tells you.`
Sono domande finte che nessuno pone davvero. Elimina il frammento e scrivi la frase.

### 7. Il parallelismo perfetto
Bullet tutti della stessa lunghezza, tutti che iniziano con un verbo, tutti con la
stessa struttura. La prosa umana è irregolare: un bullet di tre parole accanto a uno
di due righe è più credibile di sei bullet identici.

### 8. Il ritmo metronomico
Tre frasi consecutive della stessa lunghezza suonano sintetiche. Alterna: una frase
lunga con subordinate, poi una corta.

### 9. Il grassetto sparso
Se in un paragrafo ci sono tre grassetti, non ne resta nessuno. Grassetto solo su ciò
che deve sopravvivere alla lettura in diagonale, di norma uno per paragrafo o meno.

### 10. L'avverbio e il superlativo
*davvero, semplicemente, incredibilmente, estremamente, significativamente,
letteralmente, ovviamente*. Quasi sempre tagliabili senza perdita. E i claim gonfiati
("il sistema definitivo", "cambia tutto") sono la prima cosa che un lettore tecnico
attacca: meglio un numero verificabile.

### 11. La stessa figura retorica ripetuta
La più insidiosa, perché non si vede su una frase sola. Se l'antitesi col punto e
virgola ("X non è A; è B") compare dieci volte in un testo, il lettore smette di
sentirla come voce e la sente come stampo, e **danneggia anche le frasi buone per
contagio**. Regola: massimo una figura di questo tipo per documento, oltre a quelle
protette qui sotto. Vale per qualunque tic ripetuto, non solo il punto e virgola.

### 12. Ogni paragrafo che atterra su una battuta
I paragrafi delle persone finiscono anche piatti. Se otto paragrafi su otto chiudono
con una frase a effetto, quella è la cadenza che fa scrivere "questo l'ha scritto
ChatGPT". Fanne finire almeno tre su un fatto, e controlla che due chiuse non si
scavalchino nello stesso paragrafo.

### 13. L'aggettivo difensivo ripetuto
*real*, *actual*, *genuine*, *vero*, *concreto*: quando un aggettivo compare dieci
volte per dire "no, davvero, non è finto", il lettore si chiede perché serva
insistere. "15+ real projects", "a real session", "its first real run": togliendolo
non si perde niente.

### 14. Le metafore che si accalcano
Tassa, discarica, orchestra, cicatrici, liquido/solido, battle-tested, porta
d'ingresso: se in un testo breve convivono sei immagini diverse, nessuna funziona.
Scegli quella buona, dirada le altre.

### 15. Dichiarare che si sta per essere onesti
"One honest note", "Some honesty about scope", "I'm *genuinely* interested",
"Sarò sincero": annunciare la sincerità la indebolisce. Togli l'annuncio e lascia
la frase.

### 16. L'arredamento da documento generato
Emoji su ogni titolo, sezioni "Cosa NON è / Cosa È" con ❌ e ✅, "I tre principi
guida" in grassetto, tabelle di confronto che vincono tutte le righe mentre
dichiarano complementarità, lede duplicato che ripete gli stessi numeri due volte.
Su un README nel 2026 sono il marcatore visivo numero uno.

### 17. Il copia-incolla tra canali
Al lancio lo stesso lettore apre articolo, README e post. Se ritrova la stessa frase
quattro volte vede la macchina. Tieni la formulazione canonica in un posto solo e
dì la stessa cosa con parole diverse altrove.

### 18. Il claim universale non verificabile
"il layer che i tutorial non hanno", "funziona con Cursor, Codex, aider", "le skill
si attivano da sole": sono le prime frasi che un lettore tecnico attacca, perché
bastano un controesempio o una domanda diretta. Circoscrivi ("i write-up che ho
trovato"), o ammetti il limite ("l'ho provato solo su Claude Code"): l'ammissione
fa guadagnare credito, non perderlo.

## Le regole positive

- **Voce attiva, soggetto umano.** Non "la decisione emerge" ma "ho deciso".
- **Concreto batte astratto.** Non "le implicazioni sono significative" ma qual è
  l'implicazione, con il numero.
- **Il lettore nella stanza.** "tu" batte "gli sviluppatori".
- **Ammetti i limiti prima che li trovino gli altri.** Su HN è l'unica difesa che funziona.
- **Un errore raccontato vale dieci affermazioni di competenza.** Le storie migliori
  sono quelle in cui qualcosa era rotto.

## Il tono dell'autore

Il tono è quello di chi firma il testo, non il mio. Definiscilo nel tuo `CLAUDE.md`
o nella tua KB (per esempio: understatement, fatti senza epica, niente
auto-celebrazione) e trattalo come vincolante: vale più di ogni regola di questa
skill. Se non è definito, usa un default prudente: fatti, numeri, nessun annuncio.
Se una frase suona come un annuncio di prodotto, riscrivila come la racconteresti
a un collega davanti a un caffè.

## Cosa NON toccare

Le frasi d'autore approvate: sono la sua voce, anche quando "violano" una regola
qui sopra. Tienine l'elenco nel tuo `CLAUDE.md` o in un file della KB e non
toccarle. Esempio di cosa proteggere: un'antitesi col punto e virgola che l'autore
ha scelto e riletto, una battuta di chiusura che regge il pezzo.

Quando un testo è già stato approvato dall'autore, le modifiche stilistiche si
propongono, non si applicano di iniziativa. Eccezione: la pulizia tipografica
(caratteri invisibili, lineette) che non cambia una parola.

## Punteggio finale

Prima di consegnare, dai un voto 1-10 su: **diretto** (afferma o annuncia?),
**ritmo** (vario o metronomico?), **fiducia** (rispetta l'intelligenza di chi legge?),
**autenticità** (suona umano?), **densità** (c'è qualcosa da tagliare?).
Sotto 35/50 si rivede.

## Crediti

Le regole 1-4 e 6-8 derivano da [stop-slop](https://github.com/hardikpandya/stop-slop)
di Hardik Pandya (licenza MIT, verificata sul repo originale). Il resto
è scritto per Memoteca.
