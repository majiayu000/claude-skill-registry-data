---
name: tech-writing
description: Use when writing or revising technical documentation or error messages.
metadata:
  version: "1.0.1"
---

# Technical writing

Choose the reference that addresses the reader's task. For a guide, start with what the reader needs to do. For an error message, start with what went wrong and how the reader can recover.

## Technical documentation

### Plan a document

- [Audience](./one/audience.md): Read when identifying who will use the documentation, what they already know, and what they still need to learn.
- [Documents](./one/documents.md): Read when defining a document's scope and intended audience, writing its opening summary, or ordering sections around readers' needs.
- [Organizing large docs](./two/large-docs.md): Read when deciding whether to split a large guide into several pages or when readers need better navigation through a long document or site.

### Edit the prose

- [Self-editing](./two/editing.md): Read when planning how to revise your own draft, check it against a style guide, or get a useful peer edit.
- [Paragraphs](./one/paragraphs.md): Read when a paragraph buries its main point, mixes topics, or leaves readers wondering what something is, why it matters, or how it works.
- [Lists and tables](./one/lists-and-tables.md): Read when choosing between prose, lists, and tables, editing list items, introducing a list or table, or checking table readability.
- [Words](./one/words.md): Read when defining unfamiliar terms, introducing acronyms, standardizing names in a document, or clarifying what a pronoun refers to.
- [Active voice](./one/active-voice.md): Read when checking for passive voice, rewriting a sentence to name who acts, or deciding whether passive voice suits a research report.
- [Clear sentences](./one/clear-sentences.md): Read when vague verbs, openings like “there is,” or unnecessary modifiers obscure what a sentence means.
- [Short sentences](./one/short-sentences.md): Read when a sentence packs in several ideas, uses more words than it needs, or needs a choice between “that” and “which.”
- [Punctuation](./one/punctuation.md): Read when deciding how to use a comma, semicolon, colon, or parentheses in a sentence.

### Illustrate a document

- [Illustrating](./two/illustrations.md): Read when creating or revising a diagram or screenshot, writing its caption, or deciding which details to highlight or remove.
- [Creating sample code](./two/sample-code.md): Read when writing or reviewing code that readers should be able to run, understand, and adapt.

## Error messages

### Explain the problem

- [Identify the cause](./error-messages/identify-the-cause.md): Read when an error message needs to explain exactly what went wrong.
- [Identify the user's invalid inputs](./error-messages/invalid-inputs.md): Read when an error involves a user-supplied value and the message needs to identify which value caused it.
- [Specify requirements and constraints](./error-messages/specify-requirements.md): Read when the error depends on a rule the user needs to know, such as a size limit, a permission requirement, or a required format.

### Explain the solution

- [Explain how to fix the problem](./error-messages/show-fix.md): Read when the cause is known and the message needs to tell the user what to do next.
- [Provide examples](./error-messages/provide-examples.md): Read when a sample value or worked example would help the user apply the fix.

### Revise a message

- [Be concise](./error-messages/be-concise.md): Read when shortening an error message whose key information is buried in redundant wording.
- [Avoid double negatives](./error-messages/avoid-double-negatives.md): Read when two negatives in an error message make it hard to tell what the user must do or what the system allows.
- [Write for the target audience](./error-messages/target-audience.md): Read when choosing how much technical detail or jargon an error message should use for the people who will see it.
- [Use terminology consistently](./error-messages/use-terminology-consistently.md): Read when different messages name the same thing differently or report the same problem in conflicting ways.
- [Format error messages](./error-messages/format-for-readability.md): Read when deciding where to display an error message, how to make it stand out, or whether to link to or reveal more detail on demand.
- [Set the right tone](./error-messages/set-tone.md): Read when revising an error message that sounds blaming, overly apologetic, or flippant, or when turning a reprimand into a constructive instruction.

### Design error reporting

- [General error handling rules](./error-messages/error-handling.md): Read when deciding how software should raise, report, or log failures and preserve their underlying causes.
- [Additional guidelines for back-end engineers](./error-messages/back-end.md): Read when including an error code in a back-end message or choosing a stable error identifier for log searches.
