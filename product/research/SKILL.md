---
name: research
description: Plans user research from its decision on - picks methods, writes guides and surveys, turns notes into a report. Triggers - "/product:research", "리서치 설계해줘", "인터뷰 질문지 만들어줘", "어떤 조사 방법이 맞아", "설문 만들어줘", "인터뷰 정리해줘", "비슷한 제품 찾아줘", "plan user research", "which research method", "write an interview guide", "make sense of these notes".
allowed-tools: AskUserQuestion, Read, Write, Edit, Bash, Glob, Grep, WebSearch, WebFetch
---

# product:research — the question picks the method

**A study usually goes wrong before it starts**: somebody has decided on a survey, and the question is one that a survey cannot answer. So nothing is prepared here until the decision, the questions and the method have been settled, in that order.

**Part of a plugin.** The scripts and the methods this skill reads ship beside it under `${CLAUDE_PLUGIN_ROOT}`. If that path does not resolve, this file was installed on its own — stop and say the plugin itself is needed.

**Mode.** Nothing in the request, the spec, the folder or `meta.mode` speaks of a body: a screen, go on. Otherwise read `${CLAUDE_PLUGIN_ROOT}/_common/mode.md` first, then [`device.md`](device.md). It adds what exists already and trying a body with people.

```
1 decision → 2 questions → 3 method → 4 kit → (the field) → 5 records → 6 themes and reading → 7 report
```

| Document | Holds | Read |
|---|---|---|
| [`kit.md`](kit.md) | Guide, sheet, questionnaire, consent, invitation | at step 4 |
| [`records.md`](records.md) | Notes into records: what was seen, what it is taken to mean | at step 5 |
| [`themes.md`](themes.md) | Themes, what speaks against them, the reading, what to do | at step 6 |
| [`report.md`](report.md) | The report, and what goes on from it | at step 7 |

**Come in anywhere.** With a study plan, start at 4. With notes, start at 5, once the decision they serve is known: if nothing says it, ask that one thing. **Open the notes file by file, never the whole folder at once: `who.csv`, the list of who is who, stays closed.** **Asked for a guide or a survey with no plan**, do steps 1 to 3 in short first: settle what it decides, say in two or three sentences whether that method can, and make it if the person still wants it. The field itself is for people. Claude carries out only the methods whose file says `run_by: claude`, and when one of those is chosen it does so, with what the person gives it, and goes on to step 5.

## When to invoke

- "plan user research", "which method should we use", "should we do interviews or a survey"
- Something is known to go wrong and nobody knows why
- A guide, a sheet or a survey is needed, or notes have come back and nobody has read them together
- A spec is about to rest on a guess about its users
- A device is about to be sketched, and nobody has looked at what does its job already

## When NOT to invoke

- Finding out what is wrong with a spec or a design by looking at it → `/product:review`
- Checking a build against what was asked for → `/product:qa`
- The answer is known and has to be written down → `/product:prd`

## Inputs

- `decision` (asked for if missing): what will be decided with this, by whom, by when
- `material` (optional): earlier studies, a spec, numbers, a thread, notes from the field
- Limits, as far as they are known: time, who can be reached, what is recorded

## 1. The decision

**No decision, no study.** What would be done differently for each likely answer? A request that gives the decision is not asked for it again; say in one line how it was understood. Where only *by whom* or *by when* is missing, leave it open, say so, and go on.

If it is missing, ask that one thing, in the language of the request, with two to four decisions to choose from, the likeliest first and all of them marked as guesses. Then wait. No plan is made and no method recommended before the answer.

**One thing does not wait: a method the person came with that cannot answer what they asked.** They may be about to spend their week on it. Read the pool (section 3), and above the question say in two or three sentences what that method cannot give here, what kind of thing could, and what theirs is still good for.

If nothing would change whatever came out, say that the study is not worth making, and stop. That is a result.

## 2. The questions

Turn the decision into the few things that have to be known for it. **Two to four; the rest is curiosity.** Mark each:

| | |
|---|---|
| *why* or *how many* | a reason, or an amount |
| *does* or *says* | what people do, or what they think and remember |

Then look for what is known already, before planning to find it out: `research.dir` and `prd.precedent.archive_dir` (`python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/resolve-config.py` prints the settings), the spec, what the person gave. A question that is answered there is closed, with its source. What was searched and not found is said, and so is that there was nowhere to search.

A question about the business rather than its users, such as what a fee brings in, belongs here when the decision turns on it.

**Never fill a gap with a likely fact about the users.** A guess is written as a guess, and it is what the study tests.

## 3. The method

Read the pool. Do not choose from memory.

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/methods.py
```

It lists every method with what it is good for and what it cannot answer, as `research.methods.off` and `research.methods.extra_dirs` leave the pool. A non-zero exit prints what is wrong: show it and stop.

1. For each question, **drop every method whose *Cannot answer* covers it.**
2. Read the files of the two to four that are left and most likely, in all and not for each question, `file` in the list, and only those. Drop what the time, the access or the people do not allow, and say what that costs. Access that nobody has mentioned is not refused: recommend it, say that it is not known, and say what to do without it.
3. **From the rest recommend a pair**: one that shows what people do, and one that tells why. A third needs a question of its own; a bigger pool is no reason for a bigger study. Say how the first feeds the second, such as whom to invite and which step to ask about.
4. Where there is room for one only, take the one that the decision leans on, and say what will then not be known.

**If the person came with a method**, hold it against their question like any other. Where it does not fit, say what it will give, what it will not, and what would, before making anything. Then let them choose. Their method stays on the list: it may be all there is time for, and it is their study.

**Nothing in the pool fits**: say so, and name what kind of method would. A method from outside the pool may be suggested, marked *not in the pool*, with where it was read about.

**What would happen if it were changed** is answered by none of the methods that look at today; only by trying the change, such as with an `ab-test` or a `field-trial`. Without one, say so under *not known*, and never let the plan sound as if it covered that.

**Numbers.** How many people, how long, how many replies: from the method's file with its condition, or marked as an estimate for this plan, with what would change it. Where the file says that its sources give none, the message says so too: *no source gives a number for this; 20 is my estimate*. Never a bare number that sounds like a rule.

## What to show

**The first line is the answer**: what is recommended, and by when it can be decided. Under it, in this order and in the language of the request:

```
[decision]    what is decided with this, by whom, by when; what each likely answer would lead to
[questions]   each with its marks, and what is known already
[recommend]   each method: the question it answers, who or what, how many, how long
[order]       what happens when, up to the date of the decision
[not chosen]  the two or three nearest, each with the reason that holds here
[not known]   what this will not tell, in words that can be taken to whoever decides
[need]        what the person has to provide: access, permission, names
```

Before it is shown, and before a kit or a report is, `${CLAUDE_PLUGIN_ROOT}/_common/hand-over.md`: people, days and dates add up, and every question of the study has something that answers it or is under *not known*.

One screen or two, not four. A part that has one thing to say is one line; a fact is said in one part and not repeated in the next. The detail of the method, the days and the questions goes into `study.md`, not here.

Then ask which way to go: the pair, one of the two, or something else, with the recommendation first. One question.

**The person chooses. Then write `study.md`** with what was chosen, in `{research.dir}/{YYYY-MM-DD}-{name}/`. With `research.dir` not set, ask where once the choice is made, offering the current folder. The name is short, lowercase, hyphenated. A file that is there already is shown before it is changed. Then go on to the kit, `kit.md`, without asking again.

## Personal data

- People are `P1`, `P2`, sites `S1`, `S2`, described by what they did: *left at payment in the last month*. Who is who stands in `who.csv` and nowhere else, and is not opened to read notes
- In a folder that git tracks, say so when the plan is written, before any record is made, and offer to have the folder ignored: a record of a person does not belong in a repository
- Records are not copied to a document tool, a chat or a ticket. The report may be, by the person

## Connections

**Nothing has to be connected.** What stands in for a connection that is not there: `${CLAUDE_PLUGIN_ROOT}/_common/connections.md`.

## Constraints

- **Claude never stands in for a participant.** An answer it made up is not data, and is not offered as a quick substitute
- **What the notes say is reported, not what was hoped for.** Asked to make something the main finding that the notes do not carry, say so and show what they carry
- No percentage from a handful of people
- Nobody is written to. An invitation is drafted if asked for, and the person sends it
