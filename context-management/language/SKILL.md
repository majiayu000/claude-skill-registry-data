---
name: language
description: Have English replies rewritten in your language, or turn that off.
disable-model-invocation: true
---

# Reply-language check

1. Take the argument: a language, or `off`. From `/empstack:language` it is `$ARGUMENTS`. Sent here by a hook note, it is the language the note names. A word for off in the user's language, such as `끄기`, means `off`.
   - The note names several languages that share one script → ask which one.
2. Run `node "<dir>/set.mjs" <language>`, where `<dir>` is the folder holding this file. Pass the language as the user wrote it, English or native name.
   - No language → the script lists the supported ones. Ask which one, then run it again.
   - Not supported → name the supported languages, and say that languages written in Latin letters cannot be told from English, so they are not offered.
   - Turned off → say so, and stop. Their memory line, if any, stays.
3. Say, in that language, that from the next reply on, a reply that comes out mostly English is sent back once to be rewritten, and an English note between tool calls gets a reminder to write the rest of the turn in that language.
4. Look at the memory already in your context (`CLAUDE.md` files, `~/.claude/rules/`) for a line that tells you to answer in that language.
   - None → say the hook only fixes a reply after it is written, and each fix costs a rewrite. Suggest one line for their memory, in their language, with any style the user asked for, for example `한국어로 답해 줘. 코드, 경로, 오류 메시지는 그대로 둬.` Offer to add it to `~/.claude/CLAUDE.md`, and write it only on their yes.
