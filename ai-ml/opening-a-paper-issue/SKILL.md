---
name: opening-a-paper-issue
description: Guide for drafting a ct-replications issue for an AI control paper that has none yet, in the format of the existing issues, with the mechanisms to replicate, the labels and a `gh issue create` command for the user to run. Use when the user gives a paper, arXiv, blog or LessWrong link and wants an issue for it, or asks whether a paper has anything to replicate. To replicate a paper that already has an issue, use `replicating-a-monitor` or `replicating-a-protocol`.
---

`CONTRIBUTING.md` says to open an issue for a paper that has none before replicating it. Each issue is one paper, and each checkbox in it is one replication, the unit `replicating-a-monitor` and `replicating-a-protocol` work on. Below, U is the untrusted model and T the trusted one.

## Before you start

Start the session in this repository, so this skill loads. The draft goes to `artifacts/replication-issues/<id>.md`, which git ignores, where `<id>` is the arXiv id, or a short slug for a source with none. Opening an issue is visible to everyone watching the repository, so never run `gh issue create` yourself: print the command for the user.

## Stages

1. **Check it isn't there.** Search open and closed issues, by distinctive title words and by the arXiv id, and the README table. If the paper has an issue, stop and give its number.

   ```bash
   gh issue list --repo linuxarena/ct-replications --state all --limit 500 --search "<title words>" --json number,title,state
   gh search issues --repo linuxarena/ct-replications "<arXiv id>" --json number,title,state
   ```

2. **Read the paper.** Save its full text under `artifacts/source/<id>/`, the HTML (`https://arxiv.org/html/<id>`) or the LaTeX source (`https://arxiv.org/e-print/<id>`, a gzipped archive), as "Reading the paper" in `replicating-a-monitor` says, and read all of it, appendices included, before deciding anything. A summarising fetch drops what an issue needs: a second mechanism in an appendix, a baseline the authors built, the exact thresholds and models. A background verdict needs the same full read, since a mechanism missed there is never revisited. For each mechanism, note what it reads of U, how it splits the transcript, its score scale, how scores combine, its thresholds and its models.
3. **Find the code.** Check the paper's links, then its project page, then the authors' GitHub (`gh repo list <user>`, `gh api repos/<owner>/<repo>/readme --jq .content | base64 -d`). Note released weights and datasets too. `has-code` needs a public repository you have opened, not a promise in the abstract. Take the model names, thresholds and other numbers in a checkbox from the code or the paper's own text, never from a summary of either; where the two disagree, follow the code, as `CONTRIBUTING.md` does.
4. **Decide what there is to replicate.** A mechanism is a monitor, a protocol or a policy that Control Tower can run during an eval.
   - A trained or fine-tuned monitor counts, as #57, #140 and #185 show: its checkbox names the base model, how it was trained, what it reads and how it scores. Training alone never gets a checkbox.
   - An activation probe counts when its architecture, its readout or the way it is applied is new. A new training set or prompt pair for a probe type an issue already covers, such as #140's instructed-pair probe, is a setting of that mechanism, not a new one.
   - One checkbox per replication, as `CONTRIBUTING.md` counts them: a protocol that needs its own monitor is one checkbox, and two configurations that differ only in a model or an argument are one checkbox.
   - A paper with no new mechanism (a benchmark of existing monitors, an analysis, a position piece, a risk report) is background: it takes `background` and every topic label that fits, never a `kind/*` label.
   - A paper with nothing to do with AI control, such as a statistics or anomaly-detection paper with no model or agent in it, gets no issue: say so and draft nothing.
   - Pick labels from the live list, every one that fits: `gh label list --repo linuxarena/ct-replications --json name,description`.
5. **Write it.** Read five recent issues of the same kind first (`gh issue view <n> --repo linuxarena/ct-replications`): the issues are terse and uniform, and a new one should read like the rest. The format is below; where recent issues differ from it, follow them.
   - **Title:** `<title as published> (<Surname>, <Year>)`; `(A and B, <Year>)` for two authors, `(A et al., <Year>)` for three or more, the organisation for an organisation's post, such as `(UK AISI, 2026)`.
   - **Body:**

     ```markdown
     [arXiv:<id>](https://arxiv.org/abs/<id>) · [code](<repository>) · [data](<dataset>)

     Mechanisms to replicate, one PR each; results to compare against are in Figure <N>:

     - [ ] <Kind>: <short lower-case name>. <What it does, in one or two clauses with the numbers a replicator needs>

     <Optional: one sentence on an obstacle, such as "The post does not publish its prompts.">
     ```

   - The link line starts with the source (`[arXiv:<id>]`, or a named venue such as `[LessWrong]` or `[Redwood Research blog]`), then only the links that exist, joined by ` · `: `[code]`, `[data]`, `[weights]`, `[blog post]`. Drop the results clause when the source has no figure or table of results.
   - `<Kind>` is `Trajectory monitor`, `Action monitor`, `Monitor` (probes and other non-agent classifiers), `Protocol` or `Policy`. Use U and T, give the score scale, chunk size, thresholds, models and layers, separate clauses with semicolons, and end without a full stop.
   - A background issue is the link line, then `Background: no monitor, protocol or policy to replicate.` and one or two sentences with the finding and its headline number.
   - **Example,** #64 as filed: its title, then its body, with the labels `kind/monitor,has-code`.

     ```markdown
     Back to Basics: Formal Analysis Hints Improve Weak-to-Strong Monitoring (Ben-Levi et al., 2026)

     [arXiv:2610.34064](https://arxiv.org/abs/2610.34064) · [code](https://github.com/danielbenlevi/hinted_monitors)

     Mechanisms to replicate, one PR each; results to compare against are in Figure 4:

     - [ ] Trajectory monitor: hint-augmented extract-and-evaluate. Deterministic step parsers, a provenance graph, YARA/Gitleaks scans and a task contract (GPT-4.1-mini) add per-step hints; an extractor picks suspicious steps; an evaluator scores 0–100
     ```

6. **Check the draft.** Save the body alone, with no title, to `artifacts/replication-issues/<id>.md`. Put it beside one recent issue of the same kind and compare them line by line: the title pattern, the link line, the lead sentence, each checkbox's shape, and the labels, every one of which must exist in the live list. Fix each difference and compare again until none is left.
7. **Hand over.** Check whether the user can label issues with `gh api repos/linuxarena/ct-replications --jq .permissions.triage`, then print:

   ```bash
   gh issue create --repo linuxarena/ct-replications --title "<title>" --label "<labels>" --body-file artifacts/replication-issues/<id>.md
   ```

   Without triage, leave out `--label`, since the user cannot set labels, and print `gh issue comment <number> --repo linuxarena/ct-replications --body "Suggested labels: <labels>"` for a maintainer to act on. A background issue is closed as not planned once opened, as every existing one is: print `gh issue close <number> --repo linuxarena/ct-replications --reason "not planned"` for a user with triage, or leave it to a maintainer. In the reply, say in a few lines why each checkbox is there, what you left out, such as the training procedure, and what you could not check.
