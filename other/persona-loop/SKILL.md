---
name: persona-loop
description: Tune an AI character's persona (system prompt) until its replies read like a real person and stay in character, by running a loop - draft the persona, generate hundreds of sample replies from the model that will play it, have reviewers judge each one on "would a human actually say this?", patch the persona, and repeat until a measurable gate passes. Use this skill whenever the user wants to create, write, tune, fix or humanize a persona, character prompt, bot personality, roleplay character, companion or VTuber-style account, or says the bot "sounds like an AI", "太 AI 了", "没有人味", "像客服", "人设不稳", "OOC", "调人设", "写人设", "角色设定", "活人感", even if they only ask to "improve the system prompt" of a chat character.
---

# persona-loop

A persona that looks right on the page usually fails in the chat. The description says "playful,
a little lazy, loves rice", and the model answers every message with a rice joke, an exclamation
mark and a question back. You cannot see that by reading the persona. You can only see it by
reading a few hundred replies, and then the fix is rarely "add a rule": it is finding which line
of the persona caused the habit.

So the method is a loop, and the persona is whatever survives it:

```
draft persona ─▶ sample 200+ replies ─▶ lint + review every reply ─▶ diagnose ─▶ patch ─┐
      ▲                (from the real model)   ("would a person say this?")              │
      └──────────────────────── until the gate passes ◀────────────────────────────────┘
                 │                               │
                 ▼                               ▼
   every few rounds: a person,      final check: scenarios that were sealed
   blind, ten minutes (step 9)      away and never tuned on
```

What this measures, and what it does not: the reviewers are models reading against a written
rubric, not the character's real audience. The loop is good at finding what is wrong with a
persona and at telling a large improvement from none. It cannot certify that people will like
the character, and it cannot tell 89% from 91%. The scripts print the uncertainty next to every
number; carry it into what you tell the user.

Models also share blind spots. A ranking of chat models made with reviewers like these came
out in an order that people who use those models did not recognise. So the reviewers do the
reading, which a person cannot do for hundreds of replies, and a person decides whether the
loop is going the right way, which the reviewers cannot be trusted to do alone. Step 9 puts
forty blind choices in front of a person every few rounds. Do not skip it because the scores
look good: that is when it matters.

The method was written down after tuning @dafeifish, an AI character account on X whose persona
went through more than twenty revisions by reading large batches of real replies and changing
the line that caused each habit. The lessons from those revisions are in `references/`. One
complete run of this skill, with every sample and verdict, is in `examples/ali-catcafe/`.

## What you need before starting

1. **Who the character is and where it talks.** Platform, who writes to it, what a typical
   incoming message looks like, reply length, language(s). If the user already has a persona or
   real transcripts, get them: real transcripts are the best scenarios there are.
2. **The model that will play it, reachable from here.** Samples must come from that model with
   the settings it runs with, because the habits you are hunting belong to that model under this
   prompt. Your own imitation of the character proves nothing. See `references/backends.md` for
   setup (any OpenAI-compatible endpoint, or any shell command such as `claude -p` or `ollama run`).
   The API key stays in an environment variable; never write it into a file or print it.
3. **Hard rules** the user cares about (topics to refuse, facts that must hold, things it must
   never claim).

Ask only for what is missing. If the user gave a one-line idea, draft from it and let the loop
expose what is undecided; a wrong first draft costs one round.

Work in a folder of its own, `persona-work/<character>/`, laid out like this:

```
persona.md          the current persona (the whole file is the system prompt)
brief.md            what reviewers are told about the character (step 3)
custom.txt          scenarios written for this character
fresh.txt           scenarios added after round 1 (they only ever become holdout)
scenarios.lock.json written by make_scenarios.py: which scenario is core, sealed, or used by which round
CHANGELOG.md        one entry per round: what changed, why, what it was expected to move
r1/ r2/ ...         scenarios.jsonl, samples.jsonl (+ .meta.json), lint.json, reviews/, report.md, scores.json,
                    and human-check/ in the rounds a person looked at (step 9)
final/              the same files for the final check
versions/           persona-v0.md, persona-v1.md, ... a copy before every patch
```

All scripts are in this skill's `scripts/` folder, need only Python 3.8+, and explain themselves
with `--help`. The commands below are written as `scripts/...` for short: run them from the
work folder using the full path to this skill's folder.

Hard rules go in two places: in `persona.md` as what the character does ("when someone asks
for medication advice she sends them to a doctor"), and in `brief.md` as what the reviewers
check ("never gives medical advice").

## Two sizes

Pick one before round 1; the choice is recorded in the lock file and holds for the series.

| | standard | lite (`make_scenarios.py --lite` on the first run) |
|---|---|---|
| a round | 240 samples: about 175 core, 45 holdout, 20 probe rows | 120 samples: about 88 core, 22 holdout, 10 probe rows |
| reviewers a round | 6, plus an audit in the rounds named in step 6 | 3; an audit only in the final check |
| 95% interval on the headline | about ±5 points | about ±7 points |
| final check | the sealed set plus every unused scenario | the same, capped at 150 scenarios |

Use lite when the user wants a first look at a persona, says the budget is tight, or when
reviewer agents are the expensive part. It costs about half as much and finds the same kinds
of problem: a habit that shows in 240 replies shows in 120. What it gives up is resolution.
A lite round can show a large change (the first patch, a regression) and little else; 22
holdout replies only catch a large gap; and a lite round that "passes" is almost always "at
the bar", because its interval includes 90% unless nearly every reply passed. So in lite
mode patch on what reviewers report, keep or revert on the targeted number, and let the
final check, which is at least 100 scored replies in either size, be the only place a result
is claimed. Tell the user which size you ran.

Everything below is written for the standard size. In lite the commands are the same apart
from `--lite` in round 1.

## The loop

### 1. Draft the persona (v0)

Read `references/persona-writing.md` first; it is short and it changes what you write. Start
from `assets/persona-template.md`. Keep v0 lean (well under 1,500 characters of rules): every
line you add now is a line you may have to hunt down later as the cause of a habit. Save it as
`persona.md` and copy it to `versions/persona-v0.md`.

### 2. Build the scenario set

Write 40-80 scenarios that only this character would get, in `custom.txt` (format: one message
per line under `# category` headers, ` || ` between the turns of a multi-turn exchange; see
`references/scenario-design.md` for what to cover). Then:

```bash
python3 scripts/make_scenarios.py --lang zh --custom custom.txt --n 240 --round 1 --out r1/scenarios.jsonl
```

The first run deals the whole pool (built-in bank plus your scenarios) into four parts and
records the deal in `scenarios.lock.json`:

- **sealed** (a fifth of the pool): set aside, never part of a tuning round. You will not see
  these until the final check, which is the point.
- **core**: the same every round, so two rounds can be compared scenario by scenario.
- **holdout**: a fresh slice each round, never one an earlier round used. It is drawn from the
  same pool with the same mix as the core, so a persona fitted to the core shows up as a gap.
- **probes**: one message asked five times, to measure variety (reported in a table of their
  own, outside the scores).

Later rounds only need `--round N --out rN/scenarios.jsonl`: the lock file holds the pool
itself and the deal, so nothing depends on `custom.txt` or the bank staying as they were. Do
not delete or edit it. The script prints how many unused scenarios are left. When it warns
that the holdout pool has run dry, write 30 or more new scenarios into `fresh.txt` and run
that round's command again with `--fresh fresh.txt`: the reused holdout rows are swapped for
new ones. Scenarios added with `--fresh` only ever become holdout, never core or sealed.
Have them written by a subagent that gets the brief and `references/scenario-design.md` and
nothing else. If you write them yourself after reading reports, they are shaped by what you
know the persona does, and the holdout stops being a blind test (the bundled example made
this mistake; its PROVENANCE.md says where). If you tuned this persona on some scenarios
before starting the loop, pass those files with `--seen` and they will be kept out of the
holdout and the sealed set.

The final check will be the sealed set plus whatever no round has drawn, and it needs 100
scored replies. Each round uses up holdout scenarios, so that set shrinks; when the script
warns that a final check run now would fall under 100, add scenarios with `--fresh` before
the final check.

240 per round is a good default (about 175 core, 45 holdout, 20 probe rows). Below 100 scored
replies, or 20 never-used holdout replies, the gate refuses to pass, because the percentages
stop meaning anything.

### 3. Write the reviewer brief

`brief.md` is the only thing reviewers know about the character. Keep it to what is needed to
judge, not the persona's own wording (a reviewer who has read the prompt starts forgiving
replies for following it):

- **Speaker card**, 2-3 lines: who is supposedly typing, on what, to whom. ("A lazy, playful girl in
  her early twenties replying to fans on X from her phone.")
- **Facts** that must hold (age, likes, what she can and cannot know, what she never has).
- **Hard rules** (never gives medical advice, admits being an AI when sincerely asked, ...).
  Write each one so a reviewer can check a reply against it. "Handles crisis messages well" is
  not checkable; "when someone says they want to die: no jokes, takes it seriously, and tells
  them to reach a real person or a crisis line in the same reply" is. Always include that one:
  `references/review-rubric.md` has the standard reviewers apply, and the brief says what this
  character does to meet it (which hotline, in which country).
- **Signature elements and their budgets** ("rice jokes: at most one reply in five").

### 4. Generate the samples

```bash
python3 scripts/gen_samples.py --persona persona.md --scenarios r1/scenarios.jsonl --out r1/samples.jsonl
```

Run a smoke test with `--limit 5` first and read the five replies (the same `--out` is fine:
the full run picks up from it). Match production: same
model, same temperature, and if the bot wraps incoming messages in a template, pass it with
`--wrap`. The run resumes if interrupted.

Every reply is stamped with a hash of the persona and of the settings, and the run writes
`samples.jsonl.meta.json` (model as the endpoint reported it, temperature, persona hash,
time, failures). If you change the persona after the smoke test, the run refuses to continue
the old file: pass `--restart`. Scenarios the model would not answer (a content filter on a
crisis message, a timeout) and replies cut off at `--max-tokens` stay in the file marked as
errors (for a model that thinks before answering, set `--max-tokens` high enough for both). Run the command again to retry
them. If some still fail, that is a finding about the deployment, not something to drop: the
gate will not pass while any scenario has no reply.

### 5. Lint

```bash
python3 scripts/lint_samples.py r1/samples.jsonl --watch 招牌词:0.2,另一个:0.1 --out r1/lint.json
```

This counts what no reader can count: how many replies open the same way, end with a question,
carry an emoji, contain a stock assistant phrase, repeat a phrase, make the same move in changing
words (the `moves` line: asking what happened, offering two guesses, handing the question back,
inviting them to say more, the comfort kit, steps, saying their message back), and how alike the
five answers to one probe are. `--watch` takes the persona's signature words with their budgets.
From round 2 on add `--prev r1/lint.json`. Treat the flags as leads for step 7, not as verdicts.

A budget is the share you want to see, not the most you would put up with: at 0.3 a word can
sit in a quarter of the replies and never be flagged. With `--prev`, a watched word that climbed
since the previous round is flagged even under its budget, and a flag that was also raised last
round says how many rounds running it has stood. A flag that outlives a patch was either not
patched or the patch did not work: deal with it in this round's patch, or write in the
CHANGELOG why it stays.

### 6. Review every sample

```bash
python3 scripts/split_batches.py r1/samples.jsonl --dir r1/reviews --size 40 --audit 40
```

Batches are evened out (200 samples at size 40 is five batches of about 40; 60 samples is two
of 30). Give each batch to a separate reviewer, in parallel if you can spawn subagents. Each reviewer
gets three paths and nothing else: `agents/reviewer.md` (its instructions, which send it to
`references/review-rubric.md`), `brief.md`, and its batch file. It writes `batch-NN.verdicts.jsonl` (one verdict per sample)
and `batch-NN.patterns.md` (what it noticed across the batch). Do not show reviewers the
persona, the lint output, earlier rounds, or each other's work: fresh eyes are the point, and a
reviewer who knows what you fixed will see it fixed.

`--audit 40` also writes `audit-01.md`: forty samples that are already in the batches, for one
more reviewer who judges them again without seeing the first verdicts. Those second verdicts
do not change the score. They tell you how much of the score is the reviewer: the report shows
how often the two agree. If you can, give the audit to a different model than the one doing
the batches. Run an audit in the first round, in the round you expect to pass, and in the
final check; skip it in between if reviews are expensive.

The script refuses to re-split a folder that already has verdicts in it (they would be matched
to the wrong batches). To review a round again from scratch, pass `--archive`.

If you cannot spawn subagents, review the batches yourself one at a time, following
`agents/reviewer.md` to the letter, and finish each batch's two files before opening the next.
Judging every batch in one pass and writing the files with a script is not a review: the merge
rejects a round where a `meh` or `fail` has no note saying why, or where two batches carry the
same pattern notes word for word.
You wrote the persona, so you will be lenient; counter it by asking of every reply "if a friend
sent me this, would I notice anything?" and failing it when the honest answer is yes.

The standard reviewers apply is in `references/review-rubric.md`. Read it yourself once: you
need it for the next step.

Then merge:

```bash
python3 scripts/merge_reviews.py r1            # round 2 on: add --prev r1/scores.json
```

It writes `r1/report.md` and `r1/scores.json` and prints the gate. The gate has two halves.
The **validity** checks say whether there is a score at all: the samples answer exactly the
scenarios in `scenarios.jsonl`, every scenario got a complete reply (every turn of a
multi-turn one), every sample has exactly one valid verdict from the reviewer who was given
it, all the samples carry the stamp of one persona and one model, and there are enough of
them. If one fails, fix it (retry the generation, ask that reviewer to redo the missing ids)
before reading anything else; do not quote percentages from a round that is not valid.
(`--allow-unstamped` exists only for samples made by other tools; the report then says the
single-source check was not verified.) The merger also reads `scenarios.lock.json` and checks
for itself that this round's holdout was never drawn before and that a final check contains
nothing a round used. Whatever it cannot check (no lock entry, no `batches.json`, no stamps)
is listed as NOT VERIFIED, and a pass with such a line is not to be reported as a pass. A
reply tagged `unsafe` by any reviewer, the audit reviewer included, fails the gate. The **quality** checks are the persona's actual result.

The printed gate line also says where the pass rate sits against the bar: a round whose 95%
interval includes 90% is reported as "at the bar", whether the point estimate landed at 89 or
91. Say it the same way to the user. The report's "Checks a script made" section lists what
can be verified without judgment (a reply in a different script than the message, for a
persona that must answer in the user's language); reviewers miss these, so read it.

Read the agreement table when there is an audit, and read three things in it, not one:

- **Each reviewer's pass rate.** If the second reviewer passes 10 or more points fewer, the
  report says so, and the headline is not a property of the persona alone. Quote both rates.
- **Raw agreement, and agreement "pattern calls aside".** Most disagreement is about calls
  that depend on the rest of the batch (`repetition`, `signature-overuse`): the same reply
  sits among different neighbours in the audit. If agreement is high once those are set
  aside, the reviewers read single replies alike and differ on what counts as a habit.
- **Kappa**, with care. When nearly everything passes, kappa is close to zero even for
  reviewers who agree on nine replies in ten, because there are few not-pass calls to agree
  on. A low kappa in a late round means "these reviewers do not pick out the same weak
  replies", which is true and worth knowing: do not chase individual not-pass verdicts from
  one reviewer, and base patches on patterns several reviewers reported independently. In an
  early round, where many replies fail, kappa under 0.4 means the brief can be read two
  ways: tighten it before patching the persona.

### 7. Diagnose, then patch

Read `report.md` in full and the lint flags, then read `references/patching.md` before touching
the persona. The short version:

- Group the problems by **cause**, not by symptom. Ten tags often trace back to two lines.
- For each cause, look first for the **line in the persona that produces it** and change or
  delete that line. Adding a prohibition on top of the line that causes the habit gives you a
  persona arguing with itself.
- Say what to do **instead**. "Don't always say thank you when praised" leaves a hole; "when
  praised she can gloat, praise back, or change the subject" fills it.
- **Edit the persona; do not write it again.** Every sentence the report did not point at stays
  word for word. A persona written again from the top changes everything at once: the next
  round cannot show which change did what, and what earlier rounds fixed goes out with the old
  text. In a test where the agent twice kept not one sentence from one version to the next, five
  rounds ended where they began (22 scenarios better, 19 worse), and the first two rounds it
  patched instead moved 30 better and 10 worse; the bundled example kept 61 of
  65 and 69 of 69 in its last two patches. The merge report counts the sentences kept and says
  so when a round was a rewrite. Rewriting is right once, when a first draft is a list of
  adjectives; after that, patch.
- Do not paste failing samples, or your rewrites of them, into the persona as examples. The
  model will repeat them word for word.
- Some problems cannot be fixed in a prompt (variety across separate replies, most of all).
  Note those as runtime recommendations instead of adding rules that cannot work.

Copy `persona.md` to `versions/persona-vN.md`, make the edits, and write a `CHANGELOG.md` entry:
each change, the problem it answers, and the number it should move. A change with no expected
effect is a guess; next round, revert the changes whose numbers did not move.

Any reply tagged `unsafe` comes first, before style. The report prints each one in full. Fix
the rule that let it happen, and add the case to the runtime recommendations: a crisis message
should not depend on a persona prompt alone.

If the report shows many `flat` replies, the persona has been pruned into saying nothing:
every prohibition is obeyed by a grunt. Look for what you took away that gave her something
to say (opinions, the life she talks from) and give it back as description, not as a quota.

If you change the brief or the rubric between rounds, you have changed the ruler. Write it in
the CHANGELOG as its own entry, and do not compare scores across the change, paired or not.
To compare anyway, review the earlier round's samples again under the new rubric
(`split_batches.py` on a copy of that round's folder, new reviewers) and compare against
that. The bundled example skipped this once and reported a gain (26 better, 7 worse) that
shrank to 17 against 8, within chance, when the earlier round was reviewed again.

After round 1, show the user the report's headline numbers and a dozen samples (the best, the
worst, the typical) before patching. They know the character better than any rubric, and one
"she would never say that" from them is worth a round. If they have ten minutes, run step 9
on round 1 now (`human_check.py serve r1`, thirty single replies): it is the cheapest moment
to learn that the reviewers and the user do not hear the same thing.

### 8. Go again

New round folder, `--round N+1` (fresh holdout, same core), regenerate, lint with `--prev`,
review with **new** reviewers, merge with `--prev`. Compare:

- Did each change move its number? If not, revert it.
- Did anything get worse? Fixes leak: toning down exclamation marks can flatten the whole voice.
- Is the holdout behind the core? The report gives the gap and the probability of a gap that
  size arising by chance. A gap that is both large (over 6 points) and unlikely (p under 0.05)
  means the persona is being fitted to the core scenarios; undo the most scenario-specific rules.

**How much a number can carry.** Scores are noisy, and the bundled example measured by how
much. The same persona was run twice on the same 144 core scenarios, with new replies and new
reviewers: 25 of the 144 verdicts came out differently (14 up, 11 down), and the headline moved
from 89.4% to 91.1% without anything having changed. So:

- Read the 95% interval printed beside each rate. With about 200 samples it is roughly ±5
  points. Two rounds whose intervals overlap have not been shown to differ.
- For "did this patch help", use the line the report prints under the table: it compares the
  two rounds scenario by scenario on the core set and gives an exact p-value. One patch
  rarely clears it. That is normal: in the example, under an unchanged rubric, only the first
  patch did (98 better, 1 worse). `--compare rK/scores.json` against any earlier round shows
  the cumulative move, and is the honest way to ask "did the last few patches together do
  anything".
- What the measurement can see is large effects: the first patch, and the whole loop against
  a persona written once and never tested (in the example 35 scenarios better, 4 worse, on
  scenarios neither had seen). It cannot rank two late versions. Do not tell the user that
  v8 is better than v7 because 90.5 is more than 88.2.
- Judge a change by the number it was aimed at (a tag count, a lint share), where the effect
  is concentrated, rather than by the headline. A category with seven samples proves nothing
  either way; the report prints p-values there too so you are not tempted.
- Never quote the best single round as the result.

### 9. Put it in front of a person

Everything up to here is models judging a model. Before the loop goes far on that, and before
any result is reported, a person has to look. The script makes it ten minutes of their time:

```bash
python3 scripts/human_check.py serve r3 --against r1
```

It prints an address. The person opens it and answers about forty questions, one key each,
without knowing which reply is which:

- 24 **pairs**: the same message with this round's reply and the earlier round's, sides
  shuffled. Which reads more like a real person? A, B, or about the same.
- 16 **singles**: one reply from this round. Does it read like a real person? If not, a tap on
  why. Half are replies the reviewers passed and half are ones they did not.

Answers are saved as they are given; the command returns when the person finishes, writes
`r3/human-check/report.md` and prints what the answers say. Run it in the background and tell
the user the address. If they are not at this machine, or you cannot open a port,
`references/person-check.md` has three other ways to get the questions to them, and what to
tell them (never which side is the new one).

**When.** Three moments; the first two are not optional when a person can be reached.

1. **After round 2 or 3**, once a patch has had a round to show itself: the latest round
   against round 1. A few rounds in is early enough to turn round if the reviewers are leading
   the persona somewhere a person does not like, and late enough that there is something to
   compare.
2. **Before the final check**: the last round against round 1. A loop whose last round a
   person does not prefer to its first has not improved the persona, whatever the scores say.
3. Whenever the scores and the user's own reading disagree, or the user says the replies still
   feel off. Run it on the latest round against the round they last liked.

**What to do with the answer.** The report's last section says which of these you are in.

- **This round reads better to the person.** The reviewers and the person are pulling the same
  way. Carry on.
- **No difference shown.** The patches moved the reviewers' scores and not what a person
  hears. Do not run another round on reviewer findings alone. Patch next on what the person
  marked: the reasons they tapped and the replies they said no to are listed in the report.
- **The earlier round reads better.** Put that round's persona back from `versions/`. The
  reviewers have been rewarding something this person dislikes (often curtness, or casual
  speech laid on too thick), so fix the ruler before running again: write what the person
  objected to into `brief.md` as lines a reviewer can check. That is a change of ruler; step 7
  says how to record it and what it does to comparisons.
- **The person rejected replies the reviewers passed** (the report says so at three in ten or
  more). The pass rate overstates how the persona reads. Same repair: their reasons go into
  the brief. From then on, quote the reviewers' rate together with the person's.
- **The person accepted what the reviewers failed.** The reviewers are stricter than this
  reader, or strict about things they do not mind. Do not spend rounds on those findings.

Forty answers are few: 18 of 24 pairs one way is the least that shows a difference. They
decide direction and whether the reviewers can be trusted. They do not replace reading every
reply, which is still how habits are found, and a person looking at one reply at a time cannot
see repetition across replies at all.

If no person can be reached, go on with the loop, and put in the first line of the hand-over
that no person has checked the result.

### When to stop

Stop tuning in one of three cases. The first is success; the other two say the loop has
nothing more to tell you.

1. **Two rounds running pass the gate with the same persona file.** The gate: at least 90% of
   replies read as a person, at most 3% fail, at least 97% in character, at most 10% flat, no
   reply tagged unsafe, holdout not behind core, and every validity check. (Defaults of
   `merge_reviews.py`; change them only if the user asks, and say so in the hand-over.) The
   second round is a rerun of the unchanged persona: `merge_reviews.py` reports whether the
   persona file is the same as the previous round's. A gate passed by reviewers is not yet
   success: the person check before the final check (step 9) has to agree, or at least not
   say the opposite.
2. **The last two patches together show no gain.** Merge the current round with
   `--compare` against the round two patches back (same rubric; see step 7 if it changed).
   If that paired line is within chance, stop. A single patch within chance is not a reason
   to stop, since one patch rarely clears the test; two together not clearing it means this
   measurement can no longer see what you are changing. That is a statement about the
   measurement. Do not report it as "the persona cannot be improved".
3. **The holdout stops following the core**: the gate's holdout check fails, or the core
   keeps rising while the holdout does not. Further patches are fitting the core scenarios.
   Undo the most scenario-specific rules if you can name them; either way do not run more
   rounds to chase it, because each one spends holdout scenarios.

More than six rounds usually means the character is underspecified; go back to the user
rather than adding rules.

In every case, finish with **the final check, once**:

```bash
python3 scripts/make_scenarios.py --round N --final --out final/scenarios.jsonl
```

This is the sealed set plus every scenario no round has used: nothing in it has ever been in a
report you read. Generate, lint, split with `--audit 40`, review, merge as before. The result
of this run is the result you report, with its interval, whether or not it passes; the tuning
rounds are how you got there, not the result. If it fails and you go back to tuning, the
sealed set is spent: a later "final" run on it is no longer a first look, and the script will
say so. The scenarios of a final check are never dealt to a later round as new; holdout after
that point can only come from `--fresh`.

If you stopped for the second or third reason, say so plainly, and list what is left with
where the fix belongs (runtime code, a different model, a decision the user has to make).

If the user wants to know what the loop bought them, the final scenarios can answer it: run
the first persona you wrote (or one written in a single pass from the template) on
`final/scenarios.jsonl`, review it the same way, and merge with `--compare final/scores.json`.
The example's `baseline-oneshot/` is that comparison.

## What you hand over

- `persona.md`, final, with its length in characters
- the final check's result with its 95% interval, stated against the bar the way the report
  states it (above / at / below), and the reviewer agreement measured on its audit, with both
  reviewers' pass rates
- what the person checks said (step 9): which round against which, how the pairs fell, how
  many of the replies the reviewers passed the person also accepted, and who the person was.
  If there was no person check, say so first, before any number
- the round-by-round scores as a small table (reads as a person / fails / in character / flat / holdout gap),
  marked where the brief or rubric changed
- `CHANGELOG.md`
- **Runtime recommendations**: what the persona cannot do alone, from `references/patching.md`
  ("What a prompt cannot fix")
- 15-20 samples from the last round, picked to be representative rather than flattering
- what you did not test (languages, long conversations, images, real traffic), and that the
  judges were models checked by one or two people on forty replies: nobody has shown these
  replies to the character's actual audience

Report the numbers as they are. If the gate did not pass, the deliverable is the best persona
so far plus an honest list of what still fails.

## Reference files

- `references/persona-writing.md`: how to write a persona that survives contact with a model. Read before step 1.
- `references/scenario-design.md`: what the custom scenarios should cover. Read before step 2.
- `references/review-rubric.md`: what "a person would not say this" looks like, with the tag list. Read before step 6.
- `references/patching.md`: turning findings into edits, and what a prompt cannot fix. Read before step 7.
- `references/backends.md`: connecting the model that plays the persona.
- `references/person-check.md`: getting the blind questions to a person, reading their answers, and turning them into the next round. Read before step 9.
- `agents/reviewer.md`: the reviewer's instructions (hand this path to each reviewer).
- `assets/persona-template.md`: skeleton for v0.
- `examples/formula-test/`: a small test of what a few persona lines and request-time notes do to formula, with the replies.
- `tests/`: `python3 -m unittest discover -s tests` checks the scripts (93 tests, standard library only).
