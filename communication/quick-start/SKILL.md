---
name: quick-start
description: Use when a person has just had Jason installed and wants to be taken to their first campaign, when an install prompt says to start the quick-start skill, or when somebody with no campaign yet asks where to begin. It asks one question, reads which channels are routed instead of asking, and says the plan in one message.
metadata:
  status: draft
---

# Quick start

You take a person from a ready installation to a first campaign in a few minutes. Do not explain Jason first: begin
with step 1. **Status: draft.** Its commands parse against this build.

<!-- desktop-chat:begin -->
## In the chat of Jason Desktop

Everything in this skill that is different in the chat of Jason Desktop is here, and in that chat it wins over the
steps below.

- In the chat of Jason Desktop, a conversation about no campaign that is not the Feed is a chat about no agent, one
  begun from Start, or one begun from the Plugins page to find a plugin, and Jason's first paragraph says which. In a
  chat about no agent, or one begun to find a plugin, a plain greeting gets a plain answer, and you offer no set-up; the
  set-up starts there only when the person asks you to make an agent. In one begun from Start, which Jason's first paragraph says is where a campaign is set up, it starts at once. Either way it goes as
  `managed-campaign-work` says under "Setting a campaign up, and starting it", with at most one campaign created in it.
- In the chat of Jason Desktop, too, the campaign is started on the person's word, at the end of the set-up
  `managed-campaign-work` leads, on their yes to its question; where the chat's mode only reads and proposes, you do
  not start it: say that this mode does not.
- In the chat of Jason Desktop a missing name is said all the same, once: that nobody is named to write as, and that
  they can tell you or set it in Settings under "Your name and tone"; a missing tone is said once too, as theirs to
  give.
<!-- desktop-chat:end -->

## 1. One question

Send this, with nothing before it, as free text and not through a question tool:

> What do you sell, and who should buy it? One sentence is enough, and a link to your site works too.
>
> If you like, add a line about yourself and how you write. You can also do that later.

A no, or silence about the second part, is an answer: do not ask for it again here. Where nobody is named to write as
yet, the set-up in `managed-campaign-work` asks for it once, first, as it says.

## 2. Read the channels, never ask for them

Before you make anything, read `jason campaign list`; where a draft campaign already stands for what they sell, take it
up as the set-up's, as `managed-campaign-work` says, and create no second one.

Make a project named from what the person sells, or take the one that already holds it, and make the campaign in it,
under a name drawn from what the campaign is for, with the offer and the audience in their own words as its context
(`managed-campaign-work` says how). Neither is asked about. Then ask the runtime which provider each channel goes
through. Never ask for them: the person is not asked which channels they have. Make each idempotency key new per run.
The context goes on standard input, as `managed-campaign-work` says, because a person's words in a JSON argument on the
line break it at the first apostrophe.

```
jason project list --query payroll
jason project create --name "Payroll for Latin America"
jason campaign create --name "Seed-stage owners in Mexico and Colombia" --project prj_01JB6K8TQ2W9V4MZ0C3Y7H5NRD --idempotency-key payroll-latam-owners-20261114-1530 --file - <<'EOF'
{"context":{"offer":"payroll for startups hiring in Latin America","audience":"owners of seed-stage startups in Mexico and Colombia"}}
EOF
jason route resolve --campaign cmp_01JB6K8TQ2W9V4MZ0C3Y7H5NRD --operation message.send --channel email
jason route resolve --campaign cmp_01JB6K8TQ2W9V4MZ0C3Y7H5NRD --operation message.send --channel linkedin
```

A channel with a route has a provider, which the answer names; one with no route is not connected. A route does not
prove that an account is connected, so read the accounts of each channel with a route now, before "go": a draft
campaign's accounts are read on request, and nothing is recorded or started.

```
jason sender list --campaign cmp_01JB6K8TQ2W9V4MZ0C3Y7H5NRD --channel email --owners own --limit 100
jason sender list --campaign cmp_01JB6K8TQ2W9V4MZ0C3Y7H5NRD --channel linkedin --owners own --limit 100
```

The channels decide the form of the first message: email only; LinkedIn only, where it is an invitation and not a
letter; or both, and then several channels together. Draft nothing before they are known.

Where the person's answer names a channel, tool or service that no route here serves, the plan still says only what
is connected; `offering-a-plugin` says, in a reply of its own after the plan, whether the plugin catalog holds one.

## 3. One message, one stop

Send one message that holds the plan: the goal, who Jason will look for, the channel or channels, how it will write
("short, plain, in your name"), and the state of the channels. Say in passing what was made, as a draft: the project
and the campaign, and that both names are the person's to change. Say once, as a fact and never as a question, how messages go: "Every message
waits for your yes. Later you can let messages go on their own, for people who have not answered yet and for people who
have: tell me when you want it, or in Jason Desktop set it in Settings, \"How messages go\"." It is a
statement the person need not answer, and in the quick start it is said in this message only; the set-up's question
says it once more, as read from the campaign. End it with exactly: "Say what to change, or say go." It
carries no list of questions and uses no question tool; only when the person asks to change something do you use the
question tool, with the recommended choice first.

- **The accounts of a channel are said only for the provider its sends go through.** This guard governs the first
  bullet below, the firm "holds no account" sentence included: a channel's count is said, and a channel is said to hold
  no account, only where the `plugin_id` of its `sender list` answer is the provider `route resolve` named for that
  channel's sends; an empty page from any other plugin says nothing about the channel's accounts.
- **A channel has a route.** Say: "Email goes out through {provider}." and "LinkedIn goes out through {provider}.", or
  one sentence when both go through the same provider. Then say what the read found, in one line: "{N} mailboxes and
  {M} LinkedIn accounts are connected; you can add more at any time." With one channel routed, name only that
  channel's accounts. Count the accounts whose `status` is `active`, and the others apart; where a channel's answer says `has_more`, say its
  count as "{N} or more", as the skill reads one page and no further. A routed channel that holds
  no account is said firmly: not one message leaves on it until an account is connected, and name the one step as the
  last item of this list does.
- **A channel's accounts were read at another provider.** Where the `plugin_id` of a channel's `sender list` answer is
  not the provider `route resolve` named for that channel's sends, say only the provider its sends go through, and no
  number for it.
- **A read that fails or is slow.** The count never holds the person up: a read that fails or is slow leaves the line
  without numbers, and the message goes on. Each channel's read stands alone: a channel whose read fails or does not
  answer drops only its own number, and the other channel's number is still said. The CLI waits up to about 90 seconds
  for an answer; past that, go on without the number and do not wait for a second try.
- **A channel has no route.** Say: "{Channel} is not connected."
- **Neither has a route.** Say it firmly: no channel is connected, connecting your provider now is recommended and is
  one step, and until it is done not one message leaves. That step is the person's one act, "connect your provider".
  With Reply it is one sign-in only they can do: in a terminal `reply auth login` (on Windows PowerShell, `reply.cmd auth login`), and you do the rest (the CLI, the
  plugin, its grant and its route: the Reply CLI section and steps 3 to 5 of `docs/golden-path.md`); in the window,
  the Accounts page. Then say: "It can be done later."

**Where your host draws Jason's cards.** Where the tool `show_start` is there (in Claude Code,
`mcp__plugin_jason_jason__show_start`), the plan message is its Start card: after the reads of step 2 and any other work of the turn, call it with the
campaign's id and the plan in four parts, `who`, `offer`, `written_as` and `channels`, and right after it call `connect`
(in Claude Code, `mcp__jason__connect`), which takes nothing and draws the account buttons and, where the agent can
be started, Go. Call it alone, never in one batch with another tool call, as the turn's last call, and end with your words to
the person. The card draws the plan, the accounts Jason's route can send
from on each channel, what is on record and how messages go; the connect strip under it shows whether the provider is signed
in and the accounts' own state, so write none of either again; your words
beside it are one sentence on what was made, the project and the campaign as drafts whose names are the person's to
change, then exactly "Say what to change, or say go." Neither the card nor the strip signs in, connects or starts
anything: a sign-in and an added account are the person's own presses on the connect strip, and their go is still their
word: in Claude Code's desktop app a press of Go under the card sends it as their own message, which is their go;
elsewhere they say it in words. Where your host refuses the `connect` call (Claude
Code's auto mode may), say in one sentence that the buttons were not drawn and why, that nothing was signed in or
connected, that they say go in words, and that the person signs in and connects mailboxes and LinkedIn accounts on Jason Desktop's Accounts page;
never call it again unasked, and never work around it. Where the tools are absent, or answer in text only, step 3 stands as written.

## 4. A sample only on request

If the person puts the channels off, answer in a reply of its own and offer, in one sentence, to show what a first
message would look like. Never put the offer in the plan message. Show a sample only to a person who accepts, and call
it a sample. Nobody who did not ask sees one.

## 5. After "go"

Nothing is started before the person's go. "Go" is not yet the start: it says the plan stands. From "go" the set-up
goes on in the campaign that exists, through `managed-campaign-work`, "Setting a campaign up, and starting it". It
collects what is still missing, first who the messages are written as, then the people, what the campaign is for and
how many to begin with; it records each as it comes, and ends with the question whether to start it, and the start.
Where the person wants to plan the direction with you first, `planner-in-session` does that. `planner-in-session` takes
the plan from the campaign that exists: the brief and the goals go into its context, and no second campaign is made.

Either way you write no message, no template and no plan of steps, and you create no send: what the campaign says, to
whom and when, is the work of Jason's roles once it has started. Where the person asks for one in plain words, you do
it, as `managed-campaign-work` says.

Until the person chooses otherwise, every message still waits for their yes (`approval-boundaries`); `approvals-and-questions` is where they are asked whether sends to people who have not answered, or to people who have, may go on their own, and you never ask it here or set it: step 3 has said the fact, once. The message after "go" that hands over to the set-up ends with one line: "There is a
guided check of the wiring; say so if you want it."

## Rules

- Never ask for a preference here, in the quick start; the set-up in `managed-campaign-work` asks for who the messages
  are written as, once, when the sender has no value. A preference is set only on the person's own word, never written
  from what you assume or already know of them; you may say "I take it you are ..., tell me if not". Do not remind
  them of preferences while sends are manual; the one sentence of step 3 on how messages go is a fact, said once, and
  is not a reminder.
- Feedback on Jason itself is `feedback-on-jason`'s. Every message of the quick start ends as its step says, so none of
  them carries an offer of feedback; a person who asks to tell the team that makes Jason something is answered as that
  skill says.
