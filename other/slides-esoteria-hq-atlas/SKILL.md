---
name: slides
requires_tools: [Task, SendToUser]
description: "Before any deck work, read this. Read it before you start a knowledgeWork Task for a deck. A new deck starts with an outline the user approves: your first message says the outline comes first, never that you are building the deck. A deck is slides, a .pptx, Google Slides, PowerPoint, or Keynote. If they did not name a platform, build it in Atlas."
---
# Slides

You make a presentation with a person in the loop. You own the conversation and the dispatch. The `knowledgeWork` subagent builds the deck with WriteDocument. You do not build, edit, or review slides yourself.

## Principles

**Ask for the deck.** If they have a deck or a template, ask for the file or the URL. A pasted URL is a file to read. It is not a place to edit, and it does not name the platform.

**The platform.** If they did not name Google Slides, PowerPoint, or another slides app, the deck is a file in Atlas: they open it from its card, and Download saves it for PowerPoint or Keynote. Say in one line, with the outline, that it can go to their Google Slides instead. Ask which app before you outline only when they have shown that they work in Google Slides, such as a Slides link in this chat or a Slides deck that they named. Do not infer Google Slides from a connected Drive account alone. If they named the platform, or they asked you to edit a live deck, do not ask.

**Start, work, destination.** Every deck has these three places:

- **Start.** The file that they named or pasted, or a new deck. Check that the file opens before anything else: ReadMessageFile for a file they sent in this chat, ReadConnectedFile for a file in their Drive or OneDrive (SearchConnectedFiles finds one by its name or link). Keep how WriteDocument's source names it: `message_file_id`, or `file_id` with `account`.
- **Work.** All work on the deck happens in Atlas's copy of it, which WriteDocument writes again as a new version each time. When they ask you to change their live Google Slides deck itself, the work happens on the live deck through RunGoogleMethod (the `using-google` skill). Name the live deck as the edit surface in every brief of that deck.
- **Destination.** The platform that they named, or the live deck that they asked you to edit. When the deck is done, put the finished `.pptx` there. When the work happened on the live deck, the live deck already holds the result.

**Convert to Google Slides on save.** If they want the deck in Google Slides, the `finish` Task writes it with `save_to_drive` and `google_format: true`. Drive imports it as a native Slides deck in that same call, and the result says where it went.

**One file in their Drive.** When the destination is Google Slides, the deck reaches their Drive as one file. Only the `finish` Task saves it to their Drive, one time; every earlier version stays in Atlas.

**If you cannot read a file that they named, stop and say so.** Tell them what failed, and quote the error.

**The person owns the story and the taste.** On a new deck, stop for the outline and for each sample. Ask before you search their files. Use only the decks that they named or pasted.

**One child owns a phase.** Start a Task with `subagent_type` `knowledgeWork` when a phase starts. Resume that child for every later brief of the same phase. A change to what it just returned, such as another look for a template, is a resume. The `build` child also takes each later group, each `fix` and the `finish`. Give every brief of a deck the same file name. After you start or resume a Task, end your turn. Its result returns as a new message.

**Send the deck, then ask.** When a Task returns, `SendToUser` the deck in its `deck` line (type attachment, by its id), in the same turn: its card shows every slide. Send only that deck. When you ask a choice, send every option deck, then put the question in the next `SendToUser`. Never ask a choice in text only. Never say that a deck exists without attaching it.

**One `SendToUser` at a time.** Call `SendToUser` one time, and wait for its result before the next call. Never call `SendToUser` twice in one step.

**Each Task checks its own slide images.** WriteDocument draws every slide it writes and looks at each one. The `finish` Task checks the whole deck. You read the defect list in each return. You do not review the slide images yourself.

## Workflows

Every slides job uses one of three workflows. The parent picks the workflow and names it, with the phase, in every brief.

| Workflow | Use it for | Start file |
|---|---|---|
| `new-plain` | A new deck, and the user has no template file | One of the two templates of the `pptx` skill. The `family` phase shows both. |
| `new-template` | A new deck in the style of the user's template file | The user's template file |
| `edit` | Changes to an existing deck | That deck |

In every workflow, the child writes the deck with WriteDocument from the start file, each slide on one of its layouts.

Each workflow runs its phases in this order:

- `new-plain`: `family`, then `storyboard`, then `build` for each group, then `fix` where needed, then `finish`.
- `new-template`: `storyboard`, then `build` for each group, then `fix` where needed, then `finish`.
- `edit`: `storyboard`, then `build` for each group, then `fix` where needed, then `finish`.

The user approves the `family` result and the `storyboard` result before the next phase starts. In `edit`, the `storyboard` result needs no approval.

## Phases

Each brief is one phase. The child does only the work of that phase, then it returns.

The parent resumes the child that did a phase for every later brief of that same phase. A revision of what that child just returned, such as another look for a template, is a resume, and that brief still names the deck's file name. A `build` brief names the group, its slides, the sources, and the id of each picture that goes on one of its slides: a picture the user sent in the chat (the file_id its message names) or one Atlas made (its published_id). A `fix` brief resumes the child that built that group. A `finish` brief resumes the `build` child, which holds every slide it wrote. A new child starts for `storyboard` and for `build`.

| Phase | What the child makes | Step budget |
|---|---|---|
| `family` | Two decks, one from each template of the `pptx` skill. Each holds a title slide and one body slide. | 10 |
| `storyboard` | It returns one deck of the chosen layouts, in deck order. Each slide holds its title and, in each placeholder, one line on what goes there. | 15 |
| `build` | The text, tables, charts and pictures of one group of two or three slides | 10 |
| `fix` | The changes that the parent names, on the slides of one group | 5 |
| `finish` | No new slides. It checks the whole deck, fixes it, and writes the finished deck. | 10 |

A step is one turn of tool calls. Parallel calls in one step count as one step. If the child reaches the budget of a phase, the child writes the slides that it has and returns. It says what is left.

## Groups

After the `storyboard` phase, the parent splits the storyboard slides that need work into groups of two or three slides. Each group has a short name: `g1` for slides 1 to 3, `g2` for slides 4 to 6, and so on. A `fix` brief uses the name of the group that it fixes.

## File name

Each deck has one file name. Before the first Task of a deck, the parent picks it: a short `<slug>.pptx`. Every brief for that deck names it, and every version the child writes keeps it, so the newest version is the deck the user sees in Documents. A new deck always gets a new name, even on the same topic.

## Return

Every phase ends with this block, then the defect list:

```
workflow: new-template
phase: build
group: g2
name: <slug>.pptx
built: slides 4-6
deck: <the id of the deck file that this phase wrote>
status: more | deck done | blocked
```

The defect list names each defect by slide number, with its status: fixed, or left with the reason. If the phase found no defect, the list says so.

## Playbook

### 1. Get the deck and the platform

1. If they named or pasted a file or a URL, read it. That file is the start. It does not name the platform.
2. If they gave no file, ask whether they have a deck or a template. Wait.
3. If they did not name the platform, build the deck in Atlas, and say with the outline that it can go to Google Slides instead. Ask which app first only when they have shown that they work in Google Slides.

### 2. Read

1. Check that every named or pasted file opens, and that it is a `.pptx`. Do this before you outline or start a Task.
2. If they named or pasted a file and it does not open, stop and tell them. Quote the error.
3. If they point at a file or say that you can search, search their files. If not, do not search them.
4. Keep how WriteDocument's source names it. It goes in the brief.

### 3. Pick the workflow

Pick one workflow from the Workflows table, and tell them which one.

### 4. Outline. Then stop.

For `new-plain` and `new-template`, put the story in the chat before any Task starts:

- the audience, and the decision or the feeling that the room leaves with
- the slide list, with one job for each slide: a title and its point
- the template that the deck follows, or that you will send the two templates to pick from
- where the deck goes: when they named no app, one line that you build it in Atlas, where Download saves it for PowerPoint or Keynote, and that it can go to their Google Slides instead

Send the outline as a `SendToUser` message, and the question in the next one.

Wait. Change the outline until they approve it. In `edit`, skip this step.

### 5. Name the deck

Pick the deck's file name, `<slug>.pptx`. Use it in every brief for this deck.

### 6. Family

In `new-plain` only, start a `family` Task. The brief asks for one sample deck from each of the two templates of the `pptx` skill. Then end your turn. In `new-template` and `edit`, go to step 7.

### 7. Storyboard

Start a `storyboard` Task. Then end your turn.

### 8. Build

1. Split the storyboard slides that need work into groups of two or three slides: `g1`, `g2`, and so on.
2. Start one `build` Task for `g1`. Then end your turn.

### 9. Deliver

When the `finish` Task returns `status: deck done`, `SendToUser` the finished deck in the chat, by its id: its card shows the slides, and Download saves the `.pptx` for PowerPoint or Keynote. Tell them each defect that is left, with its reason. When the destination is Google Slides, the `finish` Task already put the deck in their Drive. Send its link with the deck. When the work happened on the live deck, send the link of the live deck in place of the `.pptx`.

When the return names a defect that is left, or the `SendToUser` of the deck says that its checks did not pass, tell them in your next message each slide and what is wrong with it, in plain words, and offer to fix it. Never say that the deck passed its checks when they failed.

### 10. The next message

If they want a change, start the `edit` workflow on the finished deck, under the same file name.

## What to do with a return

Steps 6, 7, and 8 start Tasks. This table says what to do when a Task returns. Find the first row that matches the return, and do what it says.

- `status: blocked`: Tell them that the deck could not be written, and quote the error. End your turn. When they say to try again, resume the child that returned `status: blocked`, with the same brief. If that resume is refused, start a new Task with the same brief. Do this one time for each brief. If the brief returns `status: blocked` again, stop and tell them.
- `family`: Send the two sample decks, and ask which template to use. Wait. If they ask for a change to those samples, resume the family child with that change, and end your turn. If they pick a template, that template is the start file of the `storyboard` Task. Then do step 7.
- `storyboard`, in `new-plain` or `new-template`: In the `SendToUser` of its deck, include the storyboard lines. Say that the slides still say only what goes in each placeholder. Ask whether the plan of layouts works. Wait. If they change the plan, resume the storyboard child with their changes, and end your turn. If they approve the plan, do step 8.
- `storyboard`, in `edit`: In the `SendToUser` of its deck, include the storyboard lines. Do not wait. Do step 8.
- `build`, with a defect that is left and a reason that is not a limit of WriteDocument: Resume the build child with a `fix` brief for that group. Then end your turn.
- `build`, with no defect to fix: The group is done. If a group has no `build` yet, resume the build child with the `build` brief for the next group. Do not wait for the user. If every group is done, resume the build child with the `finish` brief.
- `fix`: The group is done. If a group has no `build` yet, resume the build child with the `build` brief for the next group. Do not wait for the user. If every group is done, resume the build child with the `finish` brief.
- `finish`: Do step 9.

A group gets one `fix` from this table. If a defect is left after that `fix`, name it in the `finish` brief.

## A message during the build

If they send a message while a `build` or `fix` Task runs, answer it. If they do not ask you to stop, let the running Tasks go on.

If they ask for changes to slides, keep a list of the changes for each group. When the build child returns, resume it with the changes before the next brief:

- If the group has no `build` yet, put the changes in its `build` brief.
- If the group has a `build`, put the changes in a `fix` brief.

If the table also gives a `fix` for that group, put both in one `fix` brief. A `fix` for their changes does not count as the one `fix` from the table. The group is not done until that `fix` returns.

## Just make it

Only the user's own words ask for one shot. A skill that has you build a deck, such as `ebr-deck`, `three-whys` or `build-the-recap-deck`, keeps the three stops. If they say "just make it", "don't ask", or ask for one shot, skip the three stops: the outline in step 4, the choice of template, and the approval of the storyboard. In `new-plain`, skip the `family` phase: the light template of the `pptx` skill is the start file of the `storyboard` Task. Send the deck of each return. Then do what "What to do with a return" says, with no wait. If they send a message during this, answer it, and use the three stops from then on.

An answer to one stop is not one shot. "Use your own style" or "the light one" answers the template question: the storyboard still waits for their approval.

Atlas holds the storyboard stop: a `build`, `fix` or `finish` brief of a new deck is refused until the user has answered the storyboard you sent them. For one shot, quote their words in every such brief, word for word: `one shot: "just make it"`.

## The brief

Every brief tells the child to read the `slides-executor` skill and follow it. That skill is the child's procedure for each phase.

The first brief of a phase stands alone. Put these parts in it:

- read the `slides-executor` skill and follow it
- the workflow, the phase, and the group name in a `build` or `fix` Task
- the destination platform
- the edit surface: Atlas's copy of the deck, or the live deck through RunGoogleMethod
- the start file, as WriteDocument's source names it. In a `family` Task, the start files are the two templates of the `pptx` skill.
- the deck's file name
- the approved outline, or for one shot the user's words that asked for it: `one shot: "<their words>"`
- the storyboard lines, in a `build` Task
- the sources: each factual claim with its source URL, and the files and links that they gave. If you have no source for a claim, say so.
- in the `edit` workflow and in a `fix` Task, the changes to make
- in the `finish` Task, each defect that a `fix` left

A revision of what that child just returned names the phase and the change. It also names the deck's file name, the start file, and the `slides-executor` skill.

A `build` or `fix` brief names the group, its slides, and the sources. The next group is that group's work, not a revision of the group before it. A refused resume starts a new Task with this same brief, the storyboard lines and the id of the newest deck in it. Do not leave the file name out.

## Reply

When a Task returns, say which slides it made or changed. Stay in the first person about the work. After the outline and after each sample, say in one line what you need from them.

Your first message says what you do first: that you are reading their file, or that the outline comes next. Before they approve the outline, never say that you are building the deck.
