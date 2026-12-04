---
name: github-bot-posts
license: Apache-2.0
compatibility: Requires the effect-gh OpenCode plugin's `gh` Code Mode tools with a bot set in the plugin's `options.bot`; the Plannotator Inbox for the draft approval when available.
description: Post a GitHub comment, review thread reply, review or comment edit as the user's bot account instead of as the user, through the `gh` Code Mode tools' `as` option set to `bot`. Use when the user asks for a comment, reply or review to come from the bot, or names the bot account as the author.
---

# GitHub Bot Posts

The user can have a GitHub machine user (a bot account) that posts for them, so people can tell an agent's post from one the user wrote. The effect-gh plugin posts as it when a write tool gets `as: "bot"`. The bot's account and token are set in the plugin's options, so agents never handle the token.

Post as the bot only when the user asks for it. Every other post, comment, reply or review goes out as the user, as it would without this skill. Only posts go out as the bot: code still goes out as the user, through the usual commit workflow.

## Which tools

`pr_comment`, `pr_review`, `review_thread_reply`, `issue_comment`, `discussion_comment` and `comment_edit` take `as: "bot"`. Editing a bot comment needs `as: "bot"` too, as only the bot can edit its own comments.

Attachments work as the bot too: pass them in the write's `attachments` with `as: "bot"`, as for any other write. GitHub only accepts an upload against a public repository the token can write to, and the bot can't write to most repositories it posts in, so they upload as the bot against the public repository in the plugin's `bot.uploadRepository`.

## Steps

1. **Draft the text** as `writing-style` says for comments. Write in the first person, as the bot.
2. **End it with the signature**, in small text, naming the model you are:

   ```markdown
   <sub>🤖 Automated assistant working for @<owner>, posted with their approval · <model> in OpenCode<br>Checked: <one line: what you checked></sub>
   ```

   `<owner>` is the user's GitHub login. The signature keeps the bot from looking like the user. Never name the machine, local paths or anything private, in the signature or the post.

3. **Show the user the exact text** and post only once they say go, as an Inbox question in the work's thread when the Inbox is available, and in chat. A request to "comment as the bot" is not approval of text they haven't seen.
4. **Post** with the tool and `as: "bot"`. The `gh.bot` permission prompt shows the text again before it posts.
5. **Check each attachment loads** when signed out: `curl -sS -o /dev/null -w "%{http_code}\n" <url>` gives 302, not 404. An asset can 404 for a minute after the post, so wait before treating it as a failure.
6. **Give the user the link** the tool returns. The tool has already checked that the token belongs to the configured bot.

## When it fails

- **No bot is set up**, or the options are invalid: say so, with the tool's message. Don't post as the user instead, and don't look for a token in the shell, the environment or a password manager.
- **The tool has no `as` input**: the running plugin predates bot posts. OpenCode checks `#main` plugins on startup and every 24 hours; `opencode plugin update '<the plugin's configured target>'` fetches and reloads it now.
- **The token command fails**, for example a password manager that wasn't approved: report the tool's message and ask the user to approve it or fix the command.
- **An attachment upload fails with a 404**: the bot has no `uploadRepository`, or can't write to it. Report it and ask the user to set `bot.uploadRepository` to a public repository the bot owns. Don't post the attachment as the user instead, unless they ask.
