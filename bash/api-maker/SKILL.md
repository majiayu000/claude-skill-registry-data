---
disable-model-invocation: true
name: api-maker
description: Bounded dynamic authenticated browser exploration and reusable blackbox adapters for targets, recon providers, authenticated dashboards, and browser workflows. Explore via guarded browser capture; graduate repeated flows into validated TypeScript adapters.
allowed-tools: Bash(bun:*) Bash(api-maker:*) Bash(jq:*) Bash(curl:*) Bash(httpx:*) Bash(katana:*) Bash(nuclei:*) Bash(ffuf:*) Bash(nmap:*) Bash(subfinder:*) Bash(mkdir:*) Bash(chmod:*)
---

# API Maker v4

Bun/TypeScript CLI for bounded authenticated exploration and reusable adapters.

```bash
SKILL_DIR="$HOME/.agents/skills/api-maker"
CLI="bun $SKILL_DIR/src/cli.ts"
```

After `bun link`, the `api-maker` binary replaces `$CLI` in every command below.
Run any command with `--help` for exact flags; this file shows canonical workflows only.

## Safety rules (mandatory)

- **Browser-bound auth first.** Never paste cookies, tokens, or storage state into
  prompts, files, or shell history. Authenticate through `auth login` only.
- **Storage state is `0600`, profile dirs `0700`, umask `077`.** Never relax these.
- **Exact-origin guards before navigation.** Every browser action runs behind the
  guard (`browser, then guard, then action, then cleanup`). Service workers are
  always `block`; WebSocket and SSE stay disabled unless the adapter opts in.
- **Request and deadline budgets are hard caps.** Total 400 requests per run
  (200 primary, 200 worker), 400 per exact origin, at most 5 origins, run length
  1 to 15 minutes (default 15), one leased worker with a 10 minute cap.
- **Evidence before claims.** Save raw JSON, then rank. Schema drift fails closed
  with a structured error, never with guessed data.
- **Approval before writes.** `read` actions run freely; `write` or `destructive`
  actions require an explicit `--approve` flag and user confirmation first.
- **No raw secret output.** Account actions return sanitized quota/level fields
  only. Never print credentials, cookies, signing material, or storage state.

## Auth

```bash
$CLI auth login shodan-web --profile default --from brave
$CLI auth login shodan-web --profile default --browser brave
$CLI auth login shodan-web --profile default --from chrome
$CLI auth login censys-platform --profile work
$CLI auth status censys-platform --profile work
$CLI auth clear censys-platform --profile work
```

`--from brave|chrome|edge` imports allowlisted cookies from a local browser
 profile (optionally `--source-profile "Profile 2"`). Without `--from`, run the
 command in a real TTY; headed Chrome opens and waits for Enter. Noninteractive
 callers must use `--from`. State lives at
`~/.config/api-maker/profiles/<adapter>/<profile>/auth-state.json` and is
revalidated and rewritten after every browser run. Expired logins exit `4` with
the exact re-login command. Profile names must be portable
(alphanumeric, underscore, dash; no leading dash).

For an authenticated discovery target, initialize the run first, then use
`auth target login --run "$RUN" --from brave`; headed Chrome without `--from`
requires a real TTY. Target profiles are namespaced by the selected exact origin.

## Layer 1: bounded target runs

One run owns normalization, scope, deadlines, reservations, checkpoints, and
final status. Full stage sequence is in `references/web-target-workflow.md`.
The workflow defines a mandatory deep-probe baseline (versions gate, httpx
fingerprint, curl baselines, one exact-port Nmap probe, depth-3 Katana crawl,
metadata plus asset inventory, focused Nuclei with coverage record, one-time
read-only reproduction, final report); agents must follow it in order.

```bash
RUN="$($CLI run init --target https://target.example/app --print-run | jq -r .)"
$CLI run select-origin --run "$RUN" --origin https://target.example/
$CLI auth target login --run "$RUN" --profile default --from brave
$CLI capture https://target.example/app --run "$RUN" --profile default
$CLI analyze-js "$RUN/app.js"
$CLI run finalize --run "$RUN" --status completed --reason all-candidates-disposed
```

- `run init` accepts `--run` (resume that exact target), `--root`,
  `--minutes 1..15`, `--scope-root-domain`, `--print-run`.
- `run available|reserve|settle` enforce actor/origin budgets. `run execute`
  runs one managed command (`curl`, `ffuf`, `httpx`, `katana`, `nmap`,
  `nuclei`, `subfinder`) under a reservation; exit `124` on timeout, `127` when
  the executable is missing. `capture` handles its own reservation, exact-origin
  guard, evidence, browser shutdown record, and settlement.
- `run add-origin` records candidates; only an explicit expansion promotes one
  to `allowed`. `run validate-urls` and `run check-list` bound every input list.
- `run handoff` leases at most one background candidate; `run finish-candidate`
  validates its coverage matrix (`checked`, `finding`, `not-applicable`, or
  `blocked` per area) and requires independent durable evidence for `confirmed`.
- `run finish-browser` needs shutdown evidence with `contextClosed: true` and
  `remainingPages: 0` inside the run directory. `run finalize` rejects
  outstanding reservations, leases, external commands, or browser sessions.
- `run versions` pins managed tool versions for the record.

## Layer 2: saved adapters

```bash
$CLI adapters list
$CLI adapters describe shodan-web
$CLI adapter shodan-web search --query 'product:nginx' --profile default
$CLI adapter shodan-web search-pages --query 'product:nginx' \
  --start-page 1 --page-count 3 --profile default
$CLI adapter shodan-web facet --query 'product:nginx' --facet country \
  --profile default
$CLI adapter censys-platform search --query 'services.service_name: HTTP' \
  --profile default
$CLI adapter censys-platform credits --profile default
$CLI adapter fofa-web search --query 'app="Apache"' --size 50 --profile default
$CLI adapter netlas-web count --query 'http.status:200' --profile default
$CLI adapter leakix-web search --scope service --query 'port:443' \
  --profile default
```

Built-ins: `censys-platform` (search, credits), `fofa-web` (search,
search-pages, stats, account), `shodan-web` (search,
search-pages, facet, account), `netlas-web` (search, search-pages, count,
account), `leakix-web` (search, search-pages, account), and `replit-web`.
All search actions are `read` risk and browser-gated.
`fofa-web` invokes the live frontend search module so signing values stay in
the browser; rendered-page parsing is a bounded fallback. Adapters retry at
most once on rate limits, honor `Retry-After`, and classify plan limits,
auth failures, Cloudflare challenges, and contract drift as distinct errors.

## Waves and ranking

`api-maker wave fofa`, `wave fofa-peel`, and `wave shodan` run resumable
coordinators directly. `api-maker rank` scores saved JSON or JSONL with stable
candidate IDs, cross-provider dedupe, and provenance. Ranking never probes
targets. See `references/web-target-workflow.md`.

## Output, errors, exit codes

- stdout is one deterministic JSON document per invocation (stable key order,
  single trailing newline). Progress events go to stderr.
- Errors print one JSON document to stderr,
  `{ok: false, error: {name, message}}`, with empty stdout.
- Exit codes: `0` success (for `run execute`, the managed command status);
  `1` generic failure; `4` expired login; `64` bad input or missing `--approve`;
  `124` managed-command timeout; `127` spawn failure; `130`/`143` on
  SIGINT/SIGTERM abort.

## Installation

```bash
bun install
bun test && bunx tsc --noEmit
bun link
```

`bun link` exposes the `api-maker` binary from `package.json`. Authoring new
adapters is covered in `references/adapter-authoring.md`.
