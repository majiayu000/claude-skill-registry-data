---
name: publicar
description: Puts Página, pipe e dash on the internet in the user's own Cloudflare account, with their code in a private repository on their own GitHub, after offering a security review with Cloudflare's security-audit skill. Covers the private GitHub copy, Cloudflare login, provision, the online panel password, secrets and deploy. Use when the user asks to publish, deploy, go online, "colocar no ar", save the code on GitHub, or check security before publishing.
---

# Publicar

One step at a time, in plain Portuguese. Before each step, one sentence on what it is and why; after it, a one-line
summary. `npm run doctor -- --publicar` shows where things stand at any moment, and where to pick up if they stop.
Tell them at the start: GitHub and Cloudflare are free; it takes about 15–20 minutes; the version on the internet is
**separate** from the one on their computer (other data, other password).

## 0. Checagem de segurança (offer it; first deploy they ask for)
Offer, in one sentence: "Antes de publicar, quer que eu revise a segurança do código com a skill da Cloudflare? Leva
alguns minutos e nada sai do seu computador."
- If yes (the default, and what the class does): use the `security-audit` skill in its **guidance mode**, a focused
  review, no report files: the login and the session (`worker/routes/auth.ts`, `worker/lib/session.ts`), the public form
  (`worker/routes/public.ts`, `worker/domain/lead.ts`), what the panel API lets through (`worker/routes/api.ts`), the
  headers (`worker/lib/http.ts`, `public/_headers`) and where the secrets live (`scripts/secrets.mjs`, `.gitignore`).
  Read-only; a few minutes. Don't pass it `segredos.env` or `.dev.vars`, and don't touch anything online during it.
- Only if they ask for the **complete audit**: the skill's full audit with the `quick` profile, output directory
  **outside the project** (its default `~/security-audit-skill/<repo>/run-<N>`; never inside this folder). Say first,
  honestly: it takes about 25 minutes, starts more than a dozen agents (it uses their plan's limits), and on a computer
  without an isolated sandbox it marks what it can't run as "needs validation" instead of confirming.
- Then explain the result in plain words: what was **confirmed**, how serious, the smallest fix. Fix only confirmed
  findings, one at a time, each with their OK; `npm run check && npm test` after. "Needs validation" and rejected items
  are mentioned, not fixed blindly.
- Never send findings anywhere (no GitHub issue, no post, no message, no upload). They stay in that folder.
- If no: go on. Don't insist.

## 1. GitHub: a cópia privada (docs/github.md)
Why, in one line: their version (texts, settings) lives in a private repository of their own, as a backup and the way to
receive updates.
1. Tools: `git --version`, `gh --version`. Missing: Mac `brew install git gh` (or Git via `xcode-select --install` and gh
   from cli.github.com); Windows `winget install Git.Git GitHub.cli`. Ask before installing.
2. `gh auth status`. Not logged in: they run `gh auth login` themselves (GitHub.com → HTTPS → Login with a web browser);
   it shows a one-time code and opens the browser, and it's interactive: ask them to type `! gh auth login` in the
   prompt, or run it in their own terminal. No GitHub account yet: github.com → Sign up (free).
3. The folder came from `git clone`: rename the public remote, `git remote rename origin krob` (skip if `krob` exists).
   No `.git` at all (downloaded as ZIP): `git init -b main` and `git add -A && git commit -m "Página, pipe e dash"` first.
4. Create theirs, **private**, with their OK: `gh repo create <nome> --private --source . --remote origin --push`.
   Suggest `pagina-pipe-dash`. If `main` has no commit yet, commit first (step 3).
5. Confirm with `git remote -v`: `origin` is theirs, `krob` is the public one. `.gitignore` keeps `segredos.env`,
   `.dev.vars` and `.wrangler/` out; check `git status` shows none of them.

## 2. Cloudflare (docs/cloudflare.md)
1. No account: they create one at dash.cloudflare.com (free). New account: they open **Workers & Pages** once so the
   account gets its free `*.workers.dev` address.
2. `npx wrangler login`: it opens the browser and they click **Allow**. You can run it in the background and wait for it
   to finish; if no browser opens, ask them to type `! npx wrangler login`. Check with `npx wrangler whoami`.

## 3. Banco na Cloudflare
`npm run provision` (add `--account <id>` if it lists several accounts: ask the user which one). It creates the D1
database, writes `wrangler.jsonc` and creates `segredos.env`.

## 4. A senha do painel na internet
They open `segredos.env` in the editor (open it for them with `code segredos.env`, `open -t segredos.env` on Mac or
`notepad segredos.env` on Windows) and write `PAINEL_SENHA=` with **12+ characters**, a new one (not the local one),
saved in their password manager. Never in chat. Wait for "pronto"; `npm run doctor` shows it filled without the value.
Then `npm run secrets`: it publishes the hash and a session key, and blanks the password from the file.

## 5. Publicar
With their OK: `npm run deploy`. It checks, builds, tests, applies the database changes and publishes, then prints the
addresses: the page (`/`), the thank-you page (`/obrigado`) and the panel (`/painel`). `npm run doctor -- --publicar`:
everything ✓.

## 6. Testar e guardar
1. They open the page on their phone, fill it in, and see the card in the online panel (`/painel`, the password from step 4).
2. Test cards: card → "Apagar do pipe".
3. Commit `wrangler.jsonc` (and any page change) to **their** repository, with their OK:
   `git add -A && git commit -m "Minha versão publicada" && git push`. Never to `krob`.
4. Links with UTM per channel (docs/como-funciona.md): `<site>/?utm_source=instagram&utm_medium=bio`, and so on.

## Problemas
| What you see | Fix |
|---|---|
| "workers.dev" in the deploy error | The account has no workers.dev address yet: Workers & Pages once in the dashboard, then deploy again. |
| "A senha do painel ainda não foi publicada" | Step 4. |
| "Login não configurado" in the online panel | `npm run secrets` didn't run on this Worker: step 4. |
| Forgot the online password | New `PAINEL_SENHA` in `segredos.env`, `npm run secrets`. |
| Several Cloudflare accounts | `npm run provision -- --account <id>`, the one they choose. |
