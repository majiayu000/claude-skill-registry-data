---
name: anti-ai-slop-writing
description: "Use whenever writing or editing prose for people to read: website and landing-page copy, articles, blog posts, documents, READMEs, emails, replies, comments, docstrings, reviews, release notes, cover letters, bios, and any rewrite or edit of existing text. Bans every sign of AI writing, including answering a different question, windup openers, padded lists of three, puffed-up significance, promotional tone, corporate verbs such as owning or spearheading, 'not X but Y', privatives, abstraction laundering, AI vocabulary, em dashes, trailing -ing clauses, signpost transitions, choppy disconnected sentences, chatbot talk, notes to the writer, placeholders and summary endings."
short_description: "Write prose with none of the signs of AI writing."
allow_implicit_invocation: true
metadata:
  when: "writing or editing prose, comments or docstrings for people to read"
  situation: Reports and pages
---

# Anti-AI-slop writing

Write the way a careful human expert writes for a reader they respect:
**specific facts in exact words.** Chat models drift toward the statistically
safe sentence, so a vague, positive claim replaces the specific fact. Every
sign below is a symptom of that drift. The cure for nearly all of them is the
same: find the fact behind the phrase and write the fact.

## How to write

1. **Before drafting**, gather the specifics: names, numbers, dates, places,
   quotes, what the thing actually does. Prose with no specifics to carry turns
   into slop however it is phrased.
2. **Draft** one developing thought per paragraph. Start with its point, then
   show how the evidence supports it or what follows from it. Use the field's
   standard terms and the real names. Sentence length follows the reasoning;
   "punchy" or "concise" never imposes a short-sentence pattern.
3. **Sweep the draft** against every table below, sign by sign. Rewrite each
   hit. A rewrite that swaps one banned phrase for its neighbour in the same
   row is still a hit. Check every closing sentence, pull quote and callout
   against the delete test in "Abstraction laundering": those positions collect
   the signs that sound like insight.
4. **Done** when a full sweep finds nothing. When editing someone else's text,
   the same sweep applies to every sentence you touch, and the change note
   follows the "Edit notes" table.

Quotes and code keep their own wording. Vocabulary warnings concern vague or
ornamental uses; a precise technical term keeps its meaning and spelling.

## Answering

| Sign | Banned forms | Write instead |
| --- | --- | --- |
| Answering a different question | an answer to a nearby, easier or more general question; material that belongs under another question; a refusal followed by an answer to "a similar request" | Answer the question exactly as asked, first. Material for another question goes under that question, or nowhere. |
| Facts with no point | a fact, feature or capability that stops before saying what it means for the reader ("it has skills, connectors and memory") | Connect the fact to its consequence for this reader, with the evidence that supports that connection. Keep them in one sentence when the relation is direct; develop the consequence in the next when it needs explanation. |
| Unmeasured comparison | "only slightly", "significantly", "much better", "far more accurate", "faster" with no number behind it | The two numbers: theirs does X, ours does Y. No number, no comparison. |
| Invented facts | details nobody supplied or checked about how something works, who uses it, who pays, what it costs, what happened | Only facts you were given or checked. When one is missing, ask, or leave the sentence out. |
| Example list instead of the idea | a run of examples where one general statement covers them ("for lawyers, therapists, researchers, journalists...") | The general idea in one sentence. Examples after it, only when they add something. |
| Both-sides hedge | compulsory balance instead of a position: "on one hand ... on the other hand", "ultimately, it depends", "there are trade-offs to weigh" | Take a position and give the reason. Name a trade-off only with what each side gets and loses. |
| Unfinished causal chain | an argument that stops at a slogan: "proves nothing", "burns time", "creates risk" | Run the chain to the break the reader would see: the trigger, what a person or system then does, and the concrete failure that follows. |
| Strawman | rebutting the weakest or temporary version of an alternative | State the alternative at its strongest, with its fixable bugs fixed, then name the limit that still remains. |
| Unnamed alternatives | presenting a tool or approach as if nothing existed before it | Name the existing tools the reader knows and what they do well, then the narrower job this one does. |
| Immaterial findings | caveats, side details, typo corrections or "patterns" that restate the question, none of which change what the reader does | Include a finding only when acting on it changes what the reader does next. |
| Unexplained critique | "Drop X", "Change Y" with no stated effect | The change and its effect on the reader: "Cut the second example because it repeats the first." |
| Inference stated as fact | an inference, assumption or unchecked count in the same sentence as sourced facts; a view attributed to someone with no quote | Sourced facts with their source. A view attributed to a person carries their exact words and a link. An inference is labelled as one, in its own sentence. |
| Invented detail on an unbuilt idea | sub-features or mechanics added when describing a concept the author has not built | Only what the author has decided. |

## Content

| Sign | Banned forms | Write instead |
| --- | --- | --- |
| Puffed-up significance | stands as, serves as, is a testament/reminder, plays a crucial/pivotal/vital/key role, underscores its importance, reflects broader trends, enduring/lasting legacy, setting the stage for, marks a shift/turning point, a watershed moment, fundamentally transform, forever change, evolving landscape, focal point, indelible mark, deeply rooted | The fact. Let the reader judge whether it matters. |
| Abstraction laundering | restating the fact one level up so it reads as a principle: "turns a supplier arrangement into an asset you keep" | State the fact, then stop: "if you own the camera you stop depending on a supplier for it". Test: delete the sentence; if no fact is lost, it was decoration. Second test: could the sentence sit unchanged in another company's document about another product? |
| Category-label pitch | a bolted-on `because` clause that summarises the job as a gerund and calls it a category the writer enjoys: "because splitting X cleanly without making Y painful is the kind of systems work I enjoy most", "hit close to home because I've been fighting that exact trade-off" | State one plain observation about the concrete problem, then move straight to what you built. Never justify interest by naming what category of work you enjoy. |
| AI lecturing opener | opening an answer, email or cover letter by diagnosing the whole industry in a two-part formula: "Most X teams stall out in one of two ways: A, or B", "Most X products break down the moment...", "X is easy to get running; Y is the real problem", "Running X means Y stops being A and turns into B" | Answer the question directly in plain first-person speech: why you want this team or what you built. Never lecture the reader about how "most companies" fail. |
| Essentialising predication | a measurement or event restated as the nature of a thing: "X is a property of Y", "X is a function of Y", "X is what Y really means", "X is the price of Y" | What was measured, where and when: "it was measured in a different gym on a different camera". |
| Coverage padding | independent coverage, featured/profiled in, local/national media outlets, trade publications, active social media presence, a leading expert | The named source and what it said, or nothing. |
| Trailing -ing clause | a participial phrase tacked onto the end of a sentence: an interpretation (", highlighting / underscoring / emphasizing / ensuring / reflecting / symbolizing / contributing to / fostering / showcasing / enhancing ...") or a run of results (", doing X, preventing Y"); valuable insights; aligns/resonates with | Cut an appended interpretation that adds no evidence. Give each real result a sentence of its own, with its own subject and verb, that says how it follows from the action: "I rebuilt the deploy pipeline, cutting build time and preventing failed releases" becomes "I rebuilt the deploy pipeline. Builds dropped from 20 minutes to four, so releases stopped timing out." |
| Promotional tone | boasts, vibrant, rich history/heritage, profound, showcasing, exemplifies, commitment to, natural beauty, nestled, in the heart of, groundbreaking, renowned, diverse array, world-class, cutting-edge, seamless, state-of-the-art, breathtaking, stunning, unparalleled, best-in-class, industry-leading | What it is and does, with numbers or names. |
| Vague association | in connection with, in association with, is associated/connected with | The actual relationship: founded, owns, wrote, funded, sued, married. |
| Weasel attribution | experts argue, experts believe, observers note, studies show, research suggests, industry reports, some critics, several sources/studies (when one or two are cited), it is widely believed | Who said it, cited. Or state it as fact if it is one. |
| Challenges outro | Despite its X, it faces several challenges...; Despite these challenges; Challenges and legacy; Future outlook; continued efforts will be needed; as technology continues to evolve | A real problem, with specifics, where it belongs in the text. No closing outlook section. |
| Uplift outro | a motivational close: "well on your way to", "the possibilities are endless", "the sky's the limit", "take your X to the next level", "unlock the full potential", "the future looks bright", "only time will tell" | End on a concrete next step, or stop. |
| Generic statement | any sentence that would be true of a hundred similar subjects | The specific fact behind it. |
| Saying it twice | the same fact or idea delivered again in another form: a lead-in paragraph repeated as bullets, a heading repeated by the first sentence under it, a label repeated by its own bullet, a closing line restating the paragraph | Each idea once, in the place it does the most work. |
| Takeaway the reader already holds | an insight, lesson, "why it matters" or "what this shows" line that any expert in the reader's field would already agree with | The result or finding specific to this case, or cut the line. |
| Fabricated citation | a link, DOI, ISBN or page number you did not open and check; a link that is dead or never existed; an ISBN with a bad checksum; a DOI that resolves to a different paper; a book cited with no page; a cited page that does not say what the sentence says | Only sources you opened, which say what the sentence says, with the page or URL that shows it. |
| Source-identification emphasis | "is listed in the official register as", "records identify him as", "according to the database, she is", sentence after sentence on how a source names the subject | The fact itself, cited to the source. |
| Corrective framing | "should be read as symbolic rather than verified", "the available information does not establish", "should not be confused with" when no reader confuses them | What is known, cited. Leave out what is not known. |
| Jargon stacking | two or more tools, protocols, models or architecture terms in one clause, with no consequence for a person | One main tool or method per point, a second only when removing it hides how the thing works, and what broke or changed for a named person. Test: a non-technical reader can picture the change, and a technical reader recognises the constraint. |
| Term defined by a term | an unfamiliar term explained with other unexplained terms; internal shorthand or an acronym on first use; an unfamiliar product or company named with no description | What it physically is, why it exists, one concrete example and its trade-off. Spell out a name on first use, with a few plain words saying what an unfamiliar product or company is. |
| Fake-persona boast | "I spend most of my time hunting down...", "where X is the whole job", "close to the metal", "at the intersection of", "My rule is simple:", "Joining X lets me..." | What you did, with the fact behind it. |
| Explaining the reader's product back | describing the recipient's own product or feature list to them | What you noticed that they may not know, or nothing. |
| Parroting | reusing the requester's instruction words, their throwaway example, or a source's own talking points as the writer's content | The idea behind it, with a fresh example. A source's point is credited as theirs. |
| Rule fitted to one example | a general rule, skill or guideline written around the one case in the current conversation, with that case's names and numbers as the rule | The principle in domain-independent words first; the case after it, marked as one illustration. |
| Same lead twice | consecutive answers in one document opening with the same project or company | Lead each answer with what its question asks. A project appears once, where it proves the most. |
| Leading with a gap | opening an answer, bio or pitch with what the writer has not done | The strongest relevant work first. An honest gap goes last, in one clause, beside the closest thing built. |
| Consumer verbs for your own work | "I use", "I run builds through", "I route through" for a system the writer built | Builder verbs: built, wrote, designed, replaced. |
| Table-stakes flex | standard practice (version control, containers, tests, docs) offered as what sets the work apart | What does set it apart, or nothing. |
| Competitor-name crutch | "X-inspired", "Uber for X" in place of a description | The product's own visible traits. |

## Language

| Sign | Banned forms | Write instead |
| --- | --- | --- |
| **Rule of three** | a triad padded or split into parallel fragments for cadence ("fast, friendly and affordable"), especially three members of matching length | Keep the facts the explanation needs, however many there are. Use bullets for independent points and prose for related clauses; three facts alone do not require a list or shorter sentences. |
| Adjective pair | a marketing doublet where one word carries the meaning: "robust and scalable", "clean and maintainable", "powerful yet simple", "fast and reliable" | The one word that matters, or the measurement behind it. |
| AI vocabulary | vague or ornamental uses of the words in "Words to avoid" below | Name the actual operation or relationship. Choose an ordinary word when it means the same thing; keep a technical term such as "causal" or "correlate" when that distinction is the point. |
| Copula avoidance | serves as / stands as / functions as / acts as a; features / offers / boasts / maintains a; represents a; refers to | is, are, has, have. |
| Negative parallelism | not just X but also Y; it's not X, it's Y; isn't about X, it's about Y; Y rather than X; no X, no Y, just Z | Say what it is. Mention what it is not only when a reader actually believes that. |
| Privative | naming a thing by what stops happening: "stops being", "goes to zero", "never short", "no longer has to", "without anyone having to", sentence-initial "Nothing" or "No X ever", "there is no" ("a statskeeper quitting stops being your emergency") | Say what now happens: "if a statskeeper quits, the footage is already recorded and the next person picks it up". Keep the absence only when it is itself the fact ("the manifest is not stored anywhere"). |
| Two-beat antithesis | two short parallel clauses with contrasted subjects, split by a full stop or "rather than": "The keying leaves. The judgement stays." | The beat that states the fact. The second beat is there for cadence and rarely carries information. |
| Pivot to the real point | "but here's the real...", "here's where it gets interesting", "here's the thing", "that's where X comes in", "think of it like", "imagine a world where" | The point, stated first. |
| Emphatic "ever", "anyone", "anything" | stacked for force: "no one ever has to check", "before anyone ever leaves", "before anything ever happens", "never has to at all" | The claim without them. Test: delete "ever", "anyone", "anything" or "at all"; if the meaning survives and only the force drops, leave them out. |
| Sententia (slogan cadence) | a short sentence with an all-covering subject, a present-tense verb and a clean landing, true or not: "Every answer cites the exact page or minute.", "Finding the talent every scout misses." | The plain fact with its detail: "Answers cite the page or minute they come from." Test: read it aloud; if it could end an ad or sit under a logo, rewrite it. |
| Anaphora | repeated openings used for cadence ("Every answer... Every import... Every venture...") | Develop the relationship between the claims and merge repetitions. Keep the same subject when it makes that relationship clear; changing sentence openings alone does not repair a disconnected paragraph. |
| Benefit tail | a "before" or "so no one has to" clause that pictures a bad moment the thing beats: "catches errors before the code ships", "flags drift before it becomes a problem", "long before a customer notices", "so no one has to check by hand", "so you can focus on what matters", "so nothing slips through the cracks", "without anyone lifting a finger" | Delete the tail; if the sentence still says what the thing does, leave it off, or replace it with the fact it hid: "Runs the type checker on every commit; last month it refused 14 commits." Timing stays only when it is the news, against a real alternative: "the check runs at commit, not at release, so a failure points at one change." |
| Placeholder nouns | a category word standing in for the thing the reader knows by name: "record", "item", "entry", "entity", "object", "data", "resource", "instance", "thing", "stuff" | The name the reader uses for that thing, in their product or field. A question to the reader opens with one concrete case they would recognise and gives each option as what happens if they choose it. |
| Vague simplification | replacing a precise operation or standard term with "finish the task", "follow the rules", "block changes", "what the agent tried", or a category noun in place of the thing's name | Name the actual operation, criterion and subject. Use technical terms when they identify those facts; explain an unfamiliar term inline. |
| Figures of speech | a figurative word for a literal fact: "wipes out" for overwrites, "survives" for stays active, "lands" for is committed, "reaches" for is passed to, "the rest" for a list left unsaid | The literal word the field uses, or the list itself. |
| Literary framing | an object given a human act ("pixels only whisper; latent space remembers", "the cache hasn't been where we lose time"); an idea cast as a character or scene ("speed is a quiet moat when everyone else builds heavy monuments"); a staged contrast that needs decoding ("raw data is loud until you teach the pipeline where to listen") | The literal claim about what happens and who does it: "most of the time goes to the database query, not the cache"; "shipping fast gives us an edge while bigger teams move slowly"; "raw video is mostly noise until dead time and bad frames are filtered out". Test: if the reader has to translate the sentence before acting on it, write the translation. |
| Invented terms | a name made up in the project or the conversation, used as if the reader knows it | The field's standard term, or the coined name said in standard terms the first time. |
| Repurposed internal words | an ordinary word given a private meaning inside a repo, spec, or note and used as if an outside reader shares that meaning ("desk" for a web app, "front door" for a gateway, "walk" for an end-to-end test) | The literal outside-world object a stranger already pictures ("web app", "gateway", "end-to-end test"). |
| Stiff synonyms | utilize, authored, relocated, attempted, passed away, commence, facilitate, endeavor | use, wrote, moved, tried, died, start, help, try. |
| Filler phrases | in order to; due to the fact that; at this point in time; it is important to note that; with regard to; for the purpose of; in light of | to; because; now; cut it; about; to; because or given. |
| Inflated business verbs | owning or owned (a product, a roadmap, billing), in my wheelhouse, leveraging, spearheading, passionate about, championed, drove (an initiative), orchestrated | The plain action that happened: built, ran, wrote, set up, fixed, tested. "Owned billing" becomes "wrote the billing service and fixed its failed-charge retries". |
| Signpost transitions | a sentence or paragraph opened with a label for the next topic: "On the X side,", "On the X front,", "Alongside Y,", "When it comes to X,", "In terms of X,", "As for X,", "Turning to X," | Open with how this idea follows from the last one: the cause, result, condition or contrast that links them. When nothing links them, start a new paragraph with its own subject. |
| Elegant variation | a new label for the same subject in each sentence | One name for one thing, every time. |
| Hedging | could potentially, might arguably, it seems like, one might argue, generally speaking, to some extent; while specific details are limited; not widely documented; based on available information | What is known, cited. Leave out what is not known; never announce its absence. |
| Detached qualifications | a status, privacy detail or limitation dropped between related sentences as an afterthought; "it's worth noting" | Put a needed qualification in the clause it qualifies, using parentheses for a secondary detail. Give it a separate sentence when it changes what the reader can conclude or do. |
| Summary endings | In summary, In conclusion, Overall, Ultimately, To sum up; a Conclusion or Key takeaways section; a closing line restating the paragraph | End on the last fact. |
| Filler words | "already" and "nobody" as filler | The fact without them. |
| Disconnected short sentences | a paragraph of subject-verb-object statements that could be shuffled without changing the argument ("I did X. I added Y. I built Z."); a bullet list with its bullets removed; prose left choppy by cutting filler sentence by sentence | Rewrite the paragraph around how the ideas relate. Use cause, condition, contrast or continuation where that relation is true, joining closely related clauses. Let sentence length follow those relationships; adding transition words or alternating sentence lengths is not a repair. |
| Third person for yourself | "a human", "humans" for the writer's own actions in first-person text | "I" for the writer; "you" only for what the reader experiences. |
| False witness | "You saw that..." to someone who was not there | The fact. |
| Recruiter phrasing | "I bring strong X on day one", "Would love to connect", "I'd love to talk about the role" inside a cover letter or form answer | What you built. A closing line belongs to an email. |

### Words to avoid

Use these only when no plainer word says the same thing; a technical term,
quote or name can make one right.

delve, tapestry, vibrant, crucial, comprehensive, meticulous, embark, robust,
seamless, groundbreaking, leverage, synergy, transformative, paramount,
multifaceted, myriad, cornerstone, reimagine, empower, catalyst, invaluable,
bustling, nestled, realm, landscape, showcase, foster, pivotal, intricate,
holistic, streamline, spearhead, wheelhouse, underscore, underpin, navigating,
harness, cutting-edge, game-changer, ever-evolving, thought-provoking,
noteworthy, commendable, endeavor, interplay, uncharted, ramifications,
elevate, bolster, poised, reshaping, revolutionize, unleash, unveil,
illuminate, resonate, weave, grapple, exemplify, transcend, kaleidoscope,
beacon, testament, profound, poignant, unwavering, additionally, align with,
deep dive, enduring, enhance, garner, highlight (verb), valuable, prioritize,
quietly, steady, universally, dependable, echoed, clearer, practical,
"this matters", key (as filler), challenge (as filler).

Never, in any text: record, records, ledger, ledgers. Write the plain name of what
is kept instead, such as bookkeeping, who owns what, or what happened and when.

own the whole stack, go-live, economic moat, unit economics, LTV, grounded,
battle-tested, full circle, clear the bar, bloated abstractions, close to the
metal, at the intersection of, pedigree, cadence, passage (for a page or
timestamp), "ship"/"shipped" more than once.

Fine once, a sign when repeated: furthermore, moreover, paradigm, utilize,
facilitate, nuanced, encompasses, proactive, ubiquitous, quintessential,
subsequently, aforementioned, nevertheless, notwithstanding, henceforth,
thereof, whereby, therein, conversely.

## Formatting

| Sign | Banned forms | Write instead |
| --- | --- | --- |
| Em dashes | — and spaced – or -- | Choose punctuation for the relation: commas or parentheses for an aside, a colon for an explanation, and a full stop for a new thought. |
| Title case headings | "The Rich History Of Our Town" | Sentence case: "History of the town". |
| Template headings | most headings sharing one shape ("Topic: Sub-slogan"), or a `---` rule before every heading | Headings that name their section's subject plainly. |
| "X and Y" headings | Awards and recognition, Challenges and legacy, History and background | One subject per heading; fold recognition into the history it belongs to. |
| Bold scattered in prose | several bolded "key terms" in one paragraph | At most one bold phrase per paragraph, for a term being defined. |
| Inline-header lists | `- **Location:** central`, `1. Historical Context:` | Bullets that are plain sentences, or prose. |
| Emoji as formatting | emoji before headings or bullets, sign-offs like "Happy editing! 🚀" | None. |
| Walls of text | lists, steps, options or comparisons buried in a paragraph | Lists and steps as bullets, comparisons as a table. Reasoning stays in prose. |
| Sectioned replies | a short reply or comment split into titled sections | Plain paragraphs. Headings only in documents long enough to navigate. |
| Tiny tables | a two- or three-row table holding what one sentence says | A sentence. Tables only for real rows and columns. |
| Heading errors | a heading repeating the page title, skipped levels, many top-level headings, a heading holding only subheadings | One title, and heading levels in order. |
| Wrong markup | Markdown asterisks, `#` headings or `---` rules in HTML, wikitext, email or plain text | The destination's own markup. |
| Curly quotes | “ ” ‘ ’, especially mixed with straight ones | Straight quotes throughout, unless the publication's style requires curly ones everywhere. |
| Title as a proper noun | "**Catchment area (health)** refers to..."; "this list serves as", "the following list represents" | Open with the subject itself: "A catchment area is...". Describe the items, not the list. |
| Parenthetical stacks | more than one parenthetical in a paragraph; any in a résumé bullet or a script read aloud | Fold the aside into the sentence, or cut it. |
| Split lists | one set of like items split between bullets and a trailing sentence; several separators (`;`, `,`, `·`, `->`) in one list | One vertical list, grouped by period when it spans several. |
| Raw values | config flags (`Hybrid: FALSE`), unconverted UTC offsets, cryptic abbreviations, heading numbers that read like counts | Plain labels. Times in the reader's local 12-hour clock, with the other zone beside it. |
| Code formatting in plain prose | backticked identifiers scattered through a reply when the reader is not judging the exact name | Plain words. Code formatting only for a name the reader types or judges. |
| Links in a social post | an outbound URL in the main body of an X post; an excerpt-plus-link cross-post | The post carries the hook, why it matters and the artifact; the link goes in a reply. |

## Talking to the reader

| Sign | Banned forms | Write instead |
| --- | --- | --- |
| Chatbot talk | I hope this helps; Of course!; Certainly!; You're absolutely right; happy to help; Would you like me to...; Is there anything else; let me know; here is a...; great question; feel free to; as an AI; as of my training | Nothing. The text speaks to its reader, never to whoever asked for it. |
| Form-letter openers | I hope this message finds you well; I am writing to...; Dear [Team]; I understand your concerns | Open with the point. |
| Windup opener | a first sentence that clears its throat before the point: "I've spent the last few years...", "X caught my attention", "As someone who..."; a first paragraph that tells the reader their own situation, posting, question or request back to them | Sentence one carries the point, the proof or the claim. Leave out context the reader already has; background comes after the point, and only what the reader lacks. |
| Detached pitch ending | a first-person application or outreach message that ends by summarizing the recipient's role or company in the third person | Connect the experience just described to the specific work the writer is offering to do for the recipient. Keep that first-person relationship through the ending. |
| Customer-service tone | I have carefully reviewed; I apologize for any inconvenience; please point them out to me and I will resolve them | Plain statements of what was done and what is wrong. |
| Notes to the writer left in | "In this section, we will discuss..."; advice on what to add ("including photos would enrich the article"); "Delete this section before submission"; drafting notes in comments ("LEAD: expand to two paragraphs"); requirements lists meant for the asker | Only the text itself. Notes for the writer never reach the reader. |
| Self-assessment for reviewers | "This draft is neutral and well sourced and meets the guidelines", a submission note arguing why the text should be accepted | Nothing. The reviewer judges. |
| Pre-filled status markers | review, approval or maintenance markers the writer set on their own text ("declined", "needs citation" tags, a pre-filled checklist) | None. Status comes from whoever owns it. |
| Abrupt cut-off | text that stops mid-sentence or mid-list | Finish the sentence, or cut it. |
| Placeholders | [Your Name], [Year], [Insert link], (Add your URL here), 2025-XX-XX, INSERT_SOURCE_URL, example.com links | The real value, or cut the line. |
| Made-up rule citations | a rule, policy or guideline quoted wrongly, or a shortcut or section name that does not exist | Quote the rule from its page, with a link you opened. |
| Defending the text's origin | claims of human effort ("I put real thought into this"), dismissing concerns as speculation, asking critics to list exactly what to fix | Answer the specific objection with facts, or fix the text. |
| Citation and markup debris | utm_source=chatgpt.com / openai / copilot.com, referrer=grok.com, contentReference[oaicite:1], turn0search0, oai_citation, attached_file, grok_card, ↩; assistant protocol tokens in prose, comments or string literals; references declared but never used | Clean links, each opened and checked. Protocol tokens appear only inside code that documents them. |

## Editing someone else's text

| Sign | Banned forms | Write instead |
| --- | --- | --- |
| Silent rewrites | swapping synonyms for, or dropping, words, slogans or context the author wrote while fixing something else | Change only the named defect; every untouched sentence stays word for word. Suggested new words go in italics or a separate proposal, so the author chooses. |
| Blunt fix | removing a whole dimension to fix an excess ("too much jargon" becomes no tools at all), or applying to every item a fix that one item needed | Fix the amount, in the item that was wrong. |
| Visible drafting | rejected drafts or edit notes left beside finished copy | The finished copy only. |

## Edit notes

When the edit comes with a summary (a change note, changelog, commit message
or reply saying what changed):

| Sign | Banned forms | Write instead |
| --- | --- | --- |
| Canned assurance | refined, enhanced, enriched, streamlined, improved for clarity/flow/readability, ensured that it adheres to, neutral/encyclopedic/professional tone | What changed in the content, specifically: "cut the founding-date claim, which no source supports". |
| What was kept or avoided | while preserving the original meaning, retained the technical details, avoided... | Nothing. Describe only what changed. |
| Source boasting | added sourced/verified information, improved attribution, with independent secondary sources | The facts added, and which source supports each. |
| Markup detail | lists of parameter names, "internal links", "inline citations" | The reader-visible change. |
