---
name: research
description: "Build the reading of one account before the team acts on it, scoped to the move it has to serve and written as a hypothesis. Four variants resolved at stop 0 by what fired the run: pre-outreach writes the durable POV on an account the team decided to work, meeting-prep writes the brief for a booked sales call scoped to its deal stage, inbound reads a request that came in, signal weighs a trigger and says whether it is worth a reading. Opens what the brain and the CRM already hold before any tool, sends one question to one tool for what is left, and hands the durable half to sync. Not for: sourcing companies (list-build), the gate verdict and the segment (icp-qualifier), per-person depth and the angle (enrich-persona), the message (outreach), the Tier (account-tiering), the CRM or entity write (sync), the call afterwards (process-call)."
when_to_use: "'fai research su X', 'costruiscimi il POV su questo account', 'analizza questo account prima di scrivergli', 'preparami la call di domani con X', 'brief prima del meeting', 'ci hanno scritto dal sito, cosa sappiamo di loro', 'e' scattato un segnale su questo account, vale qualcosa?', '/research'. Fires on an account the team decided to work, on a booked sales call, on an inbound request and on a trigger nobody works yet. Not a trigger: 'trovami aziende come X' (list-build), 'scrivi la mail a X' (outreach)."
goal: "One account in, one reading out, scoped to the move it has to serve and marked as a hypothesis."
outcome: "resolved at stop 0 by the variant: pre-outreach and inbound write 12-workspace/01-workstreams/gtm/02-prospecting/accounts/{slug}/pov.md, edited and never dated, and hand the durable half to sync variant entity for 03-entities/org/{slug}/; signal hands its [signal] row to sync and continues as pre-outreach only on a combination; meeting-prep writes 12-workspace/01-workstreams/gtm/03-pipeline/{slug}/precall-{YYYY-MM-DD}.md and propagates nothing. Or a STOP record in .claude/skills/research/memory.md"
inputs:
  required: [account]
  recommended: [variant, verdict, segment, entity-page, prior-pov, attendees, call-date, deal-stage, signal, request]
tier: shared
validation: outcome-anchored
status: draft
mcps_used: [crm, enrichment-provider, search, scraper, structured-extraction, platform-reader, calendar, browser, notetaker]
feeds_into: [enrich-persona, outreach, sync, process-call]
version: 2
last_updated: 2026-11-22
model: sonnet
---

# research, one account in, one reading out

The reading is the product: the signals are how it is built, and the move or the call it serves is what it earns. It never starts from a tool, because what the brain already holds is grounded and already paid for, and an account the team has touched is never researched from zero.

## How it works

### Stop 0, memory, the variant, the mode

Read [[.claude/skills/research/memory.md]] first. Its learnings patch the stops below and record which tool answered which kind of question.

Then resolve the variant from what fired the run, and open only its file.

| Variant | What fired it | File |
|---|---|---|
| `pre-outreach` | the team decided to work this account and nobody has written to them yet | [[.claude/skills/research/variants/pre-outreach.md]] |
| `meeting-prep` | a sales call is booked | [[.claude/skills/research/variants/meeting-prep.md]] |
| `inbound` | they came to us: a form, a reply, an intro, a request | [[.claude/skills/research/variants/inbound.md]] |
| `signal` | a trigger fired on an account nobody works yet | [[.claude/skills/research/variants/signal.md]] |

The variant file declares what the reading must carry, where it lands, which legs are walked at stop 5 and the STOP records that are its own.

- **No account**: the subject resolves to no domain and no entity page. `STOP: no account`.
- **Two variants fit and nothing in the request decides**: `STOP: variant unresolved`, naming both and the question that settles it.
- **Already written**: meeting-prep finds a `precall-{YYYY-MM-DD}.md` for this account and this call date: show it and `STOP: duplicate`, unless the operator asks for it again.

Then the mode, a second axis that decides how much is built and how much is inherited.

| Mode | When | What it produces |
|---|---|---|
| Anchored | a POV exists | the new layer on top of it. The company read, the signal stack, the committee and the diagnosis are inherited, never rebuilt |
| Cold | no POV | the research areas, in the order the variant declares |
| Delta | a reading exists and this run repeats it | what changed since the last one, and nothing else. On a repeat where no signal fired, nothing was promised and the CRM did not move: `STOP: nothing moved` |

### Stop 1, open what the brain holds, each rung only when the one above did not answer

1. `03-entities/org/{slug}/`: `{slug}.md` for the Summary and the State, `history.md` for what happened, `org-chart.md` for who is there. On a repeat the delta comes from here.
2. The CRM: the verdict, the segment, the Fit Explainer, the Account Score, the Tier, the owner, the deal and its stage, the last interaction per channel. Field names as [[02-wiki/04-revenue-operations/01-context/01-data-model/company-record.md]] and [[02-wiki/04-revenue-operations/01-context/01-data-model/deal-record.md]] give them.
3. `09-sources/call-summaries/`, searched on the account, when a conversation ever happened.
4. The desk: `pov.md` and `enrichment.md` in `12-workspace/01-workstreams/gtm/02-prospecting/accounts/{slug}/`.

**The transcript through the Notetaker is the last rung and a deliberate act.** The summary is normally enough. Go back to the transcript only when something is unclear and the answer decides the next move: the exact wording of a commitment, who said a number, whether something was agreed or only discussed.

**A gate already refused.** The CRM carries `outside` or `kill` and no new signal contradicts it: `STOP: gate not passed`. Re-qualifying is `icp-qualifier`. meeting-prep handles this case its own way, in its file.

### Stop 2, the router, one question one tool, only for what stop 1 left open

Read [[.claude/skills/research/prompts/company-signals.md]] before choosing: it says which observations are worth paying a tool for. Each role's vendor and the rules for reading a site are in [[.claude/tools/connections.md]].

| What to learn | Role | Why this one |
|---|---|---|
| firmographics, funding, stack, mail provider, open job postings | the Enrichment provider, company lookup | one call returns all of it, the postings included |
| a source nobody knows exists yet: news, a round, a partnership, a post | the Search provider | it searches by meaning and answers "what happened to this company" |
| who the investors are | the Search provider | a funding block returns amounts and stages, never names |
| one page, URL in hand | the Scraper | clean text, one call |
| where the pricing, careers or customers page lives | the Scraper's site map, then one page | it lists the URLs instead of guessing them |
| the same fields out of many pages | Structured extraction | schema-driven, no parsing by hand |
| the company or a person on LinkedIn | the Platform reader | structured, no scraping |
| who is in the room | the Calendar | the invitation names the attendees |
| behind a login, a click or an infinite scroll, or visual proof such as a pricing page | a browser, last rung | it costs a session |

**Two rules whatever the table says.** One question, one tool: never fire a second surface at a field the first already returned. And cross-check anything load-bearing on a second source before it enters the reading, because aggregator headcount is routinely inflated and a stale round is worse than no round.

**Reading a team.** Search the function under every name it goes by, and verify on the people who work there, not only on the open postings: a team exists with zero postings. Technology detected is evidence in favour; technology not detected is unknown and becomes a question for the call, never an argument against.

### Stop 3, compact, then form the hypothesis

The stops above open the entity page, the CRM record, the call history and several tool payloads, so distil them into a brief of at most 12 lines scoped to this account before writing a word. Log what was opened and what was skipped.

Place the account on [[02-wiki/02-demand-generation/01-context/01-motion/gtm-maturity-ladder.md]], five stages from 0 to 4, before naming the tension: the stage decides which problem is next. A prior reading that carries the stage is inherited.

Then the reading, against the problem families of [[01-foundations/01-identity/problem.md]] and the Pain points of the account's segment page in `01-foundations/02-audience/02-segments/`. A segment with no page yet: say so and read the problem page alone.

Three rules, the same at every altitude.

1. **The reading is a hypothesis.** It carries `[HYPOTHESIS]` in its text and `trust: candidate` in its ground: our inference is off the weight chain, [[.claude/rules/knowledge-format.md]] section 4. What we observed is a fact; what we think it means is not.
2. **The precision floor**: it is specific enough when changing the company name breaks it.
3. **It is stacked, never built on one signal.** The gate is the combination of the Signal combinations section of [[02-wiki/02-demand-generation/01-context/02-signals/signal-taxonomy.md]]: two or more data points living in different systems that no single tool surfaces together. When the stack holds one commodity signal and the research was already widened once: `STOP: no combination`.

The reading is stated to be tested on the call, never defended.

### Stop 4, build what the variant's output carries

The variant file declares it: the committee and the move, the request and the one thing to establish, the verdict on a signal, or the room, the questions and the objections. Everything above this stop is the same work for the four.

### Stop 5, write, and walk only the legs the variant turns on

The variant file names the home and the legs. Where the durable half propagates, the order is pinned for the merge: `history.md` is newest-first and merged by `merge=union` in [[.gitattributes]], so two operators on one account on one day conflict by one line each, both kept, and this order keeps the conflict that size.

1. **`history.md` first**, through `sync` variant `entity`: one typed row per event, the types of [[02-wiki/04-revenue-operations/01-context/01-data-model/entity-record.md]] section 3, never a rewritten block.
2. **The page body second**: the diagnosis as one `[HYPOTHESIS]` line in § Summary of `{slug}.md`, with its ground.
3. **§ State once**, rewritten at the end of the run and never during it, by the State rules of [[03-entities/CLAUDE.md]].
4. **`sync` variant `crm` last**, the only leg that leaves the repo, so it carries the settled state.

## Output

The home is resolved at stop 0 and declared in the variant file:

- `pre-outreach` and `inbound`: `12-workspace/01-workstreams/gtm/02-prospecting/accounts/{slug}/pov.md`, one per account, edited and never dated, plus the legs of stop 5.
- `signal`: the `[signal]` row on `03-entities/org/{slug}/history.md` through `sync`; on a combination the run continues as `pre-outreach`.
- `meeting-prep`: `12-workspace/01-workstreams/gtm/03-pipeline/{slug}/precall-{YYYY-MM-DD}.md`, dated because briefs accumulate, and nothing propagated.

Every file carries a `## Provenance` block: what was opened, what was skipped, which tool answered, and what was not found.

**STOP record**, in chat and as a dated row `YYYY-MM-DD | account | reason` under `## STOP records` of [[.claude/skills/research/memory.md]]. Shared by the four variants, and each variant file adds its own:

- `no account`: the subject resolves to no domain and no entity page.
- `variant unresolved`: two variants fit, both named with the question that settles it.
- `duplicate`: the brief for this call already exists.
- `gate not passed`: the CRM carries `outside` or `kill` and no new signal contradicts it.
- `no combination`: one commodity signal, and the research was already widened once.
- `nothing moved`: a repeat where no signal fired, nothing was promised and the CRM did not move.

## References

- The pre-outreach variant, the committee shape and the move: [[.claude/skills/research/variants/pre-outreach.md]]
- The meeting-prep variant, the brief for a booked call: [[.claude/skills/research/variants/meeting-prep.md]]
- The inbound variant, what a request already tells: [[.claude/skills/research/variants/inbound.md]]
- The signal variant, and what it refuses: [[.claude/skills/research/variants/signal.md]]
- What to observe at company level: [[.claude/skills/research/prompts/company-signals.md]]
- The signal patterns and the signal combinations: [[02-wiki/02-demand-generation/01-context/02-signals/signal-taxonomy.md]]
- The five stages an account is placed on: [[02-wiki/02-demand-generation/01-context/01-motion/gtm-maturity-ladder.md]]
- The problem families the reading argues from: [[01-foundations/01-identity/problem.md]]
- The CRM fields of a company and a deal: [[02-wiki/04-revenue-operations/01-context/01-data-model/company-record.md]], [[02-wiki/04-revenue-operations/01-context/01-data-model/deal-record.md]]
- The entity page, its sections and the State rules: [[03-entities/CLAUDE.md]]
- The six row types: [[02-wiki/04-revenue-operations/01-context/01-data-model/entity-record.md]]
- Hypothesis marking and the weight chain: [[.claude/rules/knowledge-format.md]]
- The roles and the rules for reading a site: [[.claude/tools/connections.md]]
- The entity and CRM write: [[.claude/skills/sync/SKILL.md]]
- Memory, learnings and STOP records: [[.claude/skills/research/memory.md]]
