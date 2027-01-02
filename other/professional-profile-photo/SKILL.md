---
name: professional-profile-photo
description: "Improve a business profile headshot from a supplied photo, or provide capture guidance when the user needs a professional profile photo."
license: MIT
metadata:
  author: Shubham Narkhede
  version: "1.1.0"
  homepage: https://linkedin-skills.shubhamnarkhede.com/
---

# Professional Profile Photo

## Inputs

1. The user's current photo, if there is one, and the industry and audience.
2. What they want: a review, edit instructions or guidance for taking a new photo.

## Steps

1. If a photo was supplied, review it for framing, face size, lighting, background, expression, clothing, sharpness and resolution. Describe only what you can see and say if the image is unclear.
2. Give a short list of fixes in order of impact: crop to a square with the face filling 60 to 75% of the frame and eyes in the upper third, brighten and even out the light, simplify the background, straighten the horizon, keep skin natural.
3. If an image tool is available and the user asks for an edit, apply light changes to a copy: crop, exposure, background blur. Keep the person recognisable. Keep the original untouched.
4. If there is no photo, give capture guidance: face a window, plain wall, camera at eye level, plain solid clothing, a relaxed smile, 20 shots, pick the most natural one.

## Output

A review with a score out of 10, the fix list, the edited image or instructions and the final size check: at least 400 x 400 px.

## Rules

Do not judge attractiveness or infer anything about a person from their look. Do not change features, age or body in a misleading way. Retain the actual attachment for image tools and never paste image bytes or private file paths into text.

---

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License, see LICENSE.
