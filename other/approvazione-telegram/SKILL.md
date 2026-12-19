---
name: approvazione-telegram
description: "Fai chiedere l'ok su Telegram prima di un'azione irreversibile a un agente che lavora senza presidio (attività pianificate, routine, automazioni). Da usare quando un agente non presidiato sta per pubblicare, inviare una mail, fare un deploy o applicare una correzione in produzione, o quando l'utente vuole un bot Telegram con pulsanti approva/rifiuta. NON da usare per sessioni interattive, dove basta chiedere in chat, né per canali verso gli utenti finali."
---

# Approvazione su Telegram

**Principio**: un agente che lavora da solo prepara l'azione, chiede l'ok a una persona e si ferma. Riprende solo con "approvato". Nessuna risposta vale come rifiuto.

## Quando serve

- Azioni difficili da annullare: pubblicare, inviare una mail o un messaggio, fare un deploy, cancellare dati, toccare la produzione.
- Agente senza presidio: nessuno vede la sessione mentre gira.
- In una sessione interattiva questa skill non serve: chiedi in chat.

## 1. Crea il bot

1. Su Telegram apri `@BotFather` e scrivi `/newbot`. Scegli nome e username.
2. BotFather risponde con il token. Trattalo come una password: chi lo ha comanda il bot.
3. Scrivi un messaggio qualsiasi al tuo bot dalla chat che deve approvare.
4. Ricava il tuo chat id: `https://api.telegram.org/bot<TOKEN>/getUpdates` mostra `message.chat.id`. È un numero. Fallo in locale, senza incollare l'URL in chat o in un ticket.
5. Usa un bot dedicato a questo scopo: non riusare un bot che serve anche altro.
6. Usa una chat privata con il bot, non un gruppo: lo script confronta `from.id` (chi ha cliccato) con il chat id, e i due coincidono solo in chat privata. In un gruppo nessun clic verrebbe accettato.

## 2. Dove tenere i segreti

- Token e chat id stanno in variabili d'ambiente o in un file `.env` fuori dal repo, con permessi ristretti (`chmod 600`).
- Mai in un file versionato, mai in un prompt, mai nei log. Se il token finisce in un posto sbagliato, rigeneralo con `/revoke` in BotFather.
- Nel codice la variabile non si chiama `TOKEN`: molti scanner di segreti bloccano `TOKEN = ...`. Qui si usa `BOT_KEY` nel codice e `TELEGRAM_BOT_TOKEN` nell'ambiente.

## 3. Il flusso

```
agente prepara l'azione
   -> manda su Telegram: cosa farà, testo esatto, pulsanti Approva / Rifiuta
   -> aspetta, con scadenza (es. 2 ore)
   -> esito: approvato | rifiutato | scaduto | errore
   -> agisce solo su "approvato"; negli altri casi non fa nulla e lo scrive nel log
```

Regole del messaggio:

- Mostra il **testo esatto** che verrà eseguito o pubblicato. È ciò che la persona approva.
- Se il testo cambia dopo la richiesta, l'ok non vale: rimanda la richiesta.
- Un ok vecchio non vale: ripeti la richiesta se è passato troppo tempo (es. 24 ore).
- Il messaggio viene riscritto dopo la risposta ("Approvato", "Rifiutato", "Scaduto"), così la chat resta leggibile.

## 4. Esempio minimo

`${CLAUDE_SKILL_DIR}/chiedi_ok.py` è uno script Python senza dipendenze, in attesa sincrona:

```bash
export TELEGRAM_BOT_TOKEN=...   # dal tuo .env, non scritto qui
export TELEGRAM_CHAT_ID=...
python "${CLAUDE_SKILL_DIR}/chiedi_ok.py" --azione "Pubblico il post X sul blog" --timeout-min 120
echo $?   # 0 approvato, 1 rifiutato, 2 scaduto, 3 errore
```

Stampa una riga JSON con l'esito. Chi lo lancia agisce solo se l'uscita è 0.

Come funziona:

1. Scarta gli aggiornamenti vecchi (`getUpdates` con `offset=-1`), così un clic passato non conta.
2. Manda `sendMessage` con una `inline_keyboard`. I pulsanti portano `callback_data` con un id casuale della richiesta.
3. Aspetta con `getUpdates` in long polling, fino alla scadenza.
4. Accetta un clic solo se `from.id` è il chat id autorizzato **e** l'id della richiesta è quello giusto.
5. Risponde sempre con `answerCallbackQuery` (senza, il pulsante resta in caricamento), poi riscrive il messaggio con `editMessageText`.

## 5. Quando l'agente non può aspettare

Alcune attività pianificate hanno un limite di tempo per comando o chiudono i processi in background. L'attesa lunga non può stare nell'agente. Schema:

- Un servizio separato (launchd, systemd, un container) tiene il bot, manda le richieste e scrive l'esito in un file.
- L'agente scrive la richiesta in una cartella (coda), esce, e alla prossima esecuzione legge l'esito.
- Solo il servizio scrive gli esiti. L'agente li legge e basta.
- Il token sta nel servizio, non nella cartella che l'agente vede.

## Regole di sicurezza

- **Un solo processo per token.** Due programmi che leggono gli aggiornamenti dello stesso bot si rubano i messaggi (errore 409 o clic persi). Un bot per uso, un processo che fa `getUpdates`. Per solo avvisi basta `sendMessage`, che convive con un altro processo.
- **Whitelist del chat id su ogni azione.** I `callback_data` sono stringhe che chiunque scriva al bot può inviare. Controlla `from.id` su ogni callback, non solo sul menu.
- **Scadenza sempre.** Niente attesa infinita. Scaduto vuol dire non fare nulla.
- **Id della richiesta nel callback.** Un clic su una richiesta vecchia non approva quella nuova.
- **Log senza segreti.** Non scrivere token, chat id né testi sensibili nel log. Se un errore contiene l'URL dell'API, mascheralo: il token è nell'URL.
- **Il controllo del testo.** Lega l'ok al testo (per esempio con un hash) e verifica che non sia cambiato prima di agire.
- **Se il bot è raggiungibile da fuori** (webhook invece di polling), verifica anche il secret token di Telegram a ogni richiesta, oltre alla whitelist.

## Il limite

L'ok vincola un agente che rispetta le istruzioni. Un agente manipolato (per esempio da una pagina web con istruzioni nascoste) che ha già in mano lo strumento (browser collegato, ssh, API) può agire senza passare dalla richiesta. Per azioni gravi la garanzia vera è che l'azione finale la esegua un **processo separato**, che parte solo dopo l'esito "approvato". Lo schema sopra non lo fa da solo.

## Anti-pattern

- Un token nel repo, anche privato.
- Approvare un riassunto invece del testo esatto.
- Nessuna scadenza, o scadenza che vale come ok.
- Due processi sullo stesso bot.
- Usare il bot dell'amministratore come canale verso gli utenti finali: sono due bot e due scopi.
