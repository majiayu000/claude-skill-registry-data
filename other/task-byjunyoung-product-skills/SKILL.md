---
name: task
description: Turns a request or a finding into a task with done conditions, files it as a ticket, keeps lists in step. Triggers - "/product:task", "일감 초안 잡아줘", "일감 등록해줘", "완료 조건 써줘", "이 스레드로 일감 만들어줘", "티켓 갱신해줘", "일감 동기화해줘", "draft a task from this thread", "file this task as a ticket", "write the done conditions", "reconcile the tasks".
allowed-tools: Agent, AskUserQuestion, Read, Write, Edit, Bash, mcp__claude_ai_Notion__notion-fetch, mcp__claude_ai_Notion__notion-search, mcp__claude_ai_Notion__notion-create-pages, mcp__claude_ai_Notion__notion-update-page, mcp__claude_ai_Notion__notion-query-data-sources, mcp__claude_ai_Notion__notion-get-users, mcp__claude_ai_Slack__slack_read_thread, mcp__claude_ai_Slack__slack_read_channel, mcp__plugin_figma_figma__get_metadata
---

# product:task — one task, from the request to the ticket

**Part of a plugin.** The scripts this skill runs ship beside it under `${CLAUDE_PLUGIN_ROOT}`. If that path does not resolve, this file was installed on its own: stop and say the whole plugin is needed, rather than improvising what the scripts do.

A task has a **record**, where it is planned (a file in `./tasks` unless the settings say otherwise), and may have a **ticket**, in the tracker engineering works in. The **contract**, the done conditions and the QA steps, says when it is finished.

| Mode | Does | Read |
|---|---|---|
| `draft <source>` | Sorts a request into a record | [`draft.md`](draft.md) |
| `publish <record> --contract` | Writes the done conditions and QA steps, into the ticket or, with no tracker, into the record | [`contract.md`](contract.md) |
| `publish <record>` | Files the record as a ticket, or updates the one it has | [`publish.md`](publish.md), [`filing.md`](filing.md) |
| `publish <record> --template` | Brings one ticket back to the tracker's own template | [`template-pass.md`](template-pass.md) |
| `sync [mine]` | Compares both lists and proposes what to put right | [`sync.md`](sync.md), [`filing.md`](filing.md) |

Where tasks are kept in the tracker and nowhere else, read [`tracker-alone.md`](tracker-alone.md) before the mode's document: it says what changes.

## When to invoke

- A thread, a page, a conversation or a review finding has to become a task
- A task has to say when it is finished, or has to reach engineering as a ticket
- The task list and the tracker may have drifted apart
- **`/product:review` listed tasks that have to change** with the spec or the design

## When NOT to invoke

- Writing what the product has to do → `/product:prd`
- Repairing what a review found, now → `/product:design`
- Recording what was done today → `/product:worklog`
- Checking a running build against the done conditions → `/product:qa`

Without a mode word the request decides. Ask only when it is still unclear.

## A review's list of tasks

Each kind has its way, and all of them share one preview that shows every line before and after. What `waits` on a finding is left out until that is settled.

| Kind in the list | What is done |
|---|---|
| `behind`, `line missing`, `line without ground` | `publish <record> --contract`, section 7 of `contract.md`: the contract that is there is reconciled. **A ticked line that changes loses its tick**, and the preview says so |
| `answered` | The open question goes, and the answer goes where it belongs: the scope, or a condition |
| `link` | The one property or row is corrected |
| `scope` | A preview of its own: what stays, and what moves to which task |
| `no task`, `finished before the change` | `draft`, with the entry, and for the second a link to the finished one |

## A level of a device's build plan

One level of `build-plan.md` (`/product:build`) is one task: its question is the scope, *yes looks like* the done condition, *no looks like* and *stops or changes* go under the notes, and the parts are linked and not copied. A QA step says what the person does with the device and what they see. A no is an answer: the task is finished when the question is answered, and the condition says so.

## Settings

**Nothing has to be connected.** What stands in for a connection that is not there, and what to do where the settings name one that does not answer: `${CLAUDE_PLUGIN_ROOT}/_common/connections.md`.

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/resolve-config.py --authored task.record.type,task.record.ref,task.link_property
```

A non-zero exit prints what is missing and why. Show it and stop. Do not ask for the value here and carry on. For any `type`, `none` and `null` mean the same: there is none.

**With no tracker** (`task.mirror.type` is `none`), `draft` and `publish --contract` work as they are. Plain `publish`, `--template` and `sync` stop here, before anything is asked or read:

> There is no tracker to file them into, so these tasks stay as records. To write what finishes this one, run `/product:task publish <record> --contract`. To connect a tracker, set `task.mirror` in `product.yaml`.

**With a tracker**, one more call before `publish` and `sync`:

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/resolve-config.py --need task.mirror.ref,task.record.ref,task.link_property --authored task.contract.level
```

Leave `--authored …` out for `--template` and `sync`, which write no contract.

A tracker needs at least these, and a run that meets a gap says which line to add:

| Setting | Without it |
|---|---|
| `task.mirror.type`, `task.mirror.ref` | No tracker |
| `task.contract.level` | `publish` stops: `task`, `parent` or `none` |
| `task.label_map.project` | `publish` stops at the first record whose project has no label. Show the tracker's own labels and the line to write |
| `task.label_map.priority`, `task.assignee_map` | The ticket is filed without that label or person, and the preview says so |

## Adapters

The calls for each tool are in one file per tool, never in these documents.

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/adapter.py --kind trackers --type {task.record.type} --role record
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/adapter.py --kind trackers --type {task.mirror.type} --role mirror
```

It prints the file to read. `draft` and `--contract` read the record's; everything that touches a ticket reads the mirror's too, before the first call. Exit 3 means nobody has written the calls for that tool, exit 4 that the file answers for the other side. Either way stop, say "this tool isn't supported yet", and name `${CLAUDE_PLUGIN_ROOT}/_common/trackers/README.md`, which says how a file for it is written. Never improvise the calls.

A call marked `(unverified)` in a person's own adapter has not been run yet. The preview names it. If it works, take the mark off that line, under the same go. If a write fails, stop and name the call; if a read fails, treat it as a read you do not have.

## Rules every mode follows

- **A record and its ticket are matched by `task.link_property` alone**, the property on the record that holds the ticket's address. A link back in the ticket is for people to click, never for matching: it can point at something thrown away
- **Never invent a mapping.** A project, a priority or a person the settings do not map is never guessed at; `sync` skips the row and reports it
- **Every write is previewed and waits for a go**, a file in `./tasks` included. Read back afterwards
- **A task names, with its scope, every task it can only be finished after**, found by going through its done conditions one by one. What is said to be able to start now agrees with that
- **A changed requirement goes into the spec first**, where there is one, by `/product:prd`, and then into the task. With a spec, the task never holds the only copy of a decision
- **Finished work stays finished.** More work on a closed task is a new task that links to it. `task.done_statuses` says which statuses count as finished

### Titles, and the sentences under them

- **Name the work, as a noun phrase**, by what somebody will see or do. *Repeat-booking button*, not *handler for the clone action*. A symptom is what a defect is called, not a task
- **In the written register**: *removal*, *restriction*, not *taking out*, *keeping people from*. In Korean `중복 예약 제한`, not `중복으로 못 잡게 막기`. The formal word still has to be one the reader uses, and a name on the screen stays as it is there
- **Take the grammar from the neighbours**, read before writing. Not their register, where they are worded as speech
- **A record's title is not changed quietly.** Where it reads as internals, offer a better one beside it
- **Grounds go under the notes**, never in a done condition: a clause number, a decision's id

## The tracker's own rules

For whatever writes to a ticket, once per session, before the first write:

- **`task.policy.doc`** is the tracker's rule document. Where it disagrees with the settings or with these files, **it wins**
- **`task.template.task` and `task.template.parent`** are the skeleton everyone filing by hand gets. It decides which sections exist and in what order; `task.ticket.sections` and `task.contract.sections` only say which slot a heading is. A form's field labels are its headings
- **A configured section that is not in the template stops the run**: one of the two is out of date. Name both. A template that cannot be fetched does not stop it: say so and use the configured names

## Ends with

**Before the preview, `${CLAUDE_PLUGIN_ROOT}/_common/hand-over.md`**: a task says what the spec and the design say today, and nothing promised in them is without a task, or is named as left out.

What was written and where, what was skipped and why, and what is left for a person, each with its address.
