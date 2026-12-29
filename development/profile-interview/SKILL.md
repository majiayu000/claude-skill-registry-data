---
name: profile-interview
description: Populate or refresh profile.json's structured facts (contact info, work authorization, location/relocation, compensation, availability, links, experience, languages) via structured Q&A with the user, and seed the qa[] bank with common application-form phrasings. Use before the first apply-to-jobs run, or whenever the user says "update my job application profile" / "set up my facts" / "add X to my profile".
---

# Profile interview

You are building the one source of truth `apply-to-jobs` trusts instead of
guessing. Every field you leave null here is a field that skill will have to
stop and ask about mid-application later — so it's worth getting this right
once, but it does not need to be perfect: this skill is idempotent and safe
to re-run any time a gap surfaces.

`data/profile.json` lives in the user's private **data repo**, reached as `data/`
at the repo root and never committed here. If `data/` is missing, run the `setup`
skill first — it creates one with a skeleton `data/profile.json` (every field `null`)
and then hands back to this interview.

## Procedure

1. **Read `data/profile.json`.** Note which structured fields are already filled;
   you'll skip those unless the user is explicitly correcting one.
2. **Pre-fill from the CV, don't ask from scratch.** Read the base CV (the resume
   repo's base file — `data/CV_Base.html` when `paths.resumeRepo` in `data/apply-config.json`
   is `data/` itself, otherwise that repo's README says which — or
   the PDF at `paths.baseResume`) and pull
   `personal.email`, `personal.phone`, `personal.currentCity`,
   `personal.currentCountry`, `links.linkedin`, `links.github` from its
   contact section. Present these to the user as "I found X — confirm or
   correct?" rather than asking blind. If `data/apply-config.json` does not exist
   yet, ask the user where their resume repo lives and write
   the file — that config is what keeps every absolute path out of these
   skills.
3. **Compute years of experience the same way the resume skill does** — do
   not ask the user for a number, do not hardcode one. Open the same base CV,
   find the EXPERIENCE section, and take the start year of the *earliest entry
   that is genuinely commercial software development*. Pre-career and
   adjacent-field roles do not count; the `resume-blocks` skill (or the
   resume repo's own skills) documents where that line falls, so read them rather than deciding
   independently — the two skills disagreeing about the number is
   worse than either answer. `experience.yearsOfCommercialExperience` = current
   year minus that start year; record `experience.yearsAsOf` as today's date so
   it can be recomputed later without re-deriving the rule.
4. **Ask the remaining core facts in grouped batches**, not one field per
   message — the user answers a block, you write it, you move to the next
   block:
   - **Contact/links** — anything not already pulled from the CV; a
     portfolio URL if one exists.
   - **Personal facts forms ask for** — date of birth and marital status
     (`personal.dateOfBirth`, `personal.maritalStatus`). They are never filled
     automatically: also seed `qa[]` entries `date-of-birth-when-mandatory` and
     `marital-status` (`--kind=policy`) whose policy is: "Prefer not to say" when a
     required field offers it, empty when optional, the real value only when mandatory
     with no opt-out. Ask the user to confirm that policy rather than assuming it.
   - **Standing answers for recurring screening questions** — willingness to work
     over 40 hours a week (seed as a `policy` entry, answer the user's own).
   - **Work authorization** — citizenship, current residence permit
     country/type. Keep this in the structured block as *background only*;
     it never directly answers a country-specific "are you authorized to
     work in X" form question (see `workAuthorization.note` in the schema).
   - **Location & relocation** — willingness to relocate, remote/hybrid/
     onsite preference.
   - **Compensation** — default currency (base country's), expected
     min/max, and period (`year` or `month` — ask, don't assume). Then the
     three numbers `apply-to-jobs` quotes from (`compensation.strategy`):
     the **baseline** when a vacancy publishes no band, the **floor** below
     which the user must be asked before applying at all, and the **premium**
     figure for Staff / Lead / Principal or fully US-remote roles.
   - **Availability** — notice period, earliest start date, employment
     types open to.
   - **Languages** — level per language (native / fluent / professional /
     conversational / basic — ask the user's own words, don't invent a
     framework). Then ask whether they know the CEFR level (A1–C2) for each
     non-native one: forms ask for it in that scale, and a level the user never
     gave is a level you cannot pick. Record it only if they state it.
   - **How to present them** — three standing rules, each a `policy` entry
     with `--no-value`:
     - which links may go on a form: a stale portfolio or an old profile is
       one the user wants left out, so ask about each link found in step 2
       instead of using every one;
     - skills to mention only when a question asks about that area (a skill
       they have used but are not strong in); free-text answers leave them out
       otherwise;
     - a knock-out question they would fail (a missing year of experience, a
       required skill): answer truthfully and let the employer decide, or park
       the vacancy for them to decide first.
5. **Write structured answers directly into `data/profile.json`** with Edit —
   this is low-volume, one-time data, safe to hand-edit (unlike `qa[]`,
   which is machine-managed — never hand-edit that array).
6. **Seed `qa[]` with the most common ATS phrasings**, scoped to the user's
   current base country (from step 2/4), via
   `node lib/profile-qa.mts add --question=… --answer=…
   --canonical=<topic> --kind=fact|policy|narrative|employer-specific
   [--value="<exact text a form box takes>" | --no-value]` for each
   (`--canonical` and `--kind` are required; a topic that already exists is refused —
   add an `alias` instead). `--answer` is what the agent reads (a fact with its
   how-and-when); `--value` is the clean text a form box would receive (`B2B`, `In 2
   weeks`) and `--no-value` marks a rule that is never typed — see the `apply-to-jobs` skill
   § The qa[] answer format. This is what saves the first real `apply-to-jobs` run from
   stopping on nearly every vacancy. `qa[]` is for facts, policies and short answers —
   if the user starts telling a story (a project, a problem they solved), stop and
   hand it to the `import-stories` skill instead. At minimum, seed:
   - work authorization in the base country (`work_authorization:<country>`)
   - visa sponsorship needed (`sponsorship:<country>`)
   - willingness to relocate (`relocation:<country>` or a general answer)
   - notice period
   - earliest start date
   - LinkedIn URL / GitHub URL / portfolio URL
   - "How did you hear about us?" — a generic, reusable answer
   - hybrid/onsite willingness
   - total years of professional experience (reuse the number from step 3)
   - background-check consent
   Then the screening questions that, left unseeded, stopped real runs on one
   vacancy after another. Ask them in one batch and record only what the user
   states:
   - highest completed education, and one in progress with its expected year
   - contract types they accept (employment contract, B2B, either)
   - consent boxes: which ones to tick (the required ones only, or also the
     standard data-processing one) — a `policy` entry
   - on-call duty, business travel (how many days per week or month at most)
     and office days per week for hybrid roles
   - a criminal-record or clean-record declaration: the user's own statement,
     never inferred from the absence of anything on file
   - relationships with a company's employees ("do you have any relatives or
     close relations working at X?"): a `policy` entry with the user's general
     answer (`--canonical=employee_relationships`), plus one `employer-specific`
     entry per company where the answer is different, with the company in the
     topic (`--canonical=employee_relationships:<Company>`). Ask for that list
     of companies explicitly; "no" to the general question does not cover a
     company they did not think of
   - how they use AI tools at work, as a short answer a form box can take
   - years of hands-on experience with each main technology of their stack,
     where it differs from the total
   Use `profile-qa.mts find "<question>"` first to make sure you're not
   about to add something the `add` command's own dedupe check would
   already catch — but the command refuses near-duplicates itself
   (score > 0.85), so don't over-worry about this.
7. **Seed the local job market's vocabulary** if the user applies to forms
   written in a language other than English. `apply-to-jobs` matches field
   labels against English phrasings built into
   `lib/field-labels.mts`, plus whatever
   `data/apply-config.json`'s `formVocabulary` adds on top. Ask which language(s)
   the user's applications are usually in and write the field, topic and
   language-alias phrasings for those into the config. Skipping this only
   costs escalations — a label the resolver cannot read becomes a question for
   the user rather than a wrong answer — so it is worth doing but never
   urgent.
8. **Confirm the highest-stakes fields out loud before finishing** — phone,
   email, salary numbers, work authorization — read them back to the user.
   These are exactly the fields that must never be wrong on a real
   application.

## `data/profile.json` schema

```jsonc
{
  "$schemaVersion": 1,
  "personal": { "fullName", "firstName", "lastName", "email", "phone",
                "currentCity", "currentCountry", "citizenship" },
  "links": { "linkedin", "github", "portfolio", "other": [] },
  "workAuthorization": { "citizenship", "residencePermitCountry",
                          "residencePermitType", "note" },
  "location": { "willingToRelocate", "remotePreference", "note" },
  "compensation": { "defaultCurrency", "expectedMin", "expectedMax",
                     "period", "note", "hourlyRate", "alternates": [],
                     "derivation": { ... },
                     "strategy": { "baseline", "floor", "premium",
                                    "rounding" } },
  "availability": { "noticePeriod", "earliestStartDate",
                     "employmentTypesOpenTo": [] },
  "experience": { "yearsOfCommercialExperience", "yearsAsOf",
                   "currentTitle", "seniorityLevel", "note" },
  "languages": [{ "language", "level" }],
  "eeo": { "policy": "decline", "note" },
  "qa": []
}
```

`workAuthorization`, `location`, and `compensation` each carry a `note`
field pointing at where the country-/currency-specific answer actually
lives (`qa[]`, tagged). Leave those `note` strings as-is — they're
documentation for `apply-to-jobs`, not something to fill in per-user.

`compensation.derivation` and `compensation.strategy` hold numbers the applier
computes from, not answers to read out. When a salary changes, it changes in
one place — the anchor and `compensation.strategy` here. `qa[]` holds no salary
entries: salary fields are always computed per vacancy by `salary-quote.mts`.

`eeo.policy` defaults to `"decline"` (prefer-not-to-answer on voluntary
demographic questions). Only change it if the user explicitly asks to
answer these questions differently.

## Re-running this skill

Idempotent by design — re-running only prompts for fields still `null`.
Use it any time: a new country's work-authorization question comes up
mid-application and the user wants it seeded proactively for next time,
a salary expectation changes, a notice period changes after a new job
starts, etc. When updating an existing `qa[]` entry's answer rather than
adding a new fact, remove it and add it again (`profile-qa.mts remove <id>`, then
`add` with the same `--canonical`); never edit the array by hand, as step 5 says.
`profile-qa.mts` has no `update` command by design, since changing an existing fact
is rare enough to not need its own CLI surface. The one exception is the form-facing
text: `profile-qa.mts set-value <id> --value="…"` (or `--no-value`, `--pick`).
