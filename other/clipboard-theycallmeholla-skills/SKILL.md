---
name: clipboard
description: Copy the message Claude just drafted (a text, iMessage, Slack or RingCentral post, DM, or email) to the Mac clipboard, word for word, without Claude's commentary around it. Chat messages go on as clean plain text; emails also go on as rich text so bold headings and links survive a paste into Gmail. Use when the user types /clipboard or says "copy that", "copy it", "copy the email", "put it on my clipboard", or "clipboard it". Only on request. Never copy on your own just because you wrote a draft, because copying replaces whatever the user already had on the clipboard.
allowed-tools: Bash(${CLAUDE_SKILL_DIR}/scripts/clip.sh *)
---

# Clipboard

Put the message Claude drafted onto the clipboard, ready to paste. Claude Code's built-in
`/copy` copies a whole response (or a block picked from it), markdown and all. This skill
copies only the message, cleaned up for where it is going.

## 1. Find the message

- Look for the most recent draft meant to be sent to someone. It is usually in a code block,
  a blockquote, or under a heading like "Draft".
- Copy the message only. Leave out "Here's a draft:", notes after it, the code fence or `>`
  markers, and any `Subject:` line.
- Copy it word for word. Do not reword, tighten, or re-voice it.
- If the user asks for a change in the same breath (`/clipboard make it shorter`), make the
  change, show the new version, then copy that version.
- Several drafts on screen: the argument picks one (`/clipboard the email`,
  `/clipboard the one to Sam`, `/clipboard 2`). With no argument, copy the most recent one and
  say which one you copied.
- No draft in the recent conversation: say so in one line. Do not write a message just to have
  something to copy.

## 2. Pick the format

**Plain text** is the default: texts, iMessage, Slack, RingCentral, DMs, and anything unknown.

- Remove markdown symbols: `**bold**` becomes `bold`, `# Heading` becomes `Heading`, and
  backticks go away.
- Never drop a link. `[label](https://url)` becomes `label: https://url`, or just the URL when
  the label is the URL.
- Keep line breaks and blank lines between paragraphs exactly as drafted. Put each list item on
  its own line starting with `- `. Keep emoji.

**Plain + rich** is for emails, or anything the user says is going into Gmail, Outlook, or a
doc, when the message has formatting that matters (headings, bold, link text).

- Write the plain version by the rules above. It is the fallback for plain fields.
- Also write an HTML version: one `<p>` per paragraph, `<b><u>Heading</u></b>` for bold
  underlined topic headings, `<a href="...">label</a>` for links, `<ul><li>` for lists.
- Leave out `<html>`, `<body>`, styles, and fonts, so the email client uses its own font.
- The subject line goes in neither file. It is shown in the reply instead.

## 3. Copy

1. Write the plain version to a file in the scratchpad (or `$TMPDIR`) with the Write tool. The
   Write tool keeps quotes, `$`, and backticks out of the shell.
2. If rich, write the HTML version to a second file.
3. Run the script:

```bash
${CLAUDE_SKILL_DIR}/scripts/clip.sh /path/to/message.txt [/path/to/message.html]
```

The script puts the text (and HTML, if given) on the clipboard, reads it back to check it
landed, and prints one line such as `copied 412 characters, 9 lines (plain + rich text)`.
It exits non-zero with a plain-words reason if anything fails.

## 4. Reply

Keep the reply to one line. Do not repeat the message.

- Success: `Copied: the email to Sam (plain + rich).`
- Email: add the subject on its own line in inline code, so it can be grabbed separately.
- Script failed: quote its error exactly, then show the plain version in a single fenced block
  so the user can grab it with `/copy`.
- No Mac clipboard in this session (the script exits 3, for example in Cowork or a cloud
  session): show the plain version in a single fenced block and say to use the copy button or
  `/copy`.

The clipboard is the one on the computer the session runs on. In a remote session viewed from
a phone, the copy lands on that computer, not the phone.
