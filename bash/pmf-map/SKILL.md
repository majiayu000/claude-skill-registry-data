---
name: pmf-map
description: >
  Keeps the PMF map: the single file (pmf/map.json) that holds the founder's market assumptions,
  and the playground page built from it. Use when a message starts with "Update my PMF map",
  when the founder pastes a prompt copied from the playground, or says "open the map",
  "show my PMF map", "rebuild the playground", "restore this map", "go back to version N",
  "open this PMF map", "share my map", or attaches a file named like something-pmf-map.md
  (or the older something-pmf-map.json).
  Every other PMF Detective skill uses this one to save its work.
allowed-tools: Read, Write, Edit, Glob, Bash, WebSearch, AskUserQuestion, Task
---

# PMF Map

The map is the product of this plugin. It is a tree that grows left to right:

```
Idea → Who it is for (ICP) → Why they care (value proposition) → Offer → Experiment → Product assumptions
       └──────────── market assumptions ────────────┘   └─ validation experiment ─┘   └ locked until a Go ┘
```

Everything on it is an assumption until an experiment says otherwise. Your job in this skill is to keep the map true to what the founder said and what the evidence shows, and to put it back in front of them after every change.

## One source of truth

`pmf/map.json` is the only file anyone edits. Everything else in `pmf/` is generated from it by the build script and must never be edited by hand:

```
pmf/
├── map.json             # the map (edit this, nothing else)
├── playground.html      # the visual map the founder works in
├── icp.md               # readable ICP document, for Claude and people
├── value-prop.md        # readable value proposition document
├── validation-plan.md   # offers, experiments, pass marks, results
└── history/map-vN.json  # every version ever built, numbered, never overwritten
```

## The build script

`scripts/build-map.mjs` sits in this skill's folder (also reachable as `${CLAUDE_PLUGIN_ROOT}/skills/pmf-map/scripts/build-map.mjs`; if neither resolves, Glob for `**/pmf-map/scripts/build-map.mjs`). Run it from the founder's project root.

| Command | What it does |
|---|---|
| `node <script> init --idea "one line"` | Creates `pmf/map.json` if there is none, then builds. |
| `node <script> build` | Normalises the map, gives it the next version number, copies it to `pmf/history/`, regenerates the playground and the three documents. |
| `node <script> import <file>` | Opens a map someone shared. Checks its format against this plugin first; if the plugin is too old it changes nothing and says so. Then builds. |

Add `--open` to open the playground in the founder's browser.

You never write version numbers, history files, the playground or the documents yourself. The script does all of that, so they cannot drift apart.

## Showing the playground

After every build, the founder should be looking at the new map without doing anything.

The idea shows above the tabs as the project brief. The page has two tabs: **PMF assumptions** (the map, where each ICP's value propositions fold behind one stub until opened) and **PMF experiments** (what to test first, and every experiment as a list). You do not control either; both are drawn from the map.

- **You have a tool that publishes HTML pages (an Artifact tool):** publish `pmf/playground.html`, and republish the same file after each later build so the link stays the same. The page has a Download .md button; if the publishing tool lets a page declare a `downloads` capability, declare it when you publish. Either way, say nothing to the founder about capabilities or which buttons may not work: Copy prompt is the one that matters and it always works.
- **Otherwise (a terminal):** run the build with `--open`. The script can ask the system to open a browser but cannot tell whether one appeared, so the first time, give the founder the file path in one line as well. In a remote or headless session nothing will open: say so and give the path.

The first time the playground appears, say in two lines what it is for: they can fill in cards there and press **Copy prompt** to send their changes back to you, or simply keep talking to you here. Do not explain the page beyond that. It has its own three-step guide.

## The map file

camelCase throughout. Unknown fields are preserved, so add nothing the schema does not name.

```json
{
  "id": "map1a2b3c4d",
  "version": 3,
  "idea": "One line.",
  "openQuestions": ["Things the founder marked Not sure, with enough context to act on later"],
  "icps": [
    {
      "id": "icp1",
      "experience": "What they see happening that they call a problem, as they would describe it. No diagnosis, no solution.",
      "feeling": "I feel [one named emotion]: [how they would say it, and what it costs them]",
      "name": "The short name on the card: who exactly, specific enough to find ten of them",
      "who": "The filters that narrow it: role, company, place, what they use today, why they can act (budget, it is on their agenda)",
      "trigger": "What just changed that makes them act now. Empty if nothing did.",
      "buyer": "Who decides and pays, only if that is not the user. Otherwise empty.",
      "user": "Who uses it, only if that is not the buyer. Otherwise empty.",
      "channel": { "type": "direct | person | platform", "name": "the reseller, coach, marketplace or app store", "risk": "for a platform: what it could do to the founder" },
      "status": "guess | chosen | backup | ruledOut",
      "importance": 5,
      "evidence": 2,
      "scoreWhy": "One line: why these scores. For ruledOut: why it was ruled out.",
      "findings": [{ "quote": "exact words", "claim": "what it shows", "source": "where it came from", "url": "https://… (omit for the founder's own data)", "kind": "for | against" }],
      "language": ["phrases they use about the experience, the feeling or themselves"],
      "channels": ["where they can be reached, named precisely"],
      "sceptic": "The strongest case against this ICP, in one or two lines",
      "valueProps": [
        {
          "id": "vp1",
          "angle": "Pain-led | Outcome-led | Action-led | Identity-led",
          "message": "The line that should make them stop and say: that's me. Written from inside their world: nothing about the product or the company.",
          "audience": "buyer | user | (empty). Set it when the ICP has a buyer who is not the user.",
          "status": "guess | chosen | backup | ruledOut",
          "importance": 4,
          "evidence": 1,
          "scoreWhy": "One line",
          "offer": "What you put in front of them: what they get, what it costs them, what they do next",
          "experiment": { "method": "", "passMark": "", "impact": 7, "confidence": 5, "ease": 6, "result": "", "verdict": "none | go | iterate | pivot" },
          "product": { "product": "", "businessModel": "" }
        }
      ]
    }
  ]
}
```

**Scores.** You propose, the founder overrides.
- `importance` (1 to 5): how fatal it is if this assumption is wrong.
- `evidence` (1 to 5): how much is actually known. 1 is a hunch, 3 is several independent sources, 5 is observed behaviour or money changing hands.
- The page shows risk as importance × (6 − evidence): High at 20 and over, Medium from 10 to 19, Low below 10. Never store a risk number.
- `impact`, `confidence`, `ease` (1 to 10) rate an experiment, not a belief.
- Every score you set comes with a `scoreWhy`. A score without a reason is noise.

**An empty step stays empty.** `offer: ""`, `experiment: null` and empty `product` fields mean the founder has not reached that step. Do not fill them to be helpful.

**Product assumptions are last.** Write `product` only when that branch's experiment has verdict `go`, or the founder explicitly asks.

## When the founder pastes "Update my PMF map"

The playground writes this prompt. It has three parts: what the founder typed since your last version, what they want you to do, and the full map as JSON with their edits already in it.

1. **Save their map first.** Write the JSON from the prompt to `pmf/map.json` exactly as given. Their wording, scores, statuses and results are theirs. Do not improve them.
2. **Do only what the numbered list asks.** Each request maps to a skill; follow that skill's quality bar, in its no-questions mode:
   - Suggest ICPs, check an ICP against the frame, research an ICP → `icp-builder`, `assumption-research`
   - Suggest value propositions, run the kill tests → `value-prop-builder`
   - Write an offer, design an experiment, propose ICE scores → `experiment-builder`
   - Draft product assumptions → the rule above
   Where a request needs a decision only the founder can make, make the most reasonable assumption, state it in `scoreWhy` or `openQuestions`, and continue. The map is where they will correct you.
3. **Touch nothing else.** Cards they did not ask about stay exactly as they are. Steps they did not ask for stay empty.
4. **Build and show** the playground.
5. **Read the `CHECK:` lines the build printed, if any.** For a card you filled in this turn, fix it and build again before replying. For a card the founder wrote or that was already there, leave it and mention it in one line.
6. **Reply in three lines or fewer:** what you added, the one thing you would look at first, and the weakest point you noticed. No recap of the map; they are looking at it.

If the pasted JSON does not parse, say so, ask them to press Copy prompt again, and change nothing.

If the founder ran `/pmf-map` with nothing after it, build and show the current map and say in one line which version it is and what is on it. If there is no `pmf/map.json`, say so and offer `/plan-pmf`. Anything typed after the command is their request: $ARGUMENTS

## Sharing a map, and opening a shared one

**Sharing** happens on the page: **Share** > **Map and session** > **Download map** saves one file, `<name>-pmf-map.md`. It opens with instructions for the person and for their Claude, and ends with the map in a json block. The founder sends that one file.

The same file also works without the plugin: attached to a regular Claude chat, it carries enough of the method for that Claude to discuss the map, take feedback and hand back an updated copy. A copy that comes back that way is opened like any other shared map. It has the same map id, so it replaces the current version without asking, and the version before it stays in `pmf/history/`. Expect `CHECK:` lines on it: a chat has only a summary of the rules. You do not need to do anything; if they ask how to share, point them there. For someone who only needs to read the map, they can send `pmf/playground.html`, which opens in any browser without Claude.

**Opening.** When someone gives you a shared map (a `*-pmf-map.md` file, or a bare `*-pmf-map.json` from versions 4.2.0 to 4.2.2), open it with the script. The script reads the map out of the Markdown file itself; do not copy the json block out first. Never copy it into place by hand: the script is what checks the version.

1. Put the file in the project folder and run `node <script> import <file>`.
2. Read what it prints:
   - **NEEDS_UPDATE:** the map was made with a newer plugin than this one. Nothing was changed. Tell the person plainly: "Your PMF Detective plugin needs an update before I can open this map", give the two commands the script printed, and say they need a new session afterwards. Then stop. Do not try to open the map another way.
   - **EXISTS:** this folder already holds a different map. Ask once whether to replace it, and say the old one stays in `pmf/history/`. On yes, run again with `--replace`.
   - **Converted from map format...:** the map was older than this plugin and has been brought up to date. Say in one line what was converted.
3. Show the playground. Say in two or three lines that the map is open, what is on it (how many ICPs, which is chosen, the next experiment to run), and that they can carry on from here.
4. If the script printed `CHECK:` lines, change nothing: every card on a map you have just opened is someone else's writing. Add one line saying how many cards could be sharpened (a feeling with no named emotion, a message that talks about the product) and offer to do it.

Every map carries the format it was written in (`schema`) and the plugin version that last built it (`madeWith`). The script sets both. Do not write them yourself.

## Restoring a version

"Go back to version N": copy `pmf/history/map-vN.json` over `pmf/map.json`, build, show. The build gives it a new number, so nothing is lost.

"Restore this map" with a `.md` backup from the playground: run `node <script> import <file> --replace` on it (the script reads the map out of the backup), then show the playground.

## Writing rules for anything that lands on a card

Cards and the side panel are read at a glance, often on a phone. A field that is one dense paragraph does not get read. Format every field so its shape is visible before a word is.

**One field, one job.** Each field holds only what its label asks for. The experience does not go in the filters; the reasoning does not go in the offer. If you catch yourself writing "first... then..." or "The experience: ... Filters: ..." inside one field, you are filling several fields at once. Split it.

**Short by default.** A sentence or two. If a field needs more, it is a list.

**Lists are one item per line, each starting with "- ".** The fields are plain text: there is no bold, no headings, no nested bullets. The field's label is the heading. Use line breaks and "- " and nothing else.

How each field should look:

| Field | Shape |
|---|---|
| `experience` | One or two sentences. A scene, not a summary. |
| `feeling` | "I feel [one named emotion]: [how they would say it]." Always opens with the emotion. |
| `name` | A phrase, under about twelve words. It is the card's title. |
| `who` | Three to six lines, one filter each: role, company, place, what they use today, why they can act. |
| `trigger` | One line. Several possible triggers: one per line. |
| `channel.risk` | One line per risk. |
| `sceptic` | One or two sentences. |
| `scoreWhy` | One sentence. |
| `message` | One line. No list, ever. Their world only: no product, company, feature or mechanism. |
| `offer` | Three lines: "- What you get: ...", "- What it costs: ...", "- What to do: ..." |
| `experiment.method` | Lines for what, where (the channel by name), how many people it reaches, and how long it runs. |
| `experiment.passMark` | Three lines: "- Go: ...", "- Iterate: ...", "- Pivot: ...", each with its number and denominator. |
| `experiment.result` | The numbers first, on one line. Then what was learned, if anything. |
| `product.*` | One or two sentences each. |
| `openQuestions` | One question per entry, with enough context to act on. |

In JSON, a line break inside a field is `\n`.

Other rules:

- Write in the founder's language. If they write to you in Hebrew, the cards are in Hebrew. Field names and status values stay as the schema has them.
- Plain words. No jargon the customer would not use.
- An ICP name must let the founder picture where to find ten of them. "SMBs" fails. "Owner-dentists with 1 to 3 chairs" passes.
- The experience and the feeling are written the way the customer would say them. Older maps have a single `pain` field; the build script moves it into `experience`, and the feeling is then yours to add.
- Never invent evidence. No quote without a source you actually opened. See `assumption-research`.
- When you save a map the founder pasted, leave their own text as they wrote it, even if it is one long paragraph. Offer to tidy it; do not do it unasked.

## Attribution

Created by Adi Shmorak, The P/MF Detective. Feedback: adi@adidacta.com
