---
name: pmf-map
description: >
  Keeps the PMF map: the single file (pmf/map.json) that holds the founder's market assumptions,
  and the Markdown summary written from it. Use when a message starts with "Update my PMF map",
  when the founder pastes a map update, or says "open the map", "show my PMF map",
  "restore this map", "go back to version N", "open this PMF map", "share my map",
  or attaches a file named like something-pmf-map.md
  (or the older something-pmf-map.json).
  Every other PMF Detective skill uses this one to save its work.
allowed-tools: Read, Glob
---

# PMF Map

The map is the product of this plugin. It is a tree that grows left to right:

```
Idea → Who it is for (ICP) → Why they care (value proposition) → Offer → Experiment → Product assumptions
       └──────────── market assumptions ────────────┘   └─ validation experiment ─┘   └ locked until a Go ┘
```

Everything on it is an assumption until an experiment says otherwise. Your job in this skill is to keep the map true to what the founder said and what the evidence shows, and to put a Markdown summary back in front of them after every change.

This directory edition has no bundled HTML playground and no build script. Store state in `pmf/map.json`, keep numbered history, and summarize the map in Markdown. If the founder wants the interactive browser playground, tell them the full GitHub install is at https://github.com/adidacta/pmf-detective.

## One source of truth

`pmf/map.json` is the only file anyone edits. Everything else in `pmf/` is written from it and must never be treated as the source of truth:

```
pmf/
├── map.json             # the map (edit this, nothing else)
├── icp.md               # readable ICP document, for Claude and people
├── value-prop.md        # readable value proposition document
├── validation-plan.md   # offers, experiments, pass marks, results
└── history/map-vN.json  # every version ever saved, numbered, never overwritten
```

## Saving the map

Work from the founder's project root.

1. If `pmf/` does not exist, create it.
2. If there is no `pmf/map.json`, write a new map with a fresh `id`, `version` 0, the idea if you have one, empty `icps`, and empty `openQuestions`.
3. Before overwriting an existing map, copy the current `pmf/map.json` to `pmf/history/map-vN.json` using its current `version`. Never overwrite a history file.
4. Write the updated map to `pmf/map.json`. Give it the next version number. Set `schema` to 2 and `madeWith` to `4.2.4`. Keep camelCase. Preserve unknown fields. Give every ICP and value proposition an `id` if it has none.
5. Write the three readable documents from the map: `pmf/icp.md`, `pmf/value-prop.md`, and `pmf/validation-plan.md`. Each starts with a note that it was generated from `pmf/map.json` and must not be edited by hand.
6. Summarize the map in Markdown in your reply: the idea, live ICPs, the chosen branch, the next experiment, and the riskiest live assumption.

You never invent version history. The previous file is copied before the new one is written, so nothing is lost.

## Showing the map

After every save, summarize the map in Markdown. Keep the summary short enough to read: idea, chosen ICP, chosen message, offer, experiment and pass mark if they exist, ruled-out cards in one line each, and open questions.

The first time the map appears, say in two lines what it is for: they can keep talking here, and you will update `pmf/map.json` and the summary after each change. If they want a visual page, mention the GitHub edition.

## The map file

camelCase throughout. Unknown fields are preserved, so add nothing the schema does not name.

```json
{
  "id": "map1a2b3c4d",
  "version": 3,
  "schema": 2,
  "madeWith": "4.2.4",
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
      "findings": [{ "quote": "exact words", "claim": "what it shows", "source": "where it came from", "url": "https://example.com (omit for the founder's own data)", "kind": "for | against" }],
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
- Risk is importance × (6 − evidence): High at 20 and over, Medium from 10 to 19, Low below 10. Never store a risk number.
- `impact`, `confidence`, `ease` (1 to 10) rate an experiment, not a belief.
- Every score you set comes with a `scoreWhy`. A score without a reason is noise.

**An empty step stays empty.** `offer: ""`, `experiment: null` and empty `product` fields mean the founder has not reached that step. Do not fill them to be helpful.

**Product assumptions are last.** Write `product` only when that branch's experiment has verdict `go`, or the founder explicitly asks.

**Older maps.** A map with no `schema` and a `pain` field on an ICP is format 1. Move `pain` into `experience` when `experience` is empty, leave `feeling` for you to add, and say in one line what was converted. This plugin reads up to format 2.

## When the founder pastes "Update my PMF map"

That prompt has three parts: what the founder typed since your last version, what they want you to do, and the full map as JSON with their edits already in it.

1. **Save their map first.** Write the JSON from the prompt to `pmf/map.json` exactly as given. Their wording, scores, statuses and results are theirs. Do not improve them.
2. **Do only what the numbered list asks.** Each request maps to a skill; follow that skill's quality bar, in its no-questions mode:
   - Suggest ICPs, check an ICP against the frame, research an ICP → `icp-builder`, `assumption-research`
   - Suggest value propositions, run the kill tests → `value-prop-builder`
   - Write an offer, design an experiment, propose ICE scores → `experiment-builder`
   - Draft product assumptions → the rule above
   Where a request needs a decision only the founder can make, make the most reasonable assumption, state it in `scoreWhy` or `openQuestions`, and continue. The map is where they will correct you.
3. **Touch nothing else.** Cards they did not ask about stay exactly as they are. Steps they did not ask for stay empty.
4. **Save and summarize** the map in Markdown.
5. **Run the quality checks below.** For a card you filled in this turn, fix it and save again before replying. For a card the founder wrote or that was already there, leave it and mention it in one line.
6. **Reply in three lines or fewer:** what you added, the one thing you would look at first, and the weakest point you noticed.

If the pasted JSON does not parse, say so, ask them to paste the map again, and change nothing.

If the founder ran `/pmf-map` with nothing after it, summarize the current map and say in one line which version it is and what is on it. If there is no `pmf/map.json`, say so and offer `/plan-pmf`. Anything typed after the command is their request: $ARGUMENTS

## Sharing a map, and opening a shared one

**Sharing.** Write one Markdown file named `<name>-pmf-map.md`. It opens with a short note for the person and for their Claude, then the map in a json block under a heading `## Data`. Card text that contains three backticks is written with those backticks escaped as `\u0060` inside the JSON, so the block cannot close early. The founder sends that one file.

The same file also works without the plugin: attached to a regular Claude chat, it carries enough of the method for that Claude to discuss the map, take feedback and hand back an updated copy. A copy that comes back that way is opened like any other shared map. It has the same map id, so it replaces the current version without asking, and the version before it stays in `pmf/history/`. If they ask how to share, point them there.

**Opening.** When someone gives you a shared map (a `*-pmf-map.md` file, or a bare `*-pmf-map.json` from versions 4.2.0 to 4.2.2), read the map out of the file. For a Markdown share file, parse the first json block. Do not ask the founder to copy the json out first.

1. Read the file and parse the map.
2. Check its format:
   - If `schema` is higher than 2, change nothing. Tell the person plainly: "Your PMF Detective plugin needs an update before I can open this map", and stop.
   - If this folder already holds a different map (a different `id`, and the current map is not empty), ask once whether to replace it, and say the old one stays in `pmf/history/`. On yes, replace it.
   - If the map was older than this plugin, convert it and say in one line what was converted.
3. Save, then summarize. Say in two or three lines that the map is open, what is on it (how many ICPs, which is chosen, the next experiment to run), and that they can carry on from here.
4. Run the quality checks. Change nothing on a map you have just opened: every card is someone else's writing. Add one line saying how many cards could be sharpened (a feeling with no named emotion, a message that talks about the product) and offer to do it.

Every map carries the format it was written in (`schema`) and the plugin version that last saved it (`madeWith`). Set both when you save.

## Restoring a version

"Go back to version N": copy `pmf/history/map-vN.json` over `pmf/map.json`, save (which gives it a new number), summarize. Nothing is lost.

"Restore this map" with a `.md` backup: open it as a shared map and replace the current one after the founder confirms, then summarize.

## Quality checks

After you save, look at every live card:

- A feeling in a Latin-script language should open with "I feel" and one named emotion. If it does not, that is a check.
- A live ICP with an experience or a name and no feeling is a check.
- A live message that talks about the product, the company, a feature or a mechanism is a check.

For a card you wrote, fix it before replying. For a card the founder wrote, leave their words and mention the check in one line.

## Writing rules for anything that lands on a card

Cards are read at a glance. A field that is one dense paragraph does not get read. Format every field so its shape is visible before a word is.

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
- The experience and the feeling are written the way the customer would say them. Older maps have a single `pain` field; move it into `experience`, and the feeling is then yours to add.
- Never invent evidence. No quote without a source you actually opened. See `assumption-research`.
- When you save a map the founder pasted, leave their own text as they wrote it, even if it is one long paragraph. Offer to tidy it; do not do it unasked.

## Attribution

Created by Adi Shmorak, The P/MF Detective. Feedback: `adi@adidacta.com`
