---
name: simplify
description: "Check: use when the code a piece of work changed should be cut back, behaviour unchanged: old paths left behind, unused code, duplicates. Produces fewer lines, tests green. Not for a whole codebase (simplify-rework)."
---

**The tool**: `T="npx -y swarmstorm@2"`, then `$T <tool> …`; Node 22.5 or later.

**The range is the context**: a commit range's diff and messages say what each change replaced, so the pass reads them instead of exploring. Delete, never rewrite.

0. **The baseline**: the full test suite, and the verify that judged the work if there was one, run on `<head>` before any cut, results kept.
1. **Read the range** (`git log <base>..<head>` and its diff) and list the candidates: a path a change superseded, code left without a caller (no name match outside its file), two implementations of one concern. Check each one's reach (`references/reach.md`); a reached candidate is dropped.
2. **One pass per candidate**: a dead path as `references/path.md` says, a duplicate as `references/consolidate.md` says; candidates sharing no file run in parallel, each in its own worktree, placed as the `swarm-board` skill's `references/machine.md` says. Removals on a cheaper model, consolidations on a strong one.
3. **Net lines per pass** with `$T net-lines` (`code -<n> +<n>`, tests apart): a pass that did not go negative is reverted, and every added code line is justified in its report.
4. **Parity**: the full suite, then the verify of step 0, written on the spot from the last verify's steps or the range's done-whens when the work had none. A pass that broke parity is reverted, never patched.
5. **The summary**: one row per pass (what went, why, commit, `code -<n> +<n>`), the total, the reason for every `code +`, parity before and after (or "not verified"), what was left and why.

- **A pass is one candidate**; simplifying the survivor while removing is a second pass.
- **Two implementations of one concern**: choose one, or record why they are different concerns.
- **No new dependency without the person's yes.**
- **Stay inside the range's files and what they reach**; a finding beyond is named in the summary.
