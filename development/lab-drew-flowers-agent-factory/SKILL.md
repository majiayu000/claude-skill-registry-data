---
name: lab
description: Explore a design with the owner before it's ready for /shape. Enumerate the things involved and how they interact, choose how deep each interaction goes, then agree, build and review small throwaway experiments until the design can be written as testable criteria. The lab keeps a system catalog, an interaction matrix and a journal per topic, so the work builds up across sessions. Use only when the owner asks to explore, whiteboard, spike, prototype or try out an idea, a behaviour or how systems interact, or says yes to an offer to run it, such as the offer that /shape makes for a question it can't settle on paper. A builder, a lander or a verifier never invokes it.
argument-hint: "[topic or question]"
---

# Lab

The factory can only build what someone can describe. Some designs can't be described yet: nobody knows whether retries will rescue a struggling service or bury it until they've seen it, or which of three approaches holds up under load until it's been measured. The lab is where the owner and you find out, in experiments cheap enough to throw away.

You work together. The owner leads the thinking and decides; you widen it, build the experiments and show the evidence. Two things go wrong without care. Topics snowball, because every interaction pulls in another system and every disappointing result invites a deeper fix. And your defaults look like the owner's decisions. So surface every expansion, mark everything you contributed, and let the owner's intent set the depth. Your own pull is towards simulating more: resist it, and keep the shallow option in front of the owner.

Topic: $ARGUMENTS

## Where the lab lives

The lab is the directory holding `LAB.md`: this repo's root, or the path in the `## Lab` section of the product's `CLAUDE.md`. If that path is missing on this machine, clone the lab from the remote the section names, or ask the owner where it is.

```
<lab>/
  LAB.md                intent, system catalog, interaction matrix, feedback loops, topics
  topics/<slug>.md      one journal per topic
  topics/<slug>/        the evidence its decisions rest on, and the topic's model, its .cfg file and the runner's output
  sandbox/              shared model code that grows as systems are adopted
  experiments/<slug>/   one small runner per experiment, using the sandbox (a model check has none of its own here)
  out/                  generated evidence: regenerable, not committed
```

If there's no lab, ask the owner where it goes: a directory in the product repo, or its own repo or folder beside it. A separate repo suits a lab that will outgrow the product's tooling, or a trunk that refuses direct pushes. Then run `bash ${CLAUDE_SKILL_DIR}/tools/setup.sh <lab-dir> [product-repo]`, and set up the firewall.

### The firewall

Lab code is evidence, not product code. It never reaches the product except as decisions, invariants, reference material and the model of a topic, all carried by `/shape`. Make sure the product can't pick it up by accident:

- The product build must not compile it. For example, .NET projects compile every `.cs` file below them, so exclude the lab (`<Compile Remove="lab/**" />`) or keep it outside the project folder. Tools that scan the whole tree, such as bundlers, test runners and linters, need the lab excluded too.
- If the product has `.factory/config`, add the lab path to `PROTECTED`, so factory PRs that touch it wait for the owner.

The setup script adds a `## Lab` section to the product's `CLAUDE.md` that tells every agent the same.

## Workflow

Keep the topic's journal current after every step, so a session can stop anywhere and resume. Commit and push lab changes as you go.

1. **Read** `LAB.md`, the topic's journal if one exists (then resume where it stopped), the journals of topics that share its systems, and the `## Intent` section of each spec in the product's specs directory, if it exists. The Derivation line of [Experiment cards](#experiment-cards) names that directory. Start a new journal from `${CLAUDE_SKILL_DIR}/templates/topic.md`.
2. **Frame it.** Agree the topic and the question in one or two sentences. Anchor it to intent: what kind of product this is and how much depth it wants. If `LAB.md` has no intent yet, get it now in the owner's words, because every later choice is judged against it.
3. **Diverge.** Enumerate the properties of each thing involved, then how each pair interacts. The owner leads. Add breadth: how the real-world thing behaves, how other designs have handled it, edge cases, and how a user could abuse it. Write it in the journal, marking each item you added with `(agent)`, so the owner can see what's theirs.
4. **Watch for expansion.** When an interaction pulls in a new system (retries pull in rate limiting, then backoff, then autoscaling), name it and ask the owner to **adopt** it, **defer** it, or **stub** it as a fixed rule for now. Record the answer in `LAB.md`'s catalog. Never let a topic grow silently.
5. **Set the fidelity** of each interaction with the owner. This is intent, not yours to choose:
   - **Scripted:** a fixed outcome. "A failed job is retried once." It needs a decision, not an experiment.
   - **Rule-based:** local rules on simple state. "A job that fails three times goes to the dead-letter queue."
   - **Simulated:** quantities and thresholds. "Retries back off with jitter, and the rate limiter sheds load above its threshold."

   Record each in the matrix. Offer the shallowest fidelity first. For each rule-based or simulated interaction, ask the owner whether they know its outcome. Each one whose outcome the owner doesn't know needs an experiment.
6. **Agree an experiment card** (see [Experiment cards](#experiment-cards)) before building anything. The next sentence is for each experiment that isn't a model check. If the owner's topic has no number in digits, first ask the owner which number in the specs the experiment tests, and wait for the answer, also when the owner has told you to build. When the question names two or more options, the card has a variant for each option. Words of the owner that tell you to build or run the experiment, such as "let's try it", are the agreement: write the card with your choices marked `(agent)`, tell the owner what you chose, and build. The owner can still change them at review.
7. **Build and run it.** Build the smallest model that answers the card. For a model check, follow `${CLAUDE_SKILL_DIR}/references/model-checks.md`: it puts no runner in `experiments/<slug>/`. For each other experiment, put reusable model code in `sandbox/` and the runner in `experiments/<slug>/`, and keep it seeded and deterministic. Run the card's sanity checks and controls before trusting anything, and produce the evidence the card names. See `${CLAUDE_SKILL_DIR}/references/evidence.md` and, for simulations, `${CLAUDE_SKILL_DIR}/references/systems.md`. Stay within the card: its Model line, or the Promises and Paths lines of a model check, say what the model is. Change the code only to make it do what the words of those lines say. A value of a parameter inside a range that the card's Model or Variants line gives is within the card. Record each change to the code and each such value on the card under Deviations, and why. For each other change, such as a new mechanism or a system that those lines don't name, stop: report what you have, and agree a new card. If the card turns out to be wrong, stop and agree a new one.
8. **Review together.** Show the evidence (Read images yourself, and point the owner to files they can open), then say what you saw against the hypothesis. Lead with surprises. With each result, offer a scripted or rule-based way to get the outcome alongside any deeper fix, so the owner can choose less depth as easily as more. The owner decides: answered, revise and rerun, a new card, simplify, park, or drop it. Record the result and decision on the card, copy the evidence the decision rests on into `topics/<slug>/`, and update the catalog, matrix and loops.

   **Watch for depth.** Step 4 catches new systems; this catches a topic going deeper on the same one. Before proposing a new mechanism to fix the last result, or once one system has had three cards, stop and ask the owner whether the topic still serves the intent, and whether the interaction could be scripted or rule-based instead. The owner may go on, simplify, or **park** it: a parked topic or system keeps a **Resume** note in its journal (where it stopped, what was tried, what to try next) and its status in `LAB.md` becomes `parked`.
9. **Graduate** when the topic is ready (below). Write its handoff, set its status to `ready`, then ask the owner whether to take it to `/shape` now, and wait for their answer. On a yes, invoke the `shape` skill with the topic. Shape sets it to `handed off`.

Not every topic reaches step 9. A topic that answers "no, keep it simple" is a good result: record the decision and close it. A topic parked to come back to later is a good result too.

## Ready for shape

A topic is ready when:

- its behaviour can be written as observable criteria, including the invariants an experiment confirmed;
- its key parameters are known within a range;
- the owner calls each open question cheap to change, or has marked it as judged by feel, which shape will label `risk:high`.

Write the handoff in the journal, and invoke the `ste` skill on it, because `/shape` reads it in a later session with none of this one's context:

- **Intent:** the owner's words, quoted.
- **Decisions:** including fidelity per interaction, and what was deferred or stubbed.
- **Invariants:** testable properties with bounds and how to measure them. "Across 500 seeds, queue depth never exceeds 10,000 jobs after a 60-second outage."
- **Parameters:** the ranges that worked, and what broke outside them.
- **Judged by feel:** what tests can't prove.
- **Model:** the topic's model, if it has one: the lab paths of its `.tla` file, its `.cfg` file and the runner's output, with the commit.
- **Reference:** for each result that the owner asks to keep as reference, the algorithm as pseudocode or a short spec, with the lab path and commit. It informs the issues and never replaces their criteria.
- **Open:** anything left, each cheap to change.

## Experiment cards

```markdown
### E3: Does exponential backoff prevent a retry storm after an outage?
- **Question:** one question, answerable by this experiment alone.
- **Derivation:** the derivation of each number that the experiment tests: each number in digits in the owner's topic or, if the topic has none, each number in the owner's answer to the question of step 6. If the topic has no number in digits and the owner's answer has none either, quote the owner's answer here, and write `The experiment tests no number of the specs.` For each number, search each file in the product's specs directory for it: `SPECS_DIR` in `.factory/config`, `docs/specs` by default. Then write one of these, by what the search found:
  - A line of a spec's `Derived from the core` section contains the number: quote that spec's Core, then copy each line of that section, whole and in order. A step from the Core to the number can be on a line that doesn't contain the number.
  - No line of a `Derived from the core` section contains the number: write `The spec gives no derivation of <the number>.`, and write no steps of your own.
- **Expect:** if the idea holds, we'll see …; if not, we'll see ….
- **Model:** what's in, what's faked, what's left out.
- **Variants:** what's compared side by side, if anything.
- **Evidence:** what gets produced, e.g. 20 seeds × 3 variants as a contact sheet, a chart of queue depth per tick.
- **Checks:** what must always hold (every job is completed, failed or still queued, never lost), every run ending before the tick cap, and the control (the same run without retries).
- **Deviations:** anything run differently from the card, and why. Leave out if none.
- **Time-box:** when to stop and report, answered or not.
- **Result:** after the run, what we saw, linking the evidence.
- **Decision:** the owner's call.
```

A **model check** is a type of experiment. `${CLAUDE_SKILL_DIR}/references/model-checks.md` says what a model check is, when it fits and how to run it. Read it before you agree the card. The card has these lines in place of the Model and Variants lines:

- **Promises:** each rule that holds after every path, in the owner's words.
- **Paths:** each way in which the state changes.

The rules about a number don't apply to a model check: ask for no number, and give the card no Derivation line. The topic's model, its `.cfg` file and the runner's output are in `topics/<slug>/`. The shared `${CLAUDE_SKILL_DIR}/tools/check-model.sh` takes the place of a runner in `experiments/<slug>/`.

## LAB.md

`LAB.md` holds what every topic shares. Keep it short, because every session reads it.

- **Intent:** what the product is and how deep it wants to go, in the owner's words.
- **Systems:** each system with its state, status (adopted, deferred, stubbed, parked) and the topic that owns it.
- **Interaction matrix:** row acts on column. Each cell holds a short rule and its fidelity, `—` for no interaction by decision, or `?` for not yet explored. A `?` is a question for a future topic. A row or column of `—` is a system nothing interacts with, which is worth asking about when emergence is the goal.
- **Feedback loops:** each loop as a chain of effects, marked reinforcing or balancing, with the experiment that confirmed it. A reinforcing loop with nothing to balance it is a runaway.
- **Topics:** each topic's status: open, parked, ready or handed off.

[Diagrams](../shape/SKILL.md#diagrams) of `shape` says how to sketch a diagram, and when to offer the owner a private page.
