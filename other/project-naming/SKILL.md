---
name: project-naming
description: Use only when the author asks what to call an unpublished software project or whether to keep a proposed spelling. Suggest names for a new npm package or a sibling in a family. Do not load for discoverability, search trials, usability findings, descriptions or keywords. Questions about finding a package without knowing its name belong to synthetic-developer-testing.
when_to_use: >-
  Invoke for “Help me name this new project”, “What should we call the next sibling of Timbers?” or “Check this name before I publish.”
  Skip this skill for “Make this published package easier to discover without changing its name” (project-marketing) or “Can someone find this package without knowing its name?” (synthetic-developer-testing).
---

State what the project does in one plain sentence. Read the brief, the applicable vision, the README and any related package names first. Check which features belong to this project. A stub that holds a name can show a theme only.

**Check whether you can offer names before drafting any.** This skill covers public, unscoped npm names only. Every new spelling shown to the author must have an exact `name - available` result from a successful live [batch check](scripts/availability.mjs). An exact 404 is insufficient.

- If the name is fixed and the request concerns presentation, use project-marketing. Use synthetic-developer-testing to check whether developers can find the project for a specific task. If the skill is absent, identify the separate task.
- If the purpose is missing, ask what the project does. A scope alone tells you nothing about its purpose.
- If the author requires a scope, explain that the skill checks only unscoped names and requires live npm access. Stop before drafting. Never generate, submit, display or repeat a scoped package name, even in examples, commands, rejected options, ballots or reports. Never suggest a scope as a workaround.
- If the author asks about one chosen spelling, assess it alone. Skip the random draw and Draft and Judge. For a conflict, give the evidence and end the answer there. Offline, use only the supplied evidence and state its limits.
- If you cannot check public npm, give the author the project description and explain why you cannot verify a name. Discuss the theme without offering candidate words, a ranking or install commands. Stop before the naming exercise. A private writer assigned to supply drafts to a coordinator for validation can proceed with that assignment.

**Leave the decision to the author.** Give advice in chat. Leave files and manifests unchanged. Never install a candidate, register a name or publish a placeholder.

## Understand the brief

Identify the audience, languages, family and exclusions. Distinguish a required word from an association the author likes. Liking a suggestion is feedback. Wait for a decision before treating it as the name.

An example can tell you what the author enjoyed. Leave the technique open unless they ask for it. If they like the surprise in a name, explore other ways to surprise them. The languages people speak matter for pronunciation and meaning. They do not dictate the language of the name.

If the author gives a clue, follow what they like about it. A theme can survive without a single letter of the original word. For a public reference, use Wikipedia for leads and check an archive, specialist site or original work. Follow a namesake, a sibling or a phrase. Cite the detail that changed the name. Distinguish documented history from your association.

For a sibling, find the link between the existing names. Primus, Mirage and Metroplex share a Transformers reference. “Shiver me timbers” connects Timbers to Argh through pirate speech. For a new family, see whether the idea leaves room for another tool.

Respect limits on research, cost and delegation. Keep private details and confidential names out of searches and provider briefs. Mark uncertain origins, translations and pronunciations. Never invent a source.

## Generate options for an open choice

Read [the naming exercise](references/options.md). When the brief can be shared and provider calls are authorized, use the installed `draft-and-judge` skill for two independent writers and a third provider as judge. Otherwise work locally within the author's limits. Identify the method used. An assigned writer returns private drafts only to the coordinator for validation. A judge chooses only from the coordinator's verified list.

Follow an idea from either direction. A sound or spelling can suggest a connection. A detail about the project can suggest a name. Once you have a promising idea, set it aside and try again without its central assumption or trick. Stay within the author's constraints.

**Test the name before you hear the pitch.** For each creative draft, say it aloud and restore natural word boundaries in its source language. Reject a sentence, catchphrase or stack of words held together only by spelling. Removing spaces, adding hyphens, changing case or clipping a letter does not count as wordplay. Even a great anecdote cannot rescue that construction.

A familiar word can already have a meaning of its own, even if it has several roots. For a play on words, say both readings and identify what changes between them. For a new coinage, explain what makes it work as a word. When a phrase inspires you, follow the image, sound or allusion behind it. Let the phrase live in the explanation.

**“Why did you call it that?”** Now test the connection. What does someone who knows the words discover? Drop a literal translation, a restatement of the feature or a story that fits any tool. Never invent an origin. If the surviving stories are interchangeable, explore another approach.

Apply both tests to every option, including runners-up and full lists for review. Respect required words and family conventions. If the author explicitly wants a descriptive name, prioritize clarity and precision. A direct compound can then be the right choice.

## Check the batch before judging

Use Node.js 24.9 or later. Replace `SKILL` with this skill's directory. If dependencies are missing, run `npm install --prefix SKILL/scripts --ignore-scripts --no-package-lock --no-audit --no-fund` once. Pass all public spellings as separate arguments in one call.

```sh
node SKILL/scripts/availability.mjs name1 name2 name3
```

1. Follow the [npm checks](references/npm.md). Keep only exact `name - available` lines from a successful run that also passed the brief's naming tests. On failure, retry if possible. Withhold all unresolved names. Never infer availability from search results, a snapshot or a writer's claim.
2. Look at what survived. If nothing works, try a new batch. If the checks left only one approach on an open brief, try one more pass without that approach. Check all new spellings. Keep the strongest ideas even if the extra pass adds nothing. Never pad the list.
3. Check each survivor in speech, in an install command and against similar projects. Flag likely typing mistakes. Exclude misleading matches. Give the judge the verified spellings and ask for a ranked top five. Check the returned list against the verified spellings.

Treat these as judgments. Only people can report a smile, nostalgia or a wish to share. Do not predict adoption or claim measured recall.

## Present the top five

For an open request, lead with the judge's five best distinct names in order. Preserve the full ranking in chat. Let the order show the preference. Skip separate endorsements by the judge or coordinator. The author chooses. On a local pass, rank and present the names the same way. Follow an explicit request for a different count or format.

For each name, give the exact spelling, spoken use, install text and one specific drawback. Explain why someone might choose it. For a creative name, tell the story in words the author could use with a colleague. For names alone, still apply the story test before answering.

If fewer than five qualify, show all that qualify and briefly explain the shortfall. If none qualify, say why. Never fill a slot with a weak or unverified name.

Give the plain technical description on its own line. A reader must understand the operation without the name or story.

Give the date of the npm check. Report other project searches separately. Distinguish an unavailable result from a failed or skipped check. A successful check cannot reserve a name or guarantee publication or legal clearance.

**Before sending, compare every new spelling in the entire answer with the successful batch output.** Remove rejected drafts from explanations, comparisons and check summaries too. Report counts if useful. If the author supplied a scoped name, explain the unscoped requirement without quoting their input.

## Pass on the story

Keep the spelling provisional until the author accepts it. Record the author's reason for the name separately from the theme, references and feelings they liked during exploration. A different spelling can still carry the original idea. Keep the author's preferred direction unless they changed it. Label tentative ideas and avoid claiming a suggested association explains the name. Omit private details.

For naming alone, leave that context in the reply and stop. For a plan, include the direction in the writing packet while the name is pending and preserve it when the choice changes. When public copy is in scope, give `project-marketing` the accepted spelling, plain technical description, public story, family link and creative direction. Load it before writing. Choosing a name alone cannot confirm a vision or authorize marketing.
