---
name: apply-sop-writer
description: >-
  Write, review, score, or revise a Statement of Purpose (SOP) or a letter of motivation (LOM, motivation letter) for PhD, research or taught master's, Erasmus Mundus, scholarship, fellowship, and research internship applications. Use whenever the user asks for an SOP, motivation letter, or application essay: strategy, structure, programme or research fit, faculty alignment, draft critique, or revision. It first decides which of the two documents is being written, from the official prompt rather than the title, then follows that path. Every review and plan checks the draft against the programme's declared theme, specialisation, or track, searching the web for the live official programme page when the target is not already known.
---

# SOP and Letter of Motivation Writer

Two documents, built mostly from the same facts:

- A **Statement of Purpose** argues that the applicant is ready to do research and says what they would work on.
- A **letter of motivation** argues why this programme is the right next step for this applicant, and why the applicant suits it.

Decide which one is being written before anything else.

## Use this when

- The user is applying to a PhD, research or taught master's, Erasmus Mundus, scholarship, fellowship, or research internship and needs an SOP, motivation letter, or application essay.
- The user asks for structure, draft review, scoring, revision, or tailoring to a school.
- The user wants to discuss faculty fit, programme fit, or application narrative.

## Do not use this when

- The user is writing a research paper. Use paper-writing skills instead.
- The user needs a CV/resume rewrite without an essay narrative.
- It is a cover letter for a non-academic job. Advertised PhD positions are in scope.

## Workflow

### 0. Decide which document this is

Do this first, for planning, drafting, and review alike. Draft and judge nothing until it is settled.

| What you have | What to do |
|---|---|
| The official prompt | Go by what it asks, whatever the title says |
| No prompt, but a programme name or link | Search for the current call and read its prompt |
| No prompt available, user named a type ("motivation letter", "SOP") | Use that type, mark it **provisional**, and ask for the prompt |
| Still unclear | Ask one question: "Is this mainly about why this programme, or about the research you would do?" Then stop until answered |

How to read a prompt:

- **SOP:** asks for research experience, research questions or interests, methods, what the applicant would investigate.
- **LOM:** asks why this programme, the applicant's motivation, goals, background, what they expect from it and bring to it.
- **Both:** load both path files, follow the prompt's own order, and write **one** document.
- **A separate personal or background statement** (life experience, obstacles, diversity): neither path fits. Say so, use the prompt as the outline, and apply the shared rules below.

Then print the decision at the top of the answer, so the user can correct it:

```
Document: SOP | LOM | LOM + SOP content | other   (add "provisional" if no prompt was read)
Because: <what the prompt asks, or what else decided it>
```

- If the user's word for it disagrees with the prompt, say so ("You called this an SOP, but the prompt asks for a motivation letter"). If the user then states which they want, follow the user.
- When reviewing, the prompt picks the path, not the draft's title or content. A draft of the wrong kind is the **first finding**. Name both kinds in that finding ("This is a letter of motivation, not an SOP") before listing what is missing; calling it incomplete is not enough.

**AI-use notice.** Some calls ban or restrict AI-written application text. When you read a call or programme page, look for such a rule, including on its application FAQ. If there is one, print one line with the rule in its own words, the consequence it states, and the link:

```
AI rule: "<the call's words>" (<consequence, if stated>) <URL>
```

It is a notice, not a gate: print it, then carry on with whatever the user asked, including drafting and rewriting. The risk is theirs to take. If no rule was found, add no line and do not claim AI use is allowed.

Then read the matching file and follow it: `references/sop-path.md` or `references/lom-path.md`.

### 1. Extract the application context

Identify:

- target program and degree
- field or research area
- faculty or labs of interest, if any
- prior study, work, and research experience
- technical preparation
- long-term goal or research direction
- constraints: word limit, prompt, deadline, country/program norms

If the prompt or word limit is still missing after step 0, ask for it or make assumptions explicit.

**The prompt defines the document — its name does not.** `references/statement-conventions-by-system.md` covers what genuinely varies: whether the application targets a **named project or position** (much of Europe, MSCA/EURAXESS, UK studentships, Australian projects — argue fit to *that* project) or a **department or cohort** (typical US admissions — argue direction and fit to several possible advisors); whether a separate research proposal carries the research content; and the extra scored dimension that mission-driven scholarships attach to post-degree plans.

That file flags its own register claims — how personal or narrative a statement should be — as **weakly sourced**. Do not assert them as national rules. Read the prompt's own verbs and answer the question actually asked.

Three rules from that file are hard, and apply to every draft and every critique:

- **Never praise a country to show fit.** "I admire Germany's precision," "Singapore is renowned for excellence" — these give a reader no evidence of applicant–programme fit and signal that the applicant researched the country instead of the lab. Test: if a sentence would survive being moved to an application in a different country, it is doing no work.
- **Facts fixed; weights vary.** Adapting across targets changes which evidence is salient, its order, depth, and which published criterion it is framed against. It never changes what the applicant did, never adds a claim, and never drops an inconvenient one. Seven targets do not mean seven identities.
- **Never force-fit a declared theme.** Where the programme states a theme, specialisation, or track ("digital and green transition", a mission-scoped school, a topic-restricted call), relevance to it is a published criterion the statement must answer — but only with a bridge naming specific work the applicant actually did and the specific part of the theme it serves. Same swap test: if the sentence survives substituting a different specialisation, it proves nothing. Where no honest bridge exists, tell the user this is the wrong programme instead of wording around it; screen with `apply-program-fit-mapper` first.

**Identify the scheme's genre before drafting** — it decides what must dominate the document, and two schemes from the same national agency routinely differ. The reference file names seven (academic-excellence, development/change, leadership/influence, industry/professional, research-cooperation, consortium/mobility, diplomatic/bilateral) and carries the extraction method: identify the application regime, identify the funding regime, extract the published criteria, reweight existing evidence against them, note the hard constraints. Watch for **two selectors** on one application — a host institution or national sending partner may screen and nominate before the funder reads anything.

A country only enters the reasoning where it produces a **documented institutional mechanism** (France's supervisor-and-laboratory doctoral structure, Australia Awards' development mandate, HKPFS's published four-part rubric). A true geopolitical fact does not by itself license an emphasis — that requires the full chain *geopolitical objective → programme objective → published selection criterion*.

When the essay is (or contains) a forward-looking **research plan** or a fellowship
proposal, `references/proposal-and-research-plan-craft.md` covers proposal-specific
craft: the research-statement-vs-plan distinction, the hourglass structure, the four
highest-leverage parts (title / abstract / opening / conclusion), word-level
discipline (kill "unique"/"I believe", avoid negativity bias), and the resubmission
mindset. Grounded in Knapen et al. (2025), arXiv:2504.01645.

### 2. Build the narrative

Use the questions and structure in the path file chosen in step 0. Prefer concrete details over broad passion claims.

### 3. Evaluate fit and specificity

**Check the declared theme first — before faculty fit.** Run this on every draft review and every plan, not only when the user raises it.

Where the target declares a theme, specialisation, track, or topic scope, relevance to it is a published criterion, and a statement that never answers it fails on the committee's own terms no matter how strong the research record behind it is. **Academic strength does not compensate for an unanswered declared theme.**

Get the theme from the live source. If the target is not one you already have text for in this conversation, **search the web for the programme's or call's official page** — including the specific track or pathway page where the programme has several — and read the declared scope in the programme's own words. Never infer the theme from the programme's name. If the page cannot be found or the cycle's call is unpublished, say so and ask the user for the link rather than reviewing against a guessed theme.

Then judge the draft:

- Does the statement name the theme's actual content, or only its slogan?
- Is the bridge built from **specific work the applicant did**, serving a **specific part** of the theme?
- Swap test: substitute a different specialisation into the bridging sentence. If it still reads fine, it proves nothing — mark it as filler and rewrite it or cut it.
- For multi-pathway programmes, does the draft fit the **chosen pathway**, not just the umbrella? Fitting the umbrella while fitting no pathway is a common disqualifier.
- Where no honest bridge exists, say plainly that this is the wrong programme instead of wording around it, and route to `apply-program-fit-mapper`.

Where the target declares no theme, record `no declared theme — N/A` with the page checked, so the reader can see the check was run.

**Check the "why this programme" material next.** A fit paragraph that only echoes the programme's own brochure is evidence of nothing.

- **Brochure-echo anti-pattern.** Never repeat a programme's selling points back to it ("your world-class faculty", "your unique interdisciplinary environment", "your strong industry links"). The committee wrote that copy. Same swap test as above: if the sentence survives moving to a competing programme, cut it.
- **Build from verified differentiators and outcomes.** Use a programme profile from `apply-program-theme-extractor` (pass C) where one exists; otherwise search the web for the programme's learning outcomes, graduate profile, and what it offers, recording URL and access date. Extract that profile **first and applicant-free** — its content must be unchanged for a different applicant, so do not let the applicant's goal, draft, or background decide what is read, kept, or phrased — and only then relate it to the applicant. Use only differentiators backed by a page — a named partner, a mobility structure, a compulsory component, a facility — and never an unbacked claim.
- **Tie each one to a need the applicant has.** "Your compulsory semester at [partner] gives me [specific capability my next question needs]" does work; naming the differentiator alone does not.
- **Match "what after" to the intended graduate.** Where the programme declares whom it aims to produce, the post-degree plan should be legible against that profile — without changing the applicant's real goal. Facts fixed, weights vary: where the goal and the profile genuinely diverge, flag it and route to `apply-program-fit-mapper` rather than rewording the goal.

Then run the fit checks in the path file.

### 4. Revise for admissions readers

Improve the transitions (show progression between experiences), the contribution clarity (what the applicant personally did), and the fit paragraph (programme-specific and evidence-based). The path file covers the opening, the forward-looking part, and the close.

**Do not assume how much the statement counts.** Programmes rarely publish a weight for it, and those that score it do so very differently. State a weight or score scale only when the target's own page gives one.

**When reviewing a draft, check its main claims against its own evidence** ("I am prepared for this research", "this programme is the next step"). Mark each supported, only asserted, or missing, and give the smallest fix under weaknesses. If a main claim is weak and the `argument-audit` skill is available, offer to go through that claim with it. Start it only if the user says yes, since it questions one step at a time.

Avoid inflated language, generic praise, and unsupported claims of passion. One
specific source of inflated language deserves naming: **vocabulary drilled for IELTS
or GRE must not migrate into a statement.** A language test scores lexical range; an
admissions committee does not, and *significant / crucial / myriad / delve into /
underscore / testament to* spend budget a concrete detail could have used.

`references/prose-craft.md` carries the sentence- and paragraph-level craft: the
chained-cycle skeleton (one motivation carried through project → result → unresolved
gap, at rising stakes, so the essay reads as one argument rather than a list),
scene-before-claim narration, the test-register anti-pattern above in full, emotional
register, and readability devices. Those are craft heuristics, not a scoring rubric —
apply them as hypotheses about a draft, not as rules a committee enforces.

## Output formats

Start with the step 0 lines, then use the path file's review or plan template. Every review and plan includes the section below.

- **LOM + SOP content:** one document in the prompt's order, using the LOM template plus the SOP template's research sections.
- **Other:** the prompt's questions as headings, plus this section.
- **Any path:** if the call asks for an actual letter, add the salutation, the addressee it names, and a signature.


```markdown
## Declared-theme fit
<!-- Theme in the programme's own words + source page and date checked, or "no declared theme — N/A".
     Verdict: core / adjacent, bridged / stretch / outside scope.
     Review: quote the draft's bridging sentence and state whether it survives the swap test.
     Plan: state the bridge the draft must earn. -->
```
