---
name: enrich-persona
description: "Enrich one person at an account so the message they get could not have gone to anybody else: research and stack the person-level buckets, place them on a role of the buying committee and on a persona, find the angle that is theirs alone, verify a reachable channel, hand what was learned to their person page through sync and the contact payload to the CRM through sync. Runs on a person the account POV placed on the committee, and on a contact whose page has gone stale. Not for: the account POV, the company signals and the diagnosis (research), the gate and the segment (icp-qualifier), writing the message (outreach), the CRM or entity write itself (sync), or their role in the purchase, which is state on the org chart."
when_to_use: "'arricchisci questa persona', 'arricchisci il contatto', 'personalizza per X', 'chi e' questa persona', 'fai research su questa persona', 'trova la mail di X', 'prepara il contatto prima di scrivergli', '/enrich-persona'. Fires on one named person at an account whose POV exists, and on a contact already in the CRM whose page has gone stale. Not a trigger: 'fai il POV su questo account' (research), 'scrivi la mail a X' (outreach)."
goal: "One person in, one angle that is theirs alone plus a reachable, verified channel."
outcome: "12-workspace/01-workstreams/gtm/02-prospecting/accounts/{slug}/enrichment.md, one section per person, edited and never dated; the person page 03-entities/people/contacts/{person-slug}.md handed to sync variant entity; the contact payload handed to sync variant crm. Or a STOP record in .claude/skills/enrich-persona/memory.md"
inputs:
  required: [person, account]
  recommended: [pov, role, existing-contact]
tier: shared
validation: outcome-anchored
status: draft
mcps_used: [crm, enrichment-provider, platform-reader, search, scraper, browser]
feeds_into: [outreach, sync]
version: 2
last_updated: 2026-11-22
model: sonnet
---

# enrich-persona, one person researched to the angle

One person, researched deeply enough that the message they get could not have gone to anybody else. The angle is the product: the buckets are how it is built, and the verified channel is what makes it sendable.

## How it works

### Stop 0, memory, and what is already held

Read [[.claude/skills/enrich-persona/memory.md]] first: its learnings patch the stops below and record which tool answered which kind of question.

- **No person named**: `STOP: no person`.
- **No POV and no entity page for the account**: `STOP: no POV`. The account is researched first: personalising against a diagnosis nobody wrote produces trivia.
- **Two people match the name** at the account or in `03-entities/people/`: `STOP: ambiguous person`, naming both.
- **Already enriched**: `enrichment.md` holds a section for this person and nothing on their page or in the CRM moved since: show it and `STOP: duplicate`, unless the operator asks for a refresh.

Three reads before any tool, cheapest and most trustworthy first.

1. **The POV**, `12-workspace/01-workstreams/gtm/02-prospecting/accounts/{slug}/pov.md`: the diagnosis, the committee shape, the role this person holds, the company context. Inherit it, never research it again.
2. **The person page** in `03-entities/people/contacts/` when one exists, and the account's `org-chart.md`: who they report to and their role.
3. **The CRM contact record**: the channels already held and the last interaction per channel, which says whether a thread exists.

The person holds no role the POV mapped: `STOP: not on the committee`. Enriching somebody nobody is going to write to is research with no destination.

### Stop 1, research the person, cheapest rung first

The buckets, what each carries and how each is used: [[.claude/skills/enrich-persona/prompts/person-buckets.md]]. Read it before choosing a tool. Each role's vendor is in [[.claude/tools/connections.md]].

| What is needed | First | Fallback |
|---|---|---|
| the profile: headline, about, role, tenure, trajectory (B3, B5) | the Platform reader | the Scraper on the public profile |
| what they published (B1): posts, talks, podcasts, articles | the Search provider, which finds by meaning across surfaces LinkedIn does not index | the Scraper on a page once the URL is known |
| what they engaged with (B2) | the Platform reader | a browser, last rung, and only when B1 came back empty |
| the email | the Enrichment provider | a pattern inferred from the domain, a guess until verified |
| whether the email is deliverable | the Enrichment provider's verification | none: an unverified address enters no record |

**Found is not reachable.** An address the enrichment did not return already verified goes through verification before it is written anywhere. A bounce costs the sending domain, which every account shares.

**Rank the research, do not sweep it.** B1 first, because it is what they think about now; B2, B3 and B5 after; B4 skipped by default. Stop when the highest bucket reached is strong enough to open from. Every finding carries its source URL, its date and its recency: recent within 30 days, current within 90, historical beyond.

### Stop 2, compact, then stack

The POV, the page, the CRM record and the tool payloads are open, so distil a brief of at most 10 lines scoped to this person first.

Then stack: each finding to the highest bucket it belongs to, duplicates dropped, each bucket rated **strong** (recent, primary, specific), **weak** (older than 90 days, secondary, vague) or **missing**.

**Readiness has one test: a strong B1, B2, B3 or B5.** Company context alone is a company signal, and a message built on it could have gone to anybody there. Every person-level bucket missing or weak: `STOP: no anchor`, and the honest output is a core-static touch declared as such, never an invented angle.

### Stop 3, the role and the persona, two different questions

A persona is a kind of person, a role is what they do in a purchase, [[02-wiki/01-product-marketing/01-context/02-personas/README.md]]: one persona can be the Champion in one segment and the End user in another.

| | Where it comes from | What it opens |
|---|---|---|
| **The role** | [[01-foundations/02-audience/03-archetypes/buying-committee.md]], then the role's own page where it has one | what this person can do to the deal and what they fear |
| **The persona** | the company's persona folder, `02-wiki/01-product-marketing/01-context/02-personas/{persona}/` | the profile page, who this human is: their week, what they answer for, their fears; the approach page, how they are approached: the angle, the CTA, their objections, the language that converted |

Open the one persona folder, both files, never the parent. A B2B company works with eight to twelve personas and the brain ships three: a person who fits none is enriched on the role alone, and the section names the persona that is missing. A page still a skeleton: say so and work from the diagnosis and the buckets.

### Stop 4, the pain, the desire and the goal

Three hypotheses about this person, built by crossing three sources and never by copying one: the persona's two pages, the account diagnosis inherited from the POV, and what this person's own buckets returned.

| | The question it answers |
|---|---|
| **Pain** | what is costing them now, in their week, in their words rather than ours |
| **Desire** | what they want instead, which is rarely the absence of the pain |
| **Goal** | what they are measured on, which makes the desire urgent or optional |

**The test of the account diagnosis, one level down**: swapping this person for anybody else in the same role at the same company has to break it. These three live in `enrichment.md`, never on the person page: they are working hypotheses.

### Stop 5, the angle, owned here

One angle per person, connecting the account diagnosis to what this person carries: the pain, the desire and the goal, aimed through their role's own pressure and opened from the highest bucket that came back strong. **No angle is repeated across the committee**: two people at one account receiving the same argument read it as a template, and they talk to each other. The angle goes to `outreach`, which picks the channel and writes every word.

### Stop 6, the person page, through sync

`sync` variant `entity` writes `03-entities/people/contacts/{person-slug}.md` in the shape of [[03-entities/people/_TEMPLATE/{slug}.md]], with what each section holds in [[03-entities/people/README.md]]. Enriching somebody the team is about to write to creates their page: they are a named contact on an account the team works.

| Section | What this run hands over |
|---|---|
| § Summary | role, company and why they matter, two lines |
| § Anchors | `linkedin:` the profile URL until the id is read, `org:` the account page, `crm:` the record |
| § State | `As of YYYY-MM-DD`, where the team stands with them, one line |
| § History | a `[signal]` row for what they published or said in public, its URL as `src:`; a `[fact]` row for tenure and a previous role, dated the day it was read |

- **A deduction is never a row.** What we infer they hold true, or how we think they want to be dealt with, is a `[HYPOTHESIS]` line in § Summary when the next writer needs it, `trust: candidate` in its ground, and nowhere otherwise: the four questions before a `[fact]` in [[02-wiki/04-revenue-operations/01-context/01-data-model/entity-record.md]] section 3.
- **Never from enrichment**: what they told the team (`[feedback]`) and what they undertook (a `[decision]` naming them). Both come from a conversation.
- **Their role in the purchase is state**, on the account's `org-chart.md` and in the CRM, never a row. The org-chart line that names them gains the wiki-link to their page in the same bundle, section 7 of the same page.
- **Business identity only**: no email or phone on the page, [[.claude/rules/security-baseline.md]] section 3. The email goes to the CRM.

### Stop 7, the contact payload, through sync

To `sync` variant `crm`, never written from here, each slug copied from [[02-wiki/04-revenue-operations/01-context/01-data-model/contact-record.md]] and never guessed from a label: the LinkedIn profile, the email only once verified, the other channels found, the headline, the job title, the location, the company relation, and the role in the purchase. A second role held by the same person is named on their org-chart line. The notes field is left empty: it is the operator's own.

The CRM has no field for who they report to, which goes on `org-chart.md`, nor for what happens next, which is § State of their page. The angle is not a CRM field: it goes to `outreach`.

## Output

`12-workspace/01-workstreams/gtm/02-prospecting/accounts/{slug}/enrichment.md`, one file per account with one section per person, edited and never dated. Each section: the role and the persona, the buckets with their rating, the pain, the desire and the goal, the angle, the channel and whether it is verified, and `## Provenance`, what was opened, which tool answered, what was not found.

**STOP record**, in chat and as a dated row `YYYY-MM-DD | person | reason` under `## STOP records` of [[.claude/skills/enrich-persona/memory.md]]:

- `no person`: nobody named.
- `no POV`: the account has no POV and no entity page; routed to `research`.
- `ambiguous person`: two people match, both named.
- `duplicate`: the section exists and nothing moved.
- `not on the committee`: the person holds no role the POV mapped.
- `no anchor`: every person-level bucket missing or weak; a core-static touch declared.
- `unreachable`: no channel resolves and no email verifies. The person goes back to the committee shape as a gap, and the role is opened through somebody else.

## References

- The buckets, the stacking and the core-static fallback: [[.claude/skills/enrich-persona/prompts/person-buckets.md]]
- The roles of a purchase: [[01-foundations/02-audience/03-archetypes/buying-committee.md]]
- The personas, and how many a company works with: [[02-wiki/01-product-marketing/01-context/02-personas/README.md]]
- The two pages of a persona: [[02-wiki/01-product-marketing/01-context/02-personas/_TEMPLATE/profile.md]], [[02-wiki/01-product-marketing/01-context/02-personas/_TEMPLATE/approach.md]]
- The person page, its sections and who gets one: [[03-entities/people/_TEMPLATE/{slug}.md]], [[03-entities/people/README.md]]
- The six row types, where a row goes and the org chart links: [[02-wiki/04-revenue-operations/01-context/01-data-model/entity-record.md]]
- The contact fields of the CRM: [[02-wiki/04-revenue-operations/01-context/01-data-model/contact-record.md]]
- What never enters a page: [[.claude/rules/security-baseline.md]]
- The roles of the tools: [[.claude/tools/connections.md]]
- The entity and CRM write: [[.claude/skills/sync/SKILL.md]]
- Memory, learnings and STOP records: [[.claude/skills/enrich-persona/memory.md]]
