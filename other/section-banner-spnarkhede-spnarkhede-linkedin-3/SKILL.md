---
name: section-banner
description: 'Designs a LinkedIn background banner at 1584 x 396 px with a value line placed clear of the profile photo. Use when the user wants banner text, a banner layout, or a ready to upload banner image. Not for the headline (use section-headline).'
license: MIT
metadata:
  author: Shubham Narkhede
  version: "1.0.0"
  homepage: https://www.shubhamnarkhede.com
  github: https://www.github.com/spnarkhede
---

# LinkedIn Banner

The banner is the largest image on the profile and most people leave the default grey. A good banner works as a second headline. The common mistake is text hidden behind the profile photo or cropped on mobile.

## Step 1: Collect inputs

1. Target role and one line value proposition
2. 3 to 6 core skills
3. One proof point (employer, adoption, award)
4. Website or portfolio URL
5. Brand colours or employer guidelines, if any

## Step 2: Write the text

| Line | Purpose | Example shape |
| --- | --- | --- |
| Main line | Role or value, 4 to 8 words | [Role] and [Role] Engineer |
| Skills line | 3 to 6 skills, middle dots between | React · TypeScript · Kubernetes |
| Proof line | One fact | Design system used by 5 products |
| URL | Where to learn more | yoursite.com |

Offer 3 alternative main lines. If the user has a second language profile, add one main line in that language.

## Step 3: Lay it out

- Size 1584 x 396 px, PNG, under 8 MB.
- Leave the left 450 px clear. The photo covers the bottom left on desktop and the centre on mobile.
- Keep text in the right 60 percent and the top 75 percent.
- Text contrast at least 4.5 to 1. Dark background with light text, or the reverse.
- Two fonts at most, one accent colour.
- Optional background: a subtle pattern linked to the field (node graph, grid, blueprint lines). No stock photos of handshakes.

## Step 4: Produce the image

If an image or code tool is available, render the PNG (for example with Python Pillow or HTML and a screenshot), then look at the result. Check that no text runs off the edge and nothing sits in the photo zone. Fix and render again if needed.

Without an image tool, give the full spec: colours as hex codes, font names and sizes, exact positions.

## The refusals

- No employer logos or brand marks unless the user confirms they may use them.
- No copyrighted images or characters.
- No text in the photo zone.
- No claims the user cannot back.

## Output

The banner text options, the layout spec, and the PNG file if one was rendered, with one line telling the user to check it on mobile after upload.

---

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License, see LICENSE.
