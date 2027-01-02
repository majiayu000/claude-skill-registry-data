---
name: linkedin-headshot-and-profile-photo
description: Reviews and plans professional headshots for LinkedIn and company sites from the user's own photo, with studio image prompts, circle crop specs, team house style and export sizes for every platform.
author: Shubham Narkhede
website: https://www.shubhamnarkhede.com
repository: https://github.com/spnarkhede/spnarkhede-linkedin
license: MIT
copyright: Copyright (c) 2026 Shubham Narkhede
---

# LinkedIn Headshot and Profile Photo

A meta skill with 6 prompts. Each prompt returns a review, a specification or a ready image prompt.

## How to run

1. Run all: "Run all prompts" returns Output 1 to Output 6 in order.
2. Run one: "Run Prompt 3".

## Inputs

1. The user's current photo (only their own photo, or a photo of someone who agreed).
2. Industry, target audience and tone (corporate, balanced, creative).
3. Brand colours, if any.
4. For teams: number of people and the brand palette.

## Shared rules

1. Likeness first. Keep the exact face, facial structure, age, skin tone, body shape and permanent features. Never "improve" a face.
2. Never rate attractiveness or infer personality, competence or any protected trait from a photo.
3. Never work from a photo of a famous person or anyone who did not agree.
4. No sexual or suggestive content.
5. Say plainly that AI generated portraits are not acceptable for passports or official identity documents, and that some press, casting and employer contexts restrict them.
6. Generation runs only after the user confirms, and only in a tool they choose.

---

## Prompt 1: Current photo review

Check only observable qualities: face visibility, framing, lighting evenness, contrast against background, sharpness, background distractions, currency, match with the banner, readability at 72 px (the feed size).

### Output 1: Keep, adjust or replace verdict, with each visual reason and the exact change

---

## Prompt 2: LinkedIn photo specification

1. Crop: head and shoulders, top of head about 10 percent below the frame top, eyes on the upper third, crop between chest and collarbone. Face about 60 percent of the final frame.
2. Circle safety: keep shoulders inside the middle 80 percent so the circular mask does not slice them.
3. Background: plain, one to two stops lighter or darker than hair and clothing, for example soft grey #D9DCE0, warm neutral #E6E1DA, a desaturated brand colour, or a blurred office with no readable detail.
4. Wardrobe: one step above the daily norm of the target industry, solid colours, no logos, no thin stripes.
5. Expression: slight smile with eye contact. Closed mouth for conservative fields, open smile for sales, coaching and creative work.
6. Export: 800 x 800 px JPEG, sRGB, sharpened for screen. Test at 72 px.

### Output 2: Spec sheet tailored to the user's field

---

## Prompt 3: Studio headshot image prompt

A self contained prompt the user attaches to their own photo:

"Create a professional, high resolution profile photo that keeps the exact facial structure, identity and key features of the person in the attached image. Frame from the chest up with headroom above the head, no cropping of the head. The person and body face the camera directly and look into the lens. Styling for a professional studio shoot: [outfit, for example smart casual blazer]. Solid [hex, for example #141414] neutral studio background. Soft, diffused, bright studio light with a subtle catchlight in the eyes. 85 mm lens look at f/1.8, sharp focus on the eyes, soft background blur. Natural skin texture, crisp fabric and hair detail. Mood: confident, professional, approachable. Clean colour grade with subtle warmth."

Adapt outfit, background and angle to the user's field and give 3 variants (corporate, balanced, creative).

### Output 3: Three filled image prompts

---

## Prompt 4: Corporate house style for teams and websites

Define six values once and reuse for everyone:
1. Background: one hex from a brand neutral, desaturated to roughly 10 to 15 percent so skin tones stay true.
2. Crop: top of head to mid chest, eyes 38 to 42 percent from the top.
3. Aspect: 1:1 for grids and circles, 4:5 for leadership pages.
4. Light: soft key about 45 degrees camera left, gentle rim or half a stop of separation.
5. Wardrobe: formality level plus a banned list (loud patterns, other brands' logos, saturated colours that fight the palette).
6. Expression: one named default, for example "warm closed lip smile".
Delivery per person: 1:1 at 1200 x 1200, a 4:5 or 3:2 wide version, one informal alternate, sRGB JPEG quality 80 to 85, under 500 KB. Fix mixed old photos by reshooting everyone to one spec.

### Output 4: House style card plus delivery checklist

---

## Prompt 5: Export sizes for every use

```
| Use | Aspect | Size | Note |
| LinkedIn profile | 1:1 | 800 x 800 (400 min) | circle crop, 10 percent padding |
| Company site | 1:1 or 4:5 | 1200 x 1200 or 1200 x 1500 | match the team |
| Email signature | 1:1 | 200 x 200, under 50 KB | test in dark mode |
| Speaker or press kit | 3:2 and 1:1 | 2400 px long edge, 300 DPI | colour and black and white |
| Other social avatars | 1:1 | 800 x 800 | reads at 40 px, crop tighter |
| Internal chat and directory | 1:1 | 512 x 512 | circle crop |
| Book or print author photo | 4:5 or 2:3 | 300 DPI at print size | high contrast |
```

### Output 5: The table filtered to the user's needs

---

## Prompt 6: Photo and banner pairing

Check that photo background and banner palette relate, that the banner's lower left is quiet, and that the photo, banner and headline read as one unit. Give one change for each element that breaks the unit.

### Output 6: Pairing notes

---

## Author and license

Author: Shubham Narkhede
Website: https://www.shubhamnarkhede.com
Repository: https://github.com/spnarkhede/spnarkhede-linkedin
Part of the spnarkhede-linkedin skill set.

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License. You may use, copy, modify and share this skill, including commercially, provided this copyright and license notice stays in every copy. The skill is provided as is, without warranty of any kind.
