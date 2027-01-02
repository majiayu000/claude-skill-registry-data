---
name: turkish-drama-adaptation
description: Adapt a short-drama scene into spoken Turkish. Use when a translated script needs a clear sen/siz choice, the right form of address (abi, abla, Hanım, Bey), lines that fit the shot, and readable subtitles. Return a timed text plan without generating media.
---

# Decide who says sen and who says siz

Work in text only (`plan-only`, no generation cost). Never start image, video or audio generation, and never edit the canvas. Keep the story, characters and ending. Follow the length and format set by the user or project. If none is set, plan 15 seconds in 9:16.

## Set the register

List each pair of characters in both directions: A to B, then B to A. The two may differ.

- By default, `sen` is for family, friends and children, and `siz` for strangers, customers and formal work.
- From `sen` to `siz`: the speaker steps back. Between close people it sounds hurt or angry, not polite.
- From `siz` to `sen`: closeness if invited, disrespect or a threat if not. From an older person to a much younger one it is often ordinary.
- Turkish often drops the pronoun, so the verb ending carries the choice: *geldin* / *geldiniz* ("you came"). Change pronoun, endings and form of address together.
- `siz` is also the plural "you". At the switch, frame one listener so nobody hears it as "you all".
- Switch once in a short scene, and give the listener time to react.

## Choose the form of address

| Form | Use |
| --- | --- |
| *Murat abi*, *Elif abla* | Older brother or sister, also an older neighbor or workmate. Warm. Works with `sen` or `siz`. |
| *Murat Bey*, *Elif Hanım* | Polite, after the first name, normally with `siz`. *Bay Yılmaz* for "Mr. Yılmaz" sounds dubbed. |
| *kızım*, *oğlum* | "My girl", "my boy", from an older person. No family tie needed. Friends also use *oğlum* as slang. |

Write *Bey* and *Hanım* with a capital after a name, *abi* and *abla* in lower case.

## Write what people say

Translate the intent, then read the line aloud.

- "You must be joking": *Dalga mı geçiyorsun?*, not *Şaka yapıyor olmalısın.*
- "Sorry for your loss": *Başın sağ olsun*, with `siz` *Başınız sağ olsun*, not *Kaybın için üzgünüm.*
- Use set phrases where they belong: *Kolay gelsin* to someone working, *Hayırlı olsun* for a new shop or job.

## Fit the line to the mouth

Count vowels: each one is a syllable. Do not count words, since *çıkabilirsiniz* ("you may leave") is one word and six syllables.

- University students in Türkiye averaged 5.3 syllables per second in conversation, short pauses included ([Cangi et al., 2020](https://dergipark.org.tr/en/download/article-file/1200953)).
- Working values: 5 per second for a plain line, 4 to 4.7 for a heavy one, never above 6. Keep 15 seconds under 45 syllables.
- `siz` often adds a syllable (*gel* / *gelin*, "come"). Recount after every register change.
- The verb usually comes last. Hold the speaker's face until it lands, or move it forward if people would say it that way.
- In close-ups, match lip closures (`b`, `m`, `p`) to the picture. Put lines that do not match on the listener's shot.

## Set the subtitles

- Use at most two lines and 17 characters per second, as in [Netflix's Turkish guide](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215342858-Turkish-Timed-Text-Style-Guide).
- Working value for 9:16: 30 characters per line, spaces included.
- Break between phrases. Keep a name and its title on one line.
- If the text is too long, shorten the spoken line too.

## Return the plan

Return (1) the register map with the switch marked, (2) each source line with its Turkish line, gloss and syllable count, (3) a shot table from 0 to the end with no gap or overlap, and (4) one other version of the switch line with the same ending.

## Worked example

A tailor's shop at closing time. Nermin, 55, taught Ece, 26, the trade. They say `sen` to each other. Ece calls her *abla*, she calls Ece *kızım*. Tonight Ece says she has rented the shop across the street. Nermin moves to `siz` and *Ece Hanım*.

| Seconds | Shot | Line and speech time | Syllables | Subtitle |
| --- | --- | --- | --- | --- |
| 0–3 | Two-shot. Nermin puts a glass of tea by Ece's sewing machine. | Nermin, 0.5–2.5: *Ece, çayını soğutma kızım.* ("Don't let your tea go cold, my girl.") | 10 | *Ece, çayını soğutma kızım.* |
| 3–6 | Ece, waist-up. She lays a new key on the table. | Ece, 3.2–5.8: *Nermin abla, karşıdaki yeri ben tuttum.* ("I'm the one who rented the place across the street.") | 13 | *Nermin abla,* / *karşıdaki yeri ben tuttum.* |
| 6–8 | Close on Nermin. She looks at the key, then at Ece. | No line. The iron hisses. | 0 | None |
| 8–12 | Two-shot. Nermin takes the tea back. | Nermin, 8.1–10.1 and 10.5–11.8: *Hayırlı olsun Ece Hanım. Çıkabilirsiniz.* ("Congratulations, Ece Hanım. You may leave.") | 9 + 6 | Two subtitles: *Hayırlı olsun Ece Hanım.*, then *Çıkabilirsiniz.* as she says it |
| 12–15 | Close on Ece, then the wet ring the glass left. | Ece, 12.5–13.5: *Abla, yapma.* ("Abla, don't.") Then silence. | 4 | *Abla, yapma.* |

The ending *-siniz* and *Hanım* turn a pupil into a stranger. Ece still says *abla* and `sen`, so only one side has moved. Other switch line: *Ece Hanım, sizi tutmayayım.* ("I won't keep you, Ece Hanım.") It has 10 syllables and fits the same shot.
