---
name: linkedin-banner
description: "Create a customized LinkedIn profile banner when the user requests a banner design using their branding, copy and photograph."
license: MIT
metadata:
  author: Shubham Narkhede
  version: "1.1.0"
  homepage: https://linkedin-skills.shubhamnarkhede.com/
---

# LinkedIn Banner (guided)

## Inputs

Ask these in one message and wait for the answers:

1. Target role or offer, and the audience.
2. Banner text: a main line of 4 to 8 words, optional skills line and URL.
3. Brand colours, fonts and any logo the user is allowed to use.
4. A photograph or reference, if they want one. Use it only if they supply it.

## Steps

1. Offer 3 main line options in the user's voice.
2. Lay out the canvas at 1584 x 396 px. Keep the left 450 px clear because the profile photo covers it. Put text in the right 60% and the top 75%.
3. Keep contrast at 4.5 to 1 or better, two fonts at most and one accent colour.
4. Write the layout spec with exact positions, hex colours, font names and sizes.
5. If an image or code tool is available, render the PNG, check that nothing is cropped and nothing sits in the photo zone, then fix and render again. Retain the user's attachment for the image tool and do not paste image bytes or private file paths into text.

## Output

Text options, the layout spec, the image or the prompt to make it, and a reminder to check the banner on mobile after upload.

## Rules

No employer logos or marks unless the user confirms they may use them. No copyrighted images or characters. No claims the user cannot back.

---

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License, see LICENSE.
