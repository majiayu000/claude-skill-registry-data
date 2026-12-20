---
name: reframe
description: 'Use when a user wants the established expert terms for what they are building, analogies from neighboring fields that solved the same shape of problem, and their description rewritten with verified citations. Not for explaining one supplied concept or rewriting prose without adding domain vocabulary.'
---

# Reframe with domain vocabulary

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Teach the user the established expert terms for what they are building, borrow useful vocabulary from neighboring fields that solved the same shape of problem, surface concerns they omitted, and rewrite their description in those terms.

This skill is read-only. It makes no file, VCS, credential, paid, published, deployed, or remote mutations. The only outward reads are read-only web search and URL fetch calls (using the session's web search or URL read tool, or `curl`) to open public reference pages and verify citations.

## Start from primary material

Read the user's own files, code, and written description before naming anything. Do not work from a secondhand summary when the primary files or description are available.

If neither a description nor a file or code target is supplied, ask once for what they are building and stop until they answer.

This step is done when the user's primary files, code, or written description have been read, or when you have asked once for a missing target and stopped.

## Separate ambiguous problems first

If the user's description could refer to more than one distinct problem, list the two or three candidate problems before teaching terms:

- Name each candidate with the single established term that identifies it.
- State the concrete, observable sign that separates it from the other candidates.

Then choose the most likely problem, state why you picked it, and run the steps below for that problem alone.

This step is done when either the description maps cleanly to one problem, or the 2 to 3 candidate problems, their separating signs, and the single chosen problem with rationale are written down.

## Build the vocabulary and rewrite

Work through these four parts in order, with no padding:

1. Give 8 to 12 established terms, ranked by how much each term would change what gets built. For each term provide:
   - The term and its meaning in one plain sentence.
   - The exact part of the user's code or description it names.
   - One real project, paper, or system that uses the term in that exact sense, with a candidate source link to verify in the next step.
   - One concrete design question, search, or instruction the term unlocks.
2. Pick 2 or 3 neighboring fields that solved the same shape of problem under different names. For each field state what carries over, where the analogy breaks down, and which terms return to the user's problem.
3. Name the unmentioned concerns, failure modes, or constraints the user did not raise that materially affect what gets built.
4. Rewrite the user's original description using the new terms while keeping their actual scope and goal intact.

This step is done when all four parts are drafted: 8 to 12 ranked terms with candidate references, 2 to 3 neighboring fields with carryover, breakdown, and returning terms, omitted concerns, and the rewritten description.

## Verify every citation

Open every candidate link with the session's read-only web search or URL read tool (or `curl`) and confirm the source uses the term in the claimed sense. If a link cannot be confirmed, replace it with another primary source you open and confirm; if none is found, drop the unconfirmed link and mark that term's reference as unverified. Never invent a URL or present a remembered reference as checked.

If network access or web-read tools are unavailable, say so explicitly, include no unverified URLs, and mark named projects, papers, or systems as unverified from local context.

This step is done when every included URL is opened and confirmed (with any unconfirmable link dropped and its reference marked unverified), or when offline status is stated with zero URLs and all references marked unverified.

## Stop conditions

- Missing target: neither a description nor files were supplied; ask once and stop.
- Unverifiable citation: drop the unconfirmed link instead of shipping an unchecked reference.
- Complete run: hand back the ambiguity split (when needed), 8 to 12 ranked terms with confirmed citations (or unconfirmable references explicitly marked unverified, or an explicit offline note with zero invented URLs), 2 to 3 neighboring fields with carryover and breakdown, omitted concerns, and the rewritten description.
