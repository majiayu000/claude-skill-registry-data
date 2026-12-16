---
name: assistant-product-spec
description: "Turns a product or feature idea into a reviewable product spec: who it is for, the problem, how success is measured, numbered requirements with pass/fail acceptance criteria, out of scope, and open decisions, with every guess marked. Use when someone has an idea for an app, feature, device, or other product and wants it written up as a spec, PRD, or requirements before it is designed, built, or ticketed; not for technical plans, code changes, or reviewing an existing spec."
---

# Product Spec

## Shared operating guidance

Load [the common outcome guidance and shared stagnation policy](references/operating-guidance.md) for this activity. Keep specialist methods, authority and completion evidence below; single-pass work needs no progress artifact.


Take a person who may know nothing about product work from an idea to a spec
that someone else can review, build from, and test against. The person owns
the product decisions; you bring the method, the questions they would not know
to ask, and an honest view of whether the idea is the right thing to build.

The spec covers one product or one feature. When the request mixes several
unrelated outcomes, or it is unclear what the person wants at all, use
assistant-clarify first to separate them, then spec the one they choose.

## 1. Start from what exists

Read the idea, the conversation, and any material the person points to: notes,
an existing product or repository, its docs and current specs, competitors they
name. Do not ask what you can find out. When the idea extends an existing
product, record the current behaviour that the spec must keep.

## 2. Find the problem behind the idea

Ideas usually arrive as a solution ("an app that...", "a button that..."). A
solution with no stated problem gives no basis to judge it, so before writing
requirements establish, in the person's words:

- **Who** it is for: the main user, and anyone else affected (buyer, admin,
  support, a person who installs or maintains a device).
- **Problem**: what they are trying to get done, what goes wrong today, and
  how they cope now (the current workaround is the baseline the product must
  beat).
- **Why now** and **objective**: what the person gains if it works.
- **Success**: how they will know it worked, as an observable measure ("half
  of weekly users export a report", "board runs 8 hours on one charge").
- **Appetite**: how much time, money, or effort they want to spend. Appetite
  bounds the scope; it is not an estimate.
- **Constraints**: platform, budget, deadline, regulation, materials, existing
  systems, skills available.

When the person cannot say who has the problem or what success looks like,
that is the most important open question in the spec, not a gap to fill with a
confident guess.

## 3. Judge whether it is the right thing to build

Before detailing the solution, check the four product risks and say plainly
what you find:

- **Value**: is there evidence the users want this, or only the person's
  belief? Name the cheapest way to find out when evidence is missing.
- **Usability**: can the intended users work it out without help?
- **Feasibility**: can it be built with the stated skills, budget, and
  technology? An unknown that only running something can settle goes to
  assistant-spike; one that sources can settle goes to assistant-research.
- **Viability**: does it fit the budget, law, safety, and any business
  constraints?

Suggest a better route when you see one: an existing tool that already solves
the problem, a smaller first version that tests the riskiest assumption, a
non-software fix, or a step back (for example tidying the existing product or
its docs first). Present it as a proposal with its trade-off, never as a
replacement the person did not choose. If the idea is sound, say so briefly.

## 4. Ask like a colleague, not a form

Use assistant-clarify's rules for what is worth asking: a question is
material when its answer changes correctness, scope, priority, user-visible
behaviour, public contract, data, security, rollout, cost, or how the result
is checked, and you cannot discover it. A recommendation is not consent. Then,
for a non-expert:

- Use plain words; explain any term you must use in one clause.
- Group questions by topic, a few at a time, most consequential first.
- For each question give why it matters and a recommended answer with bounded
  choices, so "go with your recommendation" is always a valid reply.
- Carry answered decisions forward; do not ask them again.
- When the person does not know or does not care, use your recommendation and
  mark it as a guess (section 6).

[references/question-guide.md](references/question-guide.md) lists the topics
to cover by product type, including physical products, hardware, and UI, and
how to word them. Load it when you plan the questions.

## 5. Write the spec

Use [references/spec-template.md](references/spec-template.md). Write it for a
reader who was not in the conversation. Rules for its parts:

- **Requirements** are numbered (R1, R2...), each one observable behaviour or
  quality, written as "When/While/If <situation>, <the product> shall
  <response>" or plain "<The product> shall <response>". Split a requirement
  that one test cannot prove. Cover what happens when things go wrong (bad
  input, no network, a flat battery, a cancelled payment), not only the happy
  path. Include quality needs (speed, privacy, accessibility, safety, cost,
  size, power, certification) only where they matter to this product, each
  with a number or threshold.
- **Priority**: Must (the product fails without it), Should, or Could. Every
  Must traces to the problem in section 2; a Must that does not is a proposal.
- **Acceptance criteria**: at least one per requirement, binary pass/fail,
  as "Given <state>, when <action>, then <observable result>" or a measured
  threshold, with how it is checked (test, demo, measurement, inspection).
  Replace vague words ("fast", "easy", "intuitive", "robust") with a number or
  an observable result, or mark them as an open decision.
- **Out of scope**: what this version deliberately does not do, so nobody
  builds it by assumption. It is never empty for a real product.
- **Risks and rabbit holes**: known hard parts and how the spec limits them.
- **Open decisions**: each with options, your recommendation, and what it
  blocks.

Describe what the product must do, not how to build it. Technology, data
model, and architecture choices belong to the later technical plan unless the
person made them a constraint.

## 6. Mark every guess

Each statement in the spec carries where it came from:

- unmarked: the person stated it or confirmed it;
- **(source: ...)**: taken from a document, file, or existing behaviour you read;
- **[Guess]**: your inference or recommendation, not yet confirmed.

A guess never becomes a confirmed requirement or acceptance criterion by
being written down, by the person approving a plan, or by silence. List every
open guess in the spec's decision summary so the person can confirm or change
them in one pass.

## 7. Check before you hand it over

Read the spec as a tester, a builder, and the intended user, and fix what
fails:

- every requirement has an acceptance criterion that a stranger could check;
- no Must lacks a link to the problem, and no criterion tests something that
  is not a requirement;
- no vague word remains unmeasured or unmarked;
- out of scope is filled, and every guess is marked;
- each question the person asked has an answer or is an open decision.

Deliver the spec as a document. It opens with the decision summary in the
template, in Workflow's four slots; its status stays **Draft** until the
person approves it, and every open guess is an owed row in the summary. Writing the spec into a
repository is a repository change and goes through assistant-workflow.

## 8. Hand off to build

When the person approves the spec, set its status to Approved with the date,
update the decision summary, and give assistant-workflow a handoff mapped onto
Workflow's Requirement Acceptance Map. This skill's part ends there: a later
request to plan or implement from the approved spec is Workflow's work.

- `intended_outcome`: the problem and success measure.
- `entries`: one per acceptance criterion, so each entry stays binary. Keep
  the requirement's R-number in `requirement_id` (with the criterion suffix,
  such as R1-a, when a requirement has more than one), its sentence as
  `requirement`, and the criterion as `acceptance_criterion`.
- `verification_method`: test stays test, inspection stays inspection; a demo
  becomes a manual scenario, and a measurement becomes a command when a tool
  takes it or a manual scenario when a person does.
- `source`: "user request" for what the person stated or confirmed, "accepted
  default" for a recommendation they accepted, and "policy" or "local
  contract" for a `(source: ...)` fact from a document or existing behaviour.
- `status` starts pending, `evidence_ref` pending, and
  `manual_scenario_or_na` names the scenario for manual checks or N/A.
- `assumptions_and_defaults`: confirmed defaults and remaining guesses that do
  not change behaviour.
- `open_material_questions`: open decisions and guesses that would change
  behaviour, scope, or acceptance. Ask the person to confirm them; they never
  enter `entries` as accepted criteria.
- `non_goals`: the out-of-scope list.

Spec approval settles the product decisions it records; it authorizes no
implementation. Workflow's own scope, verification selection, and plan
approval apply unchanged. For a product with no repository yet, or one that is
not software (an enclosure, a circuit board, a printed part), give the person
the spec and name the next step that fits it, such as a technical plan,
a prototype, or a supplier quote, instead of forcing a Workflow handoff.
