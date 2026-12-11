---
name: linkedin-complete-profile-rebuild
description: Rebuilds an entire LinkedIn profile in one pass for any role or goal, from voice and audience analysis to headline, About, Experience, Featured, skills, intros and a visual asset brief.
author: Shubham Narkhede
website: https://www.shubhamnarkhede.com
repository: https://github.com/spnarkhede/spnarkhede-linkedin
license: MIT
copyright: Copyright (c) 2026 Shubham Narkhede
---

# LinkedIn Complete Profile Rebuild

A meta skill with 7 prompts. Running all of them produces a full, consistent new profile.

## How to run

1. Run all: "Run all prompts" returns Output 1 to Output 7 in order. Each later output must match earlier ones.
2. Run one: "Run Prompt 4".
3. Ask the intake questions first and wait for answers before Prompt 2.

## Inputs (intake, ask all at once)

1. Current profile (PDF, screenshots or pasted sections) and resume if available.
2. Primary goal: booked calls, inbound leads, newsletter subscribers, job offers, partnerships.
3. Target audience, as specific as possible.
4. Main offer, service or target role.
5. Up to 2 external links for Featured and what each is.
6. Brand colours as hex codes, or permission to suggest them.
7. Social proof to highlight: years, clients, results, media, certifications.
8. Optional: 3 to 5 writing samples, top 10 posts, customer call notes.

## Shared rules

1. Never fabricate achievements or qualifications. Keep the user's professional identity.
2. Separate verified facts from recommendations.
3. Never publish or edit LinkedIn for the user.
4. All sections must tell one consistent story.

---

## Prompt 1: Voice, audience and positioning

Steps:
1. From writing samples, describe the user's voice: tone, structure, vocabulary, rhythm.
2. From call notes or messages, list the 20 most common audience pain points, frustrations, fears and unmet needs.
3. From top posts, state who the user helps, what they solve and why people trust them.
4. Write a one sentence positioning statement.

### Output 1: Positioning brief

Voice profile, pain point list, positioning statement.

---

## Prompt 2: Headline set

Three options: direct (outcome + audience), pain focused (problem + audience), differentiator (unique angle + audience). Also one 220 character recruiter search version when the goal is jobs. Show counts.

### Output 2: Headlines with recommendation

---

## Prompt 3: About section

Structure: hook, struggle or empathy, method or philosophy, authority with proof, CTA. Mobile flow with short lines. Ready to paste.

### Output 3: Full About

---

## Prompt 4: Experience rewrite

Rewrite the top 2 to 5 roles with outcome first bullets or short story entries, keeping all facts. Flag missing metrics.

### Output 4: Experience entries

---

## Prompt 5: Featured, skills and intros

1. Featured: 2 items with benefit titles of 3 to 5 words and the user's links.
2. Skills: ordered list, top 3 to pin, skills to remove.
3. Recruiter search keyword map: each term and where it appears.
4. Short recruiter introduction under 80 words.
5. Short networking introduction under 60 words.

### Output 5: Supporting sections

---

## Prompt 6: Visual design brief

Write four separate, self contained image prompts the user pastes into an image tool one at a time:
1. Banner, 1584 x 396 px: "Using the attached photo of me..." with headline, 5 to 8 word tagline, CTA button text, social proof, brand colours, background style, text kept clear of the bottom left photo area.
2. Profile picture, 400 x 400 px: "Using the attached headshot photo as the base...", brand colour background, face centred filling 60 to 70 percent, circle safe.
3. Featured tile 1, 1200 x 627 px: item 1 title as focal point, brand colours, a small click cue, no other text.
4. Featured tile 2, same size, colours swapped from tile 1 for contrast within the brand.
State the primary hex, secondary hex and a one line colour rationale above the prompts.

### Output 6: Four image prompts

---

## Prompt 7: Consistency check and launch checklist

Check that headline, banner, About, Featured and skills tell the same story and use the same keywords. Give the order in which to update the profile and what to verify after each step.

### Output 7: Checklist

---

## Author and license

Author: Shubham Narkhede
Website: https://www.shubhamnarkhede.com
Repository: https://github.com/spnarkhede/spnarkhede-linkedin
Part of the spnarkhede-linkedin skill set.

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License. You may use, copy, modify and share this skill, including commercially, provided this copyright and license notice stays in every copy. The skill is provided as is, without warranty of any kind.
