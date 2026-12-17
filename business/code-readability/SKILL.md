---
name: code-readability
description: Review or improve code readability. Identify what makes code hard to follow and choose changes that preserve behavior.
metadata:
  language: en
  translation_of: code-readability-cn
  version: 0.1.0
---

## Identify reading obstacles

Start with the question the reader needs to answer. Point to the exact code and explain what makes it hard to follow. Report only obstacles supported by evidence.

| Cost | Where does the reader get stuck? | Evidence | Try first |
|---|---|---|---|
| Guessing | What does this term mean? | Overloaded names, bare boolean arguments, unclear units or bounds | Use domain terms, specify units, and give distinct operations explicit names. |
| Memory | What must the reader still remember here? | Reassignments, distant flags, nested conditions | Narrow scope, group statements by stage, and handle special cases with guard clauses. |
| Reasoning | How do these operations express a rule? | Mixed negations, scattered conditions, business steps mixed with low-level details | Name intermediate conclusions, split conditions, and extract a function if its name conveys the intent. |
| Navigation | Which definitions must the reader open to answer one question? | Pass-through layers, scattered logic, implicit callback chains | Order code for reading, collapse redundant forwarding, and keep coordination rules together. |
| Background knowledge | What external fact explains this choice? | Implicit protocols, time zone conventions, compatibility constraints, exceptions | Check the source. Record contracts, rationale, and boundaries in interfaces, tests, or comments. |

## Choose a change

Choose the smallest change that removes the obstacle. Explain what work it saves the reader and what burden it adds. Leave the code alone if the benefit is unclear.

| Expert guidance | Ask | How to decide |
|---|---|---|
| Naming by Boswell and Foucher, ubiquitous language by Evans | What might the reader misunderstand? What term do domain experts use? | Check existing terminology. Include details that rule out misreadings and omit implementation details. |
| Reading order and statement grouping by Kent Beck | Does information appear when the reader needs it? | Try paragraph breaks for a continuous sequence. Preserve initialization behavior when moving declarations. |
| Abstraction levels by Robert C. Martin, intent and implementation by Fowler | Can the reader skip the extracted implementation? | Extract when a name captures a stable rule. Keep the expression local if the reader would immediately open the function. |
| Command-query separation by Meyer, flag arguments by Fowler | Can the reader predict the operation and its side effects at the call site? | Make intent explicit. Report changes to public interfaces, atomicity, or calling protocols as separate design proposals. |
| Information hiding by Parnas, deep modules by Ousterhout | Which decision can the module own alone? | Hide details callers can ignore. Keep the contract they need visible. |
| Comments by Ousterhout | Which facts remain unclear after reading the implementation? | Use names to express local intent. Cite the basis for external constraints and flag unknowns. |
| Behavior examples by North and Matts, concepts and synchronizations by Jackson and Meng | What else happens after a user action? | Describe the precondition, action, and outcome. For hard-to-trace interactions, identify where readers should find the rule. |

For reviews, give advice only. When asked to edit, preserve behavior, reread from the same entry point, run relevant tests, and report the results.

## References

- [Naming](https://www.oreilly.com/library/view/the-art-of/9781449318482/index.html) · [Ubiquitous language](https://martinfowler.com/bliki/UbiquitousLanguage.html)
- [Reading order](https://www.oreilly.com/library/view/tidy-first/9781098151232/ch05.html) · [Chunk statements](https://www.oreilly.com/library/view/tidy-first/9781098151232/ch11.html)
- [Abstraction levels](https://www.informit.com/content/images/9780132350884/samplepages/9780132350884.pdf) · [Intent and implementation](https://martinfowler.com/bliki/FunctionLength.html)
- [Command-query separation](https://martinfowler.com/bliki/CommandQuerySeparation.html) · [Flag arguments](https://martinfowler.com/bliki/FlagArgument.html)
- [Information hiding](https://www.cs.lafayette.edu/~gexia/cs301/resources/parnas.html) · [Deep modules](https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lecture.php?topic=modularDesign)
- [Comments](https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lecture.php?topic=comments)
- [Behavior examples](https://martinfowler.com/bliki/GivenWhenThen.html) · [Concepts and synchronizations](https://essenceofsoftware.com/posts/wysiwid/)
