---
name: aiview
description: "For agents: use when a document is made for the person to read and react to as it evolves: a board, plan, prototype, review or report; or to register, open, list, move or retire one. Not for code or config."
user-invocable: false
---

**aiview is the local viewer and index for the documents an agent writes for a person to read.** The tool: `T="npx -y swarmstorm@2"`, then `$T aiview <verb>`; Node 22.5 or later. `$T aiview --help` lists every verb; every verb takes `--json`, preferred when parsing. On a new machine, or when `npx` fails: `references/setup.md`.

**Every document lives in the data home** (`$SWARMSTORM_HOME`, or `swarmstorm_appdata` in the home directory), under `docs/<project>/`, never in a repository; a location the person states wins.

## Making a document

```sh
F=$($T aiview path 2026-08-24-topic.brainstorm.md)   # the path, joined for this OS; --project <slug> for another
# write the document at $F
$T aiview open "$F" --tag <topic>                    # registers it, starts the server, prints the URL
```

- **Ask the tool for the path**, never build one by hand.
- **`open`'s last line says what the person now sees**: tell them that and nothing more.
- **Name `YYYY-MM-DD-<topic>.<kind>.md`**, the date when the work started (`--started <ISO>` when it began before the file).
- **Kind is mandatory**, from the name or `--kind`: `brainstorm`, `plan`, `task`, `module`, `reference`, `prototype`, `workbench`, `pr-analysis`, `report`, `pdf`, `long-horizon`, `roadmap` (one per project), `sketch`.
- **A tag names a topic, never the project**; reuse a spelling `list` already shows.
- **One `--group <slug>` per piece of work**, titled once with `--group-title`; a plan's group is `<topic>-plan`, shared with its task documents only.
- **One document per subject**: iterate the file, never a v2; a rejected variant is removed from the index. Fix metadata with `update`; scratch files stay unregistered.
- **A project is a folder of the data home**: refile with `move <ref> --project <slug>`; to declare one, or when `status --json` shows no `cwdProject`: `references/projects.md`.

## While the work runs

- **`pending add <doc> --label <L>`** puts a card at the head of a document for each unit of work still running, `pending done` removes it; one per subagent on a fan-out, closed on failure too (`references/pending.md`).
- **`show <prototype> --component <Name>… [--variant <v>]`** lights those components in the person's tab until the next `show` or `show --done`; `components <prototype>` lists the names it accepts. When to point: the `point-at` skill.
- **A document a person reads cold** opens on a part written for them: `references/human-part.md`. Describing the viewer to the person: `references/viewer.md`.

**A skill that produces documents says "through the `aiview` skill"** and states only its document's kind, tags, group and start time; command syntax stays here. Documents stay local, never a claude.ai artifact; `open` and `serve --detach` daemonise, never a background task to watch.
