---
name: rodar-local
description: Runs Página, pipe e dash on the user's own computer with one command (no Cloudflare account, no secret to type), opens the page in the browser and walks them through the three-step test. Use on the first run, right after cloning, or when the user asks to run, open, restart or test the system locally, or forgot the local panel password.
---

# Rodar no computador

Goal: in a few minutes, the page open in the browser, the panel password on screen, and the user testing. Say what
you're doing in one short sentence per step; don't paste command output.

## 1. Node (only if missing)
`node --version` must be 22.18 or newer.
- Missing or old on **Mac**: if `brew --version` works, offer `brew install node`; otherwise send them to nodejs.org →
  the LTS installer (.pkg), and wait for "pronto". The installer asks for the Mac password in its own window: that's
  theirs to type, never in chat.
- **Windows**: offer `winget install OpenJS.NodeJS.LTS` (PowerShell), then they close and reopen the Claude app so the
  new `node` is found.
Installing software changes their computer: ask before each install.

## 2. Ligar
Run `npm run local` **in the background** (it keeps running; it's the server). It installs the dependencies on the first
run (a minute or two), creates `.dev.vars` with random local keys and a random panel password, prepares the local
database and starts the server. Wait for the block that starts with `✓ Rodando no seu computador`: it has the page
address, the panel address and the **local** password. If it ends with `✗`, read the line above it and see "Problemas".

## 3. Abrir e testar
1. Open the page (`http://localhost:5173/`, or the address it printed) in the browser. Use the built-in browser if this
   app has one; otherwise `open <url>` on Mac, `start <url>` on Windows.
2. Tell them, short:
   - "Preencha a página três vezes, com nomes e WhatsApps diferentes (pode inventar). Um mesmo WhatsApp vira um card
     só."
   - "Quer ver a origem funcionando? Abra a página com `?utm_source=facebook&utm_medium=cpc` no fim do endereço: o card
     aparece como Anúncio Meta."
   - "Depois abra o painel (`/painel`) com a senha `<the local password>`. Essa senha só vale neste computador."
   - "No Pipe, arraste um card para Vendeu e diga o valor. Abra o Dash e veja os números."
3. Stay available. The panel updates by itself every few seconds; no need to reload.

## Depois
- The server keeps running while the background command runs. To stop: stop that command. To start again: `npm run
  local` (the password and the data stay; they live in `.dev.vars` and `.wrangler/`).
- Forgot the password: `npm run senha-local`. Never read `.dev.vars` yourself.
- Want a clean slate (delete the test leads): "Apagar do pipe" in each card. Wiping everything (`.wrangler/`) only if
  they ask, after saying it deletes every local lead.
- Next steps they may ask for: their page's texts and colors (skill `personalizar-pagina`), going online (skill
  `publicar`).

## Problemas
| What you see | Fix |
|---|---|
| `npm` not found | Step 1 (Node). On Windows, reopen the app after installing. |
| The install fails | Internet or a proxy. Run `npm run local` again; if it repeats, show them the last error line. |
| Port 5173 busy | Vite picks the next one (5174…) and the block shows it: use that address. |
| "Senha incorreta" | The local password is the one in the block (or `npm run senha-local`), not an online one. |
| "Muitas tentativas" | 10 wrong passwords in 15 min from this connection lock it for 15 min. Wait. |
| "Muitos envios seguidos" on the page | 10 forms per hour from the same connection (anti-robot). Normal in long tests. |
