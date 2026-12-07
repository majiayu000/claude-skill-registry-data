---
name: verify
description: Verify Cohold (Next.js 16 web app and API in web/, the pure-TS protocol in protocol/, the verifier CLI in verify/). Has the feature map of where every page, endpoint, command and job lives, how to launch and health-check the app, and a proven recipe for checking each feature. Use to prove a change in this repo works, to find where a feature lives, or to see what a change could break.
---

# Verify Cohold

`FM` is the `featuremap` tool from your agent toolkit: `FM=${FM:-featuremap}`.

- **Where does a feature live?** Look it up in `features.json` (`id`, `entry`, `reach`,
  `tests`), then read `features/<area>.md` for its recipe.
- **What did my change touch?** `$FM affected` (add `--since <base>` on a branch).
  Every feature it lists is in scope.
- **Keeping it current:** when you add, rename, move or remove a feature, run
  `$FM generate --write`, update the matching `features/<area>.md`, and confirm
  `$FM check` exits 0. Commit this with the feature change.

## Static checks

Run from the repository root.

| Check | Command | Proves | Baseline |
|---|---|---|---|
| typecheck | `pnpm typecheck` | types in protocol, verify and web (runs `next typegen` first) | passes, about 60 s |
| lint | `pnpm lint` | biome, plus `tools/check-text.ts`: no em or en dashes in app, protocol or docs text | passes, about 3 s |
| test | `pnpm test` | protocol rules (`protocol/test/*.test.ts`: fold, regressions, witness, votes, seats, anchors, vectors folded in random orders, properties) and web units (`web/test/*.test.ts`: Lightning invoices, canonical host, seals) | passes, about 30 s (188 protocol, 16 web) |
| build | `pnpm build` | the production Next build | passes; CPU heavy, run it through the machine's heavy-job wrapper if it has one |
| verify | `pnpm verify <venture url>` | the independent verifier against a real venture | see [verify](features/verify.md) |

Known pre-existing failures: none.

## Launch

```sh
cd web
PORT=$(python3 -c "import json;print(json.load(open('../.wt.json'))['port'])" 2>/dev/null || echo 4710)
MAIL=$(mktemp -d)
PUBLIC_ORIGIN=http://localhost:$PORT MAIL_DIR=$MAIL \
  node node_modules/next/dist/bin/next dev --port $PORT > /tmp/cohold-$PORT.log 2>&1 &
echo $! > /tmp/cohold-$PORT.pid
```

Ready when: `curl -sf localhost:$PORT/api/health` answers `{"ok":true,"build":"dev"}`
(the first request compiles; allow 30 s).

Needs: the repository's `.env`, which `web/.env.local` links to: `DATABASE_URL`
(the Supabase transaction pooler), `CODE_SECRET`, `CRON_SECRET`; `MIGRATE_DATABASE_URL`
for migrations only. Without `RESEND_API_KEY`, mail is written to `MAIL_DIR` as
`<time>-<to>.txt`. Without `OC_PROJECT_KEY` and `OC_SIGNING_SECRET`, OrangeCheck sign-in
refuses; key and email sign-in still work.

**The local database is the production database.** Everything a local run creates is
real and public. Name test ventures `Smoke Test ...` and remove them afterwards, from the
repository root:
`node --env-file=.env web/scripts/forget-venture.ts <slug> --people "Ada Founder,Ben Founder"`.
It refuses any slug not starting `smoke-test` or `browser-test`, and keeps people tied to any
other venture. It prints what it deleted, e.g. `deleted 11 anchors, 11 stamps, 8 records, 1
ventures, ... 2 people`.

## Doctor

```sh
curl -s localhost:$PORT/api/health; echo
ss -ltnp | grep ":$PORT " | grep -q "pid=$(cat /tmp/cohold-$PORT.pid)" && echo "port is ours"
curl -s localhost:$PORT/ | grep -o '<meta name="cohold-build" content="[^"]*"'
```

Healthy: `"ok":true` (the database answers), "port is ours", and the build meta tag
(`dev` locally, the commit SHA on a deploy). Run it before the first drive, and again
after any failure.

## Drive

- **Pages:** fetch the route and read the text, or run
  `node tools/site/shots.ts --url http://localhost:$PORT --out <dir>`: every sitemap page
  at 1440 and 390 px, light and dark, with axe (WCAG 2.2 AA), side-scroll and gutter
  checks. Run it through the heavy-job wrapper. Browsers stay on SwiftShader.
- **API and the whole signed flow:** `node --env-file=../.env scripts/smoke.ts
  http://localhost:$PORT "Smoke Test <name>"` (from `web/`) drives join, draft, invite,
  freeze, both founders signing, a vote, both ballots and the result, with real BIP-322
  signatures, then re-verifies the public bundle; with `CRON_SECRET` set (local runs) it runs
  the cron and checks the witness lists every signature. `SMOKE_ACT=1` adds an update, a key
  change and a resignation; `SMOKE_LIGHTNING=<address>` and `SMOKE_COSIGN=<project link>` add
  backing. Never `SMOKE_ACT` on the live demo.
- **Browser, end to end:** `node tools/site/flow.ts --url http://localhost:$PORT --out <dir>`
  (heavy-job wrapper) signs with real passkeys through Chromium's virtual authenticator, see
  [ops](features/ops.md).
- **CLI:** `node verify/cli.ts <origin>/v/<slug>`: stdout lists each signature's anchor
  and both folds; exit 0 when the bundle verifies.
- **Protocol:** `cd protocol && node --test test/*.test.ts`.

## Evidence

- Record the command and its decisive output: status plus body, the rendered text, the
  exit code, or the row read back.
- Capture both the action and the resulting state; check side effects through a
  second, read-only view (the venture's `bundle.json`, or the verifier).
- If a path is unreachable, name the missing precondition and prove the nearest
  real path. Never report it as verified.

## Cleanup

`kill $(cat /tmp/cohold-$PORT.pid)`. Kill only what this run started: other sessions'
servers run on this machine. Forget every `Smoke Test` venture you made. Keep evidence
files outside anything you delete.
