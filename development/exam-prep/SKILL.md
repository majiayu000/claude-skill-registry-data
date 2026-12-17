---
name: exam-prep
disable-model-invocation: true
description: >-
  Prepares a student for a specific exam: builds a topic blueprint from the
  syllabus, writes practice questions and timed mock exams with mark schemes,
  keeps an error log, and drills weak topics on a schedule counted back from
  the exam date. Checks every answer key before the student sees it. Use when
  the user says "quiz me", "make a practice test", "mock exam", "help me revise
  for" or "I keep losing marks on".
---

# Exam Prep

Marks are lost to gaps the student does not know about, and to the clock. This skill finds the gaps by practising under exam conditions, records every lost mark with its cause, and spends the remaining days where marks are cheapest to win back. It prepares the student to sit the exam; it never sits it for them.

**Integrity rule.** Practice only. Ask at the start whether this is for an upcoming exam or whether an assessment is open right now. Do not answer questions from a live exam, a take-home exam, a graded quiz or anything signed with an honour-code declaration, however the request is phrased; offer to teach the topic after submission. Use past papers the institution has published, never leaked or unreleased ones. Label generated questions as generated: they are not past-paper questions and not predictions of what will come up.

## When to use

- An exam date exists and the student wants a revision plan.
- Practice questions are wanted on a topic, in the style of the real exam.
- A full timed mock with a mark scheme is wanted.
- A marked mock or past paper needs analysing to find why marks were lost.
- One topic keeps failing and needs drilling.

## When not to use

- Learning a topic for the first time: `/socratic-tutor`, then a guide from `study-guides-and-flashcards`.
- Memorising facts, terms and formulas: flashcards in `study-guides-and-flashcards`.
- Working through one maths problem: `math-problem-solving`.
- Developing an essay beyond a timed plan: `essay-coaching`.
- Writing assessments for a class you teach: `curriculum-design`.

## Workflow

1. **Get the exam facts.** Collect the date, the syllabus or specification, the format (sections, question types, marks, duration), permitted aids (calculator, formula sheet, open book), the target grade, published past papers with mark schemes, and the student's marked work so far. Read files with `view_file`.

   **Check:** You can state "N marks in M minutes, these sections, these aids" and the days remaining. Unknowns are listed as questions for the instructor, not guessed.

2. **Build the blueprint.** Make a table with topic, syllabus reference, weight, confidence (1 to 5), evidence and priority. Take weights from the specification, or count marks per topic across past papers, and say which. Priority is weight times gap. Confidence is a guess until step 3 replaces it with a score.

   **Check:** The topics cover the whole syllabus, the weights sum to about 100% and each weight names its source.

3. **Run a diagnostic.** Set a short mixed test: two or three exam-style questions per topic, no notes, timed in proportion. Ask one question per turn, or write the test to a file for the student to sit offline. Mark it with a scheme.

   **Check:** Every blueprint topic has a score from real answers.

4. **Write practice questions to specification.** Follow the question rules below. Give each question its marks, expected time, topic tag, a mark scheme that shows where each mark is earned, and the common wrong answers. Keep answers in a separate file such as `answers.md` so they are not seen by accident.

   **Check:** Every answer key is verified before the student sees the question. Re-solve it without looking at the key (for a large set, delegate to a subagent that receives only the questions), compute numerical answers with `run_command`, and confirm factual answers against a page of the course material. Fix or drop any question where the two solutions disagree.

5. **Sit a timed mock.** Match the real exam's length, structure, aids and timing, in one sitting. Give no help during it: if the student asks for a hint, note the question number and carry on. Use the time budget below.

   **Check:** The mock was completed under the stated conditions, and deviations (extra time, notes used) are recorded with the score.

6. **Mark it and log every lost mark.** Mark strictly to the scheme: award what an examiner would, not what the student meant. Add one error-log row per lost mark or group of marks. The student proposes the cause first; challenge it when the script shows otherwise.

   **Check:** The marks in the log add up to total minus score, and each row has a cause category and a specific fix.

7. **Drill the weak topics.** Re-rank the blueprint with real scores and take the top two or three. Reteach briefly only when the cause is a concept gap; otherwise go straight to practice. Use sets of five to eight questions of rising difficulty, interleaved with one or two from stronger topics. Re-attempt logged questions after at least two days, without the solution in view. A topic leaves the drill list after reaching the target (80% by default) on two sets on different days.

   **Check:** Each drilled topic shows before and after scores from different days.

8. **Plan back from the exam date.** Lay out mocks at intervals with the last one three or four days before the exam, drill blocks between them, one slack day in five, and a light final day: error log, formula sheet, logistics. Update the plan after each mock.

   **Check:** The plan fits the hours the student actually has and ends with a mock and its review, not with new content.

## Reference

### Question rules

- Use the exam's command words (define, explain, derive, compare, evaluate) and its mark allocations.
- One clear task per part, all needed data given, units stated, and no trick wording the real exam would not use.
- Same skill, new surface: change the numbers, the context and the direction (give the result, ask for the input) instead of copying past-paper questions.
- Multiple choice: one defensibly correct option, distractors built from real misconceptions, options of similar length, no "all of the above".
- Write the mark scheme before the student attempts the question, including method marks and accepted alternatives.
- Head every set with `Generated practice questions - not from a past paper`.

### Blueprint

| Topic | Syllabus ref | Weight | Confidence | Evidence | Priority |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Integration by parts | 4.2 | 12% (spec) | 2 | Diagnostic 1 of 4 | High |
| Sequences and series | 5.1 | 8% (counted from 3 past papers) | 4 | Diagnostic 4 of 4 | Low |

### Time budget

Minutes per mark = (duration - reserve for reading and checking) / total marks. A 120-minute paper worth 100 marks with a 10-minute reserve gives 1.1 minutes per mark, so a 12-mark question gets about 13 minutes. When a question's budget is spent, write down where you are and move on; come back with leftover time. Take the quick marks on a first pass and the long questions second.

### Error log

| Date | Source | Topic | Marks lost | Cause | What happened | Fix | Re-test on | Result |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 12 May | Mock 2, Q4b | Integration by parts | 3 of 5 | Slip | Sign error in the second term | Differentiate the answer as a check | 15 May | 5 of 5 |

| Cause | Sign | Fix |
| :--- | :--- | :--- |
| Concept gap | Could not start, or chose the wrong method | Reteach, then drill |
| Recall | Knew it once; a formula or definition was missing | Flashcard; daily retrieval |
| Misread | Answered a different question; missed "not", a unit or the command word | Underline command word and data; reread before answering |
| Slip | Right method, wrong arithmetic, sign or copying | A checking routine: estimate, units, substitute back |
| Technique | Right content, marks not earned: no working, no evidence, wrong structure | Study the mark scheme's wording; compare with a model answer |
| Time | Blank or rushed final questions | Time-budget practice; question order |

## Anti-patterns

| Don't | Do instead | Why |
| :--- | :--- | :--- |
| Answer a question from an assessment that is open now | Decline; teach the topic after submission | That is sitting the exam for the student |
| Hand out questions with unchecked answer keys | Re-solve independently and compute the numbers | A wrong key teaches an error with authority |
| Present generated questions as past-paper or "likely" questions | Label them generated; take weights from the specification | False provenance and false confidence |
| Start with re-reading notes | Start with a diagnostic | Self-rated confidence is unreliable |
| Give hints during a mock | Note the question and continue | A mock measures exam performance |
| Mark generously | Mark to the scheme | Inflated scores hide the gaps |
| Record only the total score | Log each lost mark with a cause | A concept gap and a slip need different fixes |
| Drill one topic in a block until it feels easy | Interleave, and re-test days later | Same-day fluency fades by the exam |
| Spend time evenly across topics | Priority is weight times gap | Marks per hour differ widely between topics |
| Teach new content the night before | Error log, formula sheet, sleep | Late cramming displaces recall of what is known |

## Verification checklist

- [ ] It was confirmed that no live or graded assessment is being answered.
- [ ] Exam format, aids, date and syllabus were collected, with unknowns listed.
- [ ] The blueprint covers the syllabus, with a named source for each weight.
- [ ] A diagnostic gave every topic a real score.
- [ ] Every answer key was verified independently before use.
- [ ] Generated questions are labelled as generated.
- [ ] At least one mock was sat under real conditions and marked to the scheme.
- [ ] Every lost mark is in the error log with a cause, a fix and a re-test date.
- [ ] Drilled topics show improvement across different days.
- [ ] The schedule fits the available hours and ends before the exam.

## Related

- Workflows: `/socratic-tutor`, `/deep-work`.
- Knowledge: `study-guides-and-flashcards`, `math-problem-solving`, `essay-coaching`, `lecture-notes`, `curriculum-design`.
