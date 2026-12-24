---
name: product-site
description: Use when the user asks for a website or landing page for a product, tool, plugin or open source project, or asks to improve one ("make a site for this", "the page looks empty", "too text heavy", "make it pop", "add three.js", "how do people install it", "update the OG image", "the video is buffering"). For one screen inside an app use module-loop; for pages that teach a subject use clear-explainer.
---

# Product site

A visitor gives the page about five seconds. In that time they should see what the
product does, and be able to start using it, without scrolling.

## 1. Settle these with the user, in one question

| Decide | Default |
|---|---|
| The one thing the page must show | The product's effect, acted out, not described |
| Look | Dark, unless the product already has its own theme |
| Openings | Show 2 to 4 working ones side by side; the user picks |
| Where it lives while in progress | A private preview. The public page changes only when the user says publish |

Use the product before writing about it. The page may claim only what you saw it do.
What you could not check, such as where data goes, is a question for the user, not a guess.

## 2. First screen

- **How to start sits in the first screen**, under the headline: the install command or
  sign-up, with a copy button. Never only at the bottom.
- **Keep the words small:** a headline of 2 to 4 words, one sentence, the start command
  or main button, and at most two quiet links (the top bar is separate). If the user says it is heavy, cut words before shrinking type.
- **Top bar, by convention:** product name on the left; on the right two or three links,
  then the main action. For open source that is How it works, a sample or docs,
  Contribute, and a GitHub button with its icon.
- **Every command on the page has a copy button.** Test each one by reading the clipboard:
  two commands must stay on two lines.

## 3. The moving part

Act out the product's story in the visual: the problem, the change, the result.

- **One focal point.** The action and the result happen in the same place, near the middle
  of the visual and level with the headline. If things land at the bottom and the result
  appears at the top, the eye has to hunt for it.
- **Make the result pop.** While it is on show, darken the rest of the visual and blur it
  slightly; the headline and buttons stay bright. Then bring the rest back.
- **It loops by itself.** No replay button, no hard restart. Add a small pause button:
  movement that starts by itself and runs over 5 seconds needs one (WCAG 2.2.2). End the
  scene with something worth watching, such as crumbling to dust, and rebuild the next
  round from it.
- **Solid things stay solid.** When objects fall or pile up, use a real physics engine
  (matter-js is enough for 2D). Words that cut through each other read as a bug. Throw
  them in from several sides, and turn them level so the text can be read.
- **No half-covered words.** Where things stack in depth, fade or drop the label of anything
  behind, or space them so every label shows in full.
- **A floor must look like a floor:** a visible edge, thickness and a soft reflection.
- **No empty half.** The background belongs to the same world and reacts to light, the
  pointer and the section in view. Keep it calm behind text.
- Reduced motion gets a still of the result, not of the empty start.

## 4. The rest of the page

- Order: film or demo, how it works in 3 steps, what you get (before and after pairs beat
  paragraphs), what happens to your data, footer.
- **Cards over a busy background need depth:** an outline, a lit top edge, a visible side
  and a deep shadow. Give every card, player and button the same treatment.
- Icons beside links and headings, from one set. Use the real logo for GitHub and others.
- Show more, write less. If a picture says it, delete the sentence.

## 5. Film on the page

- A "Watch" link scrolls to the player first, then starts it with sound. The click allows
  sound in most browsers; if play is refused, start muted.
- Captions are a track, on by default. Watch it with them on. No film or captions yet:
  `product-video` makes them; leave the player out until the file exists.
- **Encode for the web, not the archive.** For flat graphics at 1080p:

  ```bash
  ffmpeg -i film.mp4 -r 30 -c:v libx264 -preset slower -tune animation -crf 25 \
    -maxrate 700k -bufsize 1400k -profile:v high -level 4.0 -g 60 -pix_fmt yuv420p \
    -c:a aac -b:a 96k -movflags +faststart demo.mp4
  ```

  For 60 frames a second drop `-r 30` and use `-level 4.2 -g 120`. Live footage needs a
  higher cap. Look at a text-heavy frame before accepting it.
- `preload="metadata"` at first. Switch to `auto` when the page has loaded if the film is
  under about 3 MB, otherwise when the visitor nears the player or points at Watch. Leave
  it alone where data saving is reported on (not every browser reports it). Slow a 3D background down while the film plays.
- "It buffers": measure the file, the host and the page's own load separately. Test with a
  server that sends the file slowly, or confirm in the network panel that throttling really
  slowed the video. If you
  cannot reproduce it, say so, and do not claim it is fixed.

## 6. Sharing and open source details

- Title, description, canonical link, `og:` and `twitter:` tags with full web addresses,
  image size and image alt text, a browser-tab icon, a touch icon and a theme colour.
- **Share image, 1200 by 630:** taken from the page's own best moment, with the name and
  headline large enough to read as a small thumbnail.
- For an open source project, link to files that exist: licence, contributing, code of
  conduct, security, issue forms, a pull request template. `gh api repos/OWNER/REPO/community/profile`
  gives GitHub's own score, but it leaves out the security page and can miss issue forms,
  so check those files directly.
- A security page must give a way to report in private that really works.

## 7. Before you show it

Run `ui-self-audit`, with its "Be the critic first" section, on the moving part as well:

1. Full-size frames at the busiest, emptiest and mid-change moments, plus the result, at a
   wide desktop, a laptop, a tablet and a phone.
2. Measure what you can: overlap between solid objects (compare their boxes once they have
   settled), frames per second (count animation frames over 3 seconds), sideways
   scroll down to 320 wide (the audit script covers it).
3. After each fix look for the opposite fault. Shrinking the text can leave a hole; adding
   objects can bring the overlaps back.

After publishing, open the public address: the page, film, share image and every link.
Say what was not tested, such as a real phone or Safari.

## Red flags

| Thought | Reality |
|---|---|
| "Install goes in its own section below" | People who are ready to try it should not have to scroll. |
| "The scene explains itself" | Ask where the eye goes at each moment. If it jumps, restage it. |
| "It passed every check" | Checks do not see dull, empty or crowded. Look at full size. |
| "They said publish the page, so I'll merge the rest too" | Each public step needs its own yes. |
