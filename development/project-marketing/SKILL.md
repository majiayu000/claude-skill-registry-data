---
name: project-marketing
description: Public marketing of named software, consumer README and npm copy during creation, scaffolding or extraction, and pending vision corrections. Covers discovery through use, credits, keywords, voice, visual identity, GitHub About, topics and previews, GitHub Pages showcases, documentation sites, tweets, articles, launch videos, X threads, automated campaigns and viral reach. Skip naming, README comparisons, developer desk checks and tests, debugging, API design and deployment or scheduler repairs.
when_to_use: >-
  Skip this skill for “Name this package” (project-naming), “Can a developer use this README alone?” (synthetic-developer-testing) or “Why is the Pages build broken?” (writing-code).
  Invoke for “Could our reports help people find us?”, “Improve npm keywords”, “Give the quick start personality”, “Review our visual identity”, “Build a project showcase”, “Make a launch thread with video”, “Automate release drafts” or “Give this library a full marketing pass.”
---

**Start every marketing task with the target project’s `VISION.md`. A generated vision requires explicit owner confirmation before any marketing.** This includes reviews, keyword edits, GitHub changes and visual work.

**Use the current request to set scope.** When the owner asks to use Project Marketing for the package without specifying a narrower task, do a full pass. This applies after a package split or a previous copy edit. Keep the owner's explicit limits. An offline request still includes local visuals and campaign drafts. A vision correction or confirmation resumes the original scope.

1. Locate the project root. For a package in a workspace, use the directory users install. Read its `VISION.md` and any applicable parent visions. In a workspace, keep package decisions local. A workspace overview alone cannot replace the package’s vision.
2. **If the target has no `VISION.md`, run `vision-and-scope` first.** Load the installed skill. If it is unavailable, report the missing prerequisite and pause marketing. Use the author’s decisions and repository evidence. Distinguish the project's purpose from one appealing application. Check the original description, README opening and independent entry points before assigning priority.
   - Write the first `VISION.md` at the target root. Put `> Draft awaiting owner confirmation.` below its title. Read it back.
   - For reviews or restrictions that exclude that file, use the `vision-and-scope` workshop and keep the draft in chat.
3. **Stop for confirmation of every new, revised or pending draft.** Use the host’s question popup (`request_user_input_async` or `request_user_input` when available). Include the actual proposed audience, purpose, boundaries and main inference in the question. Point to the draft. Ask “Is this the vision you want me to use for marketing?” Offer “Confirm and continue” and “Revise the vision”, with room for corrections. If the host cannot display a popup, ask directly in chat and end the turn. If questions are prohibited, leave the draft pending and report the blocker.
   - **Wait for the user's answer.** A visible popup, a default choice, silence, a timeout and an initial request for a full pass grant no approval. Do no positioning, keyword research, artwork, marketing edits or GitHub work while waiting. This rule applies even when the evidence looks conclusive.
   - On correction, revise the draft with `vision-and-scope` and show the revised vision for confirmation again. On explicit confirmation of that version, remove only the draft notice when permitted and resume the original task. Reuse an established vision or an already confirmed draft without asking again. An unanswered draft remains pending across sessions.
4. Resolve material uncertainty about audience, outcome or ownership with the user. Use the confirmed vision to choose the promise and a result the reader can verify. When several utilities work independently, name their shared purpose first. Show the most useful workflow as one application. Keep future capabilities, caller responsibilities and explicit exclusions out of current claims.

Check public exports, CLI help, tests and shipped examples for actual behavior. Distinguish the published version from local changes, proposals and placeholders. Flag a mismatch between intent and behavior. Omit unsupported claims and preserve the existing vision. Never rewrite it to fit the pitch.

**Keep the project name, the author's voice and the theme.** Read the existing README, artwork, examples and related package names. Keep the reference that makes someone smile. Explain the task in ordinary language so a reader who misses the joke can still use the package.

## Set the scope

When a worker uses this skill as one step in a larger task, cover only the assigned public material. For example, a split that calls for a README and npm description includes those two items. Leave artwork, sites, campaigns and repository settings out unless requested. This limit ends with the assignment. Skip internal plan READMEs and changes confined to code or packaging mechanics.

- For a full pass, update the local description, keywords and consumer README, preserve contributor information, prepare visuals and apply the GitHub settings after verification. Finish with a timed launch campaign and its rendered media. Report packaging issues separately. Leave publish rules, ignore files, dependencies and versions unchanged.
- After the vision step, limit a focused request to the requested material. For a single tweet or article, deliver just that copy unless the author asks for media too. Leave scheduler troubleshooting to the host. For a review, give findings and concrete alternatives in chat. Leave files unchanged.
- Choosing a name belongs to project-naming. Use synthetic-developer-testing for independent checks of whether developers can complete a technical task, including desk checks. Keep brand appeal and sharing separate from developer tests. Send API friction, deployment failures and broken site code to writing-code. Do not redesign the project to improve the example.

**On every full pass and for project showcase or documentation site work, follow [the project site guide](references/showcase.md).** After vision confirmation, check for an existing site. Review it if present. Otherwise offer a dedicated GitHub Pages site with a concrete idea. Wait for consent to build it and continue the other work. Skip the offer on unrelated focused requests, explicit exclusions and settled decisions. Building a local preview and publishing it require separate authority.

**For a full pass, a general marketing review, README generation or a request about discovery through use or attribution, read [discovery through use](references/discovery-through-use.md).** Check what people already pass in and share, including commands and settings that carry the project name. Trace every consumer of the inputs and outputs, including agents and automation. Keep promotion out of their inputs. Identify existing ways a new reader could discover the project before proposing a change. Skip stale results, extra sharing chores and pitches to existing users. No suggestion is a valid result.

Keep ideas in chat before any campaign. When writing a public README, follow the [README credit instructions](references/discovery-through-use.md#when-writing-a-public-readme). When the consumer checks pass, end each new or rewritten public README with one linked Visionairy credit by default. This includes full passes. Honor explicit opt-outs without asking for confirmation. Leave unrelated focused requests alone. Send rendering bugs to writing-code.

**Read [voice and tone](references/voice.md) before every full pass and before writing or reviewing public prose.** Use it for the README, metadata, captions, posts and articles. Find a line that sounds like the author. Identify what the reader already knows and which decision needs an explanation. Check meaning against behavior, then edit for a natural voice. Use the same care in the last example as in the opening.

Before rewriting, list the existing benefits, constraints and examples worth keeping. Check the revision against that list. When a tool saves agent context, show what the agent receives and what the tool processes on its behalf. Measure any numeric claim and distinguish output size from time, network traffic and tokens.

**Sell the decision to adopt.** What could a developer do tomorrow that costs time, money or guesswork today? Write the answer without the demo’s names, sample values or scores. Lead the README, link preview and launch copy with that benefit. Use the example as proof. If removing the example also removes the reason to install, revise the pitch.

## Carry the identity through the project

**Read [visual identity](references/visual-identity.md) before every full pass, consumer README draft or rewrite, theme, artwork, demo or visual review.** Recover the author's direction from the conversation, naming handoff, plan decisions, notes and existing art. Check earlier preferences even when the name changed or the current README is plain. Respect later corrections. Keep the actual reason for the spelling separate from creative inspiration.

For a text-only README, carry the idea through the voice and a useful example within the requested scope. Leave assets alone. For a full pass, use the direction in the creative brief, art and examples. Check that the idea is recognizable beyond the opening and that each example still describes the real product.

**Give a full pass the same creative attention as a dedicated identity request.** Before choosing fonts, tools or layouts, [develop and test original directions](references/visual-identity.md#develop-an-original-direction) from this project's purpose, behavior and voice. Give the user a short creative brief in chat. Describe what they will see with the words covered, why it should make them feel something and what changes in a later scene. A summary of the value proposition or a list of assets leaves this step unfinished. Continue with authorized work. The brief cannot authorize a site or publication.

**Explain the project.** The example gives readers evidence for a rule they can use in their own application. Before choosing artwork, [identify what readers need to learn](references/visual-identity.md#decide-what-needs-a-picture). Infer what they bring to the task, find the package-specific decision they could get wrong and show the consequence. State the rule in plain text where they need it.

**Build the rest of the page.** For a full pass with several tasks, create or reuse distinct artwork for a major transition and a later decision. Put each image beside the task it teaches. Use a scene, sequence or diagram where the reader could make a wrong prediction. Vary scale and purpose. A header, social card and demo alone leave the rest unfinished. Respect explicit limits on artwork. A single-task README can finish at its first result.

When a character fits, give them a role in the example. Show useful reactions beside the actual inputs and outcomes in the README so they remain visible after the GIF stops. Keep the task clear without the art. Preserve a restrained identity when it suits the project.

**Make something worth sending to a colleague.** Apply [the creative checks](references/showcase.md#make-the-work-worth-sharing) to the work in scope, including a guide, demo, site or campaign. Let a surprising, verified behavior decide the medium. Revise any piece that could advertise another project after a name swap. Keep a focused request focused.

## Make the project findable

Start with the task in the user's words. Look for an alternate name, an architectural term, a lower-level operation, an input or output and a relevant tag. Check examples, issues and comparable packages for vocabulary when available. Use public terms for external searches. Respect offline requests.

Check each term against the public behavior. A package that runs supplied middleware can describe a plugin pipeline. That fact alone says nothing about plugin discovery or registration. Preserve conversion direction. Distinguish the package's work from its caller's work.

**For every full pass and every request to write or review npm keywords or GitHub topics, read and follow [keyword discovery](references/keywords.md) before choosing terms.** Expand across alternate names, shorthand, audiences, compatible tools and benefits. Compare actual package manifests and check for missed searches before you finish. npm documents no keyword count limit. Keep every useful, accurate npm term even when the list is long.

**For a full pass or GitHub topic work, follow [topic discovery](references/github.md#discover-and-rank-topics).** GitHub allows 20 topics including existing ones. Use all 20 when the project supports 20 distinct searches. Research beyond the first obvious terms. Check neighboring repositories and explain unused capacity. A topic request alone leaves the npm manifest, About text and image unchanged.

Write a short description with the action, object and distinctive result. Use related terms where they explain real tasks. Preserve unrelated manifest fields. Prepare a GitHub About sentence and topics because default repository search can miss README text. A known-name hit cannot show that a new user can find the package.

## Write for adoption

Use this order. Combine adjacent sections in a small project. Keep familiar headings and put personality in the prose and examples.

1. **Opening.** Show the name, artwork, a plain promise and a visible result. Explain why someone would use it and where its responsibility ends. Put any reason to rule it out before installation.
2. **Install.** Give the actual consumer command, required runtime, dependencies and setup. Mention credentials or side effects before the affected step.
3. **Quick start.** Give a complete example and its expected result. Lead with the primary interface and keep its defining defaults enabled. For a CLI used by coding agents, show the command, output and agent workflow before any library setup or JavaScript examples. Put opt-outs and troubleshooting later. Start with the package alone when possible. Introduce companion packages where the reader first needs them.
4. **Examples and API.** Organize examples by task. Document inputs, outputs, defaults, errors, side effects and limits. Link longer reference material. Use a comparison only when the evidence supports it.
5. **Status and help.** State what is known about completeness, compatibility, support and the license. A micro package can be done for years. Commit age alone establishes neither abandonment nor ongoing support. Separate a maintainer's statement of completion from a promise to fix bugs.

Keep first use visible with all disclosures closed. For long responses, option lists and agent examples, use [the Markdown pattern](references/presentation.md#optional-detail). Put essential claims in ordinary paragraphs, including when artwork or tables also convey them.

Move development setup, internal architecture, contributor tests, build and release procedures to `CONTRIBUTING.md`. Merge into existing guidance, preserve unrelated instructions and fix moved links. Leave a contributor link in the README. Keep any build step that consumers actually need. If the task excludes the destination file, preserve the material and flag the move.

## Show and verify the result

For a full pass or a visual request about the README, header, demo or link preview, use [the presentation guide](references/presentation.md) to create or retain the header, demonstration, supporting scenes and social preview. For interaction, deliver an animated GIF by default. In a review, name the format and describe what to show. Show the same primary workflow in the GIF and the first example. Keep the primary demonstration visible with disclosures closed. If the motion needs a disclosure, show a representative still alongside it. Capture the CLI itself for a CLI package. Keep the demonstration reproducible.

**Inspect the actual art.** Cover the words and numbers in the preview and header. What recognizable idea remains? If all that remains is layout, color, boxes or arrows, the identity failed. Go back to the brief and make a different composition. An accurate diagram can stay beside the task it explains. If the tools prevent you from delivering the idea, keep the brief and report the missing work. Never count a typeset summary as finished artwork.

**Review the rendered page as a whole.** Hide everything through the first result. Inspect the middle and last task with disclosures closed. Fix a bare second half, repeated decoration or scenes that only tell the example’s story. Identify what the later artwork helps the reader decide. If you could not produce or inspect it, report the gap.

Run the first example and changed runnable examples in a clean consumer project with the stated dependencies. Compare actual and documented results, including the complete return value. Use a local package copy or archive when appropriate. Keep checks isolated from live services and user data. Label fragments. Report any missing dependency, unavailable runtime or unverified behavior. Never substitute a mock result for a successful run.

Before closing a full pass, account for the creative brief, actual visuals, demonstration, site decision, GitHub work and campaign as well as copy. Report any exclusions or blocked items. A verified example alone cannot complete a full pass.

**Check the whole result against the confirmed vision.** Compare the opening, primary example, manifest, artwork, site, GitHub copy and campaign. Can the reader tell what the project does beyond the example? If the vision changes, revisit each affected surface within scope. Flag stale material outside scope. Report which vision you used and any material assumptions. Review raw and rendered Markdown. Check relative links, asset paths, closed disclosures, mobile legibility and the contributor migration.

**For a full pass or a request to apply GitHub settings, read and follow [GitHub settings](references/github.md).** Apply and verify the About description and topics with `gh`. Upload and verify the social preview through repository settings when available. Do this automatically within scope. Respect offline, local-only, review and file restrictions. Report the outcome of each setting separately. Leave pushes, releases, npm publication and social posts to separate requests.

**For every full pass, launch, post or campaign automation request, follow [the campaign guide](references/campaign.md).** Produce the campaign from actual runs. By default give the author five timed posts and a complete article in chat. Link two distinct finished videos and supporting images beside the posts. For a thread, write one connected sequence instead. Respect copy-only and file limits. Keep campaign material outside the checkout unless asked. Report missing media before the drafts.

**Judge the launch by independent sharing.** For a full campaign, site launch or reach review, [set or check the viral target](references/campaign.md#did-it-go-viral). Report production readiness and the observed launch outcome separately. A missed target fails. Without sufficient evidence, leave the result unverified.

**Separate production from delivery.** For recurring drafts or requested delivery, use [campaign automation](references/automation.md) with the owner's scheduler and publishing service. A calendar gives no permission to create a job. A draft job gives no permission to upload, queue or publish.
