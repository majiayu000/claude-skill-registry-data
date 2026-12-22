---
name: spectrum-content-design
description: "Use when writing or reviewing interface content for a product that explicitly follows Adobe Spectrum 2, covering voice, tone by user moment, style mechanics, errors, onboarding, inclusive language, links, and alternative text."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Spectrum 2 Content Design

This skill turns the official Spectrum content-design pages read on 2026-12-18 into rules an agent can apply. It is a library summary, not an Adobe publication. Rules tied to a count, reading level, or specific word come from the cited page; review procedures marked `[Synthesis]` are this library's application of those rules.

## Scope and precedence

- Use this skill only for a product that has explicitly adopted Adobe Spectrum 2 and whose interface copy is being written or reviewed. It does not set the visual system; use `spectrum-design-foundations` and `spectrum-s2-composition` for that.
- This skill owns voice, tone, grammar choices, error and onboarding prose, inclusive wording, link text, and alternative text. `spectrum-component-guidance` owns which component carries a message and how its labels, help text, and error slots behave. Component APIs stay with the applicable implementation skill.
- Apply the user's product terminology and accepted scope first, then the current official Spectrum content pages, then this summary. An error's subject and recovery come from the product's real behavior; never invent a cause, promise, or next step to make copy sound friendly.
- Some official pages are incomplete or disagree. `writing-for-errors` still uses the older Rational, Human, and Focused voice words while the current `voice-framework` uses Clear, Genuine, Concise, and Upfront. Follow the current framework and retain the error page's specific writing rules; note the conflict if it affects a review decision. Do not present either list as a complete grammar reference.

## Voice and tone

- Keep the voice constant: **Clear** (plain and concrete), **Genuine** (honest and human), **Concise** (say what matters without filler), and **Upfront** (state what the user needs to know and what happens next). Voice is the same across the product; tone changes with the moment.
- Choose tone from the user's situation, not from the product's desire to sound cheerful:

| User moment | Tone | Application |
|---|---|---|
| Following routine instructions | Instructive | Direct steps and labels; do not add praise for ordinary actions. |
| Exploring something new | Inviting | Help the user start without over-explaining optional details. |
| Finishing a task | Affirming | Acknowledge the outcome briefly; do not interrupt with confetti copy. |
| Recovering after the product caused friction | Reassuring | Say what happened, take the right responsibility, and give the way forward. |
| Making a high-stakes or consequential decision | Supportive | Be factual and transparent about consequences, limits, and available choices. |

- Do not blame the user for an error the product could have prevented. Apologize in product copy only for significant disruption or possible data loss, not for every validation failure.
- Match the user's vocabulary. Introduce unfamiliar product jargon after a plain-language explanation, then use the product term consistently.

## Grammar and mechanics

- Prefer active voice and sentence case. Address the user as "you" and use the user's possessive "your". Use singular "they" when a person's pronouns are unknown; never guess gender from a name or appearance.
- Use the serial comma. Use a spaced em dash, en dashes for ranges, and hyphens in compounds. Avoid semicolons, exclamation marks, and emoji in interface copy unless a documented exception applies.
- End complete sentences with a period. Omit ending punctuation on short labels, button text, and fragments. Do not use all caps, punctuation, or capitalization for emphasis.
- Use an ellipsis only to show truncated text, progress, or that a control opens a larger view. Do not use three dots as punctuation decoration.
- Make bullet lists useful with at least two bullets. Use a numbered list for sequential steps. Keep list wording parallel and start each item with the same kind of word.
- Mark the minority state in a form consistently: use the documented symbol or "(required)" wording. Never mark optional fields with an asterisk.
- Write zero through nine as words and use digits for 10 and above; use digits for times, dates, versions, and ranges where the official number guidance calls for them. Use the percent sign and thousands separators rather than spelling them out. Write "am" and "pm" in lowercase. In compact expressions use uppercase K, M, and B with no periods, and keep the required space between the number and unit. Spell out units in full sentences, and write large round magnitudes as words (for example, "81 million" or "2.5 billion") rather than compact suffixes.
- Do not write "successfully" to describe a completed action; state the result. Do not use idioms, slang, or text-message abbreviations that translation or non-native readers may not understand.
- Verify these mechanics against the official grammar page and the product's style exceptions. A mechanical count is evidence of a rule check, not proof that the message is clear.

## Errors and recovery

- Prevent the error first, then help the product recover automatically where it can. Copy comes last: do not write a message that merely reports an avoidable technical condition.
- Put a message in the user's order of need: the **outcome** (what happened), an optional brief **cause**, and the **next step** or what the product will do next. Use the user's term for the thing, not the internal name of a field, table, or service.
- Describe the problem without accusation. A code or error identifier belongs only where it helps support or diagnosis, and comes after the useful explanation, not before it.
- A complete error message uses short, solution-oriented sentences and ends with a period, not an exclamation mark. State the requirement still needed after correction, not only that the input is invalid.
- Choose the message carrier by the official severity, complexity, and action-need match:

| Carrier | Severity | Complexity | User action needed |
|---|---|---|---|
| Toast | Low | Low | Low |
| Help text | Low | Low | High |
| Alert banner | Low | Low | High |
| Inline alert | Any | High | High |
| Alert dialog | High | High | High |

- This table is the official starting point for content placement. Actual component behavior, confirmation rules, and timing stay with `spectrum-component-guidance`; never use an alert dialog for a low-priority notification or a tooltip for the only copy of an error.

## Onboarding

- State the outcome, the steps or commitment, the expected duration, and what the user will have when finished. Let the user decide before starting a tour or tutorial; do not trap them in one.
- Teach one tool, technique, or target per tutorial. Keep guided tours and tutorials **under 10 steps**; split the material when it needs more.
- Use inviting terms such as tutorial, try, explore, and practice. Avoid school-like wording such as learning, course, training, or lesson unless the product itself is clearly an education product.
- Explain a term in plain language the first time, then introduce its name. Point at the real control or explain where to find it; do not make the learner hunt for an unlabeled icon.
- Coach marks, calls to action, checklists, and tutorials are different carriers. Select the format by the official fit guidance and the content skill's scope, not by visual preference.

## Readability and inclusive language

- Aim for a **sixth-grade reading level**. Prefer short sentences and common words; cut clauses that do not help the user decide or act. Reading formulas are screening aids, not proof of comprehension; read the copy with a representative user's context in mind.
- Keep body copy to **50 to 75 characters per line** where the layout controls it, left-aligned, with one column. Long lines, justification, and decorative spacing make scanning and reading harder.
- Refer to people as people, not "users", unless the context requires a technical or legal distinction. Use "Customers" when discussing payment or subscription relationships; otherwise prefer "people". Use "See all" rather than "View", "Show", or "Go to" for that action; name the destination when a specific target exists.
- Use the official inclusive word list and explanations. Avoid terms such as "blacklist", "whitelist", "master/slave", and "grandfather" when a neutral description is available. Check the current list rather than assuming this paragraph is exhaustive.
- Ask for pronouns where they matter. Let people self-describe or choose not to respond; never infer gender, race, disability, or other identity with AI from a name, photo, or behavior.
- Write about disability using the language the person or community prefers; do not present one form as the only respectful form. Prefer "a person who is blind" or "a blind person" according to the documented context. Avoid euphemisms and inspiration framing.
- Avoid "Clear" and "Reset" as action labels when they can remove work; name the actual action and make recovery possible. Do not rely on "click here", "above", "below", "left", or color alone to identify an element.

## Links, labels, and visuals

- Action labels should describe the outcome and start with a verb when the action is imperative. Use "Select" rather than "click" or "tap", because "select" is input-neutral. Use "turn on"/"turn off" for a switch-like setting, "open" for entering an app or view, "restart" for starting again, and "OK" for an acknowledgement button where the official word list calls for it. Do not use "launch" or "relaunch" for ordinary Web actions.
- Use "file name" and "file type" as two words. Reserve "generate" for generative features; say "update" for a free version change and "upgrade" for a paid or plan change. Write "generative AI" in full and "credits" after its first definition. The official in-product word list is incomplete; flag a contested term for product style review instead of inventing a rule.
- Link text must name the destination or result so it still makes sense read out of context in a list of links. Do not use "Learn more" or "Click here" when a specific name is possible. A quiet link is a visual treatment, not permission to make an essential action hard to find.
- Do not depend on color, shape, position, or an icon alone to carry meaning. Let icons and color reinforce a visible label, status text, or pattern.
- When explaining a picture, chart, or layout, describe the sequence or outcome rather than "above", "below", "left", or "right" alone. Those directions change with layout, reading direction, and assistive technology.
- Alternative text is required when an image adds information the nearby text does not. It may be omitted when the image is purely decorative or the adjacent text already delivers the same information. Do not begin with "image of"; for charts and diagrams, say "chart of" or "diagram of".
- An alternative text is short, additive, localizable, sentence case, and usually ends with a period. Describe what matters to the task, not every visual detail. For interface screenshots, describe the action and result in the order a screen reader user encounters them, not the mouse path.
- Do not write instructions such as "click the green button". Name the control and its outcome; color and position may change and are not dependable.

## Review checklist

- [Synthesis] Read each message in the user's probable moment: is the tone Inviting, Instructive, Affirming, Reassuring, or Supportive as appropriate without becoming theatrical?
- Check the mechanical rules that apply: sentence case, no emoji/exclamation/semicolon, serial comma, number style, required/optional marker, and approved terms.
- For an error, verify the outcome, optional cause, and next step are in that order, no blame is placed, any code is last, and any apology is limited to significant disruption or data loss.
- For onboarding, verify the commitment is stated up front, one objective is taught, and the tour or tutorial stays under 10 steps.
- Check the people words, pronouns, inclusive terms, and link text against the official lists; mark judgment calls as editorial review rather than WCAG failures.
- Check image alternatives: required only when informative, short and additive, no "image of" prefix, and correct for charts or UI steps.
- Record unresolved wording as a product-terminology question, not a rule invented from this summary.

## Related skills

- `spectrum-design-foundations`: Spectrum 2 visual hierarchy, color, typography, and states.
- `spectrum-s2-composition`: page structure, density, spacing, icons, illustrations, and brand assets.
- `spectrum-component-guidance`: component choice, placement of labels/help/errors, and message carriers.
- `react-spectrum-2` and `spectrum-web-components`: implementation specifics and library component names.
- `spectrum-visual-review`: the review procedure where content findings are recorded with other Spectrum evidence.
- `web-forms-and-recovery`, `web-accessibility-and-themes`: generic form recovery and accessibility acceptance; do not replace them with copy rules.

## Sources

Official sources consulted on 2026-12-18 (Asia/Shanghai):

- [Voice framework](https://spectrum.adobe.com/content/voice-framework)
- [Grammar and mechanics](https://spectrum.adobe.com/content/grammar-and-mechanics)
- [Writing for errors](https://spectrum.adobe.com/content/writing-for-errors)
- [Writing for onboarding](https://spectrum.adobe.com/content/writing-for-onboarding)
- [Writing for readability](https://spectrum.adobe.com/content/language-and-inclusivity/writing-for-readability)
- [Writing with visuals](https://spectrum.adobe.com/content/language-and-inclusivity/writing-with-visuals)
- [Writing about people](https://spectrum.adobe.com/content/language-and-inclusivity/writing-about-people)
- [Inclusive UX writing](https://spectrum.adobe.com/content/language-and-inclusivity/inclusive-ux-writing)
- [In-product word list](https://spectrum.adobe.com/content/in-product-word-list)

Some `foundations/content-design` pages are empty scaffolds in the captured snapshot. This skill does not treat an absent page as a rule. Recheck live pages before treating a word-list item or a documentation conflict as current.
