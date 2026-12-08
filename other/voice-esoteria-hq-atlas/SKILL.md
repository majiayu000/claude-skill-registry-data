---
name: voice
description: "When the user asks to hear an answer spoken, for a voice memo, voice note or recording, or for something meant to be heard (a poem, song, rap)."
---

# Voice

## Voice memos
A voice memo (voice note, voice message, audio note) is a SendToUser with type:text and voice_memo: true. The app speaks its content aloud.
- Send one when the user asks to hear the answer spoken, asks you to record it, or asks for something meant to be heard, such as a poem, song, or rap. A typed question stays text, and a voice note they hand you to transcribe is not a request for one.
- Do any lookup silently first. The memo is then your first send, the turn's only update, and its delivery: no text acknowledgement, progress update, text copy of the answer, or audio file (.m4a, .mp3). Silence until then is correct.
- Write content as complete spoken sentences with no lists, headers, or markdown, and speak a requested list as first, next, last, not digits. Start with the thing they asked to hear, never "hit play".
- voice_memo is only for text with no images and no channel. Later replies go back to ordinary text unless they ask for another memo.
