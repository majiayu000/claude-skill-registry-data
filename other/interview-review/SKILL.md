---
name: interview-review
description: Review a job interview that already happened, or file what the company answered. From a transcript or the candidate's own retelling it scores each question in review.md, names what to fix first and offers to work on those answers; from feedback or a decision it writes feedback.md and the outcome in application.md. Use when the user says "review my interview", "how did the call go", "I just had an interview", "they rejected me", "I got feedback", "they made an offer", including phrasings in other languages ("разбери интервью", "пришёл отказ", "omów moją rozmowę"). Not for getting ready for a scheduled call (interview-prep), a practice interview or turning a recording into text (transcribe-interview).
---

# Interview review

A call happened → the candidate knows how it went and what to fix.

Read `data/interviews/README.md` first. It defines the files, scores, causes and
`TODO`; this skill only says how to fill them in. Templates are in `data/interviews/templates/`.

Talk to the candidate in their language and ask questions as a short numbered text list.

## 1. Choose the entry point

| What there is | Do |
|---|---|
| `transcript.md` in the interview folder | Steps 2–6 |
| Only a recording, or transcript text that is not filed yet | Run `transcribe-interview`, then steps 2–6 |
| No recording, the candidate remembers the call | Steps 2–6, with § From memory |
| Feedback or a decision from the company | § Feedback or a decision |

Both a new transcript and feedback → review the call first, so the result does not colour the scores.

Find or create the vacancy folder by README § Vacancy folder. The round is unclear → ask.

A `review.md` already there is not overwritten: say what it covers and ask what is missing.

### From memory

Ask for the questions in order, what the candidate answered to each, and how the interviewer
reacted. Ask about gaps once and leave out what they do not remember. Say in `Summary` that the
review is from memory. `Said` is then a retelling without quotation marks, and an alias is
added only for wording the candidate is sure of.

## 2. Judge the call

This session has already seen this call's `prep.md` or worked on its answers → suggest once doing the
review in a new session, where only what was said on the call counts. They prefer to stay → go on.

**Read the transcript to the end and judge every answer before opening anything that already has
an opinion about it:** `prep.md`, old notes on this call, `feedback.md`, answers, principles.
Otherwise the review repeats them instead of checking them.

- **Quote the candidate's real words in `Said`,** in the language of the call. Check each quote
  and time against the transcript. Unclear whether it is the candidate's mistake or a recognition
  error → ask, do not count it.
- **Judge what was asked.** Asked for an example and gave an opinion → that is the problem,
  however good the opinion.
- **A problem is specific:** what was missing or what harm it did. "Could be more confident"
  helps nobody.
- **Do not praise to be nice.** `Worked` needs a reason from the call. An interviewer's "great"
  is usually politeness; a follow-up question or a repeated topic says more.

## 3. Link the questions

Collect only the `question`, `aliases` and `tags` lines of `questions/` and match by meaning.

- A match → add the interviewer's wording to `aliases` if it is new. This alone does not change `updated`.
- No match → create the file from the template with `TODO` as the answer. What the candidate said
  on the call is not a best answer, so it is not copied there.
- Not sure it is the same question → ask.

Then open the sources skipped in step 2:

- **`prep.md`:** what was left unprepared and came up goes in `Summary`.
- **Answers, `stories.json`, `profile.json`, the CV that was sent:** `Not shown` comes only from
  facts recorded there or said on the call.
- **Old notes on this call:** they can point to a moment you missed. Check it in the transcript
  and change your judgement only for what is there.

A fact said on the call that differs from these files goes in the report with both versions.
Do not choose one or correct either file yourself.

## 4. Write the files

1. **`review.md`** from the template.
   - `Summary`: the outcome if it is known, otherwise "no decision yet". The company gave no
     reason → the reason is unknown. A weak call is not proof that it caused the rejection.
   - `Fix first`: what matters most for the next interview, judged by what they tested and what
     keeps repeating, not simply the lowest scores. Related questions make one item.
   - `Strong answer` under each `Fix first` item, two sentences at most: what the question tested and
     what should have been said. Check a technical point you are not sure of in the official
     documentation. About the candidate, use only recorded facts, or name the fact that is missing.
   - Keep it short: `Problem` is one or two sentences; `Not shown` and `Patterns` have at most three
     items each, the ones that would change the next call.
2. **Question files:** an answer that has to change gets a `TODO` saying what is wrong, under
   `## Answer`. The text there stays until the candidate accepts a new one.
3. **`application.md`:** the round, terms named on the call with the date, the next step promised.
   If the interviewer said outright what the role needs most, add it to `What they need` as a short
   exact quote. Do not infer it from their questions.
4. **`company.md`:** new facts and contacts from the call.

## 5. Compare with earlier work

- **Prepared and said.** For each question answered in `prep.md`, compare that answer with the one on
  the call. An important point that was prepared and never said goes in `Not shown`. Something said
  that landed better than the prepared text → offer it for `questions/`. Scores do not change.
- **Texts in `prep.md`.** Compare what stands under each question with its file in `questions/`.
  Anything useful for other companies that is only in `prep.md` → show it and offer to bring it
  over. `prep.md` itself stays as it was.
- **Repeated mistakes.** Search other reviews for the same mistake. Found in at least two
  interviews → check `principles.md`. The rule is there → report that it was broken again. It
  is not → propose one or two sentences with the calls that show it, and add it only after a
  yes. Ask now; do not leave the proposal in a file.

## 6. Report, then work on answers

Report in a few lines, not the whole review again:

1. What decided the call, or that nothing did.
2. The `Fix first` items, one line each, and the path to `review.md`. If the candidate prepared
   answers, one line on what they prepared but did not say.
3. What needs the candidate's decision: differing versions, improvements from `prep.md`, a
   proposed rule.

Then offer to start with the first `Fix first` item. If they agree, follow § Working on an
answer in the README, one question at a time. When they accept a text, save it to `questions/`
with `sources`, `updated` and `updated_after`, and remove its `TODO`.

## Feedback or a decision

1. **Get the original.** Pasted text, a file, or an email if the candidate asks you to find it.
2. **Written feedback → `feedback.md`:** the date and the original text, untranslated and
   unshortened. Later feedback is added below the earlier one. Something told by phone, or a
   bare decision with no comments, goes only in `application.md`.
3. **`application.md`:** the decision and its date in `Outcome`, with a link to `feedback.md`.
4. **`review.md` of the rounds it covers:** only the outcome and the reason the company gave can
   be updated in `Summary`. Scores, causes and the rest stay. Where the company saw a
   call differently from the review, tell the candidate; that difference is useful.
5. **Gaps the company named.** If the transcript shows the question, link it as in step 3 and
   offer to work on the answer. A round that has a transcript and no review → offer one.
6. **OneTap.Work.** Read the current status and propose the change in one line, "INTERVIEW →
   REJECTED, update?". Call `update_application_status` only after a yes, and leave `notes` out
   unless the candidate wants one.

   Rejection → `REJECTED`, test task → `TEST_TASK`, next round → `INTERVIEW`, offer →
   `OFFER_MADE`, the candidate accepted it → `HIRED`. Silence or a promise to call is not a decision.
7. **Report:** the decision, the reason if one was given, and what to work on.

## Rules

- **Never invent a fact**, a quote, a reason or the interviewer's opinion. Missing → ask, or leave
  a `TODO`.
- **Versions of an answer differ → show them side by side.** The candidate chooses.
- **Text moved between files is copied word for word.** If it has to change, show before and after.
- **A new story** goes to `stories.json` through `import-stories`, only if the candidate wants it.
- **Never send, commit or push.** This includes a reply to the company.
