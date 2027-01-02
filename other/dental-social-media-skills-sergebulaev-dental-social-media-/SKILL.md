---
name: dental-social-media
description: "Social media skills for dentists and dental practices: a monthly content calendar, posts with a HIPAA consent and ADA Code check (no painless, guaranteed, permanent or specialist claims), the Benefits Countdown for year-end dental benefits and dental health months, and Google and Yelp review replies that never confirm a patient. Business memory, drafts in Publora, never published without your yes. Not for patient messages or clinical notes (use your practice software)."
license: MIT
---

# Dental Social Media Skills

A bundle of 3 skills for dentists and dental practices: what to post and when, posts
written in your voice with the HIPAA and ADA Code check, a data card for the
picture, and drafts in Publora. One signature move: Benefits Countdown.

## When to use this bundle

- **A month of posts, or first-time setup** -> `dental-content-planner`
- **One post, a caption, or checking a draft** -> `dental-post-writer`
- **The year-end benefits countdown, Children's Dental Health Month (February), Dental Hygiene Month (October), mouthguard and Halloween posts, and HIPAA-safe replies to online reviews** -> `dental-benefits-countdown`

## Core pattern

1. **Memory first.** `./dental-memory/`: profile, voice, rules, facts, ideas,
   lessons, consent (`references/memory.md`).
2. **Facts from sources.** Every number comes from a fetched feed or from
   memory (`references/sources.md`, `lib/provenance.py`).
3. **The check, every time.** HIPAA and ADA Code plus the common rules,
   shown with every fix (`references/compliance.md`, `references/precedence.md`).
4. **A draft, not a post.** Publora draft with the card attached; scheduling
   only after a yes to a read-back (`references/publishing.md`).

## Keys

API keys are optional and live in environment variables or `.env`. No skill here
asks for a key in the chat, repeats one or writes one into a file.

## Shared references

- `references/sources.md`, `references/calendar.md`, `references/post-ideas.md`
- `references/compliance.md`, `references/compliance-common.md`, `references/compliance-rules.json`
- `references/memory.md`, `references/publishing.md`, `references/images.md`, `references/autopilot.md`
- `references/voice-rules.md`, `references/precedence.md`, `references/untrusted-content.md`

## Voice rules

No em dashes. Specific numbers from the source beat adjectives. The owner's
own lines first. Full list: `references/voice-rules.md`.

Not legal advice; the owner is responsible for what they publish.
