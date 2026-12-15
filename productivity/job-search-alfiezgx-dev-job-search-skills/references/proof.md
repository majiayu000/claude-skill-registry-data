# Correct one fact across a set of drafts

Use this check when preparing a complete packet from verified evidence or reviewing a correction. The assistant prepares all mappings. Keep the candidate's files, local paths and the indexes private.

## Once per reviewed draft

Create the application JSON using the packet guide. Include the same stable job key as the search file. In a separate support map, give the verified claim IDs behind every factual section. Index positions, bullets, qualifications and answers from zero.

```json
{
  "summary": ["E1", "E2"],
  "job.0": ["E1"],
  "job.0.bullet.0": ["E2"],
  "education.0": ["E3"],
  "answer.0": ["E2"],
  "interview": ["E1", "E2"]
}
```

Here job.0 covers title, employer and dates together. Include only existing fields. Confirm that each ID really supports the corresponding language and scope, down to each figure and unit. Never cite a related fact in place of a missing one. For interview prompts, cite every fact the question assumes. Only a genuinely fact-free question may use an empty array in the interview field. Contact details and the destination are outside the field map. The whole-file fingerprint also flags changes to those parts when the draft is supplied.

```sh
python3 scripts/proof.py index SEARCH.json PACKET.json SUPPORT.json --version cv-v1 --out INDEX.json
python3 scripts/packet.py PACKET.json --index INDEX.json --search SEARCH.json --out NEW.html
```

Checked generation revalidates the evidence, copy, role identity, shortlist and check date before writing. Run it before adding a new prepared key to the tracker. If the role is already tracked, review its history separately. Do not erase a log entry to pass this check. For a redacted or provisional packet without enough evidence, supply draft text and missing facts separately. Do not label an unchecked file as reviewed.

## When a fact changes

Update the evidence record first. Keep stable IDs. Do not delete the original version of any material already used. Run a batch check against the entire private set of indexes for this candidate. Then check the current draft explicitly.

```sh
python3 scripts/proof.py check SEARCH.json INDEX1.json INDEX2.json --json
python3 scripts/proof.py check SEARCH.json INDEX1.json --packet PACKET.json --json
```

Exit 0 means no change detected in the requested checks. Exit 1 means review, and exit 2 means invalid input. The first command compares recorded links with the current evidence, without rereading drafts. The second also detects edited or added text. Changes to source labels also trigger review. Each index stores hashes, IDs and field paths. It is an audit aid, not encryption or proof of authenticity.

Return the affected job, version, passage, reason and next action. For drafts, recheck the meaning of the revised claim against each job and correct only the affected passages. Run the shortlist again. Create a fresh version and index. For previously sent material, preserve what was sent and prepare an honest clarification for the candidate to review. Never alter history, silently replace a submission or contact anyone.

## Offline practice

For a historical simulation only, set `"fictional":true` in the draft before indexing and use a reserved example.org listing. Supply `--rehearse-on YYYY-MM-DD` on the checked packet command. Use the same review date for the path comparison and shortlist. The output shows a non-clickable mock address. Keep practice history separate. Never backdate a real application or use a rehearsal to bypass an expired check.
