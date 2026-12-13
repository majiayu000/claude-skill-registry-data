---
name: writing-skills
license: MIT
description: Use when creating, editing, or reviewing a skill file.
---


## Iron Law

```
YOU MUST: VERIFY ALL SIX GATE ELEMENTS BEFORE SHIPPING ANY SKILL. No exceptions.
```

Violating the letter of this rule is violating the spirit of this rule.

**Announce at start:** "I am using the writing-skills skill to [create/edit/review] the [skill-name] skill."

Shipped text uses American spelling.

---

## BEFORE PROCEEDING

Before creating, editing, or shipping any skill or agent template:

1. **Creating a new skill?** Invoked in >=1% of sessions, and owns a domain that no skill in the session's available-skills list already owns?
   - [+] -> proceed
   - [-] -> write a reference doc in the relevant skill's `references/` instead; do not create a skill

2. **6-element anatomy check** -- all 6 MUST be present (full schemas in `references/SKILL_ANATOMY_ELEMENTS.md`):
   - FRONTMATTER: `name` + `description` starting with "Use when..."; quote a description that holds a colon followed by a space, ends with a colon, has a # after a space or tab, or starts with #
   - IRON LAW: ALL CAPS rule + "Violating the letter..." line + "YOU MUST" + "No exceptions."
   - ANNOUNCEMENT: `**Announce at start:** "I am using the [skill] to [purpose]."`
   - GATE FUNCTION: `## BEFORE PROCEEDING` with numbered conditions + [+]/[-] branches
   - RATIONALIZATION TABLE: `## Rationalization Prevention` with >=5 rows
   - RED FLAGS -> STOP: a `Red Flags -- STOP` section with >=5 items, each naming a trigger and a concrete STOP action
   - Not all 6 present -> add the missing element now; do not proceed until all 6 are in place.

3. **Alexandrian form check** -- every rule with more than one application context, or any rule that could be misapplied in an edge case, MUST answer Context + Forces. See `references/SKILL_ANATOMY_ELEMENTS.md`.
   - Not met -> identify which rules lack Context/Forces; add them before proceeding.

4. **Compressing a skill?** For every ban or prohibited phrase in SKILL.md, verify its safe substitute is also in SKILL.md -- not only in a references/ file.
   - [+] Ban and substitute co-located in SKILL.md -> proceed
   - [-] Substitute is only in references/ -> move the substitute into SKILL.md before shipping.

5. **Modifying anatomy elements OR adding a Red Flag about anatomy format?** Read `references/SKILL_ANATOMY_ELEMENTS.md` before writing or editing. When the Red Flag makes a format assertion ("MUST be inside/outside X", "MUST appear in Y position"), cite the specific line from `SKILL_ANATOMY_ELEMENTS.md`.
   - Not met -> stop. Read `references/SKILL_ANATOMY_ELEMENTS.md` now. Do not write the Red Flag until the canonical position is verified and cited.

6. **Auditing existing skills?** Load `skill-reviewer` agent template; inject 4 reference files; one agent per skill directory (reviews `SKILL.md` + all `references/` files).
   - Not following -> read `references/DISPATCH_PATTERN.md` before dispatching any review agents.

7. **Adding, removing, or renaming a reference file?** Ensure `references/INDEX.md` exists and is updated to reflect the change. Follow `references/REFERENCE_INDEX_FORMAT.md` for the required YAML frontmatter, file table, and Related section.
   - [+] INDEX.md exists and lists this file -> proceed
   - [-] INDEX.md missing or stale -> create or update it before committing

8. **Editing a permissive or exception clause?** Write down the concrete evasion sentence the clause could admit, then check the new wording against that sentence verbatim -- not against whether it merely reads as clearer. Ask whether the clause grants any permission the surrounding rule withholds; if no, delete the clause instead of rewording it. Apply the same evasion-sentence check to a reviewer's proposed replacement wording before folding it in.
   - [+] New wording fails the evasion sentence (does not admit it) -> proceed
   - [-] New wording admits the evasion sentence, or the clause grants no permission the rule needs -> delete the clause, or rewrite until it fails the evasion sentence

9. **Relocating items out of a count-floored section (Red Flags >=5, Rationalization >=5)?** Re-count the section items were moved FROM after the move, and backfill it to the floor with true general analogs written inline in SKILL.md before dispatching review. A Red Flag or Rationalization row is never moved to a reference file; only rationale may move there. If the relocation moves scoped content inline into the same file, measure the scoped-term grep count before and after -- inline relocation can increase the scoped footprint instead of shrinking it.
   - [+] Rationale moved out to a reference file, rows stay inline, source section meets its floor, scoped-term count did not increase -> proceed
   - [+] Scoped content moved inline in the same file, scoped-term count did not increase, source section meets its floor -> proceed
   - [-] A count-floored section (Red Flags or Rationalization) is now below its floor, or the scoped-term footprint increased -> backfill the section inline in SKILL.md; never move its rows to a reference file.
10. **Routing change?** A routing change covers every skill whose frontmatter triggers on the same signal. Check the full checklist in `references/REVIEW_INSTRUCTIONS.md` Step 2.
   - [+] every skill that triggers on the signal is covered -> proceed
   - [-] a routing change leaves a skill whose frontmatter triggers on the same signal uncovered -> grep every skill's frontmatter for the signal and cover each hit

11. **No temporary weakening of a check main enforces.** A change that removes, skips or weakens a check main enforces is not made as a temporary step: the replacement work is done in the same PR, or the change is dropped. A check main enforces is any CI check, or any skill enforcement text on main (Iron Law, BEFORE PROCEEDING items, Red Flag and Rationalization rows, Gate Function). A same-PR removal or weakening, even a permanent one, needs the owner's ruling.
   - [-] Check removed or weakened as a temporary step -> do the replacement work in this PR or drop the change; a same-PR removal -> stop and get the owner's ruling

12. **Enforcement text is never cut for size.** Enforcement text (Iron Law, BEFORE PROCEEDING items, Red Flag and Rationalization rows, Gate Function) is never cut or moved to a reference file to meet a size target. Red Flag and Rationalization rows stay inline in SKILL.md. Rationale may still move to references/.
   - [-] Enforcement cut or moved for size -> restore it inline

13. **Shortening, rewording, or adding a rule line to a skill?** Before shipping, run the old-versus-new eval comparison of `references/SKILL_EVAL_COMPARISON.md` for a shortened or reworded line, and name the failing case for an added rule line.
   - A rule line is added only for a case that fails without the skill: write the case, show the no-skill failure, then add the rule line.
   - A rule line added to an agent file follows the same rule: write the case that fails without the line and show the failing run before the line is added.
   - After an earlier comparison, test a change on its targeted cases first: 5 runs per case until each passes 5 of 5, then the 15-run and 30-run stages, then the whole suite; run the pre-ship check before each ship.
   - A pair with 0 passes in both arms, or all passes in both arms, is not evidence that the new text keeps the behavior.
   - [-] No comparison record for a shortened or reworded line, no failing case for an added rule line, or a confirmed LOSS -> do not ship the change

[+] All met -> proceed
[-] Any unmet -> see the "Not met ->" instruction on the failing condition above

---

## Red Flags -- STOP

- Creating a skill for a pattern in fewer than 1% of sessions -- **STOP. Write a reference doc instead.**
- Description field contains "covers", "enforces", "provides", "includes" -- **STOP. Rewrite to "Use when [conditions]."**
- Description starts with "Use when [trigger]" but continues with workflow clauses ("to conduct", "to produce", "to generate", "to create", "to interview") -- **STOP. End the description at the triggering condition. Drop all "to [verb]" workflow suffixes.**
- Iron Law lacks "letter/spirit" line -- **STOP. Add "Violating the letter of this rule is violating the spirit of this rule." now.**
- Iron Law letter/spirit line is inside the backtick block -- **STOP. The "Violating the letter..." line MUST appear OUTSIDE the backtick fence, immediately after the closing backtick.**
- Iron Law lacks "YOU MUST" and "No exceptions." -- **STOP. Both phrases are required. Add them.**
- No BEFORE PROCEEDING gate -- **STOP. Add a gate with explicit [+]/[-] branches before shipping.**
- No rationalization table -- **STOP. Add >=5 rows now. A skill without one is a suggestion.**
- Skill contains "should", "prefer", "consider" -- **STOP. Replace every instance with MUST, DO NOT, or an explicit imperative.**
- Skill or reference file contains non-ASCII characters -- **STOP. Replace non-ASCII arrows, em/en-dashes, math operators, and box-drawing chars with ASCII equivalents (-> -- - <= >= != | - +) before committing.**
- Skill frontmatter contains a `version:` field -- **STOP. Remove it. Skills carry no version field; git history is the version record. Never write a bump-the-skill-version step into a Definition of Done or checklist.**
- Skill or reference file states a behavioral claim about a command or tool ("command X does Y") that was reasoned about rather than run -- **STOP. Verify it by running the command, per the honesty skill's evidence rules; a reasoned-not-run claim is an unverified claim.**
- Adding a rule line to a skill with no case that fails without it -- **STOP. Write the case and show the no-skill failure first; a case the model passes with no skill text gets no line.**
- Adding a rule line to an agent file with no case that fails without it -- **STOP. Write the case and show its failing run first; a case the model passes without the line gets no line.**

---

## Rationalization Prevention

| Excuse | Reality |
|--------|---------|
| "The description is good enough as-is" | If it mentions what the skill does (not when to use it), models will follow the description instead of reading the skill |
| "Letter/spirit line is redundant" | It explicitly closes the rationalization that "technically I followed the rule" |
| "Rationalization tables are overkill" | They are the highest return-on-investment element -- they name and counter excuses before they occur |
| "This pattern only comes up occasionally" | Occasional patterns belong in a reference doc, not a skill. Skills loaded in every session cost context budget and dilute signal value. |
| "I'll add the gate function later" | A skill without a gate is a suggestion, not a constraint |
| "Context and Forces are extra writing overhead" | Rules without context misfire in edge cases. The overhead forces clarity about when the rule applies. |
| "This rule could just live in the hook or per-turn context instead of a skill" | Identical content enforces worse as ambient per-turn text -- it habituates into wallpaper with no auditable loaded state. Keep hot-path text a minimal tripwire that forces a `Skill` call; keep rule bodies in the skill itself; keep rationale and why-text in the skill's own references/ files; recovery from mid-session drift is re-invoking the skill, not re-injecting text. |
| "We can dedup this by pointing to another skill's table instead of duplicating it" | Never replace a skill's enforcement content (ban tables, gates, Red Flags, rationalization rows) with a pointer to another skill's material -- a dangling pointer enforces nothing, a drifted duplicate still enforces. Accept the duplication and align copies at review time; peer listings in a Related Skills section are still fine. |
| "The line is obviously right, so it needs no failing case" | A line for a behavior the model already shows costs tokens and is unmeasured; run the no-skill case and add the line only when it fails |

---

Related skills: `documentation`, `self-evaluation`; dispatch the `skill-reviewer` agent per `references/DISPATCH_PATTERN.md`.

## References

- `references/SKILL_ANATOMY_ELEMENTS.md` -- full element schemas, bad/good examples, rationale, Alexandrian Pattern Form guide
- `references/SIZE_AND_COMPRESSION.md` -- token count targets, compression rules, line limits
- `references/VOICE_AUTHORITY_RULES.md` -- authority table, Absolute Path Rule, Acronym Rule, Jargon Rule
- `references/MODEL_COMPATIBILITY.md` -- patterns most likely to be skipped by lower-end models
- `references/REVIEW_INSTRUCTIONS.md` -- review process, checklist, qualitative questions, return format; injected into `skill-reviewer` agent at dispatch time
- `references/DISPATCH_PATTERN.md` -- step-by-step dispatch instructions; read before auditing any skill
- `references/TIERED_REFERENCE_MODEL.md` -- how to structure skills with universal + paradigm-specific reference tiers; read when a skill needs conditional reference loading
- `references/SKILL_EVAL_COMPARISON.md` -- procedure for comparing a shortened or reworded skill against its prior text; read before shipping an edit that shortens or rewords a skill
- `references/REFERENCE_INDEX_FORMAT.md` -- required format for references/INDEX.md files (YAML frontmatter, file table, Related section); read before creating or updating any INDEX.md
