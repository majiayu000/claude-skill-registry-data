---
name: app-copy
description: Write or edit the words people read in the Actuarial Notes app — page headings, card titles and bodies, buttons, tooltips, empty states, success and error messages (including the errors edge functions return), completion screens, the Upgrade page, the daily email, the AI connector's descriptions and announcements — so they are true to what the code does, use the app's own nouns, and sound like a person wrote them, not a model. Use whenever you add or change user-facing copy in quiz/src, supabase/functions or quiz/api (any string a reader sees), or when the user asks to rewrite, punch up, humanize, simplify or "make it sound less AI" for any screen, message or email. Not for vault content (concept pages are actuarial-concept-definitions, resource pages resource-pages, questions question-writer) and not for code comments or docs.
---

# App copy

The app is made by one person, for people studying for actuarial exams. Its words
should read like that person talking to a candidate across a desk: plain, specific,
a little dry, and never selling harder than the thing deserves.

The rules for every reader-facing word in the project are `docs/writing-style.md`.
Read it first; this skill adds what is particular to the app: the glossary of its
nouns, the shapes of its text, and **the decisions log at the end, which outranks
everything else**. When the maintainer accepts, rejects or rewrites a line, record
what they did and why, and follow it next time. The full review these rules came
from is `docs/ui-copy-review.md`.

`quiz/src/lib/copyGuard.test.ts` fails a build on the tells a machine can see
(inflated words, "No more X", praise, "Whether you're") and holds the count of
em-dash hinges in UI strings to a ceiling. When you remove hinges, lower its
`EM_DASH_CEILING`; never raise it.

## Before you write

1. **Draft it out loud, then find out what the thing actually does.** Write the one thing the
   reader needs first, so the code's conditions don't end up in the sentence. Then read the component, the lib module,
   the server function and the doc for the feature. Copy that promises more than
   the code does is the worst kind of copy here: the vault's rule is "nothing
   invented", and that goes for the app's own claims about itself. The review found
   about 25 such lines: a tooltip promising a "dated pack" nothing made, "Try it for
   a month" with no trial, a "Start today's session" link that started an
   unfiltered quiz. If a feature is half-built, don't write around the gap with
   vague words; say less, and tell the maintainer.
2. **Never hand-type a list of what the app covers.** Exam lists, feature lists and
   counts go stale (the review found four stale exam lists). Derive them from
   `examStatus`, `scripts/exam_catalog.json` or the constants, or leave them out.
3. **Titles name the feature; bodies say what it does for the reader.** A title
   is a label the reader can find again in the app: "Track Learning Progress",
   not "See what's sticking". A clever or situational title ("Know what to study
   today", "Make it yours") is vague, and vague reads as AI. Save the reader's
   situation for the body.
4. **Use the app's own nouns, from the glossary below.** A reader learns these words
   from the app; copy that swaps in synonyms ("learning journey", "Custom Study
   Plan", "Shop" for the Store) makes them guess whether it is a second thing.
5. **Read how candidates say it.** For anything that explains or sells a feature,
   look for candidates' own words first: r/actuary through the Arctic Shift archive
   (`https://arctic-shift.photon-reddit.com/api/posts/search?subreddit=actuary&title=…`,
   a plain client User-Agent, a few seconds between calls), the reviews quoted in
   `data/storeReviews.ts`, readers' reports. Use their words where they are true of
   the app, and never quote a person on screen without their post's link.
6. **Ask whether the line applies to this reader.** A line a reader can't act on
   (a bonus a signed-out reader can't get, a study plan a free reader can't open) is
   removed for them, not reworded.

## How it should sound

Like the chosen wordings in `docs/writing-style.md`. Read that table before drafting, and read
your draft beside it before showing it.

## Glossary

One thing, one name. Use these exactly.

| Thing | Say | Not |
|---|---|---|
| The products tab | **Store** ("Search the Store") | Shop |
| The cosmetics page | **Gem Shop** | Store, shop |
| The screen that was the Dashboard | **Today** (the first of the four places, and its session card's title) | Home, Dashboard for the redesigned screen |
| The day's work on Today | the **session** ("today's session", "your daily session"); free for every account | Today's Study Plan (that is Pro's plan, which paces the session to the exam date) |
| The one exam every place opens on | the **exam in focus** in docs and code; on screen it is never named: the control shows the exam ("Exam P") and the sheet is **Your exams** | active exam, current exam, selected exam |
| Taking an exam on | **Add an exam** (the screen and the row), **Add Exam P** (the button for one exam); an exam on the list is **Added** | Track, Follow, Enrol, Start studying |
| The date question | **When is your exam?**, with **Another date** and **Not sure yet** | Target date, Sitting, Exam window (as the question) |
| Every exam, on Resources and the Store | **All exams**, beside the exam's own name on one switch | Everything, Any exam, All |
| The sheet's Edit actions | **Change date**, **Mark as passed**, **Remove** | Delete, Complete, Archive |
| How long a session is | **session length** (10, 25, 45 or 120 minutes) | session size, duration, time budget |
| The session's three steps | **Fix mistakes**, **Learn**, **Review**, in that order; finished, they read **Fixed**, **Learned**, **Reviewed** | Mistakes, New, Refresh, Revise |
| Locking an answer in | **Check** | Confirm Answer, Submit |
| Going on after an answer | **Next**; on the last question **Finish Quiz** or **Finish Practice Exam** | Continue, Done |
| Another question on a missed concept | **Try a similar one** | Retry, Try again, Similar question |
| Grading a written part | **Full**, **Partial**, **None**, each with the points it gives | Full credit, No credit |
| A written part's panels | **Your answer**, **Sample answer**, **Examiner's report** | Model answer, Solution, Examiners' report |
| The question screen's menu | **More**, holding **Flag question**, **Question info**, **Quiz settings**, **Previous question** | Options, Menu, Info, Back |
| Leaving a quiz | "**Leave this quiz?**" with **Keep going**, **Come back later**, **Finish quiz**, **Quit quiz** ("practice exam" in place of "quiz" for a Practice Exam) | Exit, Pause, Resume later, End quiz |
| The results' sections | **To fix**, **Levelled up**; the buttons **Fix these N** ("Fix this 1" for one) and **Back to Today** | Mistakes, Review mistakes, Try Again, New Quiz, Level ups |
| The coverage percentage | **Syllabus** on redesigned screens ("Syllabus 42%"): the share of the syllabus covered, 100% meaning every concept at Level 3 | ready, readiness, "NN% ready" on a redesigned screen |
| Starting a quiz from a concept or an objective | **Practice this** (a concept, with "152 questions" beside it on its page); **Practice General Probability** (an objective, by its name) | Start Quiz, Quiz this, Practice now |
| A concept's level, as a control | the level itself ("Level 2", "New"), which opens **Learning Progress** | Mastery, Progress |
| The menu beside a concept's level | **More** (Add to Flashcards, Listen, Fact Check) | Actions, Options |
| The concept after this one | **Next in General Probability** (the objective, by its name) | Up next, Continue |
| The place for projects, tools and workflows | **Apply** (the page at `/apply`; its three cards **Projects**, **Tools**, **Workflows**, in that order). The fourth of the four places | Practice (that is quizzes), Lab, Workbench |
| The Apply cards' counts | "1 in progress", "3 briefs"; "20 for Exam 5", "35 tools"; "2 saved" | active, ongoing, "20 tools for Exam 5", "0 for Exam 9" |
| A project's four steps | **Brief**, **Workspace**, **Report**, **Submit**; the page that leads into them is the attempt's **overview** (never a fifth step) | Stages, Phases, Dashboard, Summary |
| The overview's checklist | **Brief read**, **Code runs clean**, **Report**, **Appendices**, **Submission questions**; a row not done reads "Not yet", a failed run "Stopped with an error" | Pending, Incomplete, Failed, TODO |
| The overview's button | **Continue in Workspace** (the step, by its name); **Read the brief** on a new attempt | Resume, Next step, Go to Workspace |
| How an attempt is worked, as a tag | **Rehearsal**, **Practice**; **Window closed** once a rehearsal's deadline has passed | Timed, Untimed, Expired |
| Starting a project without Pro | **Upgrade to start** (on a brief's page); with Pro, **Start this project** | Unlock, Go Pro, Subscribe |
| A workflow's parts | **step**, "**Uses** Trend Fit" on a closed one, "**from** Trend Fit" under an input it fills, **Add a step**, **Delete step** | Board, card, node, connection, linked to; a step's number in a sentence |
| A workflow's marks | **Default** (still the tool's own number), **Missing** (needed and empty); the list of both is **Still to do**, under **Missing** and **Default numbers** | Example, Unset, Incomplete, Error, To do |
| The way from a tool to its concept | **Learn the method** (a row, with the reader's level square) | Read about the method as a link under a title, Docs, Theory |
| The Tools screen's tabs | the exam's own label ("Exam 5") and **All**, each with its count | My exam, Everything, Other |
| The exam page's two documents | **Official syllabus**; **Dates and fees** | Syllabus PDF, Info, About |
| The exam page's foot rows | **Readings**; the page's own titles (**Exam format**); **What you should know first**; **Fact Check** | Source Material, Prerequisite knowledge, Prerequisites |
| An exam's formulas to print | **Formula sheet**, with **All** / **Know** / **Don't know yet** and **Main formulas** / **All formulas**; its button is **Print or save as PDF** | Cheat sheet, Formulas list, Mastered, Export |
| An objective's weight | "23–30% of the exam", as the syllabus prints it | weight, weighting |
| Adding an exam from its page | **Add exam** | Track, Start, Enrol |
| The daily plan | **Today's Study Plan** as a title, tile or button; "today's study plan" mid-sentence. It is Pro's: it chooses what each day's session learns and reviews | Today's plan, Custom Study Plan, Study Plan |
| The daily podcast, when selling it | **Podcast** ("Listen to Your Study Plan as a Podcast"); in the app, the button reads **Listen to today's plan** | audio summary, episode feed |
| The day of the exam | **exam date** everywhere, the Upgrade page included ("Pace your study plan to your exam date") | exam day, sitting |
| Pro's offer on Today | **Pace my plan to Jan 14** (the reader's own exam date) | Unlock your plan, Go Pro |
| The whole-paper mode | **Practice Exam** (`PRACTICE_EXAM_LABEL`); its button is **Start Practice Exam** | Practice exam, Exam, mock exam |
| A past paper's list of questions | **Browse questions** (the button); the list is titled **Spring 2015 questions** | View questions, See all, Preview |
| An exam's released sittings | **Past papers** (`examSourceLabel`); **Sample questions** for an exam with none released | Past Papers, By Source, Mix |
| The quiz tab's page | **Practice** (the third of the four places) | Quiz, Quiz builder, Quiz setup |
| The place for the study guides | **Learn** (the second of the four places; it opens on the study guide of the exam in focus). **Study Guides** is the page above it that lists the reader's exams, Resources and the credentials | Wiki, Library, Study |
| The navigation | the **places**: Today, Learn, Practice, Apply, in that order, and **You** behind the profile button | Tabs, Menu, Sidebar, Dashboard |
| The quiz card's settings, as pills | the current value: **All topics** / "3 topics"; **All levels** / "Easy + Medium"; **Timed** / **Untimed**; **As you go** / **At the end** | Topics:, Difficulty:, Answers: |
| The setup popup | **Your quiz**, with **Topics**, **Difficulty** and its button "Start 12 questions" | Quiz settings, Configure |
| A paper's last result | **Last sat**, with "14 correct, 7 incorrect, 3 unanswered" | Score, Best, Result |
| A paper the bank doesn't hold | **Not added yet** | Unavailable, Coming soon |
| The flashcards' grid | **Deck** ("6 cards"); adding is **Add cards** | Gallery, Manage, Add flashcards |
| A flashcard's two grades | **Again**, **Got it** | Wrong, Know it |
| Search's tabs | **All**, **Concepts**, **Resources**, **Questions**; the rest of a kind is "6 more" | Everything, Show all, See more |
| Starting a quiz from search results | **Practice these 38**; "Practice the first 100" past the cap | Start quiz, Quiz these |
| A question's history, as a dot | "Answered correctly", "Answered incorrectly", "Not attempted" | Right, Wrong, New |
| Fact Check verdicts | **Fact checked** / **Not fact checked**; a problem is an **issue** | Verified, finding |
| Exam status | **Not started**, **In progress**, **Passed**; **In Development** ("Syllabus outline only. No practice questions yet."); **Beta** ("Questions and pages are still being added and checked.") | Completed, In Progress, Not Started |
| Ninety seconds of one-step calculations | **Sprints**; Start sprint, Go again, Sprint my slowest 3; **Formula** / **Keypad** switch what the foot shows; a right answer's popup says **Correct**; a **skill** is **automatic**; 90 seconds or No clock | Drills, speed round, mental math mode, fluent, mastered |
| Concept levels | **New**, **Level 1**, **Level 2**, **Level 3**, **Forgotten**; "levelled up" | L1, mastered, Decayed, Cleared |
| The coverage figure, everywhere including the Help guide's slide | **Syllabus** | Exam Readiness, Projected readiness, Study Guide |
| A credential's requirements | **track** | path |
| The profile screen | **You** (its rows: **League**, **Settings**, **Store**, **Help**) | Profile, Account, Me |
| The settings screen | **Settings**, in four groups: **Studying**, **App**, **Account**, **Your data** | Preferences, Options, Privacy (the group is Your data) |
| The XP to earn in a day | **Daily goal** ("60 / 100 XP") | Daily target, XP goal |
| The day's small tasks | **quests**; a finished one shows **Collect** | challenges, missions, tasks |
| The weekly table | the **league** ("Silver league", "Join the league", "Leave the league"); its lines read **Promoted** and **Relegated** | Leaderboard, Promotion zone, Demotion zone, demoted |
| The opt-in study email | **Daily email** | Reminders, Daily reminder email |
| The reader's avatar | **character** ("Change character") | avatar, mascot |
| Taking a reward | **Collect** | Claim, Unlock, bank |
| The date a plan aims at | **ready date** | target date |
| Accounts | **Create account**, **Sign in** | Sign up, Make an account, Sign In |
| The assistants | **Claude or ChatGPT** where the connector serves both; **Claude** only where only Claude | AI |
| An empty filter | "No resources match these filters." | No sources / the current filters |
| A syllabus change | **Added** | New in |
| Spelling | British: levelled, personalised. But **practice** with a *c*, noun and verb (decided 2026-11-15), and **analyze** with a *z* (decided 2026-11-29) | practise, analyse, leveled |

Inside a game (Quiz Battle, Concept Craft), keep the game's own nouns (card,
hand, steal) and the figures as the screen shows them (3, 2:00), and put an
in-world word's plain meaning beside it the first time it appears on a screen.

## Shapes

The shapes of a title, a body, a button, a tooltip, an error and the rest are in
`docs/writing-style.md`. Two more belong to the app:

- **Card title:** a verb and the most specific thing the reader gets: the payoff
  ("Analyze Where You're Losing Marks"), the real-world name ("Practice in the Pearson VUE
  Spreadsheet") or the format ("Listen to Your Study Plan as a Podcast"). A generic verb and
  a generic noun ("Read Your Analytics", "Open Questions in a Spreadsheet") is accurate but
  boring. Specific is not clever: "Make it yours" and "See what's sticking" are still out.
- **List items next to a price:** the titles of the cards below, word for word, so a
  feature has one name on the page and its facts are said once, on its card.

## Selling Pro

The Upgrade page, the Pro rows and tags, and the daily email's Pro lines. The rules above
still hold; these are added because persuading is a different job from explaining.

1. **Know where the reader came from** (Schwartz's stages of awareness). Nearly everyone
   on the Upgrade page tapped a Pro tag on one feature, so they know what they want: lead
   with it. A link to Upgrade from a feature says which (`upgradePath('analytics')`,
   `lib/upgradeBenefits.ts`), and that benefit is drawn first. A new Pro feature gets an
   id there and its link passes it.
2. **The headline is the offer, said specifically** (Ogilvy). It names what Pro does
   ("Pace your study plan to your exam date"), never how the reader will feel ("Know you're
   ready") and never "Upgrade" or "Pricing" alone. The subtitle says how, with the
   mechanism the reader can picture ("from the number of days remaining until your exam
   day").
2a. **Each card's title is its own small headline**: the payoff or the real-world thing,
   not the feature's menu label (see Shapes).
3. **Never list a free feature as a benefit.** Saying what is free is optional; the
   Upgrade page leaves it out (2026-11-29).
4. **A benefit is a fact the reader could check in the app**: a figure (7, 30 or 90 days;
   1,250 words; 0 to 10), a name, a thing on screen. If the sentence would be true of any
   study app, it isn't one.
5. **The price and its terms are stated plainly** beside the button: what it costs, how
   it's paid for, how to cancel. No discount language, no countdowns, no trial that
   doesn't exist.
6. **Short by the price, detail below.** The list beside the price is the cards' titles;
   each card says what the feature does in its own two sentences.
7. **Gratitude once, to someone who has paid.** "You're on Pro. Thank you." Never an
   appeal to support the maker.

## Workflow when the maintainer is reviewing

1. Draft the copy in place, in the code, and build it so the maintainer sees it
   on the real screen.
2. In your reply, put the old and new lines side by side for anything that
   changed, and flag every claim you weren't sure was true.
3. For every string you change, grep `quiz/src` tests and `quiz/e2e` for it and
   update them the same way.
4. When they push back, change the copy **and** add a line to the log below
   saying what they preferred, in their exact words. Don't just fix the one string; look for the same
   pattern elsewhere in what you wrote. If they
   reworded a line, add the pair to the examples in `docs/writing-style.md` too.

## Decisions log

Each entry: the date, the screen, what the maintainer said, and the rule it
implies. Newest first. An entry not yet reviewed by the maintainer says so; it
stands until they decide.

Rule numbers in entries before 2026-12-26 are those of an older, longer `docs/writing-style.md`.

By screen: **Everywhere** 2026-12-26, 2026-12-22 (scan) · **Analytics** 2026-12-24 · **Levels, before a quiz and results** 2026-12-22 · **Notifications** 2026-12-18 · **About** 2026-12-24, 2026-12-13 · **Today, exam outcome** 2026-12-13 · **Gem Shop** 2026-11-30 · **Upgrade page** 2026-11-29, 2026-11-23 (Today), 2026-11-08, 2026-10-31,
2026-10-24, 2026-10-23 · **Today** 2026-11-23, 2026-11-02 · **The session** 2026-11-23 ·
**Learn** 2026-11-23 · **Apply** 2026-11-23 · **You and Settings** 2026-11-23 ·
**Games** 2026-11-08 · **Everywhere** 2026-11-15, 2026-11-08.

- 2026-12-27 · Workflows, Phase 2 of the redesign · *Not yet reviewed.* The list: "Uses Age-to-Age
  Factors and Development to Ultimate", "21 figures to fill in", "2 steps need a value". An open
  step: "Origin and Latest from **Age-to-Age Factors**", **See the table**, "and 8 more rows",
  **Learn the method**, **Note** ("What this step is for."), **Delete step**. Past four changes, "You
  changed 8 of the values this step takes from others." **Still to do**, with "1 missing, 3 default
  numbers". The title's menu gains **Remove every step** ("Removed every step", with Undo). Add a
  step says "In this workflow already" (was "On the board already").
  → An input says **from** and the step's name; *linked* is off the screen.
- 2026-12-27 · Workflows, Phase 1 of the redesign · *Not yet reviewed.* The empty board: "Add data and
  calculations, one after another. A calculation that can use the result of the step before it fills
  that input in for you." A concept goes on a step: "Added Duration to Interest Converter", or, with
  no step yet, "Add a data or calculation step first". A table's step offers **Choose what it fills**.
  → *Link* for a value taken from another step; no *connection* on screen.
- 2026-12-26 · Workflows and Tools, Phase 0 of the redesign · *Not yet reviewed.* A value typed
  over a linked one: "You changed 2023’s CDF to 1.8000. Development to Ultimate has 1.6995." with
  **Change it back** ("Change them back" for several; past four, "You changed 5 linked values on
  this step."); a table with a row added or deleted: "You changed the rows of Origins, so it no
  longer follows Development to Ultimate." Removing: "Removed Chain Ladder" and "Removed the
  connection from Trend Fit to Trend Factor", each with **Undo**, which answers "Put back". Answer
  labels: **Total expense provision** (was "Total"), **Expected payment per loss** (was "Per
  loss"), **IBNR** on reported claims and **Unpaid claims** on paid (was the symbol alone), **MCT
  ratio** / **BAAT ratio**, and Age-to-Age Factors' answer is its first factor, "12 to 24 factor".
  → An answer's label says what the figure is, without the tool's title beside it.
- 2026-12-26 · Everywhere · The maintainer hadn't "quite nailed the directions to get natural
  sounding language", and picked blind between two wordings of six passages. The conversational one
  won all five times in the app, on About and in the announcements; the precise one won on a concept
  page (*Credibility*). The five replaced the old lines there. → `docs/writing-style.md` was rebuilt
  around the six pairs. In the app, say one thing as you'd say it aloud and leave the conditions out.
- 2026-12-24 · Analytics, the question that leads · "Why is lognormal what I need to focus
  on?" The card named a concept over the question's own words. Asked for a description of how
  the reader has done on it instead. A first draft gave the record, the span and the marks it
  cost: "too much! Just one simple sentence with one stat". Now "You missed 4 of your last 5
  answers." → A recommendation says why in one sentence with one figure of the reader's own.
- 2026-12-24 · About, all five pages · *Not yet reviewed.* Held to rules 14 to 17. Two lines were
  untrue: "In Development means a syllabus outline only, with no practice questions yet" (Exam 6U and
  the CIA's exams have questions) became "isn’t ready to study from… many of its pages and questions
  are missing or haven’t been checked", and "Reports go into the same record as the checks" (only the
  ones a reader publishes do) became "We’ll reply by email, and your report stays private unless you
  choose to publish it." The fact-check agent's page is now the five numbered steps its picture
  draws. → A page with a numbered picture uses the picture's steps and names.
- 2026-12-22 · Emails and every message to a reader · The maintainer: the title should be more like
  "Today's Exam 5 Study Plan is ready", with a small calendar showing the date, and "rather than the
  passive 'today has', speak more directly to the user", everywhere. "Exam 5 today: Pure Premium and
  2 more" lasted an hour. *The lines below are not yet reviewed one by one.* "You have 30 days until
  Exam P", "You have Pro until February 15, 2027" (was "Your Pro now runs to…"), "We replied to your
  report on Ratemaking", "You have 4 days to register for Exam FM", "You finished today's session",
  "You now earn points for every right answer". The full list is `docs/communications.md` §4.3. → The
  reader is the subject; what we did is "we"; a status line is a sentence said to them. Labels,
  buttons and errors stay as short as they are.
- 2026-12-22 · The whole app, a copy scan · The maintainer approved all 26 findings. Projects left the
  Upgrade page and the screen after paying, because only an approved account can open it; six
  stickers earned in closed features left the book; the December 18 announcement went, since its
  waiting times were dropped a day later; "Congratulations!" on a Pro extension became "Your Pro now
  runs to February 15, 2027." → Never sell, promise or set as a goal something the reader can't open
  yet. When a rule changes, take down the announcement of the old one.
- 2026-12-22 · Level popups, About's levels, before a quiz · The maintainer: the copy "feels
  awkward". *The rewrite is not yet reviewed.* "Why Ratemaking won't level up / A perfect score
  gives it enough points for Level 2, but a concept moves up one level a day at most. A right
  answer on it tomorrow or later takes it to Level 2." became "Ratemaking can reach Level 2
  tomorrow / You can only go up one level a day. Get a question on Ratemaking right tomorrow and
  you'll reach Level 2." The list's subtitle "Get every question right and each concept gains this
  much." became "What you'll earn if you get every question right." → Rules 14 to 17 and the info
  popup's shape in `docs/writing-style.md`: "you" as the subject, the answer in the title, one
  condition a sentence, read it aloud.
- 2026-12-22 · Before a quiz and results · "Too much subtext": the line under each concept ("Level 2
  tomorrow: one level a day") is gone, and an info button at the end of the row says why it didn't
  level up, with a link to **How levels work**. → Don't repeat a rule under every row; put the
  reason behind an info button.
- 2026-12-19 · Concept page and reader, More menu · *Not yet reviewed.* The setting that dims
  every block but the one being read is **Spotlight**, its value **On** / **Off** at the row's
  end, and its strengths **Gentle**, **Medium**, **Strong** (the maintainer's words), Gentle by
  default. Not "Focus reading": the reader's header already has **Focus mode**, a different thing.
- 2026-12-18 · Notifications · *Not yet reviewed.* The page and its rows are **Notifications**;
  an unread item is marked **New**, and its kind reads **App update** or **Pro** with how long ago
  within the week; Today's notice for a change reads its first paragraph and **Read more**, with
  "N more" when others are unread. The first announcement is titled "Levels now move only for what
  a question tests" and says the figures (5 questions; the next day, 3, 7 and 14 days; two misses at
  Level 2 or 3) and that levels so far are kept; its link is "Read how levels work". Reviewed
  against this page: "tagged" (a code word) became "on the question", "moves" became "counts toward
  the level of", "questions that count" names what they count toward, and the first paragraph
  stands alone, since Today shows only it. The Pro extension keeps its reworded title and lines,
  the email's words (its "Congratulations!" is the maintainer's to keep or cut); the list drops its
  "See it in Settings" link, which said the line above it again. → An announcement says what
  changed, what it means with the app's figures, and what stays the same, and its first paragraph
  is the whole change in brief.
- 2026-12-13 · Today, exam outcome · The maintainer asked for the pass to be celebrated: "Congratulations
  on passing Exam P!", with confetti and a popping party popper. → A passed exam is the one place an
  exclamation mark is allowed. Every other line of the notice keeps the plain rules.
- 2026-12-13 · About · The maintainer cut "no page is published 100% AI-written without a person
  reviewing it" (not every page is reviewed individually by a person), "An AI's reasoning can find a
  mistake, but it can't mark a page checked", the page's "study material, not professional advice"
  line and "The app has four places, in the order you study:". "Working through the exams … material
  they last studied years ago" became "studying for exams … a sourced reference for actuarial
  concepts". → Never claim a person reviews each page; say what the process does (sources cited,
  checks recorded, changes through a pull request). The agent that runs fact checks is "the
  fact-check agent" on screen, never VALIDATE or VERIFY.
- 2026-11-30 · Gem Shop, items · *Not yet reviewed.* The tab is **Items**, its shelves **Hats**,
  **Glasses** and **Necklaces**; an owned item worn reads "Take it off". Each item has one deadpan
  line, as a character does: Beanie "For the walk to the test centre in February.", Party Hat "For
  the day the results come out.", Green Eyeshade "What the office wore before spreadsheets.",
  Mortarboard "Four years of this, and then the exams start.", Top Hat "Formal enough for a
  reserving committee.", Crown "Heavy is the head that signs the opinion.", Round Glasses "For the
  fine print in the syllabus.", Reading Glasses "For peering at a loss triangle over the top.",
  Sunglasses "The pass list is out. Look relaxed.", Monocle "One eye on the data.", Bow Tie
  "Business casual, actuarial edition.", Exam Lanyard "Proof you were in the room.", Pearls
  "Classic, like a five-year average.", Gold Chain "Every link a development factor.", Gold Medal
  "Awarded to yourself, for 150 gems."
- 2026-11-30 · Gem Shop, awards and the new animals · *Not yet reviewed.* The awards' lines
  follow the rule below: "Exam P took the loss" / "You passed. It's developed to ultimate, with
  nothing left to emerge." (Ultimate Loss), "Every concept on the Exam P syllabus is at Level 3.
  The triangle is complete." (Fully Developed), and "Gems can't buy these. Each one is stamped for
  something you did." over the Awards section. The new animals' lines: Bear "Wake me for the
  spring sitting.", Penguin "I dress for the sitting I want.", Rabbit "I multiply. Mostly
  development factors.", Cat "I knock assumptions off the table to see if they hold.", Raccoon "I
  go through the data nobody else wants to touch.", Panda "Black and white, like every answer I
  give.", Dragon "I sit on a hoard and call it reserves.", Unicorn "I'm a 1-in-200-year event.
  Plan for me.", Phoenix "I failed once. Then I sat it again."
- 2026-11-30 · Gem Shop · The demo's sample banner, "Loss Ratio Fan", is not funny. *The
  rewrite below is not yet reviewed.* The characters' quotes were rewritten as dry jokes in
  each animal's voice, each landing on a real piece of the exam (Fox: "I don't guess. I
  estimate, with a confidence interval."; Owl: "I've read Friedland twice. On purpose."), the
  goal is "16 right answers away", a banner is collected ("Collect and wear", not "Claim"),
  the custom banner's limit is "letters and spaces" (on a page of animals, "characters" is
  the animals), and the plan bonus row is drawn only for Pro. → A joke in the app is one
  actuarial fact said deadpan, in the character's voice; a label with "Fan" or "Lover" in it
  is a placeholder, not a joke.
- 2026-11-29 · Upgrade page, fourth review · Headline is now "Pace your Exam 5 study
  plan to your exam date." (was "Pace your Exam 5 study to your exam date."). → What Pro
  paces is the plan; name the thing, not the activity.
  Subtitle is now "Pro spreads the syllabus across the 42 days you have left and sets what
  each day's session covers." (was "Pro plans your daily study session from the 42 days
  left until Exam 5."), so it no longer repeats "plan" and the exam's name from the
  headline. The plan card keeps "exam date" though the plan works back from the ready
  date: explaining the ready date would cost more than the difference. → On a selling
  page, the subtitle doesn't echo the headline's words, and a simpler near-truth (exam
  date) beats a term that needs its own explanation.
- 2026-11-29 · Upgrade page, after merging main · *Not yet reviewed.* The spreadsheet
  now opens for ALTAM and ASTAM in Excel, so "Practice in the Pearson VUE Spreadsheet"
  stopped being true of every exam it covers. Now "Practice in the Pearson VUE
  Spreadsheet or Excel". → A specific title must still be true of everything the card
  covers; widen it by naming both, not by going generic.
- 2026-11-29 · Upgrade page, third review · "Analyze" keeps its *z*. "Exam day" was
  tried and taken back: the page says "exam date" throughout, the subtitle included
  ("…until your exam date."). → One name for it everywhere: exam date. Analyze joins
  practice as a spelling exception to the British rule.
- 2026-11-29 · Upgrade page, second review · Took the titles proposed from the
  first review's rule: "Know What to Study Each Day" (was "Get Today's Study Plan"),
  "Study the Heaviest Topics First" (was "Choose a Study Strategy"), "See Your Grade on
  the CAS's 0 to 10 Scale" (was "See Your Estimated Grade"). Declined a line saying the
  daily session is free and the daily email's mention on the page. → The payoff title
  ("Know What to Study Each Day") is now allowed, reversing 2026-10-23's objection to
  "Know what to study today": what was vague there was a title standing in for an
  unnamed feature, and here the card's body names it. Selling Pro's rule 3 (say what
  is free) is not required on the Upgrade page.
- 2026-11-29 · Upgrade page, review · Accepted the rewrite below, with five changes.
  Subtitle: "Pro plans your daily study session from the number of days remaining until
  your exam day" (now "exam date", third review). "Read Your Analytics" and "Open Questions in a Spreadsheet" are too
  boring: "Analyze Where You're Losing Marks", "Practice in the Pearson VUE Spreadsheet".
  "Listen to Your Study Plan as a Podcast" is better, and its body was rewritten to say
  what the reader hears. "…against the pass marks published by the CAS." → A card title
  names the payoff or the real-world thing (Pearson VUE, Podcast, losing marks), not the
  feature's menu label. The subtitle gives the mechanism, in a picture the reader can
  hold (days remaining until the exam).
- 2026-11-29 · Upgrade page, and the rules themselves · Reviewed in the entry above. Rewritten
  from published guidance (`docs/writing-style.md`, Sources) and candidates' own words on
  r/actuary ("a daily plan counting down to the exam"; when they fell behind, a plan that
  "rebuilt the remaining days"; practice-exam scores posted with "what … the pass mark"
  might be). Headline "Pace your study to your exam date." replaced "Know you're ready
  before you sit." ("ready" was retired on 2026-11-23, and it was a feeling on the
  reader's behalf). The eight bullets beside the price, which restated the cards in other
  words, are now the cards' titles. The benefit the reader came from is drawn first
  (`?for=`). The spreadsheet card says "the CAS exams sat at Pearson VUE" (the SOA's are
  sat there too but have no spreadsheet), the Analytics card names the written-answer
  feedback on Exams 5 to 9, and the plan card says the plan is rebuilt every morning.
  The tells table and shapes were taken out of this skill; `docs/writing-style.md` is
  their one home. → See "Selling Pro".

- 2026-11-29 · Plans, Apply and Practice (roadmap A14, A15, X12) · Decided, not built. The plans
  will be named **Study** (today's Pro), **Workflows** and **Workflows for Teams**. The work
  product is **Workflows**; the record of a run is a **workpaper**. Apply's cards will be
  Workflows, Tools and Data Sources; Practice will open on Quiz, Flashcards and Projects. A
  reader who can't use Workflows yet sees it under the *In Development* tag, and the sign-up
  button says what it does: "Tell me when it's ready". → Keep writing **Pro** until the PR that
  sells the Workflows plan; that PR changes the glossary. The names considered and dropped were
  "Work" and "Workbench"; the tag is *In Development*, the one the exam rows use.

- 2026-11-29 · Projects, the briefs without Pro · Picked the brief cards: each brief leads
  with the question its memo asks, the exam's rules sit behind one "How PCPA works" row, and
  the foot's one button reads "Upgrade to Pro" (not "Get Pro"). Cut "Read any brief for free"
  from the intro. → On Projects the paywall is said once, by the button; the page doesn't
  explain what is free.

- 2026-11-23 · Redesign, You (`docs/redesign-spec.md` §7b, R3, R20) · Settings is one grouped
  screen with every value on its row and no quiz settings; Delete account is plain red text.
  Volume stays in Settings, so Sound opens a popup with the switch and the slider. A visitor
  keeps what the browser keeps (theme, sound, session length, the daily goal) and is asked to
  sign in for what an account holds. → A row shows its value, never a caption about it. Nothing
  about how a quiz is sat is written in Settings. A screen a visitor can use says "Sign in"
  once, beside what it would add.

- 2026-11-23 · Redesign, Apply (`docs/redesign-spec.md` §7c) · Four things settled before it was
  built. A card on Apply never disappears and never counts nothing: an exam with no tools reads
  the whole catalogue's count ("35 tools"), never "0 for Exam 9". Anyone can read a brief;
  starting one is the Pro action, and its button says what it does ("Upgrade to start"). A tool
  has one concept, the first its method names, and the level square, "Learn the method" and
  "Practice this" are all about it; with no questions "Practice this" is not drawn. A tool
  belongs to every exam whose syllabus names its concept, so "20 for Exam 5" counts what the
  exam covers, not what it introduces.
- 2026-11-23 · Redesign, Learn (`docs/redesign-spec.md` §7, §2.4) · A title is text, never a
  hidden menu. A concept ends in one filled button, "Practice this", on its page and in the
  reader; an opened objective ends in "Practice <objective>". The syllabus's sentences are
  shown as transcribed, with their concepts as pills under them. A pill opens the concept in
  the reader over the exam page; it does not leave the page. → No new control hangs off
  a title. A Practice button names what it practices and starts a quiz; it never says
  "Start Quiz". Never reword a syllabus sentence to fit a layout.

- 2026-11-23 · Redesign, the session (`docs/redesign-spec.md` §5.1) · The button that locks
  an answer in is "Check". It replaces "Confirm Answer". → One word for the screen's one
  filled button; "Confirm Answer" is written nowhere.
- 2026-11-23 · Redesign, a written part (`docs/redesign-spec.md` §5.2) · The grade buttons
  read "Full", "Partial" and "None", each with the points it gives under it. They replace
  "Full credit", "Partial" and "No credit". → The points say what the grade is worth, so the
  label doesn't repeat "credit".
- 2026-11-23 · Redesign, the session (`docs/redesign-spec.md` §5.2) · "Choose any answer to
  continue" is removed, with the shortcut it described. → A caption that explains a control
  goes when the control does; Next is the way on.
- 2026-11-23 · Redesign, the exam switcher (`docs/redesign-spec.md` §6, R7, R10, R11) · One
  exam is in focus everywhere; the sheet is "Your exams", adding is "Add an exam" and the date
  question is "When is your exam?". A visitor's exams are kept in the browser, and the only
  word about it is the "Sign in" button on Today. A date with nothing to come reads "No date".
  → No screen says "exam in focus", "active exam" or "track an exam"; an exam is added, has a
  date, is passed or is removed.
- 2026-11-23 · Redesign, Today (`docs/redesign-spec.md` R1, R5, R15, §4.4) · The daily
  session is free; Pro sells the plan paced to the exam date, Analytics and the daily
  podcast. The free-plan upsell on Today is "Pace my plan to Jan 14" (the reader's own exam
  date). The coverage percentage is labelled "Syllabus", because "ready" read as a forecast
  of passing. → Copy never says the daily session is Pro, and a redesigned screen never
  prints "ready" beside the percentage. The Upgrade page may say in one sentence what is
  free, so the reader can tell the session from the plan.

- 2026-11-15 · Everywhere · "Practice" with a c, noun and verb, in the app, the vault
  and the docs: it is the spelling most recognised in Canada. → practice, practiced,
  practicing. Never "practise". (The Store kit's saved step id keeps the old spelling;
  no reader sees it.)
- 2026-11-08 · Full UI copy review (`docs/ui-copy-review.md`) · Accepted the
  first batch of rewrites. On the guest save prompt, flagged "This quiz only
  lives in this browser" and "Make an account and it comes with you": "lives in"
  and "comes with you" are awkward, and "This quiz" is impersonal next to "Your
  quiz results". → Things don't act like people: say what is stored, where, and
  what the reader can do. The reader's things are theirs ("your results").
  Picked "Your results are only saved in this browser. Create an account to keep
  your scores, concept levels and streak, and see them on any device."
- 2026-11-08 · Plan-complete panel · The 2× gem bonus line for a reader who
  can't get it (signed out, no gems): show nothing. → A line that doesn't apply
  to the reader is removed, not reworded.
- 2026-11-08 · Projects tab · "Rehearse the PCPA project with R and Python in
  your browser." over a longer accurate version. → A subtitle is one short
  sentence; the screen below explains the rest.
- 2026-11-08 · Upgrade price card · Title "Get Pro", not "Try it for a month"
  (there is no trial) nor "$10 a month". → Titles name the action or feature.
- 2026-11-08 · Quiz Battle redesign, start screen · A pass changed "3 questions,
  each pairing a card from your hand with one of theirs. 2:00 each." to "Three
  questions, each on one of your topics and one of theirs. Two minutes a
  question." The maintainer put the original back: it was best. The rest of the
  pass stood (no taglines, no puns like "strong suits", no invented counts, no
  hint repeated on every card, the app's existing "No one's in the lobby right
  now"). → Inside a game, keep the game's own nouns (card, hand) and the figures
  as the screen shows them (3, 2:00). Plainer isn't better when it loses the
  game's words.

- 2026-11-02 · Dashboard "?" guide · The old slide was confusing (and its
  "Day 1 › 3 › 7 › 14 › 30" chain wasn't the app's schedule). Rewritten as five
  slides: How It Works, Concept Levels, Today's Study Plan, Exam Readiness,
  Projected Readiness. "Counts how far up the ladder the whole syllabus has
  got" was unclear; the maintainer picked "adds up your levels across the
  syllabus, weighted the way the exam weights it. 100% means every concept is at
  Level 3." Asked to merge the levels and decay slides into one. → Define a
  number by what 100% means. Explain a mechanism with the app's real figures
  (30/14/7 days, five a day, ⅓ ⅔ full), read from the code, and say each fact on
  one slide only.
- 2026-12-14 · Help guide ("Guide to Today") · Rewritten for Today: How It Works,
  Concept Levels, Today's Session, Today's Study Plan, Syllabus. Exam Readiness is
  now **Syllabus** (coverage, as Today's tile says it) and Projected Readiness is gone,
  since Today shows no projection. → Name a figure in the guide as its tile names it.

- 2026-10-31 · Upgrade page · Removed the "Track Learning Progress" card and
  bullet because levels are free now, and the "Fund New Exams and Questions" card
  (the proposal says it read as a donation appeal). Headline is now "Know you're
  ready before you sit." → A free feature never appears on the Upgrade page, and
  the page sells what Pro does, not what the money pays for.
- 2026-10-24 · Upgrade page · Cut "Actuarial Notes is made by one person."
  from the funding card. → Don't lead with who makes the app; say what the
  money pays for.
- 2026-10-23 · Upgrade page · Card titles were too vague ("See what's
  sticking"). Wanted: the feature, said precisely, Title Case, like "Track
  Learning Progress". → Titles are a verb plus the feature's in-app name.
- 2026-10-23 · Upgrade page · "A badge only Pro members can buy" is very AI.
  Better is naming the thing ("Associate and Fellowship Badges"). → Name the
  feature, never describe its eligibility in the title. (The card itself was
  dropped: the designation badges aren't Pro-only, and the one Pro-only badge
  shows nowhere yet. A benefit card needs a feature that's really gated.)
- 2026-10-23 · Upgrade page · First draft of this skill, written alongside the
  rewrite of the Upgrade page's copy. Nothing reviewed yet.
