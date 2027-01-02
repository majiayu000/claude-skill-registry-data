---
name: announce
description: How to speak an alert aloud on the home's Echo devices with the home-automation announce tool (~/home-automation/bridge/announce) — the alarm and nudge tiers, its commands and exit codes, and how to write text that is read aloud. Load before running the tool. Says how, not when.
---

# Announce

The tool lives in mark-brannan/home-automation as `bridge/announce` and runs
from the clone at `~/home-automation`. It sends text to Home Assistant, which
has the Echos read it aloud.

## Two tiers

- **alarm** speaks now. For a hazard that grows while it waits.
- **nudge** speaks after a wait: 10 minutes by default, `--after MINUTES` to
  change it. Any prompt the user submits cancels every pending nudge.

## Usage

```
~/home-automation/bridge/announce alarm TEXT [--to ENTITY]... [--dry-run]
~/home-automation/bridge/announce nudge TEXT [--after MINUTES] [--to ENTITY]... [--dry-run]
~/home-automation/bridge/announce cancel [ID]... [--quiet]
~/home-automation/bridge/announce pending
~/home-automation/bridge/announce check TEXT
```

`check` runs the text through the same screen `alarm` and `nudge` use and sends
nothing. `--to` names an Echo and may repeat; without it, every configured Echo.

| Exit | Meaning |
| -- | -- |
| 0 | sent, or a dry run |
| 1 | Home Assistant refused it or could not be reached |
| 2 | bad usage, or the text was refused |

## Writing the text

- **Length:** one or two sentences, at most 30 words, 200 characters hard cap.
- **Tone:** plain and calm. What is happening, where, and the one thing to do.
  No jokes, no apology, no "urgent" stacked on "urgent".
- **Ears:** a guest or a neighbour may hear it. Never a secret, password, token,
  key, URL, email address, account or card number, file path or id; no health,
  money or another person's business. Say "check the screen" and put the detail
  there. The screen refuses the words password, token, secret, api key and pin
  code themselves, and any web address, long number, file path or markdown;
  `check` says which.
- **Speech:** Alexa reads it aloud: words, not markdown, symbols or
  abbreviations it will spell out.
