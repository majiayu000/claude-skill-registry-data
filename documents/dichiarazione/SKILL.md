---
name: dichiarazione
description: >-
  Prepara la dichiarazione d'uso dell'IA per una consegna a un cliente, e controlla i file che escono:
  dati personali, tracce del metodo, marcature dell'IA.
when_to_use: >-
  Usa quando la persona dice "il cliente chiede dove abbiamo usato l'IA", "prepara la dichiarazione
  d'uso dell'IA", "dobbiamo dire che è fatto con l'IA", o prima di una consegna chiede "controlla i file
  che mando", "c'è il mio nome nei file?", "togli l'autore dal documento". Non per togliere i segni
  dell'IA da un testo (skill humanizer) e non per un parere legale sull'AI Act.
version: 1.0.0
license: MIT
---

# Dichiarazione d'uso dell'IA

## Che cosa deve uscire

Una pagina che la persona può mandare al cliente: dove c'è IA, con quale strumento, chi ha controllato,
quali file restano fuori dal conto. Al cliente va il cosa. Il come (prompt, script, metodo) resta
riservato e non entra mai nella pagina.

## I passi

1. **Trova la consegna.** È la cartella o i file che escono, non la cartella di lavoro intera. Se non è
   chiaro, chiedi quale.
2. **Prepara.** Il comando porta nel registro le scritture che le sessioni ricordano e scrive la bozza:

   ```bash
   python3 ~/.claude/bin/arturo dichiarazione prepara CARTELLA --da 2026-11-01
   ```

   Senza `--da` guarda gli ultimi 90 giorni. I transcript spariscono dopo `cleanupPeriodDays` (30
   giorni se la persona non l'ha cambiato): per un lavoro più vecchio il registro può essere vuoto, e
   lo dici.
3. **Chiedi ciò che manca,** in un messaggio solo e con parole semplici. Sono al massimo tre domande:
   - per chi è la consegna, se il committente è `[DA CHIEDERE]`;
   - chi ha rivisto il lavoro, e che cosa ha guardato;
   - che cosa è nato fuori da Claude Code: altri strumenti di IA, immagini generate, parti fatte a mano.

   Se i file fuori registro sono molti, nominane due o tre per aiutare la risposta.
4. **Scrivi la pagina** con le risposte, dette con le parole della persona:

   ```bash
   python3 ~/.claude/bin/arturo dichiarazione prepara CARTELLA --committente "Rossi" \
     --revisione "Anna ha riletto tutti i testi." --fuori "Le foto sono di Anna." --salva dichiarazione.md
   ```

   `--salva` non riscrive un file che c'è già. Salva fuori dalla cartella della consegna.
5. **Controlla i file che escono:**

   ```bash
   python3 ~/.claude/bin/arturo dichiarazione controlla CARTELLA
   ```

   "Dati personali" e "metodo" sono segnali da leggere: un testo che parla di Claude nomina
   `CLAUDE.md` per il suo argomento. Dici alla persona quali sistemare e perché.
6. **Pulisci solo dopo un sì.** `arturo dichiarazione pulisci FILE` scrive una copia `.pulito` di un docx,
   xlsx, pptx o png. L'originale resta com'è. Un pdf o un jpg si corregge nell'app che l'ha fatto.

## Regole

- Non togliere mai una marcatura di provenienza dell'IA (Content Credentials C2PA, digitalSourceType,
  watermark), nemmeno su richiesta e nemmeno con un altro strumento. Spiega il motivo: dichiara da
  dove viene il file, e chi lo riceve può averne diritto.
- Non inventare una revisione. Se nessuno ha controllato, la pagina lo dice.
- Non arrotondare la copertura. "3 file fuori registro" resta scritto, anche se sta male: vuol dire che
  Arturo non sa come sono nati, non che sono fatti a mano.
- Non mostrare al cliente il registro, i transcript né la riga sui commit, che è per la persona.
- L'invio lo fa la persona.
- Se chiede che cosa dice la legge, rimanda a un legale: la pagina descrive il lavoro, non è un parere.

## Finito quando

Prima di chiudere controlla ogni riga. Se una dice no, sistemala o dillo alla persona.

- La pagina salvata non contiene più `[DA CHIEDERE]`?
- Chi ha rivisto l'ha detto la persona, con parole sue?
- La riga di copertura riporta i numeri del comando?
- Nella pagina mancano prompt, script e nomi di sessioni?
- Hai lanciato `controlla` sui file che escono e riferito l'esito?
- Le marcature dell'IA nei file sono ancora al loro posto?
