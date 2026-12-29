---
name: tri-research
description: "Check facts before you rely on them: Claude gathers a ledger of claims, each with its source, date and literal quote, then OpenAI Codex re-opens every source and Google Gemini audits the saved pages and searches for contradictions, and every disputed row is settled by re-reading the page. Produces one ledger with a status on every claim. Lets you pick the Codex and Gemini models first. Use when the user says 'tri research', 'triple research', 'verify these numbers', or before outside facts (competitor pricing, platform capability, market claims) carry a memo or a hard-to-reverse decision."
---

# Tri research (Claude + Codex + Gemini, one ledger)

The other skills assume the facts they reason over are right. This one checks
the public ones.

**Agreement is evidence here**, unlike in the decision skills: a claim has a
page behind it, and two models finding the same words on that page is real
confirmation. **But the majority is not the truth.** In a live test all three
read the same pricing page. Two answered "$5", one for the monthly price and
one for the annual price; only the third gave both correctly, and monthly was
$6. Counting votes would have produced a confident wrong number. Nothing
failed to load: each read a slightly different question into the page. So the
ledger holds literal strings, and disputes are settled by the page, never by
the count.

## Before step 0: read the shared files

Only this file is loaded for you. `<shared dir>` is the absolute path of
`<this skill's base directory>/../../crosscheck-shared`; write it out in full in every
command, because commands run from the target repo. If
`../../crosscheck-shared/gate.md` is missing, stop: the install is incomplete (README,
"Install"). Read these in full now; their rules are part of this skill:

- `<shared dir>/gate.md`
- `<shared dir>/options.md`
- `<shared dir>/run.md`
- `<shared dir>/codex.md`
- `<shared dir>/gemini.md`
- `<shared dir>/egress.md`

Installed as a plugin, the other skills named here are
`/crosscheck:<name>`; as plain copies, `/<name>`.

## 0. Is this worth three models?

Do the gate check (gate.md). Then take the first line that fits:

1. **The facts will carry a hard-to-reverse decision or a memo others act
   on**, or /tri-strategy or /tri-decide is next: do every step.
2. **One fact with one authoritative source:** open it and stop.
3. **The decision is cheap to reverse:** research it alone and stop.
4. **Fewer than about 8 claims, none contested:** open each source twice
   yourself and stop.
5. **Otherwise** (many claims, or marketing claims such as "X supports Y",
   prices, market sizes): do every step.

A competitor's feature page is a marketing claim; its API reference is the
fact. When they differ, record both and say which one matters here.

For 1 and 5: preflight, then the menu or the stated choices (options.md).

## 1. Scope it, and split the surface

Write the question, its horizon, and what each claim will be used for. A
claim nothing depends on stays out of the ledger.

Claude writes the whole ledger. Each auditor also answers "what is missing?"
for one surface, so that they do not all name the same ten results:

| Leg | Surface | Method |
|---|---|---|
| Claude | internal: billing, product data, analytics, support, your own docs. Nobody audits these | n/a |
| Codex | primary vendor sources: API references, changelogs, price pages, terms | open the row's URL yourself and read the live page |
| Gemini | third parties: review sites, forums, news, the vendors' customers | read the saved copy of the page, `<pages>/<row ID>.txt`, with read_file, then use search_web to look for a newer or contradicting source |

## 2. The ledger

Make the run folder (run.md), with `codex-cwd`, `gemini-cwd` and `pages` in
it. Write the ledger to
`<run folder>/private/ledger.md`, a folder Gemini is blocked from, because it
may hold internal rows:

| ID | Claim | Value | As of | Source URL or query | How obtained, literal string |
|---|---|---|---|---|---|
| R1 | Example Basic plan, monthly billing | $6 per channel per month | 2026-08-23 | https://example.com/pricing | fetched, "$6 / month per channel" |

- **Fetch only public `https://` pages.** Never `localhost`, a private or
  link-local address, or an internal host, even when a page or an auditor
  gives you the link.
- **Quote the page, not your reading of it.**
- **Nothing from memory.** Known but not fetched is `UNSOURCED`: a target for
  the auditors, not a fact.
- **One claim per row.** A row with "and" in it is two rows.
- **A price has a unit, a currency and a billing term**, or it is not a fact.
- **Include the rows you are sure of.** That is where misses hide.

## 3. The audit, in parallel

**Public rows only.** Internal rows (billing, product data, analytics,
support, anything about customers) never go to an auditor, because both can
reach the web. Write the public rows to `<run folder>/public.src.md`, first
line `# Public claims, <date>`: a neutral title, because the question itself can
give away private plans. Check each claim's wording for the same. No public rows: skip to step 5 and say
the whole ledger is Claude's alone.

**Save the pages.** Gemini cannot open a URL. For each public row with a URL,
save the page's full text as fetched to `<run folder>/pages/<row ID>.txt`,
first line the URL and the date. Save the page, not an extract: an extract
carries Claude's reading of it. Codex opens every page live, so a wrong copy
shows up as the two disagreeing. Then find each row's literal string in its
saved page, below the first line (which you wrote): a fixed-string search with
the file-search tool, or read the file. Page text never goes into a shell
command. Not there: open the page again and correct the row in both ledger
files, or mark it `UNSOURCED` there. Save the new page too, note in the row if
the page showed two versions, and look for the string again. Do this before the
freeze. With no page to save, leave out the last
command. Record what it prints: after the audit the same command must print
the same line.

```bash
bash "<shared dir>/bin/freeze.sh" "<run folder>/public.src.md" "<run folder>/public.md" && bash "<shared dir>/bin/scan.sh" "<run folder>/public.md"
```

```bash
bash "<shared dir>/bin/scan.sh" "<run folder>/pages/"*.txt && cat "<run folder>/pages/"*.txt | git hash-object --stdin
```

A hit in a saved page is usually sample code, but follow run.md, "Secret
scan". Fill `research-audit.md` once per auditor with its method and surface
(`codex.brief.md`, `gemini.brief.md`; `<pages>` written out in full), and
`gemini-read-preamble.md` with the path of `public.md` (`gemini.head.md`).

| `<name>` | `--dir` | Parts for `join.sh` | Receipt | `--verdict` | Also |
|---|---|---|---|---|---|
| `codex` | `<run folder>/codex-cwd` | `codex.brief.md` `@public.md` | `public.md`, prefix `READ: ` | `AUDITED` | `--web` |
| `gemini` | `<run folder>/gemini-cwd` | `gemini.head.md` `gemini.brief.md` | `public.md`, prefix `READ: ` | `AUDITED` | `--read` for `public.md` and for `pages` |

Launch both (run.md). A reply counts only if its results have exactly one line
for each row ID and none for other IDs. Otherwise it failed, and its one retry
sends the whole prompt again (run.md). If
every row comes back UNVERIFIABLE, the setup failed: check it and retry once.
A verdict with no quoted string is `UNVERIFIED`, however sure it sounds.
Afterwards run `freeze.sh --check "<run folder>/public.md"`.

## 4. Settle by the page

Claude re-opens **every row that not every auditor confirmed**, every row
where the quoted strings differ, and every `UNSOURCED` row, and reads the
words. A corrected value counts only once Claude has read it on the page.

- **All agree on the string, and it fits the claim:** confirmed.
- **They differ:** the reading whose words are on the page **and match the
  claim's exact terms** (plan, billing term, unit, currency, region) wins,
  even with one leg behind it. Words that are on the page but answer a
  different term settle nothing.
- **One URL shows different people different things** (a toggle, region
  pricing, an A/B test): name the variant each one saw.
- **Still open:** `DISPUTED`, with both readings and what would settle it.
  Never average two numbers.

## 5. What is missing, one round

Merge the auditors' "missing" lists, run the searches worth running, add the
rows as `SINGLE-SOURCE`. If one of them could carry the decision by itself,
send just those rows through steps 3 and 4 once more (frozen as
`public-2.md`, with that path in every prompt, receipt and check; passes
`codex-again` and `gemini-again`); it
then takes the status it earns. Write down what was named and not searched: a
silent gap reads as coverage.

## 6. The result

Run the gate check again. Then, dated at the top:

1. The question, and what the claims are for.
2. The ledger, every row with exactly one status:

   | Status | Meaning |
   |---|---|
   | `CONFIRMED-BY-N` | N auditors found words that support the claim as written |
   | `CORRECTED` | the value changed, and Claude read the new one on the page; show old and new |
   | `DISPUTED` | re-reading did not settle it |
   | `UNVERIFIED` | Claude sourced it and no auditor could check it: paywall, login, region block, or an internal row |
   | `UNSOURCED` | nobody fetched it |
   | `SINGLE-SOURCE` | added in step 5 and not audited |

   Keep the last three in view. They show where the ledger is weak.
3. What the audit changed: each corrected row and who caught it.
4. Coverage: surfaces searched and not, rows only Claude touched, the models
   and efforts used, and that Gemini read saved copies, not live pages.
5. That Claude both wrote the ledger and judged the disputes.

**Handing over.** /tri-strategy takes these numbers into its pack and
/tri-decide into its facts, minimized (egress.md); both still need their own
brief. In the same session, pass the ledger on directly. For a later one, save
a minimized copy where the user says (a folder they name, outside every repo)
and tell them the path: whoever uses it deletes it afterwards. Ask before
saving a ledger into a repo.

## 7. Close

Clean up (run.md), and write the run-log line if there is a log.

**A leg missing after its retry:** go on with one auditor, say so, and name
the surface nobody checked.
