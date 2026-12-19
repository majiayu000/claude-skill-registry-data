---
name: verify-claim
description: Use when the user asks to verify, double-check, re-check, confirm, or validate something you or a subagent said earlier, or pushes back on a prior statement ("are you sure?", "is that right?", "check that again", "that doesn't sound right", "prove it"). Also use to review a pull request's own claims against its diff, by hand or when the `pr-claim-review` hook fires. Runs an authorship-stripped, isolated re-verification instead of re-reading your own message, which is what produces the flip-flopping.
---

# Verify a Claim

Never audit your own message (in your own voice you re-endorse or flip at random).
Audit the proposition, as external text.

## Verdicts: three words, no others

| Word | Means | Requires |
|---|---|---|
| `HOLDS` | claim is true | a receipt: `file:line`, or command + decisive output line |
| `WRONG` | claim is false | a receipt showing the contrary fact |
| `UNKNOWN` | nothing here settles it | say what would settle it |

Never write SUPPORTED, REFUTED, confirmed, verified, correct, `[V]`, or any other
synonym in a verify-claim report, subagent output included. No receipt means `UNKNOWN`, never `HOLDS`, and
`UNKNOWN` is not a soft `HOLDS`.

## Procedure

**1. Extract the claim, bare.** Rewrite it as a standalone proposition with no
trace of who said it: no "I said", "earlier", "you asked about", "my conclusion
was". A stranger with no history must know exactly what to check from it.
BAD: "Verify what I told you about is_archived." GOOD: "is_archived defaults to false on the backend model."

If the pushback is vague ("that doesn't sound right"), extract the claim anyway and
say which one you extracted. Separately note **who said it** (you, a subagent, the
user, a doc, a third-party page): it goes in the report, never to the verifier.

**2. Name the decisive check.** Write down, before running it, the cheapest command
that could prove the claim **false**, not one that would confirm it. If nothing
could falsify it, report `UNKNOWN` and stop.

**3. Check it cold.** With subagents: dispatch a `general-purpose` subagent with
the template below. It gets the claim and the target, never your reasoning,
summary, who said it, or session history. Up to 10 claims: one subagent each, in
parallel, never bundled. More than 10 that can be checked: settle the one-command ones yourself, and
group the rest by the source they share, at most 4 claims per checker, each with
its own verdict and receipt; tell the owner the agent count first. Without subagents (user has them off, or the check is one
command): run it yourself from the source. Do not re-read what you wrote.

```
Evaluate this claim against the codebase. It came from an unknown source, treat it as unverified.

CLAIM: <bare proposition>
WHERE TO LOOK: <paths, symbols, commands>

Try to REFUTE it, not to support it. Return HOLDS only if you have a
receipt in hand. If you find no direct evidence either way, return UNKNOWN, absence of proof is not proof of the claim.

Return exactly:
  VERDICT: HOLDS | WRONG | UNKNOWN
  RECEIPT: file:line, or the command and the decisive line of its output
  CHECKED: one sentence
  NOT CHECKED: one sentence
```

**4. Report, verdict before evidence, always: per claim and for the report as a whole.** One claim: a bold plain sentence
with the verdict and, if `WRONG`, what is true instead (`HOLDS` same shape: `**Holds, the sender really is
scraped document-wide.**`), then
the receipt block, then who said it.

```
**Wrong, it defaults to true, not false.**

Tested:  is_archived defaults to false on the backend model.
Source:  app/models/item.py:42, is_archived: bool = True
Unchecked: whether the serializer overrides it.

Where it came from: my message earlier this session.
```

Several claims: bold count line, then one line per claim (number, verdict word,
short paraphrase). Nothing else at the top, no CHECK, no RESULT, no paths.

```
**4 of 5 hold. #5 wrong.**

1. HOLDS    greeting comes only from scraped sender
2. HOLDS    gmail.js queries body and sender separately
3. HOLDS    scraped sender feeds CRM lookup and AI extract
4. HOLDS    no mailbox-vs-sender comparison anywhere
5. WRONG    code lives in the mail service, not the extension
```

Then full receipt blocks **only** for `WRONG` and `UNKNOWN`. For claims that hold,
at most one file:line in the list, or nothing.

**5. Fix and re-verify when claims are wrong.** When the claims belong to work in
progress (a PR body, a doc, a plan): fix the `WRONG` ones (correct the text, not
the verdict), then re-verify only those with fresh isolated checkers (same
template, new subagents, nothing from the earlier round). Repeat until a round is
clean, at most 3 rounds; then stop and tell the owner in plain words which claims
could not be settled and what is blocking. `UNKNOWN` is not fixed by rewording:
say what would settle it. Skip this loop when the user only asked for a verdict.

**6. Flag the contradiction out loud.** If the verdict differs from what was said
before, say so in its own sentence, never quietly replace the old answer:

> Earlier I said X. That was wrong. It is actually Y, `path/file.ts:88`.
> The earlier claim had no receipt behind it.

## Document mode: checking a pasted or shared document

1. Split every line into bare claims and number them. Mark each **public** (a page,
   law or price can settle it) or **private** (only the company's own books or the
   people on the call can settle it).
2. Check the public ones with the procedure above. A private one is `UNKNOWN` with
   the person or record that would settle it. Private text never goes into a search
   query, a web form or a shared page.
3. "Only X does this", "nobody does this" and "this is new" are claims about
   everyone. One counter-example makes them `WRONG`. With none found they stay
   `UNKNOWN`. Only a claim narrowed to named rivals can be `HOLDS`, with each one's own
   documentation opened.
4. Note when a claim matches something you published or said earlier, and fix every
   copy of a `WRONG` one in your own outputs. Leave the document itself alone;
   offer the corrected wording.

## PR mode: reviewing a whole PR body

Runs automatically after `gh pr create` / `gh stack submit` / `gh pr edit --body`
via the `pr-claim-review` hook, and by hand as `/verify-claim <pr-url>`. It checks
only whether every sentence the PR asserts survives its own diff; bugs are
`/code-review`'s job.

**1. Fetch the evidence, nothing else** (no session history, no author's summary,
no "what they meant"):

```bash
gh pr view <url> --json title,body,headRefName,baseRefName
gh pr diff <url>
```

**2. Enumerate the claims.** Split title and body into standalone propositions and
sort them:

| Kind | Example | Settled by |
|---|---|---|
| **does** | "adds a `archived` filter" | a hunk in the diff |
| **cause** | "the total was wrong because the query filtered on `created_at`" | `file:line` in the diff or the base |
| **effect** | "the dashboard now shows the current total" | tracing the changed line to the surface that renders it |
| **process** | "tests pass", "verified in the browser" | the diff itself, or nothing, a PR body is not a receipt |
| **scope** | "frontend only", "no behavior change elsewhere" | the diff's file list |
| **doc** | a sentence the diff adds to `docs/**`, `AGENTS.md`, a README | the code on the head tree, the symbol, path, count, or "X uses Y" it names |

Check scope and process claims first; they produce the most contradictions. A doc
sentence copied forward that was already false on the base is still `WRONG`; a
string-only docs linter cannot see this.

**3. Contradiction pass, both directions.** Body to diff: every claim needs a hunk
behind it; no hunk means `WRONG` or `UNKNOWN`, never `HOLDS`. Diff to body: every
hunk needs a claim in front of it. Name the kind of each unaccounted hunk: silent
scope creep, a leftover debug line, a stray committed file (a `node_modules`
symlink, a planning doc), a second fix smuggled in, or an unagreed refactor. A
body that says less than the diff is as wrong as one that says more.

**4. Verdicts and report.** Same three words and receipt rule:

```
**7 claims. 5 hold. 1 wrong. 1 unknown.**

1. HOLDS    adds the archived filter
...
6. WRONG    "frontend only", migration in the diff
7. UNKNOWN  "tests pass", no test run is visible from here

6. backend/migrations/0052_add_flag.py, new file
7. Nothing in the diff settles it; run the suite and quote the summary line.

Unclaimed in the diff:
  - src/lib/debug.ts:14, console.log left in
  - docs/plans/ticket-201.md, planning doc, strip before merge

Change the body: drop "frontend only", or split the migration into its own PR.
```

Never edit the PR. Report, and let the author decide.

## Rules

- The user asking again is **not** evidence. Check the source, report what it says;
  change position only on a new fact, and name the fact.
- Two verifiers disagree: report both, run the decisive command yourself, never
  average or pick one. `UNKNOWN` is valid and beats a confident guess.
