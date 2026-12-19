---
name: image-gen
description: 'Genera immagini per progetti web/mobile (loghi, icone app, sfondi store, immagini social, banner) e presentazioni (illustrazioni slide, hero image, infografiche), con un flusso gratuito di default (preventivo, mockup, handoff manuale a ChatGPT/Gemini app) prima di qualunque chiamata API a pagamento (Gemini Nano Banana, OpenAI gpt-image-2, Recraft). Da usare quando l''utente chiede di generare, creare o disegnare un''immagine con l''AI: "genera un logo", "crea un''icona per l''app", "serve un''immagine hero", "quanto costa generare...", "generate an image", "AI image generation", "create a logo/icon/banner", "background per lo screenshot dello store". NON da usare per il testo che va SOPRA l''immagine (titoli, CTA, copy: vedi una skill di banner), ne'' per icone geometriche semplici che conviene scrivere come SVG a mano.'
---

# Image Gen

**Principio 1**: l'AI genera pixel (sfondi, illustrazioni, texture), l'HTML/CSS genera testo. Un
titolo o una CTA dentro un'immagine generata da AI si legge male, non si corregge senza rigenerare
tutto, e in italiano viene fuori quasi sempre sbagliato. Il testo vero vive in un layer separato
(stesso principio di una skill di banner: vedi `docs/design-skills.md` del repo Memoteca); qui dentro l'unica eccezione tollerata e' un'etichetta
breve (2-3 parole) in una bozza di slide interna, mai su materiale pubblicato.

**Principio 2**: il percorso di default e' gratuito. Prima di qualunque chiamata API a pagamento
c'e' sempre un preventivo, quasi sempre un mockup, e per default un handoff manuale (l'utente incolla
il prompt nell'app ChatGPT o Gemini, gratis, invece di pagare la chiamata). L'API si usa solo
quando serve davvero: batch di molte immagini, un formato che il copia-incolla manuale non rende
comodo, o quando l'utente chiede esplicitamente "genera per davvero"/"usa l'API". **Automatizzare
chatgpt.com o gemini.google.com (browser headless, script di copia-incolla, screenshot dell'UI) e'
vietato**: viola i termini di servizio di OpenAI/Google ed e' comunque fragile ad ogni cambio di
interfaccia. L'unica automazione qui e' preparare il testo da incollare a mano.

## Flusso obbligatorio

Per qualunque richiesta di immagine, in quest'ordine:

1. **Brief, poi preventivo.** Capisci cosa serve (use-case, aspect ratio, stile) e lancia
   `generate.py ... --mode quote` (o senza `--mode`, che lo stampa comunque prima dell'handoff).
   Mostra il preventivo all'utente: costo di una bozza, costo del finale, alternativa manuale a
   costo zero. Nessuna chiamata di rete in questo passo.
2. **Mockup gratuito, poi approvazione della composizione.** Scrivi un SVG/HTML di layout
   (`references/mockup.md`) e renderizzalo con `mockup.py`. Fai vedere il mockup all'utente prima di
   spendere qualunque cosa: e' piu' facile correggere un layout sbagliato su un rettangolo colorato
   che su un'immagine gia' generata.
3. **Handoff manuale per default (€0).** Se l'utente non ha chiesto esplicitamente l'API, lancia
   `generate.py` senza `--mode` (o con `--mode handoff`): scrive un prompt pronto da incollare
   nell'app ChatGPT o nell'app Gemini, con formato/risoluzione spiegati a parole, cosa allegare e
   il promemoria di non mettere testo reale nell'immagine dove serve. Aspetta che l'utente incolli
   il file scaricato, poi importalo con `import_image.py`.
4. **Chiamata API solo su richiesta esplicita.** `--mode draft` (l'opzione piu' economica
   disponibile, per un'anteprima veloce a pagamento) o `--mode final` (tier/size/qualita' richiesti
   davvero) — mai di default. `--yes` si aggiunge **solo dopo** che l'utente ha approvato il
   preventivo stampato dallo script: mai precompilato in un comando.
5. **Import e post-processing.** Che l'immagine arrivi da `--mode final` o da un handoff manuale
   importato, da qui in poi e' un file come un altro: `postprocess.py` per resize/flatten/icon set.

**Quando saltare passaggi**: un'icona o un logo puramente geometrico (una forma, un pittogramma a
linee, un monogramma) non ha bisogno ne' di mockup ne' di generazione — Claude scrive l'SVG finale
a mano, costo zero, risultato immediato (vedi `references/icon.md`, `references/logo.md`). Un
batch di molte immagini simili (10+ slide di una presentazione, varianti A/B di un banner) rende il
copia-incolla manuale impraticabile: li' l'API (`--mode final` in tier `fast`) e' la scelta giusta
fin dall'inizio, dopo aver comunque mostrato il preventivo del batch.

## Comando

```bash
uv run "${CLAUDE_SKILL_DIR}/scripts/generate.py" "<prompt>" \
  --use-case {logo,icon,hero,slide,social,store-bg,generic} \
  [--mode quote|handoff|draft|final] \
  [--provider auto|openai|gemini|recraft] \
  [--tier fast|pro|lite] [--model ID] \
  [--aspect 1:1|16:9|9:16|4:3|3:4|3:2|2:3|4:5|5:4|21:9] [--size 1K|2K|4K] \
  [--ref img1 --ref img2 ...] [--style <name|path.md>] [--n 1] \
  [--out DIR] [--name slug] [--transparent] [--dry-run] [--yes]
```

`${CLAUDE_SKILL_DIR}` e' la cartella di questo SKILL.md (vedi convenzione in `testi-umani`):
funziona da qualunque cwd.

### Le 4 modalita' (`--mode`)

| Modalita' | Costo | Rete | Cosa fa |
|---|---|---|---|
| `quote` (= `--dry-run`) | $0 | mai | Stampa solo il preventivo (bozza/finale/manuale) e esce. Non scrive file. |
| `handoff` (**default**) | $0 | mai | Stampa il preventivo, poi scrive un `.md` con il prompt pronto per l'app ChatGPT/Gemini e il comando di import. |
| `draft` | a pagamento | si' | Forza sempre l'opzione piu' economica (tier `lite`, `1K`, n richiesto) — un'anteprima rapida quando vale la pena pagare qualche centesimo invece di aspettare il copia-incolla. |
| `final` | a pagamento | si' | Il comportamento "pieno": tier/aspect/size/n richiesti, guardrail di costo con `--yes`. |

`--mode` omesso = `handoff`. `--dry-run` e' sempre un alias di `--mode quote`, anche se `--mode`
e' passato esplicitamente ad altro. **Solo `draft` e `final` fanno una chiamata API**, e restano
comunque dietro al guardrail di costo (`--yes` sopra soglia): omettere `--mode` non fa mai spendere
nulla, nemmeno per errore.

**Verifica prima di generare per davvero**: se il prompt include del testo che finira' nell'
immagine (titolo, nome prodotto, CTA), fermati e chiedi se non debba invece andare in un layer
HTML/CSS — vedi il Principio 1.

## Mockup (`scripts/mockup.py`)

Renderizza un SVG/HTML scritto da Claude in PNG alla dimensione esatta di `--aspect`/`--size`,
con Playwright/Chromium headless — zero chiamate API. Vedi `references/mockup.md` per come
disegnare un mockup utile per use-case, con un template SVG minimo.

```bash
uv run "${CLAUDE_SKILL_DIR}/scripts/mockup.py" layout.svg --use-case hero --aspect 16:9 --size 2K
```

Se Playwright o il suo Chromium non sono installati, lo script lo dice chiaramente (con il
comando di installazione) ed esce senza scrivere nulla — non prova mai ad "aggirare" il problema,
e il file sorgente resta comunque apribile in un browser qualunque.

## Import manuale (`scripts/import_image.py`)

Dopo che l'utente ha scaricato l'immagine dall'app ChatGPT o Gemini (handoff, passo 3 del flusso):

```bash
uv run "${CLAUDE_SKILL_DIR}/scripts/import_image.py" ~/Downloads/immagine.png \
  --use-case icon --name logo-palestra --source chatgpt \
  --handoff assets/generated/icon/20260928-logo-palestra-handoff-v1.md
```

Copia il file (non lo sposta ne' lo cancella mai) dentro `assets/generated/<use-case>/` con la
naming convention dello skill (`-manual-vN`) e un sidecar che registra la fonte e il prompt
(recuperato dall'handoff, se passato). Da qui in poi il file e' come uno generato dall'API:
`postprocess.py` funziona identico.

## Routing: quale provider, per quale use-case

Con `--provider auto` (default) lo script sceglie da solo in base a cosa e' impostato nella
tabella sotto, scalando al provider successivo se la chiave preferita manca (stampa un avviso su
stderr quando lo fa). Vale per `draft`/`final` **e** per il preventivo mostrato in `quote`/`handoff`
(che pero' non richiede nessuna chiave, e' solo una stima):

| Use case | Ordine provider | Tier default | Aspect default | Size default |
|---|---|---|---|---|
| `logo` | Recraft -> Gemini -> OpenAI | fast | 1:1 | 2K |
| `icon` | Recraft -> Gemini -> OpenAI | fast | 1:1 | 2K |
| `hero` | OpenAI -> Gemini -> Recraft | pro | 16:9 | 2K |
| `slide` | OpenAI -> Gemini -> Recraft | fast | 16:9 | 1K |
| `social` | OpenAI -> Gemini -> Recraft | fast | 1:1 | 1K |
| `store-bg` | OpenAI -> Gemini -> Recraft | pro | 9:16 | 2K |
| `generic` | OpenAI -> Gemini -> Recraft | fast | 1:1 | 1K |

Perche' questo ordine: Recraft e' il migliore per loghi/icone perche' produce vero SVG vettoriale
(non un raster tracciato dopo). OpenAI (gpt-image-2) e' la scelta di default per tutto il resto:
nella nostra esperienza la qualita' Gemini e' inferiore su hero/social/foto. Gemini resta il
fallback universale (e l'unico gia' configurato in molti progetti gia' avviati). `--provider` forza un
provider specifico ignorando la tabella; `--tier` sceglie fast/pro/lite dentro il provider scelto
(ignorato in modalita' `draft`, che forza sempre `lite`).

Per icone/loghi puramente geometrici, prima di tutto questo: valuta un SVG scritto a mano (vedi
il flusso obbligatorio sopra) — costa zero e Claude lo scrive direttamente.

## Tier e costo (stime, verificare a ogni aggiornamento di `config/models.json`)

| Provider | Tier | Modello (risolto a runtime) | ~Costo/immagine |
|---|---|---|---|
| Gemini | lite | Nano Banana 2 Lite | $0.034 |
| Gemini | fast | Nano Banana 2 (Flash) | $0.067 (1K) - $0.151 (4K) |
| Gemini | pro | Nano Banana Pro | $0.134 (1K/2K) - $0.24 (4K) |
| OpenAI | lite | gpt-image-1-mini, quality low | ~$0.005-0.006 |
| OpenAI | fast | gpt-image-2, quality medium | ~$0.03-0.05 |
| OpenAI | pro | gpt-image-2, quality high | ~$0.13-0.20 |
| Recraft | lite | Recraft 20B | $0.022 raster / $0.044 vettoriale |
| Recraft | fast | Recraft V3 | $0.04 raster / $0.08 vettoriale |
| Recraft | pro | Recraft V3 (stesso modello di fast, alias esplicito) | $0.04 raster / $0.08 vettoriale |
| Manuale | — | ChatGPT app o Gemini app (copia-incolla) | **$0.00** |

Il prezzo di OpenAI e' una stima: `gpt-image-2` e' fatturato a token, non a immagine, quindi il
numero qui e' calcolato sulla tabella flat del predecessore `gpt-image-1.5` con un moltiplicatore
per la risoluzione. Su Recraft, `pro` **non sblocca un modello piu' caro**: e' lo stesso listino
di `fast`, tenuto come alias solo per uniformita' col flag `--tier` degli altri due provider — se
l'utente vuole restare economico, `--tier fast` o `lite` bastano quasi sempre, e la modalita'
`handoff` di default costa comunque zero.

**Guardrail automatico**: solo in `draft`/`final`, prima di chiamare l'API lo script stampa il
costo stimato. Se `n > 4` oppure il costo totale stimato supera $1.00, rifiuta e chiede `--yes`
per confermare. Un costo non stimabile (combinazione provider/tier/size senza prezzo in tabella, o
un `--model` fuori dal listino del tier) blocca allo stesso modo, prendendo il prezzo piu' alto
disponibile per non sottostimare mai. `quote`/`handoff` non chiamano mai l'API: nessun guardrail
da superare perche' non c'e' spesa.

## Setup chiavi (nessuna nel repo)

Serve solo per `--mode draft`/`final`: `quote` e `handoff` funzionano senza nessuna chiave.
Precedenza di lettura per ciascun provider: variabile d'ambiente, poi una riga in
`~/.claude/.env`. **Mai** un `.env` dentro il repo o dentro la cartella dello skill. Le chiavi non si scrivono in chat, nei file del progetto o negli esempi: restano solo nell'ambiente o nel `.env` personale fuori dal repo.

| Provider | Env var | Dove prendere la chiave | Consiglio di spesa |
|---|---|---|---|
| Gemini | `GEMINI_API_KEY` (o `GOOGLE_API_KEY`) | https://aistudio.google.com/apikey | tier gratuito assente per la generazione immagini: imposta un budget/alert nella dashboard prima di usarlo in produzione |
| OpenAI | `OPENAI_API_KEY` | https://platform.openai.com/api-keys | imposta un **hard limit** mensile in platform.openai.com/settings/organization/limits, non solo un soft alert |
| Recraft | `RECRAFT_API_TOKEN` | https://www.recraft.ai/ (Profilo -> API) | fatturazione a "unita'"/credit: controlla il piano prima di generare in batch, il vettoriale costa il doppio del raster |

Se una chiave manca, lo script lo dice in italiano (non un traceback) con il link giusto.

## Esempi

Negli esempi a pagamento `--yes` manca apposta: se lo script rifiuta per il guardrail, mostra
il costo all'utente e aggiungi `--yes` solo dopo il suo ok esplicito.

```bash
# Preventivo, il primo passo per qualunque richiesta
uv run "${CLAUDE_SKILL_DIR}/scripts/generate.py" "logo minimalista per centro sportivo, racchetta stilizzata" \
  --use-case logo --style minimal-logo --mode quote

# Handoff manuale (default): scrive il prompt pronto per ChatGPT/Gemini, zero costo
uv run "${CLAUDE_SKILL_DIR}/scripts/generate.py" "logo minimalista per centro sportivo, racchetta stilizzata" \
  --use-case logo --style minimal-logo

# Mockup gratuito della composizione, prima di generare l'hero vero
uv run "${CLAUDE_SKILL_DIR}/scripts/mockup.py" layout-hero.svg --use-case hero --aspect 16:9 --size 2K

# Icona app store via API (raster: serve per app-icon-set, il routing di default e' Recraft/SVG)
uv run "${CLAUDE_SKILL_DIR}/scripts/generate.py" "icona app prenotazione campi da tennis" \
  --use-case icon --mode final --provider openai
uv run "${CLAUDE_SKILL_DIR}/scripts/postprocess.py" app-icon-set assets/generated/icon/*-fast-v1.png --out-dir assets/icons/

# Hero fotorealistico via API, su richiesta esplicita dell'utente
uv run "${CLAUDE_SKILL_DIR}/scripts/generate.py" "costa al tramonto, vista rialzata" \
  --use-case hero --mode final --provider openai --tier pro --style photoreal-hero

# Batch di slide (10+): l'API in tier fast e' piu' pratica del copia-incolla manuale
uv run "${CLAUDE_SKILL_DIR}/scripts/generate.py" "diagramma isometrico rete WiFi domestica" \
  --use-case slide --mode final --style isometric-tech

# Variante con immagine di riferimento (coerenza di brand), via API
uv run "${CLAUDE_SKILL_DIR}/scripts/generate.py" "stessa palette e stile, ma per l'evento estivo" \
  --use-case social --mode final --ref assets/brand/logo.png
```

## Convenzioni di output

- File: `<cwd>/assets/generated/<use-case>/<YYYYMMDD>-<slug>-<tag>-v<N>.<ext>`. `<tag>` e' il
  tier per `final` (`fast`/`pro`/`lite`), `draft-<tier>` per `draft` (sempre `draft-lite`),
  `handoff` per il documento di handoff (`.md`), `manual` per un'immagine importata via
  `import_image.py`, `mockup` per un rendering di `mockup.py`. `<ext>` e' `.svg` quando il
  provider risolto restituisce vettoriale (Recraft con stile icona/logo), altrimenti `.png`
  (`.md` per l'handoff). `--out DIR` scrive direttamente in `DIR` invece che nella struttura di
  default. `<N>` e' sempre il primo libero: non sovrascrive mai un file precedente.
- Ogni file ha un sidecar `.json` con lo stesso nome e un campo `mode` (`quote` non ne scrive uno,
  non produce output): prompt finale dopo l'espansione dello stile, provider, modello
  effettivamente usato e come e' stato risolto, tier, aspect, size, riferimenti, costo stimato,
  timestamp — utile per rigenerare una variante sapendo esattamente cos'era stato chiesto, o per
  ritrovare il prompt originale quando si importa un'immagine manuale.
- I path generati vengono stampati uno per riga su stdout, cosi' un altro script/skill puo'
  leggerli senza fare parsing di testo libero.

## Post-processing (`scripts/postprocess.py`)

Serve dopo la generazione (API o manuale), non al posto di essa:

```bash
uv run "${CLAUDE_SKILL_DIR}/scripts/postprocess.py" resize IN.png OUT.png --width 1024 --height 1024
uv run "${CLAUDE_SKILL_DIR}/scripts/postprocess.py" flatten IN.png OUT.png --background FFFFFF
uv run "${CLAUDE_SKILL_DIR}/scripts/postprocess.py" convert IN.png OUT.webp
uv run "${CLAUDE_SKILL_DIR}/scripts/postprocess.py" app-icon-set SOURCE.png --out-dir assets/icons/
```

`app-icon-set` produce l'icona iOS 1024x1024 **senza alpha** (obbligatorio per App Store Connect,
che rifiuta in validazione un'icona con trasparenza) e il foreground adattivo Android 432x432 con
il contenuto scalato dentro la safe zone del 66% centrale (alpha mantenuto, e' il layer che il
sistema compone sopra lo sfondo). Usa Pillow: non legge `.svg` (vedi `references/icon.md`).

## Riferimenti per use-case

Dettagli di prompt-craft, formati e insidie specifiche in `references/`:
`logo.md`, `icon.md`, `hero.md`, `slide.md`, `social.md`, `store.md`, `editing.md` (immagini di
riferimento con `--ref`, cosa supporta ogni provider), `mockup.md` (come disegnare un mockup utile
per use-case, con template SVG).

## Stili pronti (`styles/*.md`)

`flat-illustration`, `photoreal-hero`, `isometric-tech`, `minimal-logo`, `slide-illustration`.
Ognuno e' un template con `{subject}` sostituito dal prompt passato sulla riga di comando
(`--style <nome>` o `--style path/a/un/file.md` per un template ad hoc del progetto). Vale la pena
salvarne uno nuovo in `styles/` quando un progetto ha un'estetica ricorrente su piu' immagini,
invece di riscrivere lo stesso paragrafo di stile a ogni chiamata. Lo stile expanso finisce sia nel
prompt API (`draft`/`final`) sia nel documento di handoff (`quote`/`handoff`): un solo posto dove
tenere la direzione artistica.

## Estendere con un nuovo provider

Un file nuovo in `scripts/providers/` che implementa l'interfaccia in `scripts/providers/base.py`
(`resolve_model`, `generate`, `api_key_env_vars`), registrato in `scripts/providers/__init__.py`,
piu' la sua sezione in `config/models.json` (tiers, candidate_ids, prezzi, routing). Gemini,
OpenAI e Recraft sono scritti cosi' apposta — nessuno dei tre e' un caso speciale nell'
orchestratore (`scripts/generate.py`).

## Cosa non e' verificato

Gli ID modello Gemini/OpenAI sono risolti a runtime contro `models.list()`/`GET /v1/models`
apposta perche' cambiano piu' in fretta di quanto questo file venga aggiornato: `candidate_ids`
in `config/models.json` e' un ordine di preferenza, non una garanzia. Lo shape esatto del body e
della risposta di Recraft (`config/models.json` -> `recraft._verified`) non e' stato verificato
contro lo spec ufficiale — il provider gestisce in modo difensivo sia `url` sia `b64_json`, ma va
ricontrollato alla prima chiamata reale con una chiave valida.
