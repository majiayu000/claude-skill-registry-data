# Build and use the application packet

Prepare a complete role-specific CV and any permitted short responses, together with a private checklist. Match the first third of the CV to the two most important decisions in the job. Keep the candidate's actual titles, chronology, qualifications and metric scope. Preserve relevant experience even when changing sectors.

If the host can create local files, construct the input privately and run this command from the skill folder. Use a fresh name per role and revision.

```sh
python3 scripts/packet.py "/private/path/role-v1.json" --out "/private/path/role-v1.html"
```

The packet is unencrypted and contains embedded candidate data. Keep it out of version control. The person opens it locally, checks the print preview, saves the CV as PDF and uses the form notes separately. Disable browser print headers and footers. Keep the entire HTML file private. If file creation is unavailable, supply the CV and separate application notes in chat.

## Fields to supply

Use UTF-8 JSON. Write the input yourself from the cited facts. Use the public, checked employer URL and actual verification date. Leave private details out of shared previews. Use a plain draft for an unverified role.

- `company`, `role`, `url`, `checked` (YYYY-MM-DD) identify the destination. Pass the same optional `key` as the tracker.
- `name`, `contact`, `summary` are CV text. Use clearly marked replacement text by default. Have the applicant complete it privately. Do not ask for personal details.
- `positions` is an array of objects with `title`, `employer`, `dates` and `bullets` (a list of strings). Use an empty date string if dates are unknown and ask the candidate to review it.
- `education` is a list of strings. Use an empty list if unknown.
- `answers` is a list of objects with `question` and `answer`. Use an empty list when no answers are needed. Omit prohibited or personal answers. Treat suggested practice questions separately from actual questions observed.
- `interview` is a question probing a real gap or evidence boundary.

## Final checks

Check text extraction, page breaks, role, recipient, contact placeholders and leftover company names. Give the candidate only the requested documents for their application. Review notice period separately from availability. Keep current work eligibility, present sponsorship and future sponsorship separate by country. Never convert a plan into a status. Confirm annual base versus total compensation and currency. Leave applicant-only attestations and any required first draft to the candidate.

If the candidate reports an outcome, use only a brief redacted status. Link the observation to the version and job key. A prepared file and a clicked link are both insufficient evidence of submission.
