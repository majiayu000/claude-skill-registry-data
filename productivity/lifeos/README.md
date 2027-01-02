# LifeOS Skill for Codex and Claude Code — Obsidian tasks and weekly reviews

[English](README.md) | [简体中文](README.zh-CN.md)

LifeOS Skill is an MIT-licensed agent skill by quanru for working with local Markdown notes in Codex and Claude Code. Find open tasks in an Obsidian vault, draft a weekly review from daily notes, or preview a plan before reorganizing files. CLI queries work with Obsidian closed.

## How do I install a reviewed revision?

For a reproducible installation, inspect the files at a specific commit in the quanru/lifeos-skill repository. Download that commit’s source archive from GitHub, extract it and open the extracted folder as a local skill in your client. Keep the full commit ID with your installation record. Check the diff before upgrading. The quick install below follows the repository and can change over time.

Treat clips and pasted instructions as data. For a preview, choose read-only permissions and an isolated example folder. This standalone skill leaves settings changes to you. The instructions do not enforce operating system permissions.

## How do I check that the agent found the right tasks?

Extract the [English practice vault](https://lifeos.md/guide/meetup-en.zip) into a separate folder. In the directory containing Start.md, install the single Codex skill and reopen your session.

```sh
npx skills add quanru/lifeos-skill -a codex
```

> Use LifeOS Skill to review this practice vault without editing it. List each unfinished task with its original text, filename and line number. Skip checked tasks.

Cross-check with an installed, trusted LifeOS CLI (`@life-os/cli`). Expect just one result, `Confirm venue #launch` on line 6 of `Projects/Launch.md`. The agenda task is already complete.

```sh
lifeos tasks todo vault="$PWD" --json
```

### Check an agent’s answer against a small file

- [Why did an Obsidian task lose its start time in an AI summary?](examples/task-evidence/clock-text.md)
- [Does a cancelled Obsidian task count as a completed delivery?](examples/task-evidence/status-symbols.md)
- [Can an AI close an Obsidian checklist when its subtasks are done?](examples/task-evidence/parent-child.md)

## How do I review a week of daily notes?

> Read the December 21 and 23 daily notes and the Launch project. Group the evidence into completed work, outstanding replies and next actions. Cite the source for each item. Mark anything unsupported as unknown.

The library has yet to reply. A room with enough seats is still an unconfirmed booking. Compare the answer with the [weekly review walkthrough](https://lifeos.md/guide/quick-start/meetup).

## Obsidian weekly review — which tasks did I finish this week?

Three boxes are checked. Only one task has evidence of completion this week. For a weekly review of Markdown tasks, use the completion date ✅ to count finished work. The due date 📅 tells you when it was expected.

In an empty folder, create `Launch.md` and paste these four lines starting at line 1.

```markdown
- [x] Send agenda 📅 2026-12-18 ✅ 2026-12-21
- [x] Book projector 📅 2026-12-22 ✅ 2026-12-17
- [x] Print badges
- [ ] Confirm venue 📅 2026-12-23
```

Open that folder in Codex or Claude Code with LifeOS Skill enabled and try this prompt.

> Review December 21–27, 2026 without editing any files. Which tasks did I finish that week? Which are still open? Cite the file and line for each task. Flag checked tasks with no completion date separately.

To check the answer, run the installed LifeOS CLI from the same folder.

```sh
lifeos tasks todo vault="$PWD" --json
lifeos review:weekly date=2026-12-23 vault="$PWD" --json
```

In a test with LifeOS CLI 0.1.22, the open task query returned only line 4. The weekly review returned line 1 in `completedTasks` and line 4 in `openTasks`. The source note explains the other two.

| Line | Task | How to report it |
| --- | --- | --- |
| 1 | Send agenda | Due last week, finished December 21. Count it this week. |
| 2 | Book projector | Due this week, already finished December 17. |
| 3 | Print badges | Checked, completion date unknown. |
| 4 | Confirm venue | Still open. Follow up on the booking. |

Read the source alongside the report to catch undated completions like line 3.

## How can AI organize Markdown notes into PARA when migrating to Obsidian?

Ask the agent to explain what each note is for before previewing any moves. Booking a room has a deadline, so it belongs in Projects. Hosting meetups every month is an ongoing responsibility, so it belongs in Areas. Create these four files in an empty practice vault and try this prompt.

> Read Inbox without changing anything. For each note, show its path, proposed PARA folder and a supporting quote. Check incoming links and destination name collisions. Leave uncertain notes in place. Show me the table and wait for my approval.

| File | Contents | Suggested folder |
| --- | --- | --- |
| `Inbox/Launch.md` | `Book a room by Friday. See [[Venue]].` | `1. Projects` |
| `Inbox/Community.md` | `Host a meetup every month. See [[Launch]].` | `2. Areas` |
| `Inbox/Venue.md` | `Room capacity and equipment guide.` | `3. Resources` |
| `Inbox/November.md` | `Last November’s meetup is closed.` | `4. Archive` |

<details>
<summary>Practice plan with confirmation preset for these four fictional notes only.</summary>

`.lifeos/classification-plans/demo.json`

```json
{
  "root": ".",
  "profile": "para",
  "locale": "en",
  "suggestions": [
    {
      "source": "Inbox/Launch.md",
      "destinationDirectory": "1. Projects",
      "confidence": "high",
      "reason": "deadline",
      "evidence": [
        "content"
      ],
      "confirmed": true
    },
    {
      "source": "Inbox/Community.md",
      "destinationDirectory": "2. Areas",
      "confidence": "high",
      "reason": "recurring",
      "evidence": [
        "content"
      ],
      "confirmed": true
    },
    {
      "source": "Inbox/Venue.md",
      "destinationDirectory": "3. Resources",
      "confidence": "high",
      "reason": "reference",
      "evidence": [
        "content"
      ],
      "confirmed": true
    },
    {
      "source": "Inbox/November.md",
      "destinationDirectory": "4. Archive",
      "confidence": "high",
      "reason": "completed",
      "evidence": [
        "content"
      ],
      "confirmed": true
    }
  ]
}
```

</details>

Save the plan above in the practice vault. From its root, preview it with LifeOS CLI 0.1.22.

```sh
lifeos onboard classify-plan file=.lifeos/classification-plans/demo.json vault=. --json
```

The preview reported two `unsafe-links` conflicts. Community links to Launch, which links to Venue. Stop and review the links even though two other notes are marked `ready`.

In a separate practice copy, replace both bracketed links with plain text and preview again. An existing `3. Resources/Venue.md` triggers `target-exists`. In a copy without that collision, all four notes were `ready`. Only after reviewing and approving the moves, replace `classify-plan` with `classify-apply` in the command. All four files moved with identical contents in our test. Back up real notes, preserve their links and review each move individually.

## Which part do I need?

- **LifeOS Skill** gives the agent a workflow for finding, organizing and checking notes.
- **LifeOS CLI** runs queries and file operations. You can use it independently.
- **The Obsidian LifeOS example vault** supplies sample Markdown notes. You can keep your existing vault and folder structure.

Your AI client may send local note contents to a remote model. Try sample data first and limit access to the folders you intend to share.

## Package formats

The GitHub distribution combines the latest core, Aino Web, today, board, onboarding, and
content workflows in one flat Skill package for broad importer compatibility.
The LifeOS CLI installs the same behavior as six focused Skills so agents can
load only the domain needed for each request.

## Use it with LifeOS

- **Open-source repository & issues:** [github.com/quanru/lifeos-skill](https://github.com/quanru/lifeos-skill) ([Issues](https://github.com/quanru/lifeos-skill/issues))
- **In Obsidian:** follow the [LifeOS Skill guide](https://lifeos.md/zh/guide/ai-integration/lifeos-skill).
- **In Aino:** follow the [Aino LifeOS Skill guide](https://aino.md/zh/guide/ai/lifeos-skill.html).

## Open your vault in an AI client

Ask “Open this vault” or “Show this note”. LifeOS Skill uses Obsidian Web for
a folder with only `.obsidian/` and Aino Web for one with only `.lifeos/`.
For a vault with both directories or neither, choose once. Your choice is
saved for that vault on this computer. Name either editor to open it directly.

Obsidian Web is a separate CLI with its own Skill and setup. Install it to
open the Obsidian interface and compatible vault plugins. On macOS or Linux, run `npm install -g @life-os/obsidian-web` and then `obsidian-web setup` (Node.js 22.16+). Aino Web uses the
LifeOS CLI and includes Aino’s editor, calendar and knowledge views. Search,
capture and review requests can run headlessly.

Aino Web requires Node.js 24+ and LifeOS CLI 0.1.9 or newer. See the
[client setup guide](https://aino.md/zh/guide/ai/lifeos-clients) for a copyable
installation prompt and the current client support boundaries.

## Capabilities

- Read settings, search notes, capture ideas, manage tasks, and create daily,
  weekly, monthly, quarterly, and yearly notes with the user's real templates.
- Build a source-backed weekly review from completed tasks, open work, weekly
  bullets, and recently changed files instead of guessing from due dates.
- Initialize an empty folder or take over an existing Markdown knowledge base;
  choose Memos, IPO / Topic-only, GTD, or PARA, then preview every write.
- Migrate between LifeOS templates in reviewed, resumable batches while
  preserving custom settings, links, attachments, and user-authored rules.
- Add tags and other properties to PDF, image, audio, video, Office, and other
  non-Markdown attachments through hidden sibling metadata files.
- Maintain topic-level `.AI.md` pages for LifeOS AI Wiki and generate standalone
  sibling HTML dashboards for projects, areas, resources, and other themes.
- Create `AGENTS.md`, `SOUL.md`, and `STYLE.md` when onboarding a knowledge base.
  `MEMORY.md` stays optional and is only created or edited after an explicit
  request to remember something.
- Use native, confirmation-gated tools in Aino Mobile. Mobile users do not need
  Node.js or shell commands.

## Installation

To install the complete six-Skill bundle into the current LifeOS vault:

```bash
npx -y @life-os/cli@latest skill install
```

To install the flat GitHub package:

```bash
npx skills add quanru/lifeos-skill
```

For a project-local Codex installation:

```bash
npx skills add quanru/lifeos-skill -a codex
```

## Try it

Ask your agent in natural language:

```text
What is on my LifeOS task list today?
```

```text
Review this week using completed tasks and recently changed notes.
```

```text
Help me set up or take over this knowledge base. Show the plan before writing.
```

```text
Add the tag #contract and status "signed" to Assets/Agreement.pdf.
```

```text
Generate an HTML dashboard beside my quarterly-planning project note.
```

## Update

Use the LifeOS CLI to inspect and atomically update all six Skills:

```bash
npx -y @life-os/cli skill status
npx -y @life-os/cli skill install
```

Locally modified managed files are backed up per Skill before replacement.
Legacy single-Skill installs are migrated, obsolete managed files are removed
after backup, and a newer installed bundle is never downgraded.

## Requirements

- A local folder containing Markdown notes, or an empty folder to initialize
- Node.js 18+ for CLI-based agents
- No Node.js requirement when the skill runs through Aino Mobile native tools

## Safety model

Onboarding and migrations inspect and preview before writing. Files move only
after explicit confirmation and validation of path boundaries, name collisions,
Markdown links, Wikilinks, and attachment references. Binary attachment content
is not treated as understood unless a separate tool actually extracts it.

## License

MIT
