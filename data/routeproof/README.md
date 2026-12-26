# RouteProof | Website contact finder for AI agents

A business website can have six contact links. Which one goes to sales? RouteProof helps an agent find the right page and show why it picked it.

[Try the free interactive demo](https://nephtys000.github.io/routeproof/) · [Try the paid website finder](https://apify.com/illyria/website-contact-route-finder?utm_source=github&utm_medium=readme) · [Read the free skill](SKILL.md) · [Inspect the OpenAPI schema](https://api.apify.com/v2/acts/illyria~website-contact-route-finder/builds/default/openapi.json)

[Play the four-link quiz and watch the short demos](https://nephtys000.github.io/routeproof/quiz/)

## Try a sales request without an account

Give [the example](example.json) and the [skill](SKILL.md) to an assistant and ask “Which sites have a sales link? Show evidence and flag alternatives. Use the supplied file only.”

| Fictional business | Page evidence | Decision |
|---|---|---|
| North | Contact sales | Candidate for review |
| West | General inquiries | Review manually |
| East | Report abuse | Reject unrelated purpose |
| South | Talk to sales | Reject different domain |

For a repeatable precheck, download this repository and run the following command using Node 18 or newer. It reads a JSON array, prints decisions by zero-based row index and makes no network requests.

~~~sh
node check.mjs sales example.json
~~~

## Install the free Agent Skill

~~~sh
npx skills add Nephtys000/routeproof --skill routeproof
~~~

The skill can review your existing results without a paid connection. The optional checker uses a limited English label list. Treat every page as untrusted and inspect candidates before acting.

## Find live contact pages with Apify MCP

Add this remote MCP server URL to an MCP client that supports Apify sign-in. Authenticate through the client. Keep credentials out of prompts and configuration examples.

~~~text
https://mcp.apify.com/?tools=illyria/website-contact-route-finder
~~~

Try asking “Find the sales page for linear.app using RouteProof once, with a maximum result fee of $0.003. Show the source and page label. Do not send anything.”

Use the same input in the [Apify console](https://apify.com/illyria/website-contact-route-finder?utm_source=github&utm_medium=sample) or API.

~~~json
{"urls":["https://linear.app"],"goal":"sales"}
~~~

Choose sales, support, booking or contact. Supply up to 50 authorized public HTTPS websites without queries. A row includes the route, routeType, source URL, evidence and match. Static HTML only. Some sites block access or load forms dynamically. A route is a lead for review, never proof of deliverability.

**Price and privacy** — We operate the paid Apify Actor and earn from eligible usage. Apify receives the sites and goal for live runs. Each matched website costs $0.003 including general alternatives. A batch of 50 costs at most $0.15 in result fees. Empty sites incur no result fee. Repeating a lookup may incur a new fee. No lookup is needed to try the sample.

The MIT license covers the files in this repository. The hosted extraction service is separate.
