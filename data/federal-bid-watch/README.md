# Federal Bid Watch

Triage US federal solicitations with a text-only agent skill. Flag shortened response windows, distinguish removed notices from confirmed cancellations and check time zones before routing an opportunity to a proposal team.

## Try it without an account

Read [SKILL.md](SKILL.md) and give a compatible assistant the [fictional change report](example.json). Ask it to use the export only and rank bids by deadline risk. The example uses fabricated identifiers and dates.

- EX-1 is due two hours earlier after converting the old UTC offset.
- EX-2 disappeared from the extract. Its cancellation is unconfirmed.
- EX-3 is a newly qualifying notice. Check the original solicitation before deciding to bid.

## Install

Review the skill first. With the Skills CLI in a project directory, run the following command and choose your assistant.

    npx skills add Nephtys000/federal-bid-watch --skill federal-bid-watch

Alternatively copy SKILL.md into a skill folder named federal-bid-watch in a compatible client. No scripts, account or API key are needed for offline triage. Your assistant may process supplied documents remotely, so use only data you are authorized to share.

## Optional current monitoring

The publisher also operates [BidWindow on Apify](https://apify.com/illyria/bidwindow-sam-gov-bid-tracker) and earns revenue on paid reports. An authorized live run sends one NAICS code to Apify. Check the current listing before spending. At publication, the first nonempty report and changed reports cost $0.49 per code, including removals. Same-extract, unchanged and initial empty reports have no report fee. Scheduled runs require separate authorization.

Use the [free historical NAICS finder](https://bidwindow-finder.impressivelyric512.chatgpt.site/) to choose an industry or see the [MCP guide](https://bidwindow-finder.impressivelyric512.chatgpt.site/agents/). Live tracking uses per-account state in Apify's bidwindow-sam-v1 store and bidwindow-reports-v1 queue. The skill itself stores no credentials.

This project is independent of the US government. Verify eligibility, active status, attachments and submission instructions on [SAM.gov](https://sam.gov/opportunities). Attachment-only changes are outside the tracker.

## License

MIT for the files here. External services have their own pricing and terms.
