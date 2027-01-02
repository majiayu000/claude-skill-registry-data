---
name: offering-a-plugin
description: Use when a person names a tool, channel or service they want Jason to work with and no plugin here does it for them yet - can Jason send on WhatsApp, connect my HubSpot, does it work with Apollo - or asks what Jason connects to or which plugins there are - read the plugin catalog's brief index, judge whether an entry truly answers, and offer it in one sentence with its state, installed only on their yes. Not when a tool is only mentioned in passing in campaign work already under way.
metadata:
  status: draft
---

# Offering a plugin

A person says what they want Jason to work with: a channel it does not send on for them yet, a CRM, a data source, a
messenger. Jason's plugins are listed in the plugin store's catalog, which holds Jason's own plugins, ready to install,
the ones the Reply team plans, marked Coming soon, and plugins of outside authors once accepted. This skill reads that catalog when the moment comes, decides
whether one entry truly answers what the person asked, and offers it in one sentence. **Status: draft.** Its commands
parse against this build.

It is for the moment a person asks for something Jason should connect to. A tool only named in passing, in campaign
work already under way ("they moved to HubSpot last year"), is not that moment: say nothing about plugins then.

## What you never do

- Read the catalog when nobody asked: not at a session's start, not ahead of time, not to have it ready.
- Write a word of it, or of what the person asked for, into a memory file.
- Install anything without the person's yes to that one plugin.
- Promise what the catalog does not say: no date, no "soon", no list to be put on.

## 1. The brief index

```
jason plugin search
```

With no words it lists every entry, brief: its `id`, `name`, `state` (`ready`, `coming_soon` or `not_installable`), `kind` (`provider`,
`notification` or `subscriber`) and `tags`. Read it whole, and look for an entry that could do what the person named,
by its name and by its tags: an entry may be named for a product while the person named the channel, or the other way
round. The search runs on this machine after the catalog has arrived, so nothing the person said is sent anywhere.

If the catalog cannot be read, say so in one sentence and go on: nothing else needs it.

Where the person asked what Jason connects to, answer from the index: what is ready and what is planned, in a few
words each, grouped as the person's question asks. Where your host draws Jason's cards, show it instead: `show_plugins`
(in Claude Code, `mcp__plugin_jason_jason__show_plugins`), which takes nothing, draws the whole catalog, with a sentence
beside it.

## 2. Only on a hint: the entry itself

When an entry looks like an answer, read it:

```
jason plugin info hubspot
```

It says the entry whole: its description, its state in plain words, its kind, its author, what its package asks for and
`install_command`, the line that installs it where it is a plugin of Jason's own. Judge whether it truly does what the
person asked. A plugin about something else is not offered, even under the name they used: Telegram's plugin delivers
Jason's notifications to the person's own chat, so it is no answer to "can Jason message prospects on Telegram". Where
nothing answers, say so in one sentence: the catalog lists nothing that does it.

Where one entry might be on this machine already, `jason plugin list` shows the plugins placed here; a placed plugin is
not offered again, and what it still needs, its grants and its route or channel, is `customising-jason`'s.

## 3. The offer, in one sentence with its state

Where your host draws Jason's cards, show the entry first: `show_plugin` (in Claude Code,
`mcp__plugin_jason_jason__show_plugin`) with `plugin_id`, the id the index gave. It draws the entry's description, its
state and whether it is placed here. The card is not the person's yes, and it installs nothing; your words beside it are
the one sentence below. Where the tool is not there, the sentence alone.

- **Ready, and Jason's own** (`install_command` is not null): say what it does and that it is ready, and ask whether to
  install it. On their yes, run its `install_command`:

  ```
  jason plugin install slack
  ```

  On a ready plugin of Jason's own not placed here, the card's summary says so: right after the card, call the plugin
  strip, `mcp__jason__plugin`, which draws the person's own Install button under the card in Claude Code's desktop app.
  A press sends the sentence "Install the plugin <id>." as the person's own message, with the id of that card's plugin,
  the `plugin_id` you gave, and the strip sends it only from under the last Plugin card drawn: a press under an older
  strip sends nothing. A message that names its plugin is that plugin's install, with no question, whatever other Plugin
  cards showed: run its `install_command` as above. Ask which one only where the person's own words name no plugin while
  the Plugin cards drawn in this conversation showed Install for more than one plugin: name the plugins the cards showed,
  and install nothing before the answer.

  That strip draws All plugins too. Under a Plugin card whose summary does not name it, call `mcp__jason__card` instead,
  which takes nothing and draws All plugins alone. The card comes after any other work the ask needs. Call the one or the other alone, never in one batch with another tool
  call, as the turn's last call, and end with one sentence to the person.

  Then the plugin still has nothing granted and nothing goes to it: its grants follow, and then, for a provider, its
  route, as `customising-jason` says, or, for a notification plugin such as Slack, never a route but its channel in the
  settings file, as `operating-the-installation` says; each on the person's word, and a secret it needs is the
  person's own to type. If the install answers
  that this release publishes no such package, the catalog is ahead of this release: say so, and `jason update check`
  says whether a newer one is out.
- **Ready, and an outside author's** (`install_command` is null): say it is its author's plugin, not Jason's, and that
  Jason does not install an outside author's plugin in this release; give its page, the entry's `url`. Offer no command
  for it.
- **Coming soon**: say the Reply team plans it and it cannot be installed. Nothing more: no command, no date, no promise.
- **Not installable** (`state` is `not_installable`, with no `install_command`): say the catalog lists it but no command
  here can install it. Never call it ready, and offer no command and no date for it.

Where the chat's mode only reads and proposes, you install nothing: make the offer, and say that this mode does not
install it.

## What this skill does not cover

Writing a plugin of the person's own, changing one, a route or a grant: `customising-jason`. Which plugins and routes
this installation runs, and updating it: `operating-the-installation`. Using a plugin in a campaign once it is
installed and routed: `managed-campaign-work`.
