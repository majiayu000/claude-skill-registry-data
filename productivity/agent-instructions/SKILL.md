---
name: agent-instructions
description: Use when creating, revising, pruning, or auditing instructions for an Agent, such as Skills, AGENTS.md files, Prompts, and Playbooks, or when guiding or correcting Agent behavior.
metadata:
  version: "1.0.4"
---

Agent Instructions are written for an Agent to read and follow. They include Skills, `AGENTS.md` files, Prompts, Playbooks, Tool and MCP descriptions, subagent instructions, and documents loaded by reference. When writing instructions, first identify what the user wants the Agent to do and under what circumstances. See the [glossary](./glossary.md) for the terms used here.

## Context Loading

### Instruction Formats

- [Custom Instructions](./references/custom-instructions.md): Read when writing or maintaining `AGENTS.md`, system prompts, or other Custom Instructions, or when deciding where a standing convention belongs and when it should load.
- [Skill](./references/skill.md): Read when turning a method into a Skill, revising an existing Skill, or designing how several Skills work together.
- [Prompt](./references/prompt.md): Read when drafting a task request, correcting work in progress, handing a task to another Agent, or turning similar requests into a reusable template.
- [Playbook](./references/playbook.md): Read when turning an existing practice into a reusable workflow, designing a workflow for a new kind of work, or revising one based on feedback from use.
- [Tool Description](./references/tool.md): Read when writing or revising what an Agent sees about a tool: when to select it, where its arguments come from, what a call does, and what the result tells the caller.

### Trigger

A **Trigger** tells an Agent when to load a set of instructions on its own. When writing a Trigger, identify the decision the Agent needs to make and the clues it will already have at that point.

A Skill's `description` is a typical Trigger. For a Skill the model can discover on its own, the system prompt includes the Skill's name and `description`. The body has yet to be loaded. The Agent relies mainly on the name and `description` to judge whether it needs the Skill for the current task and when to read it. Write the `description` in terms of when to use the Skill. If the user switches to manual invocation, the same description helps them choose.

A Trigger matters only when the Agent decides whether to load the instructions. Skills and Playbooks that the Agent can read on demand are examples. The Harness determines when to load standing Custom Instructions and when to inject Tool Descriptions and Hints. Those materials can still tell the Agent when to call a tool or take an action. That decision comes after the material has entered the context.

Put the Trigger where the Agent can see it before making the decision. The user's initial request may provide enough clues. Other needs arise as the task progresses. For example, `code-design` points the Agent to the “leave breathe” principle when it is about to decide what guarantees to give callers. Several entries can lead to the same material. Write the Trigger at each entry for the decision the Agent faces there.

When writing a Trigger for existing material, work back from the body to identify which tasks should reach it through this entry. Look across its sections and distinguish requests a user might make separately from steps in a single task. For separate requests, word the Trigger so the Agent can recognize when each applies. For steps in one task, naming the task is enough. Once you have a draft, pick a situation the body covers that the Trigger does not explicitly mention. Would a reader find the material from that wording? Then work in the other direction: take the action named in the Trigger as a request and check whether the body actually teaches the reader how to do it.

Word the Trigger so the Agent can distinguish requests that call for the material from similar requests that belong elsewhere. Compare “Write up the agreed design for the person taking over tomorrow” with “Compare the tradeoffs between these designs for now.” The first calls for the method for writing a Spec; the second calls for further discussion. Both mention a design. The difference is whether the user wants to hand it over now. To calibrate a Trigger, use requests that do not name the material and observe what the Agent actually selects and reads. Judge separately how well it uses what it read.

Wording also affects the strength of a Trigger. `Always` emphasizes that the Agent should load the material whenever the stated conditions hold, which generally makes loading more likely. `Only` restricts loading to the stated conditions and generally makes it less likely elsewhere. RFC 2119 terms such as `MUST` and `SHOULD NOT` also express the direction and strength of a requirement. These words influence the model's judgment. Whether it actually loads the material depends on the full wording and the context at the time.

### Pointer

A **Pointer** appears in the Agent's current context, points to material it has yet to load, and tells it when to read that material.

A Pointer usually contains a reference and a Trigger. For example: `When investigating why the Agent skipped a step, read [Diagnosis](./references/doctor.md)`. The link text describes the material's purpose, the destination gives its location, and the condition before the link tells the Agent when to read it. The same material can apply in several situations. Different tasks may follow different Pointers into their respective branches.

The Agent uses the wording of a Pointer to decide whether the current task calls for the material. Write a clear, accurate Trigger that tells the Agent when to read the material and reflects its actual purpose. “Consult as necessary” leaves the condition vague. The Agent has to guess what counts as necessary and may miss material it needs.

**Progressive disclosure** lets the Agent follow Pointers and load context as needed, without reading every document to complete one task. The key is the information hierarchy. Keep guidance shared by all branches in the main document. Put details needed only in a particular branch on its reference page.

## Structure

### Splitting

**Splitting** means moving a relatively self-contained part of a set of instructions into a separate file. When that part is long and applies only in certain situations, a separate file lets the Agent read it on demand. Keep together the rule, conditions, and exceptions the Agent needs to make a single decision.

Short instructions are usually better kept together. If the Agent needs all the paragraphs every time it acts, it can read them in order on one page. Spreading them over several files adds lookups and makes a passage easier to miss.

A self-contained topic can have its own reference page for the Agent to consult when the question arises. In a large Skill, each topic may be short, yet putting them all in the main document makes every task load material it has little use for. For example, `code-design` explains in its main document how to derive a design from actual usage. It gives topics such as the builder pattern and resource lifecycles their own pages. A design may draw on several topics or need only the main document.

Split by branch when different tasks call for different methods. Keep shared decisions in the main document and place instructions specific to a branch in its own file. For example, when writing a Skill, decide whether the user should invoke it by name or the Agent should select it based on the task. Writing a Playbook requires working out which activities depend on others. The Agent can go straight to the method for the instructions it is writing.

Split by sequence when different stages of a task need different information. Later steps can then wait until the current step is complete before the Agent loads them. If the Agent regularly starts the next step too early, first clarify what counts as completing the current one. Separate files do not automatically isolate context. Once both files are loaded, the Agent has already seen the later steps. When the person or Agent doing the current stage should see only that stage's work, the later work can go to a separate session.

Material in a separate file can serve as a reference page, with one or more entries pointing to it when needed. Give a method its own Skill entry only when the user needs to invoke it independently or the Agent needs to discover it directly from a request.

### Hierarchy

**Hierarchy** expresses how the parts of a set of instructions relate to one another. Items at the same level are peers; a level below expands on an item above it. Sections can express hierarchy within a file, and directories can express it across files.

Within a file, a heading's name and level work together. The name tells the reader what the section covers; the level tells them which section it belongs to. For example, this document places Splitting, Hierarchy, and Cost of Use side by side under Structure. Putting Cost of Use under Splitting would suggest that it covers only the cost of splitting files. Arrange peer sections in a convenient reading order. Their order represents an execution sequence only when the activities actually depend on one another in that order.

The directory hierarchy shows how files are grouped. Pointers determine the path the Agent follows to read them. For example, `code-design` keeps the builder pattern in its design patterns directory and resource lifecycles in its approaches directory. A maintainer can find related material by category. An Agent can go directly to the reference page from the line in the main document that describes its current problem. Directory depth and the number of links the Agent has to follow are different things.

Add a level only when the parent describes what its children have in common. Items that are peers can remain at the same level. Read just the headings and directory names: can a reader tell roughly what each item covers and where to look for a particular instruction?

### Cost of Use

**Cost of Use** is the effort and resources people and Agents spend finding, reading, and applying instructions. When comparing two ways to organize material, consider how the Agent will find it on tasks that need it and what it costs on other tasks.

Material that loads by default takes up context and consumes both tokens and attention each time it loads. If a long migration guide is part of the main document, the Agent loads the guide every time it reads that document. Move the guide to a reference page and only a Pointer needs to stay in the main document. The Agent then pays the cost of reading the details only on migration tasks.

Reading on demand takes work: the Agent has to find the material and decide whether to read it. If a rule sits behind several layers of indexes, each choice gives the Agent another chance to miss it. A one-sentence requirement that applies almost every time usually belongs where the Agent acts on it. Putting it there saves a lookup each time. With manual invocation, the user has to remember what material exists and when to call for it. That cost is worth paying when the decision belongs to the user.

The content itself determines how much each reading costs. Every detail in a long reference page may matter to the task at hand. An equally long page may have just two useful paragraphs, leaving the Agent to sift through the rest to find the requirements. Splitting the page out of the main document reduces how often the Agent reads it on unrelated tasks. Pruning the page itself saves tokens and attention each time the Agent does read it.

The cost of content degradation grows as poor material spreads through reuse. If a report presents speculation as a finding, notes, instructions, and research reports based on it can each become a source for later work. Over time, the original source can be hard to identify. Even after someone corrects it, the documents that drew on it can still shape what others write. As those documents multiply, readers are more likely to find a poor source first. Even reliable material takes more work to recognize and verify. Skipping one check can leave many readers to reassess the same claim and redo work that relied on it.

## Steering

### Leading Word

A **Leading Word** is a word or phrase that brings to mind a concept the model learned during pretraining so the Agent can use it to reason and act.

When a task calls for a familiar method or convention, name the method or use the notation the model already knows. In a planning task, "split the work into vertical slices" prompts the Agent to consider whether each slice delivers a user scenario end to end. To state a requirement, use RFC 2119's `MUST` directly. The model is familiar with its meaning in specifications.

A familiar form of expression can also carry over to another domain. Even if the meeting notes are an ordinary document, `SELECT action_item FROM meeting_notes WHERE owner = 'Li'` tells the Agent what to do. The SQL structure conveys that it should find Li's action items in the notes.

A Leading Word works like a compressed file. The author supplies a term, and the model uses what it already knows to unpack a whole line of reasoning. A term is especially useful when the model knows the method but tends to overlook it on tasks like the one at hand. For example, mentioning "Bayesian optimization" during planning can prompt the Agent to reconsider which question is most worth asking whenever new evidence comes in. The term carries several ideas at once: the current judgment is uncertain, asking a question can yield evidence, and that evidence can change what to ask next.

A well-chosen Leading Word may also improve the quality of the output. One possible explanation is that the model encountered the term in specialist writing during pretraining. Seeing it in the current context may bring a line of reasoning to mind that the model would otherwise overlook. To judge the effect, compare the results of the same task with and without the term. Does the work produced with the term better meet the task requirements?

When several expressions mean the same thing, prefer the one the user normally uses. To ask an Agent to watch a merge request until its checks pass, one user might say `loop until`, another `monitor`, and another `babysit`. If the user normally says "babysit this MR," use `babysit` in the instructions too. The next time the user makes the request in their own words, the Agent can more easily connect it to the project's convention. Spell out any meaning specific to the project. For example, when first defining what `babysit` entails, say who to notify if a check fails.

Look for Leading Words in the user's corrections. The last time the Agent overlooked something, which word from the user helped it see what to do? Put that word where the Agent needs to make the judgment. Wherever the same concept applies, reuse the term and keep the full explanation in one place.

### Wording

Effective **Wording** makes clear what the author wants the Agent to do. Organize paragraphs in the order the reader needs the ideas. Within each sentence, use precise terms for the action and the conditions under which it applies.

#### Paragraphs

State the main point of each paragraph in its first sentence. A reader should be able to get the gist of the paragraph from that sentence alone. The opening sentence of a section should state the main point of the whole section.

One way to develop a point is to answer three questions. Start with **WHAT** the reader needs to know, explain **WHY** it matters, then show **HOW** to apply it. When the paragraph explains a claim, the third question can instead ask **HOW** to judge whether the claim holds.

Keep each paragraph focused on its current topic. Avoid previewing later topics or recapping earlier ones. During revision, identify what each sentence contributes to the topic. Move a sentence that develops a different topic to the relevant paragraph. Delete it if it belongs nowhere in the document.

Order the material to reflect how its parts relate. Identify what the reader needs to know before each part will make sense. If a decision depends on a condition, state the condition before explaining how to decide. Present alternatives in an order that makes them easy to compare. Use steps only for actions that must be performed in sequence.

Examples are optional. When a point needs one, explain the point and why it matters first. Use the example at the end of the paragraph to show how to apply the point or judge whether the claim holds. Give the example only as much space as its purpose warrants. When background, terminology, and details about the case dominate the paragraph, the reader may take the case as the subject and the general principle as background. During revision, temporarily remove the example and check whether the remaining text explains the point and why it matters. When restoring the example, keep only the details that help the reader understand or apply the point.

#### Sentences

Prefer affirmative wording that states the action the Agent should take. A list of prohibitions leaves the Agent to infer which of the remaining actions the author intends. Never combine an affirmative statement and a negative statement in the same sentence. State any necessary prohibition in a separate sentence.

Wording is accurate when the terms identify the object, action, or relationship that matters to the decision. An incidental feature of one task can appear to be a reliable guide if the Agent gets the expected result in that case. When the feature and the actual deciding condition no longer coincide, relying on the feature can lead to the wrong decision. During revision, check which of the two the chosen term describes. For example, whether a relative path from one Skill reaches another depends on where their installation directories are relative to each other.

The wording of a rule should cover exactly the cases where it applies. Too narrow a scope leaves out cases the rule should cover. Too broad a scope can lead the Agent to apply the rule to the wrong task. Distinguish a reason for a recommendation from a condition that limits it. One scenario can show why a recommendation is useful. Before restricting it to that scenario, consider where else it applies. When reviewing a qualifier, look first for cases outside the stated condition that the rule should cover, then for cases inside it that should be excluded.

### Boundary

A **Boundary** defines the constraints the Agent must respect and the choices it can make independently.

A task can specify just the outcome or also prescribe how to achieve it. When only the outcome is constrained, state the conditions the result must meet and leave the method to the Agent. When the task specifies an execution plan, the Agent should follow the methods, steps, and sequence it prescribes. For example, a request to polish a draft can require the Agent to preserve agreed terminology while leaving sentence and paragraph structure to its judgment.

When instructions need to specify permissions, state which actions are authorized by default. For actions that need separate approval, name who can grant it. If most approaches within the authorized scope are acceptable, listing the few prohibited ones is usually clearer than enumerating every permitted option. For example, a user may ask the Agent to show a preview first and write the changes to the file only with the user's explicit approval.

### Completion Criteria

**Completion Criteria** define what counts as finished work. Start with the outcome the user requested, then state what result the recipient can check to tell whether the work is complete.

A criterion is clear when it distinguishes finished work from unfinished work. Specify the deliverable or the state to reach, and identify the evidence the recipient can check. For example, a document link check is complete when every link has a recorded result and the location of each broken link is identified.

A completion criterion sets the breadth and depth of the work by specifying which items to cover and how closely to examine each one. A deliverable can be easy to verify and still cover only part of the task. For example, when assessing the impact of a field change on callers, a list shows which callers were identified. Requiring a finding for each caller, with evidence for whether it is affected, makes the impact assessment itself part of the criterion.

When a phase is complete, check the original request for work that remains. If the next actions are authorized and their prerequisites are in place, the Agent should continue until the task meets its completion criteria. For example, an actionable plan can be the final deliverable when the user asks for a plan. When the user asks for implementation, the same plan is an intermediate result.

If work stops early, report the reason for stopping separately from the progress made. When a concrete blocker or an agreed limit ends the attempt, return the available results and identify the criteria that remain unmet. If the work is paused, state what input or decision is needed to resume.

## Maintenance

- [Audit](./references/audit.md): Read when checking existing instructions for accuracy, usability, or duplication, or when using evidence about usage, context cost, and task outcomes to decide what to keep or change.
- [Diagnosis](./references/doctor.md): Read when explaining why an Agent acted differently than expected on one task, investigating recurring rework across tasks, or reviewing an existing diagnosis.

### Pruning

**Pruning** means removing redundant content from Agent Instructions while preserving the guidance they provide.

Maintain each piece of information in one place: its **source of truth**. Other places that need it can refer to it by name or link. Repeating the same meaning consumes context and undermines change locality: a change in one place requires edits to every copy.

Repeated or similar passages are a sign to consider pruning. Ask yourself: if I change this passage, what else must I edit to keep the accounts consistent? For example, if several documents in a knowledge base explain the same concept, keep its definition in one place and refer to that definition wherever the concept comes up.

The working environment is also a source of truth. The project's dependencies, available scripts, and directory layout can usually be found by reading one file or running one command. Restating those facts in instructions amounts to maintaining a cache. Keeping that cache in context pays off only when the lookup is costly.

A keyword may be enough to cue knowledge the model already has. As models evolve, a method that once needed a detailed explanation may become familiar enough for the Agent to act on its name alone. At that point, the explanation can go and the keyword can stay.

Judge pruning by what happens afterward: does the Agent still take the intended action under the same circumstances?

### Bootstrap

**Bootstrap** means applying the method taught by a set of instructions to the instructions themselves, or using it to review actual work produced by following them.

This Skill should follow its own writing guidance. For example, Wording says to state a paragraph's main point in its first sentence. When revising this Skill, read just the first sentence of each paragraph and see whether it gives you the gist. If you have to read further to learn what a paragraph is about, revise its opening.

When reviewing your own work, return to the original request and source material. For example, a diagnostic guide can supply the method for reviewing a real diagnosis made with that guide. Check which findings the sources support, retain those findings, and correct mistaken attributions. If the diagnosis holds up, explaining why it should stand is enough.

When this review reveals a problem, decide whether to revise the work or the instructions. If the requirement is clear and the work departs from it, correct the passage or action that went astray. Revisit the instructions when following them still readily leads to a poor judgment. Look for a requirement that is ambiguous, missing, or wrong.
