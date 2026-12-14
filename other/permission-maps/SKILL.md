---
name: permission-maps
description: Research a connected-account provider's API and write its permission map — the read / write / destructive keys a user sets policies on, and the endpoint → key map the proxy enforces. Use when adding an account type, backfilling one that has no map (the permissions editor shows only an account-wide default), fixing a map that misclassifies calls, or reviewing someone else's map.
---

# Permission maps for connected accounts

Every call an agent makes through a connected account passes the proxy (`src/api/routes/proxy.ts`). The proxy asks `matchScopes()` (`src/shared/lib/proxy/scope-matcher.ts`) which **keys** govern the call, then `resolveApiPolicy()` (`policy-resolver.ts`) decides allow / review / block from the user's policy on each key, the key's **label** default (`*read` / `*write` / `*destructive`), the account default (`*`), then the global default. The Settings permissions editor lists a provider's keys, grouped by label.

A provider with no map gets none of that: the editor offers only the account-wide default, so a user cannot allow reporting while reviewing changes. This skill is how a map is researched, written, checked, and reviewed.

## What a map is made of

| File | Holds |
|---|---|
| `src/shared/lib/proxy/scope-maps.ts` | `SCOPE_MAPS[slug]`: `apiHost`, `basePath`, `allScopes` (every key), `scopeMap` (method + path pattern → sufficient keys + a description of the call) |
| `src/shared/lib/proxy/scope-metadata.ts` | `SCOPE_METADATA[slug][key]`: end-user description and `read` / `write` / `destructive` label. Its header says generated; for new providers it is edited in place (by the assembler below), and `scripts/merge-scope-metadata.ts` keeps reading descriptions from it |
| `src/shared/lib/proxy/scope-map-probes.ts` | `SCOPE_MAP_PROBES[slug]`: concrete requests and the keys they must classify as, run by `scope-map-probes.test.ts` |
| `src/shared/lib/proxy/allowed-hosts.ts` | `TOOLKIT_ALLOWED_HOSTS[slug]` — the hosts the proxy forwards to. A map's `apiHost` must be one of them. This skill never adds hosts; if the map needs one that is missing, say so |

`scope-metadata.test.ts` requires the metadata keys of a provider to equal its `allScopes` exactly, each with a description and a valid label.

CI's lint job runs `npm run check:permission-maps` (`scripts/permission-maps/check-coverage.ts`). It fails when:

- an account type in `SUPPORTED_PROVIDERS` has no map;
- a key has no description or label;
- an endpoint names an undeclared key;
- a read key governs a DELETE, PUT, or PATCH;
- a pattern has a query string or `{param}`;
- no entry of a map sits under its `basePath`.

A new account type therefore lands with its map.

### The keys: what the user sets policies on

Keys are Gamut's, not the token's. Nothing compares a key with the scopes the OAuth token was granted: OAuth consent decides what the provider will authorize, and keys decide what the agent may do without asking. So existing connections get new controls without reconnecting, and a key may be a name Gamut defines. Pick the **key model** per provider:

- **`oauth`** — the provider's own scope names, verbatim, when they already separate reading from changing at a granularity a user would set policy on (Google `*.readonly` vs full, Shopify `read_products` / `write_products`, Zoho `ZohoCRM.modules.READ` / `.CREATE` / `.DELETE`, Twitch, Pinterest). Users recognise them from the consent screen. List each endpoint's **every** scope that grants it, narrower alternatives included (`gmail.readonly`, `gmail.modify`, `gmail.full` for a read).
- **`gamut`** — keys Gamut defines when the provider's authorization is coarser than read / write: one scope for everything (Google Ads `adwords`, Dynamics 365 `user_impersonation`), an API key, or scopes that bundle reads with writes. Name them `<resource>.read`, `<resource>.write`, and where a resource has an operation worth a separate decision, `<resource>.delete` / `.remove` / `.admin`. Group by what a user reasons about (campaigns, reports, contacts, invoices), usually 4–30 keys. Each endpoint lists **exactly one** Gamut key: there are no alternatives to list, and a second key would only widen the call (see "most permissive" below).
- **`mixed`** — real scopes plus Gamut keys that split one where it is too coarse (Salesforce: `api` plus `sobjects.read` / `sobjects.write` / `sobjects.delete`). Use only when the real scopes leave a gap a user would care about, and never reuse a real scope's name for a Gamut key.

Write descriptions as consent text for the person who owns the account: what an agent holding the key can do, in under ~120 characters, no marketing, no "Allows the app to". For a Gamut key, describe the control ("Create, edit, and pause campaigns"), not an OAuth grant.

### Labels: read, write, destructive

Labels drive the default policy: read → allow, write → review, destructive → block (`LABEL_DEFAULT_BASELINE`). So destructive is a narrow, reserved bucket. The rubric is the one `scripts/label-scopes.workflow.js` used for the first 45 providers:

- **read** — only views, lists, gets, searches, exports. POST is often a read (search, batch get, GraphQL query, report query): judge by what the key does, not the verb.
- **write** — ordinary content work: create, update, send, upload, comment, and **deleting individual items** (one task, file, message, record, post). The default for a read-write content key, even though it can delete single items.
- **destructive** — only (a) irreversible or bulk destruction: permanent delete, purge, empty trash, delete an entire container or account (repository, project, workspace, campaign that cannot be restored), or (b) administrative power over the account, org, or other users: members, roles, permissions, billing, security settings, audit logs, impersonation, ownership transfer, full-access / superuser scopes.
- A key is labeled by the **most dangerous** thing it grants. Torn between read and write → write. Torn between write and destructive → write, unless (a) or (b) clearly applies.

### Endpoints: how a call finds its keys

Read `matchProvider()` in `scope-matcher.ts` once; these are its rules.

- **Path, not host.** The provider's own map is matched by method and path only; the host is checked by the allowlist. The path is the URL pathname from the host root, query string removed, `%2F` decoded to `/`. Include version prefixes exactly as sent (`/v3/...`, `/api/data/v9.2/...`). Atlassian calls through `api.atlassian.com/ex/<product>/<cloudId>/...` are matched on the site-relative remainder (`/rest/api/3/...`).
- **Patterns.** `*` matches one or more characters inside **one** segment (`/v*/customers/*/campaigns:mutate`, `/files/*.json`); segments must match in count. No `{param}`, `:param`, `**`, or query strings: an entry with `?` never matches, so its call silently falls to the next entry or the default. When a version is a variable, use `v*`. A trailing slash is significant (`/organizations/` and `/organizations` are different paths): write it exactly as the API requires (Sentry, Eventbrite, TikTok).
- **Specificity.** Of the entries that match, only those with the fewest wildcards count (a literal segment beats `v*`, which beats `*`). A literal route (`/users/me`) therefore wins over its wildcard sibling (`/users/*`). Check that a broad pattern you add does not capture a sibling's calls, and that a specific one is not shadowed — the validator flags the latter.
- **Most permissive wins.** A call's keys are alternatives; the resolver applies the most permissive policy among them. Never list a read key on a call that changes state: a user allowing reads would silently allow it. The validator refuses a read key on DELETE / PUT / PATCH and warns on POST.
- **One endpoint, several operations.** When one method + path performs operations of different risk — a batch `:mutate` that creates, updates, or removes; `DELETE /{object-id}` for any object type; an RPC `POST /execute` — write **one entry per operation**, same method and pattern, distinct descriptions, each with its own key. The matcher marks the match ambiguous, and the resolver then only lets a decision stand when every matched key agrees (otherwise review). Removal on a shared mutate endpoint is thereby never auto-allowed by a write policy alone. The cost: an ambiguous call's approval card cannot name the action, and it can only be allowed once or for the whole account. So split only where the keys differ — entries on one method and pattern that share their keys share one description (the validator enforces this), and the call keeps its name.
- **GraphQL.** One entry per root field, all on the GraphQL path, each description starting `Query: <field> - ` or `Mutation: <field> - ` (exactly; the matcher narrows by that prefix from the request body). Cover the operations an agent will run, not the whole schema.
- **RPC verbs.** Where the operation is in the path and either verb works (Slack `/api/chat.postMessage`), use method `*`.
- **Optional segments** (Meta's Graph API accepts `/v21.0/me/accounts` and `/me/accounts`) need an entry for each form you expect agents to send.
- **Coverage.** Map the operations an agent is likely to call: every documented resource's list / get / create / update / delete, search and reporting, and anything destructive or administrative (those matter most). Skip endpoints the proxy refuses or that cannot work with the toolkit's token (OAuth token exchange, app install / billing, webhook receivers). An unmatched call falls to the account default, which is safe but gives the user no control over it.
- **Several hosts, one map.** A provider whose API spans hosts (Google Analytics' Data and Admin APIs, Search Console's two hosts) has all their entries in one map, matched by path alone. Check that a path on one host cannot match an entry written for another; where two would tie, both entries' keys apply.
- **Under the base path.** Patterns are full paths from the host root, `basePath` included (`/api/v4/projects`, not `/projects`); `basePath` only names the service for `identifyServiceCall()`.
- **Shared hosts.** When another mapped provider has the same `apiHost` (`graph.microsoft.com`, `graph.facebook.com`, `www.zohoapis.com`, `slack.com`), give a distinct `basePath` where the API has one (`/crm`, `/books`), and run `src/shared/lib/tools/bash/service-call.test.ts`: `identifyServiceCall()` names a call's service from `apiHost` and `basePath`.
- **Composite and bot toolkits** (`googlesuper`, `slackbot`, `discordbot`) call the same API as a mapped provider. Reuse that provider's keys and entries for the operations the toolkit's token can perform (a bot token has bot scopes), rather than inventing new names.

## Procedure

1. **Find the API the toolkit calls.** `TOOLKIT_ALLOWED_HOSTS[slug]` names its hosts; `SUPPORTED_PROVIDERS` its display name. For Composio toolkits, `https://docs.composio.dev/toolkits/<slug>` lists the actions, which shows what an agent is likely to do. The truth is the provider's own docs: the **API reference** (methods, paths) and the **authorization / scopes reference** (scope names, what each grants, which endpoints need which).
2. **Choose the key model** (above), and write down why in the spec's `notes`.
3. **Write the spec** at `scripts/.permission-specs/<slug>.json` (git-ignored staging; schema and field docs in `scripts/permission-maps/spec-schema.ts`). Every key carries a `source` URL; `sources.scopes` and `sources.api` name the pages the map came from (they become a `// Sources:` comment above the map).
4. **Write probes**: concrete requests as an agent would send them, with the keys each must return. Cover every key the endpoints use, every destructive operation, each shared-endpoint tie (`expectAmbiguous: true`), each literal-vs-wildcard sibling, GraphQL root fields (with a `body`), and at least one request that must match nothing (`expectScopes: []`).
5. **Validate** until it passes, and read every warning:
   ```bash
   npx tsx scripts/permission-maps/validate-spec.ts <slug>
   ```
6. **Assemble** into the source files (idempotent; refuses a spec with errors), then test:
   ```bash
   npx tsx scripts/permission-maps/assemble.ts <slug> [...more]
   npx vitest run src/shared/lib/proxy/ src/shared/lib/tools/bash/service-call.test.ts
   npm run check:permission-maps
   npm run typecheck
   ```
   To change a map later, edit `scope-maps.ts` / `scope-metadata.ts` / `scope-map-probes.ts` directly, or edit the spec and re-assemble — the assembler replaces the provider's blocks in place.

## Reviewing a map

Review against the provider's docs, not against the spec's own claims. In order of harm:

1. **A read key on a call that changes state**, or a write key on a call that is destructive by the rubric — the user's allow would reach it.
2. **A key that does not exist or grants something else** (for `oauth` models): copy names verbatim from the scope reference.
3. **Wrong paths**: missing version prefix, wrong segment count, a `{param}` the API never sends, a path from another product of the same vendor. A wrong path never matches and silently falls to the default.
4. **Shadowing and capture**: a broad pattern that wins over, or ties with, a sibling that should govern the call.
5. **Missing coverage** of a destructive or administrative operation, or of the operations the toolkit's actions perform.
6. **Labels** that disagree with the rubric, descriptions that misdescribe the key.

## Pitfalls

- Inventing endpoints from a vendor's naming habits. Each endpoint must be on a page you read.
- Wrapping keys in a namespace (`googleads:campaigns.read`): `provider:scope` is reserved for keys borrowed through `scopeFallbacks`.
- Adding a host to `allowed-hosts.ts` from this skill — that changes what the proxy forwards and is a separate decision.
- Running the full `scripts/label-scopes.workflow.js` / `merge-scope-metadata.ts` pipeline for one provider: it regenerates every label from scratch.
